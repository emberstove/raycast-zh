# Raycast 简体中文汉化包

为 macOS 上的 Raycast 提供**纯中文**界面的非官方汉化方案。实测版本 **Raycast 2.18.1.0**。

> 社区汉化补丁，非官方中文版，不含 Raycast 安装程序。

## 特性

- **双层方案**：① 运行时 DOM 注入（主界面、设置、商店、命令、小组件等）+ ② 源码级字面量补丁（原生菜单、命令注册表、后端返回的动态文案、商店描述）
- **纯中文显示**：界面文案直接显示中文，不保留英文对照
- **品牌 / 技术名保留**：`Raycast`、`Pro`、`MCP`、`JSON`、`Wi-Fi`、`AI`、`Siri`、`VoiceOver`、`Apple Shortcuts`、`Quick AI`、`Raycast AI/Focus/Notes` 等保持原文；扩展名 / 软件名（如 `Linear`）不翻译
- **命令名保留英文以确保搜索**：命令标题、来源名（右侧灰字）保持英文，描述与操作项汉化
- **可一键还原**：两层安装前均自动备份，随时恢复英文原版
- **幂等**：重复安装会先从备份还原再重装，不会叠加

当前规模：DOM 映射表 **5522 条**；源码级补丁覆盖前端 157 个 JS chunk + 后端 `index.mjs`；商店描述译文 **3863 条**。

## 安装

两层都要跑。因为要写入 `/Applications/Raycast.app`，请在**系统终端**执行（若被拦截，给终端授予「完全磁盘访问权限」，不要用 `sudo` 改文件所有权）：

```bash
cd raycast-zh
pkill -x Raycast; sleep 1     # 先彻底退出
./install.sh                   # 第 1 层：注入 DOM 映射表 + 替换引擎
./install_native.sh            # 第 2 层：源码级补丁 + 商店描述译文
open -a Raycast                # 重开
```

> 关键：必须**完全退出** Raycast 再装，否则旧进程不会重新加载 JS 和映射表。

## 卸载 / 还原

```bash
pkill -x Raycast
./install_native.sh uninstall   # 还原第 2 层（JS 源码）
./raycast-zh.sh uninstall       # 还原第 1 层（HTML 注入）
open -a Raycast
```

## 查看状态 / 重建词库

```bash
./raycast-zh.sh status          # 查看注入状态
python3 build.py                # 从各词库源文件重建 dist/zh-CN.mapping.js
python3 audit_ui.py             # 自主审计：列出 UI 位置仍为英文的文案
```

`build.py` 会合并 `build_extra.py` / `build_core.py` / `build_*.py` / `r1*.py` / `r2*.py` 等全部词库，并按轮次覆盖（后出现的优先）。`install_native.sh` 另有独立的源码词库（`src_*.py` + 各轮 `RAW_*` 精确片段）。

## 目录结构

```
raycast-zh/
├── install.sh              # 第 1 层：HTML 注入安装脚本
├── install_native.sh       # 第 2 层：源码补丁 + 商店译文安装/还原脚本
├── raycast-zh.sh           # 第 1 层：状态 / 卸载辅助脚本
├── dist/
│   ├── zh-CN.mapping.js    # DOM 映射表（5522 条，build.py 生成）
│   └── inject.js           # 运行时替换引擎（MutationObserver，v5.2 低开销）
├── build.py                # 映射表构建入口（合并全部词库）
├── build_*.py, r*.py       # DOM 映射词库（按轮次）
├── src_*.py                # 源码级补丁词库（install_native.sh 用）
├── store_zh.py             # 商店扩展描述译文（3863 条）
├── audit_ui.py             # 自主审计脚本
├── tools/                  # 一次性工具：商店数据抓取 / 翻译 / 后处理
├── .gitignore              # 忽略运行时备份、原始数据、缓存
└── README.md
```

> `backup/`（安装时自动生成，含 Raycast 原始 JS/HTML）与 `store_all.json`（商店原始数据）不纳入版本控制。

## 工作原理

1. Raycast 界面由前端 HTML 入口加载，界面文案硬编码在 JS chunk 中，无官方语言文件。
2. 第 1 层把映射表与替换引擎内联注入到每个窗口入口 HTML 的 `<head>`（用注释标记包裹，便于还原）。替换引擎用 `MutationObserver` 监听 DOM，把命中的英文文本节点整段替换为纯中文（不做逐词硬拼，避免翻译腔）。
3. 第 2 层直接改前端 JS 与后端 `index.mjs` 里的 UI 字符串字面量，覆盖 DOM 注入够不到的原生菜单、命令注册表、小组件、后端动态文案；并在后端注入商店描述译文与标题防误译标记。
4. 卸载时按标记移除注入内容，并从备份还原 JS，恢复英文原版。

## 已知限制

- Raycast 更新后若 HTML/JS 结构变化，需重跑两层安装；一般无需重做映射表。
- 第三方扩展自带命令名、README 正文不翻译。
- 菜单栏原生 `NSMenu`（Swift 二进制内联字符串）无法覆盖，保持英文。
- 少数动态从系统读取的名称（如系统设置面板名）依赖映射表，遇到新名称可补入 `r20.py` 后重建。

## 安全提示

- 两层安装前均自动备份到 `backup/`，可随时还原。
- 第 2 层会改变 app 内文件签名；如触发系统拦截启动，运行 `./install_native.sh uninstall` 还原。
- 本补丁不含任何网络请求或数据收集代码。
