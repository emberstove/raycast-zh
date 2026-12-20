#!/bin/bash
# Raycast 简体中文汉化 - 安装脚本（在系统终端运行）
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP="/Applications/Raycast.app"
FRONTEND="$APP/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources/frontend"
MARK_START='<!-- RAYCAST-ZH-INJECT-START -->'
MARK_END='<!-- RAYCAST-ZH-INJECT-END -->'

[ -f "$DIR/dist/zh-CN.mapping.js" ] || { echo "缺少 dist/zh-CN.mapping.js"; exit 1; }
[ -f "$DIR/dist/inject.js" ] || { echo "缺少 dist/inject.js"; exit 1; }
[ -d "$FRONTEND" ] || { echo "未找到 Raycast 前端目录"; exit 1; }

# 若已注入过旧版，先清除旧注入（保留原始备份不变）
NEED_CLEAN=0
for h in "$FRONTEND"/*.html; do
  grep -q "$MARK_START" "$h" 2>/dev/null && NEED_CLEAN=1
done
if [ "$NEED_CLEAN" = "1" ]; then
  echo "⚠ 检测到已有注入，先清除旧注入内容..."
  for h in "$FRONTEND"/*.html; do
    [ -e "$h" ] || continue
    python3 - "$h" "$MARK_START" "$MARK_END" <<'PYEOF'
import sys
html, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
c = open(html, encoding="utf-8").read()
s = c.find(start); e = c.find(end)
if s != -1 and e != -1:
    e2 = e + len(end)
    blk = c[s:e2+3]
    c = c.replace(blk + "</head>", "</head>", 1)
open(html, "w", encoding="utf-8").write(c)
PYEOF
  done
  echo "✓ 旧注入已清除"
fi

BK="$DIR/backup"
if [ ! -d "$BK" ]; then mkdir -p "$BK"; cp "$FRONTEND"/*.html "$BK/"; echo "✓ 已备份到 $BK"; else echo "✓ 已存在备份 $BK"; fi

injected=0
for h in "$FRONTEND"/*.html; do
  [ -e "$h" ] || continue
  if grep -q "</head>" "$h"; then
    {
      echo "$MARK_START"
      echo '<script>'
      cat "$DIR/dist/zh-CN.mapping.js"
      echo '</script>'
      echo '<script>'
      cat "$DIR/dist/inject.js"
      echo '</script>'
      echo "$MARK_END"
    } > /tmp/.raycast-zh-block.txt
    python3 - "$h" <<'PYEOF'
import sys
html = sys.argv[1]
content = open(html, encoding="utf-8").read()
block = open("/tmp/.raycast-zh-block.txt", encoding="utf-8").read()
if "</head>" not in content:
    sys.exit("未找到 </head>: " + html)
block = block.rstrip("\n") + "\n  "
content = content.replace("</head>", block + "</head>", 1)
open(html, "w", encoding="utf-8").write(content)
PYEOF
    injected=$((injected+1))
  fi
done
rm -f /tmp/.raycast-zh-block.txt
echo "✓ 已注入 $injected 个窗口入口"
echo ""
echo "安装完成！重新打开 Raycast 即可看到中文界面。"
echo "卸载：$DIR/raycast-zh.sh uninstall（或 restore）"
