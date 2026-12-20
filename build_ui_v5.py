# -*- coding: utf-8 -*-
# 第 10 轮：截图 20:57-20:59 的缺漏词与翻译腔整句（地道版）
# 说明：settings 里的长句在源码里被 React 拆成多段裸字面量，DOM 层整句匹配易失败，
#       真正修复靠 src_map.py 的源码级替换；此处补齐 DOM 层键，双保险。
UI_V5 = {
    # ===== 关于 / 社区菜单 =====
    "Changelog": "更新日志",
    "Settings": "设置",
    "Community": "社区",
    "Follow us on Instagram": "在 Instagram 上关注我们",
    "Other Socials…": "其他社交平台…",
    "Quit Raycast": "退出 Raycast",

    # ===== 扩展商店分类 =====
    "Search categories…": "搜索分类…",
    "Installed": "已安装",
    "Outdated": "有更新",
    "All Categories": "全部分类",
    "AI Extensions": "AI 扩展",
    "Applications": "应用程序",

    # ===== 命令 action 面板 =====
    "Copy Deeplink": "复制深链",
    "Configure Command…": "配置命令…",
    "Configure Extension": "配置扩展",
    "Reset Ranking": "重置排名",

    # ===== 键盘设置（地道整句）=====
    "Preferred behavior for the Main window when the Escape key is pressed. The default behavior is to clear the search → navigate back → close the window in the Main window.":
        "按下 Esc 键时主窗口的首选行为。默认是清除搜索 → 返回上一级 → 关闭主窗口。",
    "This setting applies only to the Main window.": "此设置仅适用于主窗口。",
    'Change to "Close window and pop to root" to immediately close the window on Escape.':
        "改为「关闭窗口并返回根目录」，可在按 Esc 时立即关闭窗口。",
    "Dismiss windows such as AI Chat, Notes, and Settings by pressing the Escape key.":
        "按 Esc 键关闭 AI 聊天、笔记和设置等窗口。",
    "Choose what happens when pressing Escape in the Main window.":
        "选择在主窗口按 Esc 键时执行的操作。",
    "Select a physical key to remap to the ^⌥⌘⇧ modifier keys simultaneously.":
        "选择一个实体按键，将其重新映射为同时按下 ^⌥⌘⇧ 修饰键。",
    "Square Brackets": "方括号",
    "Arrow Keys": "方向键",
    "Escape Key Behavior": "Esc 键行为",
    "Escape Key Closes Window": "按 Esc 键关闭窗口",
    "Close window and pop to root": "关闭窗口并返回根目录",

    # ===== 云同步（地道整句）=====
    "Cloud Sync is part of Pro. Sign in to continue. If you’re new to Raycast, your 7-day free Pro trial starts automatically, no credit card required.":
        "云同步是专业版功能。登录即可继续。如果你是 Raycast 新用户，将自动开始 7 天免费专业版试用，无需信用卡。",
    "Cloud Sync is part of Pro. Sign in to continue. If you’re new to Raycast,":
        "云同步是专业版功能。登录即可继续。如果你是 Raycast 新用户，",
    "7-day free Pro trial": "7 天免费专业版试用",
    " starts automatically, no credit card required.": " 将自动开始，无需信用卡。",
    "No credit card required.": "无需信用卡。",

    # ===== 高级 / 连接设置（地道整句）=====
    "Choose a certificate file (.crt, .cer, .pem) to trust connections that would otherwise show security warnings or fail.":
        "选择证书文件（.crt、.cer、.pem），以信任原本会显示安全警告或连接失败的站点。",
    "Extra CA certificate file paths trusted for network requests.":
        "受信任的额外 CA 证书文件路径，用于网络请求。",

    # ===== 应用程序设置（地道整句）=====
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
