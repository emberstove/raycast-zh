# -*- coding: utf-8 -*-
# 第 19 轮：商店分类下拉、命令设置动作面板、返回按钮、日历“明天”，
# 以及动态返回的 macOS 系统设置面板名称（补进映射表，供注入引擎与源码补丁使用）。
R20 = {
    # ===== 修正 =====
    "Back": "返回",

    # ===== 商店分类（下拉与筛选，label 字段源码替换 + 映射）=====
    "AI Extensions": "AI 扩展",
    "Applications": "应用程序",
    "Communication": "沟通",
    "Data": "数据",
    "Documentation": "文档",
    "Design Tools": "设计工具",
    "Developer Tools": "开发者工具",
    "Finance": "金融",
    "Fun": "趣味",
    "Media": "媒体",
    "News": "新闻",
    "Productivity": "效率",
    "Security": "安全",
    "System": "系统",
    "Web": "网页",
    "Other": "其他",

    # ===== 命令动作面板 / 快捷键设置 / 返回 =====
    "Open Command Settings": "打开命令设置",
    "Update Hotkey": "更新快捷键",
    "Set Hotkey": "设置快捷键",
    "Set Hotkey…": "设置快捷键…",
    "Set Alias": "设置别名",
    "Set Alias…": "设置别名…",
    "Update Alias": "更新别名",
    "Open System Setting": "打开系统设置",
    "Open System Settings": "打开系统设置",
    "Open Windows Setting": "打开 Windows 设置",
    "Open Windows Settings": "打开 Windows 设置",

    # ===== 日期 =====
    "Tomorrow": "明天",
    "Remind Me Tomorrow": "明天提醒我",
    "Until Tomorrow": "到明天为止",

    # ===== macOS 系统设置面板名称（运行时动态获取，硬编码英文时由映射翻译）=====
    "Hearing Devices": "助听设备",
    "Hot Corner Shortcuts": "触发角快捷键",
    "Hover Text": "悬停文本",
    "Keyboard and Mouse Shortcuts": "键盘与鼠标快捷键",
    "Keyboard shortcuts": "键盘快捷键",
    "Language input methods": "语言输入法",
    "Live Speech": "实时语音",
    "Notifications from iPhone": "来自 iPhone 的通知",
    "Passwords": "密码",
    "Personal Voice": "个人声音",
    "Pointer Control": "指针控制",
    "Read & Speak": "朗读与讲话",
    "Translation Languages": "翻译语言",

    "Wi-Fi": "无线局域网",
    "Software Update": "软件更新",
    "Login Items & Extensions": "登录项与扩展",
    "Sharing": "共享",
    "Time Machine": "时间机器",
    "Transfer or Reset": "传输或还原",
    "Startup Disk": "启动磁盘",
    "Language & Region": "语言与地区",
    "Siri & Spotlight": "Siri 与聚焦",
    "Apple Intelligence & Siri": "Apple 智能与 Siri",
    "Autofill & Passwords": "自动填充与密码",
    "Control Center": "控制中心",
    "Desktop & Dock": "桌面与程序坞",
    "Displays": "显示器",
    "Privacy & Security": "隐私与安全性",
    "Spotlight": "聚焦",
    "Wallpaper": "墙纸",
    "Trackpad": "触控板",
    "Mouse": "鼠标",
    "Printers & Scanners": "打印机与扫描仪",
    "Game Center": "游戏中心",
    "Users & Groups": "用户与群组",
    "Internet Accounts": "互联网账户",
    "Touch ID & Password": "触控 ID 与密码",
    "Wallet & Apple Pay": "钱包与 Apple Pay",
    "Apple Account": "Apple 账户",
    "Apple ID": "Apple 账户",
    "Vision": "视觉",
    "Motion": "动态效果",
    "Live Captions": "实时字幕",
    "Hearing": "听力",
    "Sound Recognition": "声音识别",
    "Speech": "语音",
    "Motor": "动作",
    "Accessibility Keyboard": "辅助功能键盘",
    "Mouse & Trackpad": "鼠标与触控板",
    "Spoken Content": "朗读内容",
    "Typing Feedback": "键入反馈",
    "Head Pointer": "头部指针",
    "Dwell Control": "停留控制",
    "AssistiveTouch": "辅助触控",
    "Full Keyboard Access": "全键盘控制",
    "Color Filters": "色彩滤镜",
    "Night Shift": "夜览",
    "True Tone": "原彩显示",
    "Game Controllers": "游戏控制器",
    "Battery Health": "电池健康",
    "Screen Time": "屏幕使用时间",
    "Family Sharing": "家人共享",
    "Keyboard Settings": "键盘设置",
    "Trackpad Settings": "触控板设置",
    "Mouse Settings": "鼠标设置",
    "Displays Settings": "显示器设置",
    "Sound Settings": "声音设置",
    "Notifications Settings": "通知设置",
    "Focus Settings": "专注模式设置",
    "Wallpaper Settings": "墙纸设置",
    "Screen Saver Settings": "屏幕保护程序设置",
    "Privacy & Security Settings": "隐私与安全性设置",
    "Accessibility Settings": "辅助功能设置",
    "Apple Account Settings": "Apple 账户设置",
    "Wi-Fi Settings": "无线局域网设置",
    "Bluetooth Settings": "蓝牙设置",
    "Network Settings": "网络设置",
    "Battery Settings": "电池设置",
    "General Settings": "通用设置",
    "Control Center Settings": "控制中心设置",
    "Desktop & Dock Settings": "桌面与程序坞设置",
    "Lock Screen Settings": "锁定屏幕设置",
    "Menu Bar Settings": "菜单栏设置",
    "Spotlight Settings": "聚焦设置",
    "Apple Intelligence & Siri Settings": "Apple 智能与 Siri 设置",
    "Automations Settings": "自动化设置",
    "Game Center Settings": "游戏中心设置",
    "Screen Time Settings": "屏幕使用时间设置",
    "Family Sharing Settings": "家人共享设置",
    "Time Machine Settings": "时间机器设置",
    "Sharing Settings": "共享设置",
    "Software Update Settings": "软件更新设置",
    "Startup Disk Settings": "启动磁盘设置",
    "Users & Groups Settings": "用户与群组设置",
    "Date & Time Settings": "日期与时间设置",
    "Language & Region Settings": "语言与地区设置",
    "Touch ID & Password Settings": "触控 ID 与密码设置",
    "Wallet & Apple Pay Settings": "钱包与 Apple Pay 设置",
    "Internet Accounts Settings": "互联网账户设置",
    "Login Items & Extensions Settings": "登录项与扩展设置",
    "Transfer or Reset Settings": "传输或还原设置",
}

