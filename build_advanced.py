# -*- coding: utf-8 -*-
# 高级设置页（Advanced）全量地道译文 —— DOM 层（干净文本，无 \u 转义）
# 品牌/技术名保持完整：Raycast、Pro、MCP、Wi-Fi、DuckDuckGo、Google、AI、GPU、
# File Explorer、Finder、Space、Quick AI、AI Chat 等。
ADVANCED = {
    # ===== 分区标题 =====
    "Connection": "连接",
    "System": "系统",
    "Export": "导出",
    "Advanced": "高级",
    "Diagnostics Services": "诊断服务",
    "Performance Monitor": "性能监视器",
    "Device Access": "设备访问",
    "File Explorer": "文件资源管理器",
    "Accessibility": "辅助功能",
    "Diagnostics": "诊断",
    "Scheduled Export": "定时导出",
    "Scheduled Backup": "定时备份",
    "Export Settings & Data": "导出设置与数据",
    "Import Settings & Data": "导入设置与数据",
    "Export Settings": "导出设置",
    "Export Passphrase": "导出密码",
    "Export Snippets": "导出片段",
    "Ask Snippets": "询问片段",
    "Export Quicklinks": "导出快速链接",
    "Ask Quicklinks": "询问快速链接",

    # ===== 连接 =====
    "Use System Proxy Settings": "使用系统代理设置",
    "Automatically use your computer's proxy configuration for network connections.":
        "自动使用电脑的代理配置进行网络连接。",
    "Additional Certificate Authority": "其他证书颁发机构",
    "Additional Certificate Authorities": "其他证书颁发机构",
    "Tune advanced behavior, exporting, and connectivity.": "调整高级行为、导出和连接设置。",

    # ===== 定时导出/备份 =====
    "Automatically back up your settings and data with Raycast Pro": "使用 Raycast Pro 自动备份你的设置和数据",
    "Folder where scheduled backups are saved.": "保存定时备份的文件夹。",
    "Folder where scheduled backups are saved, per platform. Unset uses ~/Documents.":
        "按平台保存定时备份的文件夹。未设置时使用 ~/Documents。",
    "Automatically delete old backups to save disk space.": "自动删除旧备份以节省磁盘空间。",
    "Skip scheduled exports while on battery power and run them once back on AC power.":
        "使用电池供电时跳过定时导出，重新接通电源后再执行。",
    "Backup Location": "备份位置",
    "Backup Frequency": "备份频率",
    "Auto Delete": "自动删除",
    "Auto-Delete": "自动删除",
    "Skip on Battery": "使用电池时跳过",
    "Daily": "每天",
    "Weekly": "每周",
    "Monthly": "每月",
    "Never": "从不",
    "Keep Latest": "保留最新",
    "Keep Last 5": "保留最近 5 个",
    "Keep Last 10": "保留最近 10 个",
    "Automatically export your Raycast settings and data on a schedule.":
        "按计划自动导出你的 Raycast 设置和数据。",
    "Export Raycast settings and data for backup or to transfer them to another computer.":
        "导出 Raycast 设置和数据，用于备份或迁移到另一台电脑。",
    "Passphrase must be at least 8 characters long.": "密码至少需要 8 个字符。",
    "Last backup failed:": "上次备份失败：",

    # ===== 性能/设备/诊断 =====
    "Turn this on to see each process\u2019s network, disk, and GPU use in the taskbar\u2019s Performance Monitor and Network Monitor widgets. This installs the Raycast System Service with a one-time administrator prompt.":
        "开启后，可在任务栏的性能监视器和网络监视器小组件中查看每个进程的网络、磁盘和 GPU 使用情况。此操作会安装 Raycast 系统服务，期间会一次性请求管理员权限。",
    "Turn this on to change camera and microphone access where Windows blocks Raycast, and to see each app\u2019s energy use in the taskbar\u2019s Power widget. This installs the Raycast System Service with a one-time administrator prompt.":
        "开启后，可更改 Windows 阻止 Raycast 时的摄像头和麦克风访问权限，并在任务栏的电源小组件中查看各应用的能耗。此操作会安装 Raycast 系统服务，期间会一次性请求管理员权限。",
    "Turn this on if searches, keyboard shortcuts, or Raycast in general are slow to respond. Raycast will monitor activity and send diagnostic recordings to the Raycast team when it detects slowdowns. This installs the Raycast System Service with a one-time administrator prompt. Recordings may include process names, file paths, and function names from your computer.":
        "如果搜索、键盘快捷键或 Raycast 整体响应缓慢，请开启此项。Raycast 会监控活动，在检测到卡顿时向 Raycast 团队发送诊断记录。此操作会安装 Raycast 系统服务，期间会一次性请求管理员权限。记录可能包含你电脑上的进程名、文件路径和函数名。",
    "Turn this on if global shortcuts, snippet expansion, or copying selected text aren't working on your PC. Raycast then launches its input helper with administrator rights via the Raycast System Service. Requires an administrator account \u2014 on standard Windows accounts this has no effect, since Windows can't grant elevation without a password prompt. Takes effect after you restart Raycast.":
        "如果电脑上的全局快捷键、片段展开或复制所选文本无法正常工作，请开启此项。Raycast 会通过 Raycast 系统服务以管理员权限启动其输入助手。需要管理员账户——在标准 Windows 账户上无效，因为 Windows 无法在没有密码提示的情况下提权。重启 Raycast 后生效。",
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

    # ===== 文件资源管理器 / 辅助功能 / 窗口 =====
    "Open folders as new tabs in an existing File Explorer window instead of opening new windows.":
        "在现有的文件资源管理器窗口中将文件夹打开为新标签页，而不是打开新窗口。",
    "Open Folders in Tabs": "在标签页中打开文件夹",
    "Show in Finder": "在访达中显示",
    "Show in File Explorer": "在文件资源管理器中显示",
    "Run the Accessibility Helper Elevated": "以提升权限运行辅助功能助手",
    "Window Activation Behavior": "窗口激活行为",
    "Choose whether Raycast brings windows to your current Space or switches to the Space where they are open.":
        "选择 Raycast 是将窗口带到当前的桌面空间，还是切换到窗口所在的桌面空间。",
    "Move to Active Space": "移至当前桌面空间",
    "Switch Space": "切换桌面空间",
    "Screen containing mouse": "鼠标所在的屏幕",
    "Screen with active window": "活动窗口所在的屏幕",
    "Primary screen": "主屏幕",
    "Raycast Hotkey": "Raycast 热键",

    # ===== 网站图标 / 菜单栏 / 通用 =====
    "Favicon Provider": "网站图标来源",
    "Select the provider used to fetch favicons or None to disable favicon fetching.":
        "选择用于获取网站图标的服务，或选择「无」以禁用图标获取。",
    "Hide menu bar items to the left of a special status item when not hovering the menu bar.":
        "当鼠标未悬停在菜单栏上时，隐藏特殊状态项左侧的菜单栏项目。",
    "None": "无",
    "DuckDuckGo": "DuckDuckGo",
    "Google": "Google",
    "Local": "本地",
    "Show Favorites in Compact Mode": "在紧凑模式下显示收藏",
    "Tidy Menu Bar": "整理菜单栏",
    "Use Spotlight Gesture": "使用聚焦手势",
    "Pop to Root Search Timeout": "返回根搜索的超时时间",
    "Seconds of inactivity after which Raycast returns to root search.":
        "无操作多少秒后 Raycast 返回根搜索。",
    "Show \"What's New\" after an update": "更新后显示「新功能」",
    "Paste & Copy Shortcuts": "粘贴与复制快捷键",
    "Navigate back or close window": "返回上一步或关闭窗口",
    "Expand within Words": "在单词内展开",
    "Override System Snippets": "覆盖系统片段",
    "Completion Sound": "补全提示音",
    "Expansion Mode": "展开模式",
    "Immediately": "立即",
}
