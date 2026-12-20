# -*- coding: utf-8 -*-
# 第 13 轮：16 张截图（22:08-22:11）对应设置页
# 截图 / 笔记&天气&日历&AI Widgets / 快速链接 / 导航 / MCP / 文件搜索 /
# 表情与符号 / 剪贴板历史 / 日历 / AI / 听写 / 键盘 / 启动器 / 通用
# key 用真实字符书写，src_round14.py 会转成 JS 源码里的 \uXXXX 形态。

ROUND14 = {
    # ---------- 截屏 ----------
    "Allow Text Recognition for Cloud Files": "允许对云文件使用文本识别",
    "When enabled, text recognition will download cloud-only files (e.g., OneDrive, Dropbox) to extract text.":
        "启用后，文本识别会先下载仅存储在云端的文件（如 OneDrive、Dropbox），再提取其中的文本。",
    "Storage Duration": "存储时长",
    "Setting a short storage duration will automatically remove older screenshots. Pinned screenshots will not be deleted.":
        "设置较短的存储时长会自动删除较旧的截图。已固定的截图不会被删除。",
    "Text content in screenshots will be automatically extracted and can be searched.":
        "截图中的文本会自动提取并可供搜索。",
    "Include All Media": "包含所有媒体",
    "When enabled, all images and videos in the screenshot folders will be indexed, not just screenshots.":
        "启用后，截图文件夹中的所有图片和视频都会被索引，而不只是截图。",
    "Search Scopes": "搜索范围",
    "Screenshots in these folders will be indexed.": "这些文件夹中的截图将被索引。",
    "Screenshots": "截图",

    # ---------- Widgets 描述（weather / notes / calendar / ai / focus） ----------
    "Current conditions and the hourly forecast for your location.":
        "当前位置的当前天气状况和逐小时预报。",
    "Your pinned and recently opened notes, in the same order as Raycast Notes.":
        "你固定的笔记和最近打开的笔记，顺序与 Raycast Notes 相同。",
    "Upcoming events from your calendars, grouped by day.":
        "来自你的日历的即将开始的活动，按天分组。",
    "Next Event": "下一个活动",
    "Your next event, with its time and meeting actions.":
        "你的下一个活动，包含时间与会议操作。",
    "Your current focus session, remaining time, and progress.":
        "当前专注时段、剩余时间和进度。",
    "Enter a flight number to see its status, gate information, and time remaining.":
        "输入航班号，查看状态、登机口信息和剩余时间。",
    "AI Chat: Sessions": "AI 聊天：会话",
    "Working chats, recent completed conversations, and sessions that need your attention.":
        "进行中的聊天、最近完成的对话，以及需要你关注的会话。",
    "AI Usage": "AI 使用情况",
    "Select an AI provider to show the limits of the subscriptions you've turned on.":
        "选择 AI 服务商，以显示已开启订阅的额度限制。",
    "Memory History": "内存历史",
    "Raycast's total memory over the last three hours, against its 24-hour idle average.":
        "Raycast 过去三小时的总内存占用，对比其 24 小时空闲平均值。",
    "Memory Breakdown": "内存明细",
    "Raycast's memory right now: the backend, the host, and each open window.":
        "Raycast 当前的内存占用：后端、主程序和每个打开的窗口。",
    "Set Up Extension": "设置扩展",
    "Complete setup to see live data.": "完成设置以查看实时数据。",
    "Loading…": "加载中…",
    "Loading preferences…": "正在加载偏好设置…",
    "Retry Preferences": "重试加载偏好设置",
    "Could not save AI Usage preferences. Please try again.":
        "无法保存 AI 使用情况偏好设置，请重试。",
    "Shared with General → Region. Leave empty for your current location.":
        "与“通用 → 地区”共用。留空则使用你的当前位置。",
    "Shared with General → Region. Automatic uses your region's unit.":
        "与“通用 → 地区”共用。“自动”会使用你所在地区的单位。",
    "No chats yet": "暂无聊天",
    "Open AI Chat to get started": "打开 AI 聊天开始使用",
    "No usage to show": "暂无可显示的使用情况",
    "Connect an account in AI Settings": "在 AI 设置中连接账户",
    "Welcome to Raycast Notes": "欢迎使用 Raycast Notes",
    "All day": "全天",
    "Mostly Clear": "大部晴朗",
    "Partly Cloudy": "局部多云",
    "Cloudy": "多云",
    "Rain": "雨",

    # ---------- 快速链接 ----------
    "Create links to open your frequently used websites and apps.":
        "创建链接，用于打开常用网站和应用。",
    "Learn Quicklinks": "了解快速链接",
    "Open sites, files and folders from Raycast with a shortcut.":
        "通过快捷键从 Raycast 打开网站、文件和文件夹。",
    "Show Link Previews": "显示链接预览",
    "Prefer Existing Tabs": "优先使用现有标签页",
    "When opening a Quicklink, check if the URL is already open and activate that tab instead of opening a new one.":
        "打开快速链接时，如果网址已在浏览器中打开，则激活该标签页，而不是新开一个。",
    "Pass Selected Text as Argument": "将选中文本作为参数传递",
    "When enabled, Raycast will automatically pass selected text from the active application to Quicklinks with a single argument when invoked via hotkey.":
        "启用后，通过热键调用快速链接时，Raycast 会自动将当前应用中的选中文本作为单个参数传入。",
    "Show Warning Before Deleting Quicklinks": "删除快速链接前显示警告",
    "Quicklinks": "快速链接",
    "Create Quicklink": "创建快速链接",
    "Create a new quicklink.": "创建新的快速链接。",
    "Autofill from current app or clipboard": "从当前应用或剪贴板自动填充",
    "Prefill the link and name from the frontmost app, or from a URL or file path in the clipboard.":
        "从最前面的应用，或剪贴板中的 URL / 文件路径预填链接和名称。",
    "Search Quicklinks": "搜索快速链接",
    "Search all your quicklinks.": "搜索所有快速链接。",
    "Import Quicklinks": "导入快速链接",
    "Import quicklinks from a file or URL.": "从文件或 URL 导入快速链接。",
    "Export all quicklinks.": "导出所有快速链接。",
    "Open Quicklink": "打开快速链接",
    "Edit Quicklink": "编辑快速链接",
    "Duplicate Quicklink": "复制快速链接",
    "Delete Quicklink": "删除快速链接",
    "Copy Link": "复制链接",
    "Quicklink deleted": "已删除快速链接",
    "Failed to delete quicklink": "删除快速链接失败",
    "Delete": "删除",
    "Add from Library": "从资源库添加",
    "Featured": "精选",
    "Search Quicklink Library…": "搜索快速链接库…",
    "Copied link": "已复制链接",
    "Copied deeplink": "已复制深链",
    "Disable Quicklink": "停用快速链接",
    "Enable Quicklink": "启用快速链接",
    "Configure Quicklinks behavior and command settings.":
        "配置快速链接的行为和命令设置。",

    # ---------- 导航 ----------
    "Navigation": "导航",
    "Switch Windows": "切换窗口",
    "Switch Windows and Search Menu Items easily.": "轻松切换窗口、搜索菜单栏项目。",
    "Switch Windows easily.": "轻松切换窗口。",
    "See list of open windows from all your running apps and switch instantly. Search for window titles or app names and use the action panel to perform common window or app related actions.":
        "查看所有运行中应用的打开窗口列表并立即切换。可以搜索窗口标题或应用名称，并通过操作面板执行常见的窗口或应用相关操作。",
    "Search Menu Bar Items": "搜索菜单栏项目",
    "Search menu bar items of the active application.": "搜索当前应用的菜单栏项目。",
    "Search Menu Bar Items will not show menu items from these applications.":
        "搜索菜单栏项目不会显示来自这些应用的菜单项。",
    "Disabled Applications": "已禁用的应用",
    "Closes Window": "关闭窗口",
    "Loses Focus": "失去焦点",
    "Include Pinned Notes in Root Search": "在根搜索中包含固定的笔记",
    "Find pinned notes by title in Root Search.": "在根搜索中按标题查找固定的笔记。",
    "Show Notes Toggle Button in Menu Bar": "在菜单栏中显示笔记切换按钮",
    "Move Checked Tasks to Bottom": "已完成任务移至底部",
    "Search Notes": "搜索笔记",
    "Search through your notes": "搜索你的笔记",
    "Create Note": "创建笔记",
    "Create a new note": "创建新笔记",
    "Create Daily Note": "创建每日笔记",
    "Create a note titled with today's date, or open it if it already exists":
        "创建以今天日期为标题的笔记，若已存在则打开它",
    "Ask Raycast Notes": "询问 Raycast Notes",
    "Open Note": "打开笔记",

    # ---------- MCP ----------
    "Connect external tools and data sources using the Model Context Protocol (MCP).":
        "使用模型上下文协议（MCP）连接外部工具和数据源。",
    "Introducing Raycast MCP": "Raycast MCP 简介",
    "Let Claude or ChatGPT set up Raycast for you.": "让 Claude 或 ChatGPT 为你配置 Raycast。",
    "Install servers that give Raycast AI new tools, like GitHub or Linear.":
        "安装服务器，为 Raycast AI 增加新工具，例如 GitHub 或 Linear。",
    "Let AI apps like Claude Code or Cursor use Raycast.":
        "让 Claude Code 或 Cursor 等 AI 应用使用 Raycast。",
    "Let AI apps like Claude Code or Cursor use Raycast with Raycast Pro.":
        "让 Claude Code 或 Cursor 等 AI 应用使用 Raycast 专业版。",
    "MCP Servers": "MCP 服务器",
    "Raycast MCP Server": "Raycast MCP 服务器",
    "Install MCP Server": "安装 MCP 服务器",
    "Install a new Model Context Protocol server to use with Raycast AI":
        "安装新的模型上下文协议服务器，供 Raycast AI 使用",
    "Import MCP Servers": "导入 MCP 服务器",
    "Import Model Context Protocol servers from a JSON configuration file":
        "从 JSON 配置文件导入模型上下文协议服务器",
    "Manage MCP Servers": "管理 MCP 服务器",
    "Manage and configure your installed Model Context Protocol servers":
        "管理和配置已安装的模型上下文协议服务器",
    "Ask MCP": "询问 MCP",
    "List, search, install, and uninstall Model Context Protocol servers.":
        "列出、搜索、安装和卸载模型上下文协议服务器。",
    "Disable Server": "停用服务器",
    "Enable Server": "启用服务器",
    "Uninstall Server": "卸载服务器",
    "Install Server": "安装服务器",
    "This action cannot be undone.": "此操作无法撤销。",
    "Uninstall": "卸载",
    "MCP server uninstalled": "已卸载 MCP 服务器",
    "Failed to uninstall server": "卸载服务器失败",
    "Failed to update Raycast MCP Server": "更新 Raycast MCP 服务器失败",
    "Shared Extensions": "共享扩展",
    "Connected Apps": "已连接的应用",
    "Each app gets its own token, so you can disconnect one without affecting the others.":
        "每个应用都有独立的令牌，因此断开一个应用不会影响其他应用。",
    "Connect App": "连接应用",
    "It loses access to Raycast right away. Other apps keep working.":
        "该应用会立即失去对 Raycast 的访问权限，其他应用继续正常工作。",
    "Disconnect": "断开连接",
    "Failed to disconnect app": "断开应用连接失败",
    "Disconnect App": "断开应用连接",
    "Continue": "继续",
    "Connect Another App": "连接其他应用",
    "App Name": "应用名称",
    "Other App…": "其他应用…",
    "Turns off Raycast's own MCP server for AI apps outside Raycast.":
        "关闭 Raycast 自带的 MCP 服务器（供 Raycast 之外的 AI 应用使用）。",
    "Raycast MCP Server Disabled": "Raycast MCP 服务器已禁用",
    "Only allowed extensions are shared with connected apps.":
        "仅与已连接的应用共享允许的扩展。",
    "Limit MCP Server Extensions": "限制 MCP 服务器扩展",
    "Comma-separated extension IDs, such as calendar, notes. With none allowed, no extension is shared.":
        "以逗号分隔的扩展 ID，例如 calendar、notes。若不允许任何扩展，则不共享任何扩展。",
    "Allowed MCP Server Extensions": "允许的 MCP 服务器扩展",
    "Comma-separated websites, such as bank.com. The Browser tools can't read or control them.":
        "以逗号分隔的网站，例如 bank.com。浏览器工具无法读取或控制这些网站。",
    "Browser Blocked Websites": "浏览器屏蔽的网站",
    "Disabled Built-in Extensions": "已禁用的内置扩展",
    "Leave empty for the default time limit.": "留空以使用默认时间限制。",
    "Local AI Subscriptions Only": "仅允许指定的 AI 订阅",
    "With none allowed, no AI model can run.": "若不允许任何项，则所有 AI 模型都无法运行。",
    "Allowed AI Subscriptions": "允许的 AI 订阅",

    # ---------- 文件搜索 ----------
    "File Search": "文件搜索",
    "Search for files and folders on your computer.": "搜索电脑上的文件和文件夹。",
    "Learn File Search": "了解文件搜索",
    "Find any file on your computer from the keyboard.":
        "用键盘查找电脑上的任何文件。",
    "Pick additional folders to be included when searching for files":
        "选择搜索文件时要额外包含的文件夹",
    "Search Files": "搜索文件",
    "Quick Look": "快速查看",
    "Quick Look the file selected in File Explorer. Assign a global hotkey to preview the selection without focusing Raycast.":
        "快速查看文件资源管理器中选中的文件。可为该命令分配全局热键，无需让 Raycast 获得焦点即可预览所选内容。",
    "File Search is indexing…": "文件搜索正在建立索引…",
    "Open File Search": "打开文件搜索",
    "Stop Indexing": "停止索引",
    "Ask Finder": "询问访达",
    "Ask File Explorer": "询问文件资源管理器",
    "Ask File Search": "询问文件搜索",
    "Show Details in File Search": "在文件搜索中显示详情",
    "Open in Terminal": "在终端中打开",
    "Include Files in Root Search": "在根搜索中包含文件",
    "Content Search": "内容搜索",
    "Also search the text inside files, not just their names.":
        "同时搜索文件内的文本，而不仅是文件名。",
    "Include File Content search results in Root Search": "在根搜索中包含文件内容搜索结果",
    "Include Hidden Files": "包含隐藏文件",
    "Use ignore files": "使用忽略文件",
    "Respect .gitignore, .ignore, .rayignore files found while indexing":
        "索引时遵循找到的 .gitignore、.ignore、.rayignore 文件",
    "Use NTFS Scanner": "使用 NTFS 扫描器",
    "Use a scanner based on the NTFS Master File Table. May speed up indexing on systems with large HDDs. Requires User Account Control (UAC) permissions.":
        "使用基于 NTFS 主文件表的扫描器。在配备大容量硬盘的系统上可能加快索引速度。需要用户账户控制（UAC）权限。",
    "Keep Files from Removed Volumes": "保留已移除卷中的文件",
    "Preserve indexed files when their volumes are disconnected. Useful for network drives and external storage.":
        "卷断开后仍保留已索引的文件，适用于网络驱动器和外部存储。",
    "Ignore Patterns": "忽略规则",
    "File Search respects .gitignore, .ignore, Git exclude files, and .rayignore by default. Add comma-separated filenames or directories here to ignore them globally in Raycast.":
        "文件搜索默认遵循 .gitignore、.ignore、Git exclude 文件和 .rayignore。可在此添加以逗号分隔的文件名或目录，使其在 Raycast 中全局忽略。",
    "Enforce Low Disk Space Block": "强制低磁盘空间阻止",
    "Stop file indexing when the estimated index would not fit in the available disk space":
        "当预估索引大小超出可用磁盘空间时停止文件索引",
    "Content Search Engine": "内容搜索引擎",
    "Which engine answers file-content search: Hybrid (the default: your OS's native index for text-layer files, plus our own OCR index for images and scanned PDFs), your OS's native index alone (Spotlight on macOS, Windows Search on Windows), or our own FTS + OCR index for everything.":
        "由哪个引擎处理文件内容搜索：混合（默认：使用系统原生索引处理文本层文件，加上我们自己的 OCR 索引处理图片和扫描版 PDF）、仅系统原生索引（macOS 上为聚焦，Windows 上为 Windows 搜索），或全部使用我们自己的 FTS + OCR 索引。",
    "Index Content on Network & Removable Drives": "索引网络和可移动驱动器上的内容",
    "Include files on network shares and removable drives when indexing file contents.":
        "索引文件内容时包含网络共享和可移动驱动器上的文件。",
    "OCR Page Limit": "OCR 页数上限",
    "How many pages of a scanned PDF are read with OCR. Later pages keep only their embedded text. Higher limits find more text in long scans but use more CPU while indexing.":
        "扫描版 PDF 用 OCR 读取的页数。后续页面仅保留其内嵌文本。上限越高越能识别长篇扫描件中的文字，但索引时会占用更多 CPU。",
    "Crawl Threads": "抓取线程数",
    "How many threads a file crawl uses, shared across the drives it crawls at once. Each keeps a CPU core busy for the whole crawl, so fewer threads use less CPU but take longer. Applies from the next crawl.":
        "文件抓取使用的线程数，由同时抓取的各个驱动器共享。每个线程会在整个抓取过程中占用一个 CPU 核心，因此线程越少 CPU 占用越低，但耗时更长。下次抓取时生效。",
    "Index Network & Removable Drives": "索引网络和可移动驱动器",
    "Index files on network shares, removable drives, and virtual filesystems, including ones mounted inside your search scopes.":
        "索引网络共享、可移动驱动器和虚拟文件系统中的文件，包括挂载在搜索范围内的文件系统。",
    "Native": "原生",
    "10 pages": "10 页",
    "25 pages": "25 页",
    "50 pages": "50 页",
    "100 pages": "100 页",
    "250 pages": "250 页",
    "500 pages": "500 页",
    "1 thread": "1 线程",
    "2 threads": "2 线程",
    "4 threads": "4 线程",
    "8 threads": "8 线程",
    "Content index deleted": "已删除内容索引",
    "Failed to delete content index": "删除内容索引失败",
    "Content Index": "内容索引",
    "Reclaim Space…": "释放空间…",
    "Delete Content Index?": "删除内容索引？",
    "Failed to restore folder": "恢复文件夹失败",
    "Folder restored to File Search": "文件夹已恢复到文件搜索",
    "Folder restored, but reindexing didn't start": "文件夹已恢复，但重新索引未启动",
    "Disk Usage": "磁盘占用",
    "Total Entries": "条目总数",
    "Files": "文件",
    "Directories": "文件夹",
    "Symlinks": "符号链接",
    "Invalid Entries": "无效条目",
    "Last Duration": "上次耗时",
    "Failed to reset File Search settings": "重置文件搜索设置失败",
    "File Search settings reset, but reindexing failed": "已重置文件搜索设置，但重新索引失败",
    "File Search settings reset to defaults": "文件搜索设置已重置为默认值",
    "Restore Folder?": "恢复文件夹？",
    "Reset File Search Settings?": "重置文件搜索设置？",
    "All File Search settings, including your search scopes and ignore patterns, will be reset to their defaults. Your files will be re-indexed.":
        "所有文件搜索设置（包括搜索范围和忽略规则）都将重置为默认值。你的文件将被重新索引。",
    "Reset": "重置",
    "You are low on disk space, which may prevent Raycast from indexing your files.":
        "磁盘空间不足，可能会阻止 Raycast 索引你的文件。",
    "Select folder": "选择文件夹",
    "Add pattern…": "添加规则…",
    "Open Spotlight Settings": "打开聚焦设置",
    "Content Search uses macOS Spotlight to look inside files, but Spotlight isn’t indexing your File Search folders. To turn it on, re-enable Spotlight indexing for them in System Settings → Spotlight, or remove them from Spotlight’s Privacy list.":
        "内容搜索使用 macOS 聚焦在文件内部查找，但聚焦没有索引你的文件搜索文件夹。要开启它，请在“系统设置 → 聚焦”中重新开启这些文件夹的聚焦索引，或将它们从聚焦的隐私列表中移除。",
    "NTFS Scanner uninstalled successfully": "已成功卸载 NTFS 扫描器",
    "Failed to uninstall NTFS Scanner": "卸载 NTFS 扫描器失败",
    "Experimental": "实验性",
    "NTFS Scanner is marked for deletion, please reboot and try again":
        "NTFS 扫描器已标记为待删除，请重启后再试",
    "Index Stats": "索引统计",
    "Uninstall the NTFS Scanner service and stop it from running.":
        "卸载 NTFS 扫描器服务并停止其运行。",
    "Uninstall NTFS Scanner": "卸载 NTFS 扫描器",
    "Reset all File Search settings, including search scopes and ignore patterns, to their defaults.":
        "将所有文件搜索设置（包括搜索范围和忽略规则）重置为默认值。",
    "Reset to Defaults": "重置为默认值",
    "Search Scopes": "搜索范围",
    "Native Index": "原生索引",

    # ---------- 表情与符号 ----------
    "Emoji & Symbols": "表情与符号",
    "Search emoji & symbols from Raycast.": "从 Raycast 搜索表情符号和特殊符号。",
    "Search Emoji & Symbols": "搜索表情符号与符号",
    "Search for emoji or symbols and insert into the active app.":
        "搜索表情符号或特殊符号并插入到当前应用。",

    # ---------- 剪贴板历史 ----------
    "Save Universal Clipboard Items Immediately": "立即保存通用剪贴板项目",
    "Items copied on your iPhone, iPad or other Mac are saved to Clipboard History as soon as they arrive, instead of only after you paste them. Large items such as photos can take time to download.":
        "在 iPhone、iPad 或其他 Mac 上复制的内容一到达就会保存到剪贴板历史，而不必等到粘贴之后。照片等较大的项目可能需要一些时间下载。",
    "Clipboard changes from these applications will not be recorded.":
        "不会记录来自这些应用的剪贴板更改。",
    "Disabled Applications": "已禁用的应用",

    # ---------- 日历 ----------
    "Camera Preview": "摄像头预览",
    "Open camera preview before joining meetings": "加入会议前打开摄像头预览",
    "Auto Join Meetings": "自动加入会议",
    "Automatically join meetings as they start.": "会议开始时自动加入。",
    "Auto Transcribe Meetings": "自动转录会议",
    "Automatically save transcript to notes.": "自动将转录保存到笔记。",
    "Enter text to match meeting titles. Matching is case-insensitive and works with partial titles, for example 'team meeting' matches 'Weekly Team Meeting'.":
        "输入文本以匹配会议标题。匹配不区分大小写，并支持部分标题，例如“team meeting”可匹配“Weekly Team Meeting”。",
    "Enter text to match meeting titles.": "输入文本以匹配会议标题。",
    "Matching is case-insensitive and works with partial titles.": "匹配不区分大小写，并支持部分标题。",
    "Exclude from Auto Transcribe": "从自动转录中排除",
    "Show Events in Menu Bar": "在菜单栏中显示活动",
    "Show current or upcoming events in the menu bar.": "在菜单栏中显示当前或即将开始的活动。",
    "Show current or upcoming events in the menu bar (showEvents: seconds before an event starts, or a mode), only events with a conference link (meetingsOnly), and when to hide the current event (hideAfter: minutes after it started, or automatically).":
        "在菜单栏中显示当前或即将开始的活动（showEvents：活动开始前多少秒，或某种模式）、仅显示带会议链接的活动（meetingsOnly），以及何时隐藏当前活动（hideAfter：开始后多少分钟，或自动隐藏）。",
    "Hide Current Event": "隐藏当前活动",
    "Hide the current event from the menu bar automatically or after the specified time has passed since the event started":
        "在当前活动开始后自动隐藏，或在指定时间过后从菜单栏隐藏当前活动",
    "Default Application": "默认应用",
    "Choose the default calendar application to open events":
        "选择用于打开活动的默认日历应用",
    "Google Services": "Google 服务",
    "Choose the browser to open Google links": "选择用于打开 Google 链接的浏览器",
    "Loading calendars...": "正在加载日历…",
    "No calendars found": "未找到日历",
    "Enabled Calendars": "已启用的日历",

    # ---------- AI ----------
    "Tools that run without approval in every chat. Per-chat approvals stay with their chat.":
        "在每个对话中无需批准即可运行的工具。单个对话中的批准仅对该对话生效。",
    "Tools that run without approval in every chat. ${t} currently allowed.":
        "在每个对话中无需批准即可运行的工具。当前允许 ${t} 个。",

    # ---------- 听写 ----------
    "Learn Dictation": "了解听写",
    "Tips for dictating faster and cleaner in any app.":
        "在任何应用中更快、更准确地听写的技巧。",
    "Sign in to use Dictation": "登录后使用听写",
    "Dictation is part of Pro. Sign in to continue. ":
        "听写是专业版功能。登录即可继续。",
    "Free Dictation words used": "已用免费听写词数",
    "No rewriting": "不进行改写",
    "Light Rewriting": "轻度改写",
    "Strong Rewriting": "强力改写",
    ", Auto Styling on": "，自动样式已开启",
    "Remove filler words and fix grammar, keeping your phrasing.":
        "去除口头填充词并修正语法，保留你的表达方式。",
    "Rephrase for clarity, keeping your meaning intact.":
        "为更清晰而改写，同时保持原意。",
    "Remove fillers, fix grammar": "去除口头填充词，修正语法",
    "Rephrase for clarity": "为清晰而改写",
    "App Context needs Screen Recording access. Until it is granted, nothing is captured.":
        "应用上下文需要屏幕录制权限。在授权之前，不会捕获任何内容。",
    "Applies text formatting based on the active app or website, overriding Default Rewriting. When off, your default rewriting choice applies.":
        "根据当前应用或网站应用文本格式，并覆盖“默认改写”设置。关闭时，将使用你选择的默认改写方式。",
    "Built-in Styles": "内置样式",
    "Styles control how dictated text is processed by AI.":
        "样式决定 AI 如何处理听写的文本。",
    "Customize how Dictation understands and formats your words.":
        "自定义听写如何理解并整理你的话语。",
    "Choose which microphone Dictation uses.": "选择听写使用的麦克风。",
    "Configure experimental features and warnings.": "配置实验性功能和警告。",
    "Keep the microphone ready between dictations so recording starts right away.":
        "在两次听写之间保持麦克风就绪，让录音立即开始。",
    "Keep Microphone Warm": "保持麦克风就绪",
    "Enable to use the microphone set in macOS System Settings. Disable to manually set the priority order for all your microphones.":
        "启用后使用 macOS 系统设置中设定的麦克风。停用后可手动设置所有麦克风的优先级顺序。",
    "Use System Default": "使用系统默认",
    "Show Warning Before Canceling Dictation": "取消听写前显示警告",
    "Show Warning Before Deleting Styles": "删除样式前显示警告",
    "Import from Another App": "从其他应用导入",
    "Import vocabulary and shortcuts from another dictation app.":
        "从其他听写应用导入词汇和快捷方式。",
    "Microphone": "麦克风",
    "Sound": "声音",
    "Output": "输出",
    "Styles": "样式",
    "Style deleted": "已删除样式",
    "Failed to delete Style": "删除样式失败",
    "Could not save rewriting settings": "无法保存改写设置",
    "Save Instructions": "保存指令",
    "Failed parsing website URL": "解析网站 URL 失败",
    "Save Style": "保存样式",
    "Name & Icon": "名称与图标",
    "Organization": "组织",
    "Personal": "个人",
    "Prompt": "提示词",
    "Enter the prompt for this style…": "输入此样式的提示词…",
    "Apps & Websites": "应用与网站",
    "Which apps or websites should this style apply to?":
        "此样式应应用于哪些应用或网站？",
    "Move to Personal": "移至个人",
    "Disable Style": "停用样式",
    "Enable Style": "启用样式",
    "Vocabulary Items Skipped": "已跳过的词汇项",
    "Failed to Save Vocabulary": "保存词汇表失败",
    "Already in Vocabulary": "已在词汇表中",
    "e.g. Raycast": "例如 Raycast",
    "Paste Options": "粘贴选项",
    "Choose an output action that pastes to the active app to use these features.":
        "选择可粘贴到当前应用的输出操作以使用这些功能。",
    "Open General": "打开通用设置",
    "No input devices found": "未找到输入设备",
    "Off": "关闭",
    "Keep open 90s after dictation": "听写结束后保持开启 90 秒",
    "Exclude Device": "排除设备",
    "Built-in microphone cannot be excluded": "无法排除内置麦克风",
    "Microphone Priority": "麦克风优先级",
    "No prioritized microphones. Move one back from Excluded.":
        "没有优先使用的麦克风。请从“已排除”中移回一个。",
    "Excluded": "已排除",
    "Use for Dictation": "用于听写",
    "No excluded devices": "没有已排除的设备",
    "Disconnected": "已断开",

    # ---------- 键盘 ----------
    "Navigation Bindings": "导航键位",
    "Page Navigation Keys": "页面导航键",
    "Enforced Input Source": "强制输入源",
    "Root Search Sensitivity": "根搜索灵敏度",
    "Low": "低",
    "High": "高",
    "Built-in Hotkeys Preset": "内置热键预设",
    "Improved": "改进版",
    "Legacy": "经典版",
    "Interface Zoom": "界面缩放",
    "Hyper Key": "Hyper 键",
    "Hyper Key Includes Shift": "包含 Shift（⇧）",
    "Caps Lock Hyper Key Action": "Caps Lock 的 Hyper 键操作",
    "Trigger the Remapped Key": "触发重新映射的按键",
    "Trigger Escape": "触发 Esc",
    "Show Hyper Key Symbol": "显示 Hyper 键符号",
    "Key bindings for quick navigation in supported controls.":
        "在支持的控件中快速导航的按键绑定。",
    "Key equivalent for navigating back and forward in paginated context.":
        "在分页内容中前后导航的等效按键。",
    'Choose the preset to use for action shortcuts. "Legacy" matches Raycast v1 whilst "Improved" improves consistency and usability.':
        "选择操作快捷键使用的预设。“经典版”与 Raycast v1 保持一致，“改进版”提升了连贯性和易用性。",
    "Quick Press": "快速按下",
    "Secure Input Compatibility": "安全输入兼容性",
    "Replace Hyper Key Modifiers with ✦": "将 Hyper 键修饰符替换为 ✦",
    "Automatically switch to the selected keyboard input source when opening Raycast. The previous input source will be restored when closing.":
        "打开 Raycast 时自动切换到选定的键盘输入源。关闭时恢复之前的输入源。",
    "Auto-switch Input Source": "自动切换输入源",
    "Hyper Key Failed to Start": "Hyper 键启动失败",
    "Does Nothing": "不执行任何操作",
    "Active": "已启用",
    "Active Key": "当前按键",
    "Event Tap": "事件监听",
    "Run Loop Source": "运行循环源",
    "Key Event Handler": "按键事件处理器",
    "Copied Hyper Key log file": "已复制 Hyper 键日志文件",
    "Failed to copy Hyper Key log file": "复制 Hyper 键日志文件失败",
    "Failed to reveal Hyper Key log file": "在访达中显示 Hyper 键日志文件失败",
    "Failed to open macOS Keyboard Settings": "打开 macOS 键盘设置失败",
    "Failed to restart Hyper Key": "重启 Hyper 键失败",
    "Hyper Key Diagnostic": "Hyper 键诊断",
    "Log File": "日志文件",
    "Copy Log File": "复制日志文件",
    "Restart Hyper Key": "重启 Hyper 键",
    "Secure Input": "安全输入",
    "Remapped Keyboards": "已重新映射的键盘",
    "Conflicting Apps": "冲突的应用",
    "Karabiner Conflict": "Karabiner 冲突",
    "Exclusive HID Access": "独占 HID 访问",
    "Another keyboard tool may be taking exclusive HID access.":
        "可能有其他键盘工具正在独占 HID 访问。",
    "Caps Lock Mapping Conflicts": "Caps Lock 映射冲突",
    "macOS modifier mappings": "macOS 修饰键映射",
    "Replace occurrences of ": "将 ",
    " with \\u2726": " 替换为 ✦",
    "suffix:`sec`": "suffix:`秒`",
    "`All day`": "`全天`",
    "`Mostly Clear`": "`大部晴朗`",
    "`Partly Cloudy`": "`局部多云`",
    "`Cloudy`": "`多云`",
    "`Rain`": "`雨`",

    # ---------- 启动器 ----------
    "Show Raycast on": "显示 Raycast 于",
    "Timeout after which Raycast will reset to root search after closing the window.":
        "关闭窗口后 Raycast 重置到根搜索的超时时间。",
    "Pop to Root Search": "弹出到根搜索",
    "Search sensitivity controls the number of matching results presented in Root Search. Low sensitivity produces many results for a search term, while high sensitivity displays fewer results.":
        "搜索灵敏度控制根搜索中呈现的匹配结果数量。低灵敏度会为一个搜索词显示较多结果，高灵敏度则显示较少结果。",
    "Clear recent searches restored when pressing the up arrow in Root Search.":
        "清除在根搜索中按向上箭头恢复的最近搜索记录。",
    "Search History": "搜索历史",
    "Behavior": "行为",
    "Customize Search": "自定义搜索",
    "Fallback Commands": "回退命令",
    "Add Fallback Command": "添加回退命令",
    "Search commands": "搜索命令",
    "Remove": "移除",
    "No Fallback Commands": "没有回退命令",
    "Reset Search History?": "重置搜索历史？",
    "The history of recent searches restored with the up arrow in Root Search will be cleared.":
        "在根搜索中按向上箭头可恢复的最近搜索历史将被清除。",
    "Search history cleared": "已清除搜索历史",
    "Turn Off Content Search?": "关闭内容搜索？",
    "Content Search can stay on for the Search Files command, or be turned off completely to stop indexing file contents.":
        "内容搜索可以只为“搜索文件”命令保持开启，也可以完全关闭以停止索引文件内容。",
    "Turn Off Completely": "完全关闭",
    "Only in Root Search": "仅在根搜索中",
    "Content Search Unavailable": "内容搜索不可用",
    "Content Search uses macOS Spotlight to look inside files, but Spotlight isn’t indexing your File Search folders.":
        "内容搜索使用 macOS 聚焦在文件内部查找，但聚焦没有索引你的文件搜索文件夹。",
    "Open File Search Settings": "打开文件搜索设置",

    # ---------- 通用 ----------
    "Get Started with Settings": "设置入门",
    "A quick tour of the settings worth changing first.":
        "快速了解值得优先调整的设置。",
    "Show In Menu Bar": "在菜单栏中显示",
    "Show Raycast in Menu Bar": "在菜单栏中显示 Raycast",
    "Launch Raycast at Login": "登录时启动 Raycast",
    "Open at Login": "登录时打开",
    "Follow System": "跟随系统",
    "Follow System Appearance": "跟随系统外观",
    "Dark Theme": "深色主题",
    "Light Theme": "浅色主题",
    "Window Mode": "窗口模式",
    "Compact": "紧凑",
    "Expanded": "展开",
    "Window Position": "窗口位置",
    "Theme": "主题",
    "Theme Studio": "主题工作室",
    "Edit or create themes for Raycast": "为 Raycast 编辑或创建主题",
    "Adjust the size of the Raycast interface": "调整 Raycast 界面的尺寸",
    "Interface Size": "界面大小",
    "Choose your preferred mode when opening Raycast": "选择打开 Raycast 时偏好的模式",
    "Show your favorites as icons in the compact window":
        "在紧凑窗口中以图标形式显示收藏项",
    "Automatically Show the Taskbar": "自动显示任务栏",
    "Appearance": "外观",
    "Configure appearance, startup behavior, the Raycast hotkey, and your region.":
        "配置外观、启动行为、Raycast 热键和所在地区。",
    "Region": "地区",
    "Larger": "更大",
    "The currency amounts convert to, as in “20 USD”. Automatic uses your region’s currency.":
        "金额要换算成的货币，例如“20 USD”。“自动”会使用你所在地区的货币。",

    # ---------- Widgets 设置页 ----------
    "to go back": "返回",
    "to go to root search": "返回根搜索",
    "Preview unavailable": "预览不可用",
    "Check the preferences below and try again.": "请检查下方偏好设置后重试。",
    "Retry Preview": "重试预览",
    "No additional settings": "没有其他设置",
    "This widget uses the preferences of its built-in feature.":
        "此 Widget 使用其内置功能的偏好设置。",
    "Extension Settings": "扩展设置",
    "Configure Widget…": "配置 Widget…",
    "Drag widgets here, or click them below": "将 Widget 拖到此处，或点击下方添加",
    "Couldn’t load widgets.": "无法加载 Widget。",
    "Find More Widgets in the Store": "在商店中查找更多 Widget",
    "Your row is full. Remove a widget to add another.":
        "这一行已满。请移除一个 Widget 再添加。",
    "View useful information at a glance in Root Search.":
        "在根搜索中一览实用信息。",
    "Display widgets in Root Search. Turning this off keeps your widgets and layout saved.":
        "在根搜索中显示 Widget。关闭后仍会保留你的 Widget 和布局。",
    "Couldn’t update widget visibility. Please try again.":
        "无法更新 Widget 可见性，请重试。",
    "Add, arrange, and resize widgets, and change their settings.":
        "添加、排列和调整 Widget 大小，并更改其设置。",
    "Manage": "管理",
    "Remove Widget": "移除 Widget",
    "Add Widgets": "添加 Widgets",
    "Add Widget": "添加 Widget",
    "Show Widgets": "显示 Widgets",
    "Manage Widgets": "管理 Widgets",

    # ---------- 文件搜索命令 / 听写高级补充 ----------
    "Open With…": "打开方式…",
    "Share…": "共享…",
    "Copy File": "复制文件",
    "Paste File": "粘贴文件",
    "Save as Quicklink": "另存为快速链接",
    "Save as Duplicate": "另存为副本",
    "Rename…": "重命名…",
    "Copy to…": "复制到…",
    "Move to…": "移动到…",
    "Index Files": "索引文件",
    "Folders an app keeps rewriting, like build output and caches. Restore one to index it again.":
        "应用会不断改写的文件夹（如构建产物和缓存）。恢复一个即可重新索引。",
    "Excluded Automatically": "自动排除",
}

# 需要作为「裸字面量」全局精确替换的短 key（不在 UI 字段锚点内、且长度较短的）
LITERAL_ROUND14_KEYS = [
    "Switch Windows and Search Menu Items easily.",
    "Switch Windows easily.",
    "No rewriting",
    "Light Rewriting",
    "Strong Rewriting",
    ", Auto Styling on",
    "Remove fillers, fix grammar",
    "Rephrase for clarity",
    "Sign in to use Dictation",
    "Dictation is part of Pro. Sign in to continue. ",
    "Free Dictation words used",
    "`All day`",
    "`Mostly Clear`",
    "`Partly Cloudy`",
    "`Cloudy`",
    "`Rain`",
    "suffix:`sec`",
    "Replace occurrences of ",
    " with \\u2726",
    "Tools that run without approval in every chat. ${t} currently allowed.",
    "No chats yet",
    "Open AI Chat to get started",
]
