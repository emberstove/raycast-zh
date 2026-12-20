// ============================================================
// Raycast 简体中文汉化 - 注入引擎 v5.2
// 运行时把界面英文替换为简体中文（纯中文版）
//
// v5.2 性能优化：全量兜底扫描间隔 1.2s -> 2.5s，且窗口隐藏时跳过，
//    降低后台 CPU 空转；实时性仍由 MutationObserver 保证，不受影响。
//
// v5 核心变更（解决「半英半中」翻译腔）：
//   - 彻底移除「子串/逐词替换」兜底。旧版在整句未命中时会把句子里
//     认识的单词逐个换成中文，拼出「上下文你 want available 在 所有
//     conversations」这类怪句，比不翻还难读。
//   - 现在只做「整段精确匹配」：文本节点/属性整段命中映射表才替换，
//     否则原样保留英文，绝不再产出半英半中。
//   - 同时保留元素级 textContent 整句替换（应对 React 把一句话拆成
//     多个文本节点的情况）。
// ============================================================

(function () {
  "use strict";

  const MAP = window.__RAYCAST_ZH_MAP__ || {};
  if (!MAP || Object.keys(MAP).length === 0) return;

  // 归一化索引：压缩空白 + 统一弯引号，便于容错匹配
  const norm = (s) => s.replace(/\s+/g, " ").trim();
  const unify = (s) => s.replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"');

  const INDEX = new Map(); // 归一化 key -> 译文
  for (const k of Object.keys(MAP)) {
    const n = norm(k);
    if (!INDEX.has(n)) INDEX.set(n, MAP[k]);
  }
  const INDEX_UNIFIED = new Map();
  for (const [k, v] of INDEX) {
    const u = unify(k);
    if (!INDEX_UNIFIED.has(u)) INDEX_UNIFIED.set(u, v);
  }

  // 精确查找：只接受整段匹配（允许首尾空白、尾部句号/省略号差异、弯直引号差异）
  function lookupExact(raw) {
    if (!raw || !/[A-Za-z]/.test(raw)) return null;
    const t = norm(raw);
    if (!t) return null;
    const forms = [t];
    const noTail = t.replace(/[.。!！？?]+$/, "").trim();
    if (noTail && noTail !== t) forms.push(noTail);
    forms.push(t + ".");
    for (const f of forms) {
      if (INDEX.has(f)) return INDEX.get(f);
      const u = unify(f);
      if (INDEX_UNIFIED.has(u)) return INDEX_UNIFIED.get(u);
    }
    return null;
  }

  // 自主审计用：记录所有「看到了但词库未命中」的英文，方便下次无需截图即可定位残留。
  const MISSED = new Map();
  function noteMiss(raw) {
    const t = norm(raw);
    if (!t || t.length < 2 || MISSED.size > 800) return;
    if (!/[A-Za-z]{2,}/.test(t)) return;
    // U+2060 是后端给扩展/软件标题加的防误译标记（如 Linear），不计入缺失统计
    if (t.indexOf("\u2060") !== -1) return;
    if (!MISSED.has(t)) MISSED.set(t, 1);
  }

  const WHOLE_DONE = new WeakSet();
  const TEXT_SRC = new WeakMap();
  const ATTR_SRC = new WeakMap();
  const ATTRS = ["placeholder", "aria-label", "title", "alt", "value"];

  function isSkipElement(el) {
    if (!el) return false;
    const tag = el.tagName;
    return (
      tag === "SCRIPT" ||
      tag === "STYLE" ||
      tag === "INPUT" ||
      tag === "TEXTAREA" ||
      (el.isContentEditable === true)
    );
  }

  // 收集元素下所有文本节点（跳过 script/style/input）
  function textNodesOf(root) {
    const out = [];
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    let node;
    while ((node = walker.nextNode())) {
      const p = node.parentElement;
      if (p && isSkipElement(p)) continue;
      out.push(node);
    }
    return out;
  }

  // 元素级整句替换：把整个元素的文本拼起来做整段匹配（应对 React 拆节点）
  function translateWholeElement(el) {
    if (!el || el.nodeType !== Node.ELEMENT_NODE) return false;
    if (isSkipElement(el) || WHOLE_DONE.has(el)) return false;
    const text = el.textContent;
    if (!text || !/[A-Za-z]/.test(text)) return false;
    if (norm(text).length < 12) return false;
    const full = lookupExact(text);
    if (full === null) return false;
    const nodes = textNodesOf(el);
    if (nodes.length === 0) return false;
    nodes[0].nodeValue = full;
    for (let i = 1; i < nodes.length; i++) nodes[i].nodeValue = "";
    WHOLE_DONE.add(el);
    return true;
  }

  function translateTextNode(node) {
    const text = node.nodeValue;
    if (!text || !text.trim() || !/[A-Za-z]/.test(text)) return false;
    const p = node.parentElement;
    if (p && WHOLE_DONE.has(p)) return false;
    if (TEXT_SRC.get(node) === text) return false;
    TEXT_SRC.set(node, text);
    const zh = lookupExact(text);
    // 只做整段替换，未命中就保持英文原样（绝不逐词硬拼）
    if (zh === null) { noteMiss(text); return false; }
    const lead = text.match(/^\s*/)[0];
    const trail = text.match(/\s*$/)[0];
    const result = lead + zh + trail;
    if (result !== text) {
      node.nodeValue = result;
      return true;
    }
    return false;
  }

  function translateAttributes(el) {
    if (!el || el.nodeType !== Node.ELEMENT_NODE) return;
    let state = ATTR_SRC.get(el);
    if (!state) {
      state = {};
      ATTR_SRC.set(el, state);
    }
    for (const attr of ATTRS) {
      const v = el.getAttribute(attr);
      if (!v || !/[A-Za-z]/.test(v)) continue;
      const zh = lookupExact(v);
      // 不再用「上次已处理」短路：React 重渲染会把 placeholder 写回英文，
      // 只要当前值仍能命中词条就重新写回中文。
      if (zh !== null && zh !== v) {
        el.setAttribute(attr, zh);
      }
    }
  }

  function translateTree(root) {
    if (!root) return;
    // 第 1 遍：元素级整句替换（先做，优先命中被拆分的长句）
    if (root.nodeType === Node.ELEMENT_NODE && !isSkipElement(root)) {
      translateWholeElement(root);
      if (root.querySelectorAll) {
        const els = root.querySelectorAll("*");
        for (const el of els) {
          if (!isSkipElement(el)) translateWholeElement(el);
        }
      }
    }
    // 第 2 遍：文本节点整段替换
    const nodes = textNodesOf(root);
    for (const node of nodes) translateTextNode(node);
    // 第 3 遍：属性
    if (root.nodeType === Node.ELEMENT_NODE) {
      const all = [root];
      if (root.querySelectorAll) {
        all.push(...root.querySelectorAll("input, textarea, [aria-label], [title], [alt], [placeholder]"));
      }
      for (const el of all) translateAttributes(el);
    }
  }

  function init() {
    if (document.body) translateTree(document.body);

    const observer = new MutationObserver((mutations) => {
      for (const m of mutations) {
        if (m.type === "childList") {
          for (const n of m.addedNodes) {
            if (n.nodeType === Node.TEXT_NODE) {
              translateTextNode(n);
            } else if (n.nodeType === Node.ELEMENT_NODE) {
              translateTree(n);
            }
          }
        } else if (m.type === "characterData") {
          translateTextNode(m.target);
          if (m.target.parentElement) translateWholeElement(m.target.parentElement);
        } else if (m.type === "attributes") {
          const el = m.target;
          if (el && ATTRS.indexOf(m.attributeName) !== -1) {
            translateAttributes(el);
          }
        }
      }
    });

    observer.observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ATTRS,
      characterData: true,
    });

    // 兜底：定时全量重扫（窗口隐藏时跳过，降低后台 CPU 空转）
    setInterval(() => {
      if (document.hidden) return;
      if (document.body) translateTree(document.body);
    }, 2500);

    window.__RAYCAST_ZH_STATS__ = () => ({
      mapped: Object.keys(MAP).length,
      engine: "v5.1-whole-only",
      missed: MISSED.size,
      missedSamples: Array.from(MISSED.keys()).slice(0, 100),
    });
  }

  if (document.body) {
    init();
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
