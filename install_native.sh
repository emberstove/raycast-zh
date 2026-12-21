#!/bin/bash
# Raycast 简体中文汉化 - 源码级补丁（前端 + 后端 + 商店描述）
# 用途：DOM 注入够不到的原生菜单、命令注册表、小组件与后端返回的界面文案，
#       直接改前端/后端 JS 里的 UI 字面量字符串，并在后端注入商店描述译文。
# 特性：改前完整备份、幂等、可一键还原。
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP="/Applications/Raycast.app"
RES="$APP/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources"
FRONTEND="$RES/frontend"
BACKEND="$RES/backend"
BK="$DIR/backup/js"
BK_BACKEND="$DIR/backup/backend"
STAMP="$DIR/.native_applied"

[ -d "$FRONTEND" ] || { echo "未找到 Raycast 前端目录"; exit 1; }

ACTION="${1:-install}"

restore_all() {
  restored=0
  if [ -d "$BK" ]; then
    for bkf in "$BK"/*.js; do
      [ -e "$bkf" ] || continue
      cp "$bkf" "$FRONTEND/$(basename "$bkf")"
      restored=$((restored+1))
    done
  fi
  if [ -f "$BK_BACKEND/index.mjs" ]; then
    cp "$BK_BACKEND/index.mjs" "$BACKEND/index.mjs"
    restored=$((restored+1))
  fi
  echo "$restored"
}

case "$ACTION" in
  uninstall|restore)
    echo "=== 还原 JS 源码 ==="
    if [ ! -d "$BK" ] && [ ! -f "$BK_BACKEND/index.mjs" ]; then echo "无备份目录，无需还原"; exit 0; fi
    n=$(restore_all)
    rm -f "$STAMP"
    echo "✓ 已还原 $n 个 JS 文件（前端 + 后端）"
    echo "请完全退出并重新打开 Raycast。"
    exit 0
    ;;
  install) ;;
  *) echo "用法：$0 [install|uninstall]"; exit 1 ;;
esac

# 已应用则自动还原为原始英文，再用当前词库重装（确保词库更新生效）
if [ -f "$STAMP" ]; then
  echo "⚠ 检测到源码补丁已应用，先还原为原始文件再重装（应用最新词库）..."
  restore_all >/dev/null
  echo "✓ 已还原原始 JS"
  rm -f "$STAMP"
fi

# 备份所有将被修改的 JS 文件（首次）
mkdir -p "$BK" "$BK_BACKEND"
echo "=== 备份 JS 文件 ==="
bcount=0
for f in "$FRONTEND"/*.js; do
  [ -e "$f" ] || continue
  name="$(basename "$f")"
  [ -e "$BK/$name" ] || { cp "$f" "$BK/$name"; bcount=$((bcount+1)); }
done
if [ -f "$BACKEND/index.mjs" ] && [ ! -e "$BK_BACKEND/index.mjs" ]; then
  cp "$BACKEND/index.mjs" "$BK_BACKEND/index.mjs"
  bcount=$((bcount+1))
fi
echo "✓ 已备份 $bcount 个 JS 文件到 $BK / $BK_BACKEND"

# 执行精确字面量替换
echo "=== 应用源码级汉化 ==="
python3 - "$DIR" "$FRONTEND" "$BACKEND/index.mjs" <<'PYEOF'
import sys, re, glob, os, json
DIR, FRONTEND, BACKEND_FILE = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, DIR)

from src_map import SRC_MAP, LITERAL_MAP
SRC_MAP = dict(SRC_MAP)
LITERAL_MAP = dict(LITERAL_MAP)
for mod_name, names in [
    ('src_advanced', ('SRC_ADVANCED',)),
    ('src_ext', ('SRC_EXT', 'LITERAL_EXT')),
    ('src_round13', ('SRC_ROUND13', 'LITERAL_ROUND13')),
    ('src_round14', ('SRC_ROUND14', 'LITERAL_ROUND14')),
    ('src_round15', ('SRC_ROUND15', 'LITERAL_ROUND15')),
    ('src_round16', ('SRC_ROUND16', 'LITERAL_ROUND16')),
    ('src_round17', ('SRC_ROUND17', 'LITERAL_ROUND17')),
    ('src_round18', ('SRC_ROUND18', 'LITERAL_ROUND18')),
    ('src_round19', ('SRC_ROUND19', 'LITERAL_ROUND19')),
    ('src_round20', ('SRC_ROUND20', 'LITERAL_ROUND20')),
    ('src_round21', ('SRC_ROUND21', 'LITERAL_ROUND21')),
]:
    try:
        m = __import__(mod_name)
    except ImportError:
        continue
    for nm in names:
        d = getattr(m, nm, None) or {}
        if nm.startswith('SRC'):
            SRC_MAP.update(d)
        else:
            LITERAL_MAP.update(d)

try:
    from src_round18 import RAW_BACKEND
except Exception:
    RAW_BACKEND = {}
try:
    from r20 import NO_TOKEN20, RAW_FRONTEND, RAW_BACKEND_20
except Exception:
    NO_TOKEN20, RAW_FRONTEND, RAW_BACKEND_20 = set(), {}, {}
try:
    from r21 import RAW_FRONTEND_21
except Exception:
    RAW_FRONTEND_21 = {}
try:
    from r23 import RAW_FRONTEND_23, SRC23
except Exception:
    RAW_FRONTEND_23, SRC23 = {}, {}
SRC_MAP.update(SRC23)
RAW_FRONTEND = dict(RAW_FRONTEND)
RAW_FRONTEND.update(RAW_FRONTEND_21)
RAW_FRONTEND.update(RAW_FRONTEND_23)
RAW_BACKEND = dict(RAW_BACKEND)
RAW_BACKEND.update(RAW_BACKEND_20)
try:
    from store_zh import STORE_MAP
except Exception:
    STORE_MAP = {}

# 统一术语：Widget / Widgets -> 小组件
def fix_widget(v):
    v = re.sub(r'\bWidgets\b', '小组件', v)
    v = re.sub(r'\bWidget\b', '小组件', v)
    return v
SRC_MAP = {k: fix_widget(v) for k, v in SRC_MAP.items()}
LITERAL_MAP = {k: fix_widget(v) for k, v in LITERAL_MAP.items()}

# UI 字段锚点：只替换这些字段后的字符串字面量，避免误伤变量名/key/logic
FIELDS = "title|text|children|label|placeholder|subtitle|searchPlaceholder|description|detail|catalogTitle|name|tooltip|aria-label"
FIELD_RE = re.compile(r'(\b(?:' + FIELDS + r')\s*:\s*)(`|"|\')((?:[^\\\n]|\\.)*?)\2')
# 解构默认值：text:t=`Done`
DEFAULT_RE = re.compile(r'(\b(?:' + FIELDS + r')\s*:\s*[A-Za-z_$][\w$]*\s*=\s*)(`|"|\')((?:[^\\\n]|\\.)*?)\2')

# 裸字面量（children 文本 / 模板字符串 / toast）：合并成一个正则，单次扫描
LITERAL_RE = None
if LITERAL_MAP:
    _alt = "|".join(re.escape(k) for k in sorted(LITERAL_MAP, key=len, reverse=True))
    LITERAL_RE = re.compile(_alt)

# 短语 token 级替换：整段字面量等于含空格的 UI 短语才替换
WORD_MAP = {k: v for k, v in SRC_MAP.items() if ' ' in k and k not in NO_TOKEN20}
TOKEN_RE = re.compile(r'(`|"|\')((?:[^\\\n]|\\.)*?)\1')

hits = {}
changed_files = 0
backend_hits = 0

def field_sub(m):
    raw = m.group(3)
    zh = SRC_MAP.get(raw)
    if zh is None:
        return m.group(0)
    hits[raw] = hits.get(raw, 0) + 1
    return m.group(1) + m.group(2) + zh + m.group(2)

def lit_sub(m):
    raw = m.group(0)
    zh = LITERAL_MAP.get(raw)
    if zh is None:
        return raw
    hits[raw] = hits.get(raw, 0) + 1
    return zh

def tok_sub(m):
    raw = m.group(2)
    zh = WORD_MAP.get(raw)
    if zh is None:
        return m.group(0)
    hits[raw] = hits.get(raw, 0) + 1
    return m.group(1) + zh + m.group(1)

def apply_text_patch(c):
    c = FIELD_RE.sub(field_sub, c)
    c = DEFAULT_RE.sub(field_sub, c)
    if LITERAL_RE is not None:
        c = LITERAL_RE.sub(lit_sub, c)
    c = TOKEN_RE.sub(tok_sub, c)
    return c

# 命令搜索结果右侧灰色文字是「扩展/命令来源名」，属于品牌/标识，应保持英文。
# 在整段汉化之后，只把这些特定位置的名称还原为英文，并加 U+2060 防止运行时注入再次翻译；
# 命令标题、描述、设置项等其他译文完全不受影响。
PROPER_SUBTITLES = {
    "Browser Extension", "Browser Extensions", "Widgets", "Taskbar",
    "Raycast Debug", "AI Project", "Free Trial", "Raycast AI", "Raycast",
    "System Settings", "Windows Settings", "Quicklinks", "Script Commands",
    "Clipboard History", "Raycast Wrapped", "Apple Shortcuts",
    "Raycast for Teams", "Emoji Search", "AI Chat: Sessions",
}
ZW = "\u2060"

def protect_extension_names(c, orig):
    # 1) 内置扩展注册表的顶层 title:key:`xxx`,title:`...`
    for key, en in re.findall(r'=\w+\(\{key:`([^`]+)`,title:`([^`]+)`', orig):
        pat = re.compile(r'(=\w+\(\{key:`' + re.escape(key) + r'`,title:`)([^`]*)(`)')
        c = pat.sub(lambda m, en=en: m.group(1) + en + ZW + m.group(3), c)
    # 2) 跨平台扩展名（System Settings / Windows Settings）动态标题
    if re.search(r'key:`preferences`,title:\w+\(\{macos:`System Settings`,windows:`Windows Settings`\}\)', orig):
        c = re.sub(
            r'(key:`preferences`,title:)(\w+)(\(\{macos:`)([^`]*)`(,windows:`)([^`]*)`(\}\))',
            lambda m: m.group(1) + m.group(2) + m.group(3) + 'System Settings' + ZW +
                      '`' + m.group(5) + 'Windows Settings' + ZW + '`' + m.group(7), c)
    # 2.1) 系统设置命令的动态副标题回退值（paneName 缺失时显示来源名 System Settings）
    if 'e.payload.paneName??`System Settings`' in orig:
        c = c.replace('e.payload.paneName??`System Settings`',
                      'e.payload.paneName??`System Settings' + ZW + '`')
    # 2.2) 系统设置分类 paneName：中文系统下 localizedName 返回中文分类名
    #      （辅助功能/桌面与程序坞/键盘…），改用英文原名 e.name 并加防误译标记，
    #      避免注入引擎又把英文分类名翻回中文。map 的 value 只用于 paneName，
    #      name 字段（命令标题）不受影响，仍是本地化中文。
    OLD_PANE = 'new Map(e.filter(e=>!e.anchor).map(e=>[e.path,e.localizedName??e.name]))'
    NEW_PANE = 'new Map(e.filter(e=>!e.anchor).map(e=>[e.path,e.name+"\\u2060"]))'
    if OLD_PANE in c:
        c = c.replace(OLD_PANE, NEW_PANE)
    # 3) 命令级 subtitle 中为来源名/品牌名的字面量
    for cmd, sub in re.findall(r'title:`([^`]+)`,subtitle:`([^`]+)`', orig):
        if sub not in PROPER_SUBTITLES:
            continue
        cmd_zh = SRC_MAP.get(cmd, cmd)
        pat = re.compile(r'(title:`' + re.escape(cmd_zh) + r'`,subtitle:`)([^`]*)(`)')
        c = pat.sub(lambda m, sub=sub: m.group(1) + sub + ZW + m.group(3), c)
    return c

# 1) 前端全部 JS chunk
for f in glob.glob(FRONTEND + "/*.js"):
    try:
        c = open(f, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    orig = c
    for old, new in RAW_FRONTEND.items():
        if old in c:
            c = c.replace(old, new)
    c = apply_text_patch(c)
    c = protect_extension_names(c, orig)
    if c != orig:
        open(f, "w", encoding="utf-8").write(c)
        changed_files += 1

# 2) 后端 index.mjs（内置命令 / 小组件 / 扩展清单）
backend_changed = False
try:
    c = open(BACKEND_FILE, encoding="utf-8", errors="ignore").read()
except Exception:
    c = ""
if c:
    orig = c
    for old, new in RAW_BACKEND.items():
        if old in c:
            c = c.replace(old, new)
    before = sum(hits.values())
    c = apply_text_patch(c)
    c = protect_extension_names(c, orig)
    backend_hits = sum(hits.values()) - before
    # 2.1 商店描述译文：写入后端响应
    if STORE_MAP and 'globalThis.__raycastZhStore=tr})();' not in c:
        payload = json.dumps(STORE_MAP, ensure_ascii=False)
        helper = (
            "\n;(function(){var M=" + payload + ";var seen=new WeakSet();"
            "function tr(x){if(!x||typeof x!=='object')return x;if(seen.has(x))return x;seen.add(x);"
            "if(Array.isArray(x)){for(var i=0;i<x.length;i++)tr(x[i]);return x}"
            "if(typeof x.title==='string'&&x.title&&x.title.indexOf('\\u2060')===-1&&(typeof x.store_url==='string'||typeof x.download_count==='number'||Array.isArray(x.icons))){x.title=x.title+'\\u2060'}"
            "if(typeof x.description==='string'){var y=M[x.description]||M[x.description.trim()];if(y)x.description=y}"
            "for(var k in x){if(k!=='description'&&k!=='title')tr(x[k])}return x}"
            "globalThis.__raycastZhStore=tr})();\n"
        )
        def rep_once(text, old, new, label):
            n = text.count(old)
            if n == 1:
                return text.replace(old, new)
            print("  ⚠ 商店补丁未命中：" + label + "（出现 " + str(n) + " 次）")
            return text
        c = rep_once(c,
            "return(await Py.get(c,{headers:e,signal:i})).body",
            "return globalThis.__raycastZhStore((await Py.get(c,{headers:e,signal:i})).body)",
            "store.searchPages")
        c = rep_once(c,
            "return(await Py.post(`store_listings/latest`,{json:{filter:{id:e}},headers:t})).body.data",
            "return globalThis.__raycastZhStore((await Py.post(`store_listings/latest`,{json:{filter:{id:e}},headers:t})).body.data)",
            "store.extensionsByIds")
        c = rep_once(c,
            "body;return{...i,readme:i.readme?yes(i.readme):null}",
            "body;globalThis.__raycastZhStore(i);return{...i,readme:i.readme?yes(i.readme):null}",
            "store.extension")
        c = rep_once(c,
            "return W9o(n.body,r.body)}catch(e){throw V.error(`handler::store`,`Error fetching your extensions`",
            "return globalThis.__raycastZhStore(W9o(n.body,r.body))}catch(e){throw V.error(`handler::store`,`Error fetching your extensions`",
            "store.userExtensions")
        c = rep_once(c,
            "\"store.organizationRecommendedExtensions\":async()=>T9o.get()",
            "\"store.organizationRecommendedExtensions\":async()=>globalThis.__raycastZhStore(await T9o.get())",
            "store.organizationRecommendedExtensions")
        c = c + helper
    if c != orig:
        open(BACKEND_FILE, "w", encoding="utf-8").write(c)
        backend_changed = True

total_hits = sum(hits.values())
total_keys = len(SRC_MAP) + len(LITERAL_MAP)
print(f"✓ 修改了 {changed_files} 个前端 JS 文件 + 后端 {'1' if backend_changed else '0'} 个文件，共 {total_hits} 处替换（前端词表 {total_keys} 条，商店描述 {len(STORE_MAP)} 条）")
print("=== 替换数 Top 25 ===")
for k, v in sorted(hits.items(), key=lambda x: -x[1])[:25]:
    label = k if len(k) <= 48 else k[:48] + "…"
    print(f"  {v:3}  {label}")
if len(hits) < total_keys:
    miss = total_keys - len(hits)
    print(f"  其余 {miss} 条词条在本版本未出现（多为别名/已翻译变体），不影响使用。")
PYEOF

date +%s > "$STAMP"
echo "✓ 源码级汉化完成（标记：${STAMP}）"
echo ""
echo "⚠ 重要：请完全退出 Raycast 后重新打开，改动才会生效。"
echo "⚠ 还原命令：$0 uninstall"
