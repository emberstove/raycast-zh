# -*- coding: utf-8 -*-
# 整句/长短语映射：解决命令名与描述句被逐词拆译造成的「半英半中」
# 品牌/产品名（Raycast、AI、Webpage 等按语境）保留，通用词翻成中文。
# 长串优先由引擎保证，这里只列完整文案。

SENTENCES = {
    # ===== 截图1：剪贴板 =====
    "Paste Sequentially": "顺序粘贴",
    "Reset Paste Sequence": "重置粘贴顺序",
    "Ask Clipboard": "询问剪贴板",

    # ===== 截图2：Messaging =====
    "Messaging": "消息",

    # ===== 截图3：AI / 截图 / 脚本 =====
    "Send Window to AI": "发送窗口到 AI",
    "Paste Latest Screenshot": "粘贴最新截图",
    "Search Script Commands": "搜索脚本命令",
    "Ask Selected Text": "询问选中文本",
    "Ask Snippets": "询问片段",

    # ===== 截图4：系统操作 =====
    "Sleep Displays": "休眠显示器",
    "Toggle Bluetooth": "切换蓝牙",
    "Toggle Hidden Files": "切换隐藏文件",
    "Toggle Mute": "切换静音",
    "Toggle Stage Manager": "切换台前调度",
    "Toggle System Appearance": "切换系统外观",
    "Turn Volume Down": "调低音量",
    "Turn Volume Up": "调高音量",
    "Unhide All Hidden Apps": "取消隐藏所有隐藏应用",

    # ===== 截图5：窗口管理（底部/位置） =====
    "Bottom Center Two Thirds": "底部居中三分之二",
    "Bottom Half": "下半屏",
    "Bottom Left Quarter": "底部左四分之一",
    "Bottom Left Sixth": "底部左六分之一",
    "Bottom Right Quarter": "底部右四分之一",
    "Bottom Right Sixth": "底部右六分之一",
    "Bottom Third": "底部三分之一",
    "Bottom Three Fourths": "底部四分之三",
    "Bottom Two Thirds": "底部三分之二",

    # ===== 截图6：窗口管理（尺寸/最小化） =====
    "Maximize Width": "最大化宽度",
    "Middle Third": "居中三分之一",
    "Minimize": "最小化",
    "Minimize On This Display": "在当前显示器上最小化",

    # ===== 截图7：Raycast AI 命令名 =====
    "Deep Research": "深度研究",
    "Ask About Webpage": "询问网页内容",
    "Change Tone to Friendly": "将语气改为友好",
    "Change Tone to Professional": "将语气改为专业",
    "Explain This in Simple Terms": "用简单术语解释",
    "Find Bugs in Code": "在代码中查找错误",
    "Fix Spelling and Grammar": "修正拼写和语法",
    "Improve Writing": "改进写作",
    "Summarize Webpage": "总结网页",

    # ===== 截图8：设置页（启动器/搜索） =====
    "Display Raycast on": "显示 Raycast 于",
    "Screen containing mouse": "鼠标所在屏幕",
    "Screen with active window": "活动窗口所在屏幕",
    "Pop to Root Search": "弹出到根搜索",
    "Timeout after which Raycast will reset to root search after closing the window.": "关闭窗口后 Raycast 重置到根搜索的超时时间。",
    "Search sensitivity controls the number of matching results presented in Root Search. Low sensitivity produces many results for a search term, while high sensitivity displays fewer results.": "搜索灵敏度控制根搜索中显示的匹配结果数量。低灵敏度会为一个搜索词显示较多结果，高灵敏度则显示较少结果。",
    "Clear recent searches restored when pressing the up arrow in Root Search.": "清除在根搜索中按向上箭头恢复的最近搜索。",
    "The history of recent searches restored with the up arrow in Root Search will be cleared.": "使用向上箭头恢复的最近搜索历史将被清除。",
    "Customize Search": "自定义搜索",
    "Root Search Sensitivity": "根搜索灵敏度",
    "Search History": "搜索历史",
    "After 90 seconds": "90 秒后",
    "High": "高",
    "Low": "低",

    # ===== 本轮新增：窗口管理位置命令族（第1-3张截图） =====
    # 用中文习惯的「左/右/上 + 几分之几」表达，而非「第一个 Fourth」
    "First Fourth": "左侧四分之一",
    "Second Fourth": "左中四分之一",
    "Third Fourth": "右中四分之一",
    "Last Fourth": "右侧四分之一",
    "First Third": "左侧三分之一",
    "Middle Third": "居中三分之一",
    "Last Third": "右侧三分之一",
    "First Two Thirds": "左侧三分之二",
    "Center Two Thirds": "居中三分之二",
    "Last Two Thirds": "右侧三分之二",
    "First Three Fourths": "左侧四分之三",
    "Center Three Fourths": "居中四分之三",
    "Last Three Fourths": "右侧四分之三",
    "Left Half": "左半屏",
    "Center Half": "居中半屏",
    "Right Half": "右半屏",
    "Top First Fourth": "左上四分之一",
    "Top Second Fourth": "左上中四分之一",
    "Top Third Fourth": "右上中四分之一",
    "Top Last Fourth": "右上四分之一",
    "Top Center Sixth": "顶部居中六分之一",
    "Top Left Sixth": "顶部靠左六分之一",
    "Top Right Sixth": "顶部靠右六分之一",
    "Top Third": "顶部三分之一",
    "Top Half": "上半屏",
    "Top Two Thirds": "顶部三分之二",
    "Top Three Fourths": "顶部四分之三",
    "Bottom Center Sixth": "底部居中六分之一",
    "Bottom Left Quarter": "左下四分之一",
    "Bottom Right Quarter": "右下四分之一",
    "Bottom Left Sixth": "底部靠左六分之一",
    "Bottom Right Sixth": "底部靠右六分之一",
    "Bottom Third": "底部三分之一",
    "Bottom Half": "下半屏",
    "Bottom Two Thirds": "底部三分之二",
    "Bottom Three Fourths": "底部四分之三",
    "Bottom Center Two Thirds": "底部居中三分之二",
    # 窗口管理描述句/操作
    "Maximize Height": "最大化高度",
    "Maximize Width": "最大化宽度",
    "Minimize on This Display": "在当前显示器上最小化",
    "Cannot minimize windows on this display": "无法在此显示器上最小化窗口",
    "Import Commands & Layouts": "导入命令与布局",
    "Import Commands": "导入命令",
    "Import custom window management commands and layouts from a JSON file.": "从 JSON 文件导入自定义的窗口管理命令和布局。",
    "Custom commands & layouts": "自定义命令与布局",
    "Window Management Layouts": "窗口管理布局",
    "Create custom commands and layouts with Raycast Pro": "使用 Raycast Pro 创建自定义命令和布局",
    "Toggle Grid Overlay": "切换网格叠加",
    "Toggle Stage Manager": "切换台前调度",

    # ===== 本轮新增：通用设置页（第4张截图） =====
    "Appearance": "外观",
    "Follow System": "跟随系统",
    "Follow System Appearance": "跟随系统外观",
    "Dark Theme": "深色主题",
    "Light Theme": "浅色主题",
    "Theme Studio": "主题工作室",
    "Edit or create themes for Raycast": "为 Raycast 编辑或创建主题",
    "Interface Size": "界面大小",
    "Adjust Raycast interface size": "调整 Raycast 界面大小",
    "Window Mode": "窗口模式",
    "Choose your preferred mode when opening Raycast": "选择打开 Raycast 时的首选模式",
    "Compact": "紧凑",
    "Expanded": "展开",
    "Keep an appearance you choose yourself until you change it back or the next scheduled switch.": "保持你自行选择的外观，直到再次更改或下一次定时切换。",
    "Wait until you leave a game before changing appearance or wallpaper.": "退出游戏后再更改外观或壁纸。",
    "Toggle Raycast Appearance": "切换 Raycast 外观",
    "Toggle System Appearance": "切换系统外观",
    "Configure appearance, startup behavior, and the Raycast hotkey.": "配置外观、启动行为和 Raycast 快捷键。",
    "Configure appearance, startup behavior, the Raycast hotkey, and your region.": "配置外观、启动行为、Raycast 快捷键和所在地区。",

    # ===== 本轮新增：Widgets 设置（第5张截图） =====
    "Manage Widgets": "管理 Widgets",
    "Add, arrange, and resize widgets in Root Search, and change their settings.": "在根搜索中添加、排列和调整 Widgets 大小，并更改其设置。",
    "Add, arrange, and configure taskbar widgets.": "添加、排列和配置任务栏小组件。",
    "Learn how to add and manage widgets in Raycast": "了解如何在 Raycast 中添加和管理 Widgets",
    "Learn how to add and manage widgets.": "了解如何添加和管理 Widgets。",

    # ===== 本轮新增：键盘设置（第6张截图） =====
    "Esc Key Behavior": "Esc 键行为",
    "Choose what happens when pressing Escape in the Main window.": "选择在主窗口中按下 Escape 键时的行为。",
    "Navigate back or close window": "返回上一步或关闭窗口",
    "Preferred behavior for Main window when Esc key is pressed. The default is...": "按下 Esc 键时主窗口的首选行为。默认值为…",
    "Esc Key Closes Window": "Esc 键关闭窗口",
    "Close windows such as AI Chat, Notes, and Settings by pressing Esc key.": "按 Esc 键关闭 AI 聊天、笔记和设置等窗口。",
    "Auto-switch Input Source": "自动切换输入源",
    "Automatically switch to the selected keyboard input source when opening Raycast. The previous input source will be restored when closing.": "打开 Raycast 时自动切换到选定的键盘输入源，关闭时恢复之前的输入源。",
    "Enforced Input Source": "强制输入源",
    "Input source (keyboard layout) forced while Raycast is focused. Pass null to stop enforcing.": "Raycast 聚焦时强制使用的输入源（键盘布局）。传空值可停止强制。",
    "Navigation Bindings": "导航按键绑定",
    "Key bindings for quick navigation in supported controls.": "用于在支持的控件中快速导航的按键绑定。",
    "Page Navigation Keys": "页面导航键",
    "Key equivalent for navigating back and forward in paginated context.": "在分页内容中前后导航的等效按键。",
    "Hyper Key": "Hyper 键",
    "Select a physical key to remap to ^⌥⌘⇧ modifier keys simultaneously.": "选择一个实体键，将其重新映射为同时按下的 ^⌥⌘⇧ 修饰键。",
    "Include Shift (⇧)": "包含 Shift (⇧)",
    "Replace occurrences of ^⌥⌘⇧ with ✦": "将 ^⌥⌘⇧ 替换为 ✦",
    "Configure keyboard behavior, navigation bindings, input sources, and Hyper Key.": "配置键盘行为、导航按键绑定、输入源和 Hyper 键。",
    "Keep Main Window Visible on Resign Key": "失去焦点时保持主窗口可见",
    "Toggle Keep Main Window Visible on Resign Key": "切换失去焦点时保持主窗口可见",

    # ===== 本轮新增：计算器设置（第7张截图） =====
    "Calculator": "计算器",
    "Calculate numbers and expressions.": "计算数字和表达式。",
    "Learn the Calculator": "了解计算器",
    "Math, units, currencies and time zones in plain language.": "用通俗语言进行数学、单位、货币和时区换算。",
    "Syntax highlighting": "语法高亮",
    "Preview and convert color values from Root Search.": "在根搜索中预览和转换颜色值。",
    "Enable flight number detection from Root Search.": "在根搜索中启用航班号检测。",
    "Show weather forecasts and calculations in Root Search.": "在根搜索中显示天气预报和计算。",
    "Estimate travel times between places in Root Search.": "在根搜索中估算地点之间的行程时间。",
    "Show stock prices for references such as $AAPL in Root Search.": "在根搜索中显示 $AAPL 等股票代码的价格。",
    "REM/EM to Pixel Unit Conversion": "REM/EM 转像素单位换算",
    "Enter desired number of pixels equivalent to 1 rem/em.": "输入等同于 1 rem/em 的像素数。",
    "Turn plain language into actions and answers with extensions.": "通过扩展将通俗语言转换为操作和答案。",

    # ===== 本轮新增：剪贴板历史设置（第8张截图） =====
    "Clipboard History": "剪贴板历史",
    "Search for text, images, links and colors you copied earlier and paste it again.": "搜索之前复制的文本、图片、链接和颜色，并再次粘贴。",
    "Learn Clipboard History": "了解剪贴板历史",
    "Find anything you copied and paste it again in seconds.": "查找复制过的任何内容，并在几秒内再次粘贴。",
    "Keep history for": "历史记录保留时长",
    "1 Week": "1 周",
    "Get Unlimited Clipboard History": "获取无限剪贴板历史",
    "Text content in images will be automatically extracted and can be searched.": "图片中的文本内容将被自动提取并可被搜索。",
    "Text content in screenshots will be automatically extracted and can be searched.": "截图中的文本内容将被自动提取并可被搜索。",
    "Choose between faster processing or more accurate text recognition. Accurate mode uses more CPU resources.": "在更快的处理速度和更准确的文本识别之间选择。精确模式会占用更多 CPU 资源。",
    "Save Universal Clipboard Items Immediately": "立即保存通用剪贴板项目",
    "Items copied on your iPhone, iPad or other Mac is saved to Clipboard History as soon as they arrive, instead of only after you paste them.": "在 iPhone、iPad 或其他 Mac 上复制的项目会在到达时立即保存到剪贴板历史，而不是仅在粘贴后保存。",
    "Clipboard changes from these applications will not be recorded.": "来自这些应用的剪贴板更改不会被记录。",
    "Unlimited clipboard history will continuously occupy larger disk space if clipboard items are not manually deleted from the Clipboard History command": "如果不从剪贴板历史命令中手动删除项目，无限剪贴板历史将持续占用更多磁盘空间",

    # ===== 本轮新增：通用实词（消除「英文实词没翻」的直译腔） =====
    "Follow": "跟随",
    "Interface": "界面",
    "Behavior": "行为",
    "Preferred": "首选",
    "Pressed": "按下",
    "Pressed.": "按下时。",
    "Mode": "模式",
    "Occurrences": "出现次数",
    "Change": "更改",
    "Arrange": "排列",
    "Resize": "调整大小",
    "Configure": "配置",
    "Layouts": "布局",
    "Layout": "布局",
    "Extracted": "提取",
    "Automatically": "自动",
    "Screenshots": "截图",
    "Expressions": "表达式",
    "Numbers": "数字",
    "Currencies": "货币",
    "Time zones": "时区",
    "Plain language": "通俗语言",
    "Stock prices": "股票价格",
    "Weather forecasts": "天气预报",
    "Travel times": "行程时间",
    "Flight number": "航班号",
    "Input source": "输入源",
    "Key bindings": "按键绑定",
    "Main window": "主窗口",
    "Root Search": "根搜索",
    "such as": "例如",
    "instead of": "而不是",
    "as soon as": "一旦",

    # ===== 修正：之前不地道/错误的翻译 =====
    "Display Raycast on": "在以下屏幕显示 Raycast",
    "Choose what happens when pressing Escape in the Main window.": "选择在主窗口中按下 Esc 键时的行为。",
    "Remove Widget": "移除 Widgets",
    "Add Widget": "添加 Widgets",
    "Widget Error": "Widgets 错误",

    # ===== 第 5 轮：截图里的专业词/实词缺漏（整句优先，避免翻译腔）=====
    # --- Onboarding / Diagnostic ---
    "Show Onboarding": "显示新手引导",
    "Show Raycast onboarding.": "显示 Raycast 新手引导。",
    "Onboarding": "新手引导",
    "Toggle Diagnostic Mode": "切换诊断模式",
    "Diagnostic Mode Disabled": "诊断模式已禁用",
    "Diagnostic Mode Enabled": "诊断模式已启用",
    "Toggle Diagnostic Mode failed": "切换诊断模式失败",
    "Diagnostic": "诊断",
    "Copy Diagnostics": "复制诊断信息",
    "Copied Diagnostics": "已复制诊断信息",
    "Copy Remote Diagnostics": "复制远程诊断信息",
    "Remote Diagnostics": "远程诊断信息",
    "Export diagnostics": "导出诊断信息",
    "Exported Diagnostics": "已导出诊断信息",
    "Exporting diagnostics…": "正在导出诊断信息…",
    "Extension Diagnostics": "扩展诊断",
    "Browser Extension Diagnostic": "浏览器扩展诊断",
    "Diagnostics Services": "诊断服务",
    "Copy a diagnostic report to the clipboard": "将诊断报告复制到剪贴板",
    "View loaded extensions with diagnostics data.": "查看带有诊断数据的已加载扩展。",

    # --- 屏幕感知 / Element（整句，避免 Element 单独误伤 HTML 元素）---
    "Send Element to AI": "将元素发送给 AI",
    "Ask Screen Awareness": "询问屏幕感知",
    "Learn Screen Awareness": "了解屏幕感知",
    "Disable Screen Awareness": "禁用屏幕感知",
    "Reset Screen Awareness Setup": "重置屏幕感知设置",
    "Reset Screen Awareness Highlight": "重置屏幕感知高亮",
    "Screen Awareness": "屏幕感知",
    "Select an interface element and attach its screenshot and accessible context to AI":
        "选择界面元素，并将其截图和辅助功能上下文发送给 AI",
    "Allows you to add screenshots of apps to AI with screen awareness.":
        "允许你通过屏幕感知将应用截图添加到 AI。",

    # --- 媒体控制：Track 在音乐语境是「曲目」，整句映射避免误伤「追踪」---
    "Next Track": "下一首曲目",
    "Previous Track": "上一首曲目",
    "Previous/Next Track": "上一首/下一首曲目",
    "Play / Pause": "播放 / 暂停",
    "Play/Pause": "播放/暂停",
    "Play the next track.": "播放下一首曲目。",
    "Play the previous track.": "播放上一首曲目。",
    "Play or pause the current track.": "播放或暂停当前曲目。",
    "Pause": "暂停",
    "Paused": "已暂停",

    # --- 废纸篓（macOS 标准术语）---
    "Open Trash": "打开废纸篓",
    "Open Trash in Finder": "在访达中打开废纸篓",
    "Empty Trash": "清空废纸篓",
    "Empty the Trash": "清空废纸篓",
    "Move to Trash": "移到废纸篓",
    "Show Warning Before Emptying Trash": "清空废纸篓前显示警告",
    "Are you sure you want to move this screenshot to the Trash?": "确定要将此截图移到废纸篓吗？",
    "Trash": "废纸篓",

    # --- Except / Frontmost（整句，避免虚词翻译腔）---
    "Quit All Apps Except Frontmost": "退出除最前台应用外的所有应用",
    "Hide All Apps Except Frontmost": "隐藏除最前台应用外的所有应用",
    "Quits all running applications except the frontmost app.": "退出除最前台应用外的所有正在运行的应用。",
    "Restart Frontmost App": "重启最前台应用",
    "Quit and reopen the frontmost app.": "退出并重新打开最前台应用。",
    "Looking at Frontmost Window": "正在查看最前台窗口",
    "Open WebView inspector for the frontmost window.": "为最前台窗口打开 WebView 检查器。",

    # --- 推广伙伴（命令名翻译；Affiliate Dashboard / Wrapped 作为产品名保留不翻）---
    "Become an Affiliate": "成为推广伙伴",
    "Manage your leads, see your earnings, and find your affiliate link.": "管理潜在客户、查看收益并获取你的推广链接。",

    # --- 其他截图条目 ---
    "Toggle Bounce Animation": "切换弹跳动画",
    "Toggle bounce animation - makes the window bounce around the screen.":
        "切换窗口弹跳动画——让窗口在屏幕上弹跳。",
    "Show Theme Studio": "显示主题工作室",
    "Manage Webhooks": "管理 Webhook",
    "Manage the webhooks of your organization to receive notifications about changes in your team.":
        "管理组织的 Webhook，以接收团队变更通知。",

    # ===== 第 5 轮补充：同词族高频缺漏扫描补齐 =====
    # --- 专注/屏幕历史暂停族 ---
    "Pause Focus Session": "暂停专注会话",
    "Pause the current focus session": "暂停当前专注会话",
    "Pause Session": "暂停会话",
    "Pause Screen History": "暂停屏幕历史记录",
    "Pause While Gaming": "游戏时暂停",
    "Pause After Manual Changes": "手动更改后暂停",
    "Could not pause Screen History": "无法暂停屏幕历史记录",
    "Pause File Content Indexing": "暂停文件内容索引",
    "Pause File Content Indexing Error": "暂停文件内容索引时出错",

    # --- 诊断族 ---
    "Copy a privacy-safe Remote AI Chat diagnostic report as a text file.":
        "将保护隐私的远程 AI 聊天诊断报告复制为文本文件。",
    "Diagnostic snapshot is unavailable.": "诊断快照不可用。",
    "Hyper Key Diagnostic": "Hyper 键诊断",
    "Memory Diagnostics": "内存诊断",
    "Copied Remote diagnostics file": "已复制远程诊断文件",
    "Copied Browser Extension diagnostic report": "已复制浏览器扩展诊断报告",
    "Failed to copy diagnostic report": "复制诊断报告失败",
    "Failed to execute diagnostic action": "执行诊断操作失败",

    # --- 屏幕感知族 ---
    "Screen Awareness Attachment": "屏幕感知附件",
    "Screen Awareness commands are unavailable and its settings show as disabled.":
        "屏幕感知命令不可用，其设置显示为已禁用。",
    "Screen Awareness setup reset": "屏幕感知设置已重置",
    "Could Not Reset Screen Awareness": "无法重置屏幕感知",
    "Screen Awareness Hotkey Cleared": "屏幕感知快捷键已清除",
    "Could Not Clear Screen Awareness Hotkey": "无法清除屏幕感知快捷键",
    "Files, screen awareness, drop targets, and attachment presentation.":
        "文件、屏幕感知、拖放目标和附件展示。",
    "Preview Dictation Onboarding": "预览听写新手引导",
    "Reset Dictation Onboarding": "重置听写新手引导",
    "Dictation onboarding reset": "听写新手引导已重置",
    "Reset Quick Fix Onboarding": "重置快速修复新手引导",
    "Quick Fix onboarding reset": "快速修复新手引导已重置",
    "Show Dictation onboarding the next time dictation opens.": "下次打开听写时显示新手引导。",
    "Show Quick Fix onboarding the next time the command opens.": "下次打开命令时显示快速修复新手引导。",
    "Suggestions couldn't load right now. You can still continue onboarding.":
        "暂时无法加载建议。你仍可继续新手引导。",
    "Reset BYOS and Screen Awareness, then open AI Chat using normal eligibility rules.":
        "重置 BYOS 和屏幕感知，然后按常规资格规则打开 AI 聊天。",

    # --- Webhook 族 ---
    "Create Webhook": "创建 Webhook",
    "Copy Webhook Name": "复制 Webhook 名称",
    "Copy Webhook URL": "复制 Webhook URL",
    "Edit Webhook": "编辑 Webhook",
    "Update Webhook": "更新 Webhook",
    "Delete Webhook": "删除 Webhook",
    "Filter by webhook name": "按 Webhook 名称筛选",
    "No Webhooks": "没有 Webhook",
    "No Webhooks Found": "未找到 Webhook",
    "Webhook created": "Webhook 已创建",
    "Webhook updated": "Webhook 已更新",
    "Webhook deleted": "Webhook 已删除",
    "Webhook name copied to clipboard": "Webhook 名称已复制到剪贴板",
    "Webhook URL copied to clipboard": "Webhook URL 已复制到剪贴板",
    "Failed to copy webhook name": "复制 Webhook 名称失败",
    "Failed to copy webhook URL": "复制 Webhook URL 失败",
    "Failed to delete webhook": "删除 Webhook 失败",
    "Webhook data is missing": "Webhook 数据缺失",
    "You must be signed in to manage Webhooks.": "你必须登录才能管理 Webhook。",
    "You must be signed in to create a Webhook.": "你必须登录才能创建 Webhook。",
    "You need to be part of an organization to manage webhooks.": "你需要加入组织才能管理 Webhook。",
    "This webhook will stop receiving notifications. This action cannot be undone.":
        "此 Webhook 将停止接收通知。此操作无法撤销。",
    "Create a webhook for your organization to receive notifications about changes in your team.":
        "为你的组织创建 Webhook，以接收团队变更通知。",
    "Create a webhook to receive notifications about changes in your organization.":
        "创建 Webhook 以接收组织变更通知。",

    # --- 航班/股票追踪族 ---
    "Automatically tracks the nearest flight.": "自动追踪最近的航班。",
    "Track a flight's route, status and delay.": "追踪航班的航线、状态和延误情况。",
    "Start or stop recording what you see for Raycast AI, or resume a pause":
        "开始或停止为 Raycast AI 录制你看到的内容，或恢复暂停",

    # --- 废纸篓补充 ---
    "Moved to trash": "已移到废纸篓",
    "Failed moving to trash": "移到废纸篓失败",

    # ===== 第 8 轮：action 面板 / 菜单栏（DOM 层双保险；原生层由 install_native.sh 处理）=====
    "Search for actions…": "搜索操作…",
    "Search for actions\\u2026": "搜索操作…",
    "Store": "商店",
    "Open Command": "运行命令",
    "Add to Favorites": "添加到收藏",
    "Remove from Fallbacks": "从后备搜索中移除",
    "Move Up in Fallbacks": "在后备搜索中上移",
    "Move Down in Fallbacks": "在后备搜索中下移",
    "Send Feedback": "发送反馈",
    "Send Feedback…": "发送反馈…",
    "Subscribe for Updates": "订阅更新",
    "Join our Community": "加入我们的社区",
    "Subscribe to our Channel": "订阅我们的频道",
    "About Raycast": "关于 Raycast",
    "Copy Logs": "复制日志",
    "Restart Raycast": "重启 Raycast",
    "Open Raycast": "打开 Raycast",
    "Check for Updates": "检查更新",
    "Follow us on X": "在 X 上关注我们",

    # ===== 第 9 轮：截图缺漏（系统命令，macOS 官方术语）=====
    "Eject All Disks": "推出所有磁盘",
    "Eject all mounted disk images.": "推出所有已挂载的磁盘映像。",
    "No Disks": "没有磁盘",
    "Disks": "磁盘",
    "Reveal Raycast Logs": "在访达中显示 Raycast 日志",
    "Reveal log files in Finder.": "在访达中显示日志文件。",
    "Reveal in Finder": "在访达中显示",
    "Reveal file": "显示文件",
    "Reveal application": "显示应用程序",

    # ===== 第 10 轮：Settings 高级页 / 组织页整句地道翻译（消除翻译腔）=====
    # 窗口激活
    "Window Activation Behavior": "窗口激活行为",
    "Choose whether Raycast brings windows to your current Space or switches to the Space where they are open.":
        "选择 Raycast 是将窗口移到当前桌面空间，还是切换到窗口所在的桌面空间。",
    "Move to Active Space": "移到活跃桌面空间",
    "Couldn't determine active space": "无法确定当前桌面空间",

    # 网站图标
    "Favicon Provider": "网站图标服务",
    "Select the provider used to fetch favicons or None to disable favicon fetching.":
        "选择用于获取网站图标的服务，或选择「无」以禁用图标获取。",

    # 导出 / 定时导出
    "Export Passphrase": "导出口令",
    "Scheduled Export": "定时导出",
    "Scheduled Backup": "定时备份",
    "Scheduled Export is part of Pro": "定时导出属于专业版功能",
    "Keep using Scheduled Export": "继续使用定时导出",
    "Use Scheduled Export": "使用定时导出",
    "Automatically back up your settings and data with Raycast Pro":
        "使用 Raycast 专业版自动备份你的设置和数据",
    "Automatically back up your settings and data on a schedule.":
        "按计划自动备份你的设置和数据。",
    "Folder where scheduled backups are saved.": "定时备份的保存位置。",
    "Folder where scheduled backups are saved, per platform. Unset uses ~/Documents.":
        "各平台定时备份的保存位置。未设置时使用 ~/Documents。",
    "Skip scheduled exports while on battery power and run them once back on AC power.":
        "使用电池供电时跳过定时导出，接通电源后自动补做。",
    "Your free trial has ended. Upgrade to continue using Scheduled Export and unlock all Pro features.":
        "免费试用已结束。升级后可继续使用定时导出并解锁全部专业版功能。",

    # 连接 / 代理 / 证书
    "Use System Proxy Settings": "使用系统代理设置",
    "Automatically use your computer's proxy configuration for network connections.":
        "自动使用电脑的代理配置进行网络连接。",
    "Extra CA certificate file paths trusted for network requests.":
        "受信任的额外 CA 证书文件路径，用于网络请求。",
    "Choose a certificate file (.crt, .cer, .pem) to trust connections that would otherwise show security warnings or fail.":
        "选择证书文件（.crt、.cer、.pem），以信任那些否则会显示安全警告或连接失败的网站。",

    # 组织页
    "Create an organization to share snippets, quicklinks and AI commands with your teammates, and publish private extensions to your own Store. Start on the Free Team Plan.":
        "创建组织，与团队成员共享片段、快速链接和 AI 命令，并将私有扩展发布到你自己的 Store。可从免费团队版开始。",
    "Learn more": "了解更多",
    "Free Team Plan": "免费团队版",
    "You must be signed in to create an Organization.": "你必须登录才能创建组织。",
    "Please select an organization": "请选择一个组织",
    "You need to be part of an organization to manage webhooks.": "你需要加入组织才能管理 Webhook。",
}
