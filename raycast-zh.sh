#!/bin/bash
# ============================================================
# Raycast 简体中文汉化 - 安装 / 还原 / 状态 一体化脚本
# 通用注入式：只往 HTML 入口注入脚本引用，不改任何 JS 二进制
# ============================================================

set -euo pipefail

APP="/Applications/Raycast.app"
FRONTEND="$APP/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources/frontend"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/dist"
BACKUP_DIR="$SCRIPT_DIR/backup"

MARK_START='<!-- RAYCAST-ZH-INJECT-START -->'
MARK_END='<!-- RAYCAST-ZH-INJECT-END -->'

# ---------- 颜色输出 ----------
c_red='\033[0;31m'; c_green='\033[0;32m'; c_yellow='\033[0;33m'; c_blue='\033[0;34m'; c_reset='\033[0m'
ok()  { echo -e "${c_green}✓${c_reset} $1"; }
err() { echo -e "${c_red}✗${c_reset} $1"; }
info(){ echo -e "${c_blue}ℹ${c_reset} $1"; }
warn(){ echo -e "${c_yellow}⚠${c_reset} $1"; }

# ---------- 前置检查 ----------
precheck() {
  if [ ! -d "$APP" ]; then
    err "未找到 Raycast，请确认已安装在 /Applications"
    exit 1
  fi
  if [ ! -d "$FRONTEND" ]; then
    err "未找到 Raycast 前端资源目录，可能版本结构不同：$FRONTEND"
    exit 1
  fi
  if [ ! -f "$DIST_DIR/zh-CN.mapping.js" ] || [ ! -f "$DIST_DIR/inject.js" ]; then
    err "缺少补丁文件，请确认 dist/zh-CN.mapping.js 与 dist/inject.js 存在"
    exit 1
  fi
}

# ---------- 检测是否已安装 ----------
is_installed() {
  local html
  for html in "$FRONTEND"/*.html; do
    [ -e "$html" ] || continue
    if grep -q "$MARK_START" "$html" 2>/dev/null; then
      return 0
    fi
  done
  return 1
}

# ---------- 备份 ----------
do_backup() {
  if [ -d "$BACKUP_DIR" ]; then
    info "已存在备份目录，跳过备份（如需重新备份请先删除 $BACKUP_DIR）"
    return 0
  fi
  mkdir -p "$BACKUP_DIR"
  cp "$FRONTEND"/*.html "$BACKUP_DIR/" 2>/dev/null
  ok "已备份 HTML 入口文件到 $BACKUP_DIR"
}

# ---------- 安装 ----------
do_install() {
  if is_installed; then
    warn "检测到已安装汉化，请先运行：$0 uninstall"
    exit 1
  fi

  do_backup

  # 内联注入内容（含多行 JS，交给 Python 处理，避免 awk 换行问题）
  local inject_file
  inject_file="$(mktemp)"
  {
    echo "$MARK_START"
    echo '<script>'
    cat "$DIST_DIR/zh-CN.mapping.js"
    echo '</script>'
    echo '<script>'
    cat "$DIST_DIR/inject.js"
    echo '</script>'
    echo "$MARK_END"
  } > "$inject_file"

  local html injected=0
  for html in "$FRONTEND"/*.html; do
    [ -e "$html" ] || continue
    if grep -q "$MARK_START" "$html" 2>/dev/null; then
      continue
    fi
    # 用 Python 在 </head> 前插入注入块（严格互逆的字符串替换，保证无损还原）
    python3 - "$html" "$inject_file" <<'PYEOF'
import sys
html_path, inject_path = sys.argv[1], sys.argv[2]
with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()
with open(inject_path, "r", encoding="utf-8") as f:
    inject = f.read()
if "</head>" not in content:
    sys.exit("未找到 </head> 标签：" + html_path)
inject = inject.rstrip("\n") + "\n  "
content = content.replace("</head>", inject + "</head>", 1)
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)
PYEOF
    injected=$((injected + 1))
  done
  rm -f "$inject_file"

  ok "已向 $injected 个窗口入口注入汉化脚本"
  info "请完全退出 Raycast（菜单栏图标 → Quit Raycast）后重新打开，即可看到中文界面"
}

# ---------- 还原 ----------
do_uninstall() {
  local html restored=0
  for html in "$FRONTEND"/*.html; do
    [ -e "$html" ] || continue
    if grep -q "$MARK_START" "$html" 2>/dev/null; then
      # 用 Python 移除注入块（严格互逆替换，保证无损还原）
      python3 - "$html" "$MARK_START" "$MARK_END" <<'PYEOF'
import sys
html_path, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()
# 注入块 = start + 内容 + end + "\n  "（安装时构造）；还原时把「块 + </head>」替换回「</head>」
s = content.find(start)
e = content.find(end)
if s != -1 and e != -1:
    e2 = e + len(end)
    block = content[s:e2 + 3]  # 含末尾 "\n  "
    content = content.replace(block + "</head>", "</head>", 1)
with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)
PYEOF
      restored=$((restored + 1))
    fi
  done

  if [ "$restored" -gt 0 ]; then
    ok "已从 $restored 个窗口入口移除汉化，还原为英文原版"
  else
    warn "未检测到已安装的汉化，无需还原"
  fi
}

# ---------- 状态 ----------
do_status() {
  precheck
  if is_installed; then
    ok "汉化状态：已安装"
    local html
    for html in "$FRONTEND"/*.html; do
      [ -e "$html" ] || continue
      if grep -q "$MARK_START" "$html" 2>/dev/null; then
        info "  已注入：$(basename "$html")"
      fi
    done
    if [ -d "$BACKUP_DIR" ]; then
      info "备份目录：$BACKUP_DIR"
    fi
    info "映射条目数：$(grep -c '":' "$DIST_DIR/zh-CN.mapping.js" 2>/dev/null || echo 0)"
  else
    warn "汉化状态：未安装"
  fi
}

# ---------- 主逻辑 ----------
case "${1:-}" in
  install)   precheck; do_install ;;
  uninstall) precheck; do_uninstall ;;
  restore)   precheck; do_uninstall ;;
  status)    do_status ;;
  *)
    echo "用法：$0 {install|uninstall|restore|status}"
    echo ""
    echo "  install   安装汉化（自动备份）"
    echo "  uninstall 卸载汉化，还原英文原版"
    echo "  restore   同 uninstall"
    echo "  status    查看当前汉化状态"
    ;;
esac
