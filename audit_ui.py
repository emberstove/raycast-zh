#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自主审计：从原始 JS 的 UI 位置抽取全部英文文案，与现有词库比对，列出残留。
UI 位置：title/text/label/placeholder/subtitle/description/searchPlaceholder/name/message/tooltip/aria-label/children 字段后的字面量。
"""
import re, json, glob, sys, importlib, collections, os

def decode(raw):
    try:
        return json.loads('"' + raw.replace('"', '\\"').replace("\\'", "'") + '"')
    except Exception:
        try: return raw.encode().decode('unicode_escape')
        except Exception: return raw

lit_re = re.compile(r'(`|"|\')((?:[^\\\n]|\\.)*?)\1')
ANCHOR = re.compile(r'(?:^|[,{(])\s*(title|text|label|placeholder|subtitle|description|searchPlaceholder|name|message|tooltip|aria-label|children)\s*:\s*$')
CHILD_TERNARY = re.compile(r'children:\s*[^,}]{0,80}?$')

BRAND = {
 'Raycast','Pro','MCP','JSON','Wi-Fi','AI','Siri','VoiceOver','Widgets','Granola','Claude','ChatGPT',
 'GitHub','Copilot','Monaco','OpenAI','Anthropic','Gemini','Ollama','Spotlight','macOS','iOS','Windows',
 'Apple','Shortcuts','Quick AI','AI Chat','Raycast Focus','Raycast Notes','Raycast Pro','Raycast AI','Raycast Dark','Raycast Light',
}

def clean(s):
    if len(s) < 2 or len(s) > 260: return False
    if not re.search(r'[A-Za-z]{2,}', s): return False
    if not re.match(r'^[\x20-\x7e\u00a0-\u00ff\u2018\u2019\u201c\u201d\u2013\u2014\u2026]+$', s): return False
    ok = sum(1 for ch in s if ch.isalpha() or ch in ' .,!?;:\'"()[]-–—…/&%+*#@$')
    if ok / len(s) < 0.93: return False
    if re.search(r'(=>|function|return|var\(|#[0-9a-fA-F]{3,6}|https?://|www\.|\{\{|window\.|document\.|\.js\b|\.css\b|\.svg\b|\.png\b|rgba?\(|cubic-bezier|crypto|prototype|\.length|\.map\(|\.filter\(|\.push\(|\.slice\(|\.replace\(|\.split\(|\.join\(|\.toLowerCase|\.toUpperCase|\.then\(|\.catch\(|JSON\.|Object\.|Array\.|console\.|setTimeout|addEventListener|preventDefault|stopPropagation|defineProperty|createElement|querySelector|\.current\b|\.value\b|\.type\b)', s): return False
    if re.search(r'[,;{}<>=|$&\\^~`]', s): return False
    if re.match(r'^[a-z0-9_.-]+$', s): return False
    if re.search(r'[a-z]{2,}[A-Z][a-z]+', s): return False
    if re.search(r'(^|[^A-Za-z])[a-z]+_[a-z_]+', s): return False
    if re.search(r'\b(fn|cb|el|e|t|n|r|o|i|a|s|c|u|d|p|m|v|h|f|g|y|w|x|k|b|l|j|q|z)\.[a-zA-Z]', s): return False
    if s.count('.') >= 2 and not re.search(r'\.\s', s): return False
    return True

def load_known():
    mp = open('dist/zh-CN.mapping.js', encoding='utf-8').read()
    keys = set()
    for m in re.finditer(r'^\s*("(?:[^"\\]|\\.)*")\s*:', mp, re.M):
        try: keys.add(json.loads(m.group(1)))
        except Exception: pass
    srcraw = set()
    sys.path.insert(0, '.')
    for mod in ['src_map', 'src_advanced', 'src_ext', 'src_round13', 'src_round14']:
        try: m = importlib.import_module(mod)
        except ImportError: continue
        for k, v in vars(m).items():
            if isinstance(v, dict):
                for kk in v: srcraw.add(decode(kk))
    return keys, srcraw

def extract(ui_only=True):
    out = collections.defaultdict(set)  # string -> files
    for f in sorted(glob.glob('backup/js/*.js')):
        name = os.path.basename(f)
        c = open(f, encoding='utf-8', errors='ignore').read()
        for m in lit_re.finditer(c):
            raw = m.group(2)
            s = decode(raw)
            if not clean(s): continue
            if ui_only:
                ctx = c[max(0, m.start() - 60):m.start()]
                if not (ANCHOR.search(ctx) or CHILD_TERNARY.search(ctx)):
                    # JSX 文本片段（相邻两段之间出现 > 或 (0,X.jsx) 的情况先不抓）
                    continue
            out[s].add(name)
    return out

if __name__ == '__main__':
    keys, srcraw = load_known()
    ui = extract(True)
    res = {s: fs for s, fs in ui.items() if s not in keys and s not in srcraw}
    print('UI-position unique:', len(ui), '| known:', len(ui) - len(res), '| residual:', len(res))
    byfile = collections.defaultdict(list)
    for s, fs in res.items():
        for f in fs: byfile[f].append(s)
    json.dump({s: sorted(fs) for s, fs in res.items()}, open('/tmp/ui_residual.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for f, ss in sorted(byfile.items(), key=lambda x: -len(x[1]))[:45]:
        print(f'{len(ss):4} {f}')
