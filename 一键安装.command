#!/bin/bash
# Raycast 简体中文汉化 - 一键安装（自动删除旧版并安装最新版）
# 双击本文件，或在终端执行：bash "一键安装.command"
cd "$(dirname "$0")" || exit 1

echo "============================================"
echo " Raycast 简体中文汉化 - 一键安装"
echo "============================================"
echo ""

echo ">>> 第 1 步：安装/更新运行时注入引擎（5522 条映射 + v5.2 引擎）"
echo "    （会自动清除旧注入，再装新版）"
bash install.sh || { echo "安装失败"; exit 1; }
echo ""

echo ">>> 第 2 步：安装/更新源码补丁（前端 + 后端 + 商店译文）"
echo "    （会自动还原原始文件，再用最新词库重装）"
bash install_native.sh || { echo "安装失败"; exit 1; }
echo ""

echo ">>> 重启 Raycast 使改动生效"
pkill -x Raycast 2>/dev/null
sleep 2
open -a Raycast 2>/dev/null
echo ""

echo "============================================"
echo " 完成！汉化已更新到最新版。"
echo "============================================"
