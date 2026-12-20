# -*- coding: utf-8 -*-
# 源码级汉化：原生菜单/action 面板的词汇（DOM 注入够不到，需直接改 JS 字面量）
# 只收录截图确认 + 在 JS 里以字面量存在的词。
# 翻译与 dist/zh-CN.mapping.js 保持一致；品牌/产品名保持完整。
SRC_MAP = {
    # ===== 截图4：Store 命令的 action 面板 =====
    "Add to Favorites": "添加到收藏",
    "Open Command": "运行命令",
    "Remove from Fallbacks": "从后备搜索中移除",
    "Move Up in Fallbacks": "在后备搜索中上移",
    "Move Down in Fallbacks": "在后备搜索中下移",
    "Search for actions\\u2026": "搜索操作…",  # JS 里是转义形式

    # ===== 截图5：Raycast 菜单栏 =====
    "Send Feedback": "发送反馈",
    "Manual": "使用手册",
    "Subscribe for Updates": "订阅更新",
    "Join our Community": "加入我们的社区",
    "Subscribe to our Channel": "订阅我们的频道",
    "About Raycast": "关于 Raycast",
    "Copy Logs": "复制日志",
    "Restart Raycast": "重启 Raycast",
    "Open Raycast": "打开 Raycast",

    # ===== 其他高频且确认安全的菜单/按钮字面量 =====
    "Check for Updates": "检查更新",
    "Follow us on X": "在 X 上关注我们",

    # ===== 第 9 轮：系统命令（截图缺漏）=====
    "Eject All Disks": "推出所有磁盘",
    "Eject all mounted disk images.": "推出所有已挂载的磁盘映像。",
    "No Disks": "没有磁盘",
    "Reveal Raycast Logs": "在访达中显示 Raycast 日志",
    "Reveal log files in Finder.": "在访达中显示日志文件。",

    # ===== 第 10 轮：关于菜单 / 社区菜单（截图 2、3）=====
    "Changelog": "更新日志",
    "Settings": "设置",
    "Community": "社区",
    "Follow us on Instagram": "在 Instagram 上关注我们",
    "Other Socials\\u2026": "其他社交平台…",
    "Other Socials": "其他社交平台",
    "Quit Raycast": "退出 Raycast",

    # ===== 第 10 轮：扩展商店分类（截图 4）=====
    "Search categories\\u2026": "搜索分类…",
    "Installed": "已安装",
    "Outdated": "有更新",
    "All Categories": "全部分类",
    "AI Extensions": "AI 扩展",
    "Applications": "应用程序",

    # ===== 第 10 轮：命令 action 面板（截图 5）=====
    "Copy Deeplink": "复制深链",
    "Configure Command\\u2026": "配置命令…",
    "Configure Command": "配置命令",
    "Configure Extension": "配置扩展",
    "Reset Ranking": "重置排名",

    # ===== 第 10 轮：键盘设置项（截图 6，字段锚点字面量）=====
    "Dismiss windows such as AI Chat, Notes, and Settings by pressing the Escape key.":
        "按 Esc 键关闭 AI 聊天、笔记和设置等窗口。",
    "Choose what happens when pressing Escape in the Main window.":
        "选择在主窗口按 Esc 键时执行的操作。",
    "Square Brackets": "方括号",
    "Arrow Keys": "方向键",
    "Escape Key Behavior": "Esc 键行为",
    "Escape Key Closes Window": "按 Esc 键关闭窗口",
    "Close window and pop to root": "关闭窗口并返回根目录",

    # ===== 第 10 轮：高级 / 连接设置整句（截图 8）=====
    "Choose a certificate file (.crt, .cer, .pem) to trust connections that would otherwise show security warnings or fail.":
        "选择证书文件（.crt、.cer、.pem），以信任原本会显示安全警告或连接失败的站点。",
    "Extra CA certificate file paths trusted for network requests.":
        "受信任的额外 CA 证书文件路径，用于网络请求。",

    # ===== 第 10 轮：应用程序设置整句（截图 9）=====
    "Pick additional folders to be included when searching for Applications":
        "选择搜索应用程序时要额外包含的文件夹",
    "Manage apps that automatically quit after you stop using them.":
        "管理停止使用后会自退出的应用。",
    "Behavior when triggering an application hotkey.":
        "触发应用快捷键时的行为。",
    "Hotkey Action": "热键操作",
    "Toggle Visibility": "切换可见性",
    "Always Show": "始终显示",
}

# 裸字面量（无 UI 字段锚点：位于 children:[...] 数组或 return 后），做全局精确替换。
# 这些句子都很长且唯一，全局替换不会误伤变量名或逻辑。
LITERAL_MAP = {
    # ===== 键盘设置拆分段落（截图 6）=====
    "Preferred behavior for the Main window when the Escape key is pressed. The default behavior is to clear the search \\u2192 navigate back \\u2192 close the window in the Main window. ":
        "按下 Esc 键时主窗口的首选行为。默认是清除搜索 \\u2192 返回上一级 \\u2192 关闭主窗口。",
    "This setting applies only to the Main window. ":
        "此设置仅适用于主窗口。",
    "Change to \"Close window and pop to root\" to immediately close the window on Escape.":
        "改为「关闭窗口并返回根目录」，可在按 Esc 时立即关闭窗口。",
    "Select a physical key to remap to the ${e} modifier keys simultaneously.":
        "选择一个实体按键，将其重新映射为同时按下 ${e} 修饰键。",

    # ===== 云同步拆分段落（截图 7）=====
    "Cloud Sync is part of Pro. Sign in to continue. If you\\u2019re new to Raycast,":
        "云同步是专业版功能。登录即可继续。如果你是 Raycast 新用户，",
    "7-day free Pro trial": "7 天免费专业版试用",
    " starts automatically, no credit card required.": "将自动开始，无需信用卡。",

    # ===== 第 11 轮：高级页裸字面量（错误提示 / 动态值）=====
    "Passphrase must be at least 8 characters long.": "密码至少需要 8 个字符。",
    "The Raycast System Service is not running. Turn this off and on again to retry installation.":
        "Raycast 系统服务未运行。关闭再开启此项以重试安装。",
    "Running the helper elevated requires an administrator account; on a standard account this setting has no effect.":
        "以提升权限运行助手需要管理员账户；在标准账户上此设置无效。",
    "The Raycast System Service is not running, so the helper is not actually elevated. Toggle this off and on again to reinstall it.":
        "Raycast 系统服务未运行，因此助手实际上并未提权。关闭再开启此项以重新安装。",
    "The Raycast System Service is not running, so only limited debug information can be sent. Turn this off and on again to retry installation.":
        "Raycast 系统服务未运行，因此只能发送有限的调试信息。关闭再开启此项以重试安装。",
    "Failed to update diagnostics service": "更新诊断服务失败",
    "Failed to update Raycast core preferences": "更新 Raycast 核心偏好设置失败",
    "Last backup failed: ": "上次备份失败：",
}

# 说明：以下词在原生二进制 MacOS/Raycast 里，JS 中无字面量，源码级也改不到，
# 强行改二进制会破坏签名且极易崩溃，故放弃（保持英文）：
#   Troubleshooting, Reveal Logs, Check for updates, Settings…, Follow us