# 仅做源码字段替换的键（label: 后的字面量，不动 value:/枚举）
SRC20 = {}
for _k in [
    "Back", "Open Command Settings", "Update Hotkey", "Set Hotkey", "Set Hotkey…",
    "Set Alias", "Set Alias…", "Update Alias", "Open System Setting", "Open System Settings",
    "Open Windows Setting", "Open Windows Settings", "Tomorrow", "Remind Me Tomorrow",
    "Until Tomorrow", "AI Extensions", "Applications", "Communication", "Data",
    "Documentation", "Design Tools", "Developer Tools", "Finance", "Fun", "Media",
    "News", "Productivity", "Security", "System", "Web", "Other",
]:
    SRC20[_k] = R20[_k]

# 含空格的分类名不能进 TOKEN_RE（否则会把 value:/枚举值也翻成中文，破坏筛选）
NO_TOKEN20 = {"AI Extensions", "Design Tools", "Developer Tools"}

# 前端精确整段替换（字段锚点覆盖不到的三元/带引号属性）
RAW_FRONTEND = {
    '"aria-label":`Back`': '"aria-label":`返回`',
    's?`Back`:`Close`': 's?`返回`:`关闭`',
    # TOKEN_RE 在超大文件里会被正则字面量里的引号错位，以下精确替换
    'Bf(`Update Hotkey`):Bf(`Set Hotkey`)': 'Bf(`更新快捷键`):Bf(`设置快捷键`)',
    'label:r??`Set Hotkey\\u2026`': 'label:r??`设置快捷键\\u2026`',
    'Bf(n?`Update Alias`:`Set Alias`)': 'Bf(n?`更新别名`:`设置别名`)',
    'label:i??`Set Alias\\u2026`': 'label:i??`设置别名\\u2026`',
    '{macos:`Open System Setting`,windows:`Open Windows Setting`}': '{macos:`打开系统设置`,windows:`打开 Windows 设置`}',
}

# 后端精确替换：小组件日历“今天/明天”
RAW_BACKEND_20 = {
    '{title:rU(e,o)?`Today`:rU(e,u)?`Tomorrow`:p.format(e)':
    '{title:rU(e,o)?`今天`:rU(e,u)?`明天`:p.format(e)',
    '{macos:`Open System Setting`,windows:`Open Windows Setting`}':
    '{macos:`打开系统设置`,windows:`打开 Windows 设置`}',
    # fallback-commands 分区动态标题：Use “{命令名}” with…  ->  将“{命令名}”用于…
    # 命令名由变量注入，源码补丁的字符串级替换够不到，这里直接改模板的静态部分。
    'title:e=>`Use \\u201C${e}\\u201D with\\u2026`':
    'title:e=>`将\\u201C${e}\\u201D用于\\u2026`',
}
