# -*- coding: utf-8 -*-
# 自动生成高频缺漏文案的地道中文映射（规则模板 + 词条词典）
import re, glob, collections

FRONTEND="/Applications/Raycast.app/Contents/Resources/macos-app_RaycastDesktopApp.bundle/Contents/Resources/frontend"
src=open("dist/zh-CN.mapping.js",encoding="utf-8").read()
m=re.search(r'window\.__RAYCAST_ZH_MAP__\s*=\s*\{',src); body=src[m.end():]; body=body[:body.rfind('};')]
mp={}
for line in body.split('\n'):
    mm=re.match(r'^\s*"(.*)":\s*"(.*)",?\s*$',line)
    if mm: mp[mm.group(1)]=mm.group(2)

field=re.compile(r'\b(title|description|label|placeholder|subtitle)\s*:\s*(`([^`]*)`|"([^"\\]*)")',re.S)
cnt=collections.Counter()
for f in glob.glob(FRONTEND+"/*.js"):
    try: c=open(f,encoding="utf-8",errors="ignore").read()
    except: continue
    for mm in field.finditer(c):
        s=mm.group(3) or mm.group(4) or ""
        if '${' in s or '\\' in s or len(s)<3: continue
        if re.search(r'[A-Za-z]{2}',s) and re.search(r'\s',s): cnt[s]+=1
missing=[s for s,n in cnt.items() if s not in mp and n>=2]

PHRASE = {
 "Root Search":"根搜索","Agents":"智能体","Quick AI Autocomplete":"Quick AI 自动补全",
 "Previously Asked Prompts":"之前提问过的提示词","Prevent Sleep During AI Runs":"AI 运行期间防止睡眠",
 "Rename Branches from Chat Titles":"根据聊天标题重命名分支","Delete Merged Branches":"删除已合并的分支",
 "Remove Merged Worktrees":"移除已合并的工作树","Add Raycast Agent as Co-Author":"添加 Raycast 智能体为共同作者",
 "Send Selected Text to AI":"将选中文本发送给 AI","Send the selected text from the active app to AI":"将活动应用中选中的文本发送给 AI",
 "Capture the full screen and send it to AI":"截取整个屏幕并发送给 AI","Send Screen Area to AI":"将屏幕区域发送给 AI",
 "Select a screen area and send it to AI":"选择屏幕区域并发送给 AI","Quit Apps Closed to Tray":"退出关闭到托盘的应用",
 "Run as Administrator":"以管理员身份运行","Show Package Contents":"显示包内容",
 "Import extension from your file system.":"从文件系统导入扩展。","Enable Color Conversion":"启用颜色转换",
 "Enable Flight Tracker":"启用航班追踪","Enable Weather":"启用天气","Enable Travel Time":"启用行程时间",
 "Enable Stock Quotes":"启用股票行情","Include Contacts in Root Search":"在根搜索中包含通讯录",
 "Use Node production environment":"使用 Node 生产环境","Auto-reload on save":"保存时自动重新加载",
 "Keep window always visible during development":"开发期间保持窗口始终可见","Disable pop to root search":"禁用弹出到根搜索",
 "Add global guidance on how to transcribe text across all your transcriptions.":"添加关于如何在所有转录中转录文本的全局指引。",
 "Words and names that dictation should always get right.":"听写应始终正确识别的词语和名称。",
 "Context-Aware Paste":"上下文感知粘贴","Auto Styling":"自动样式","Sound Effects":"音效",
 "Save AI-generated custom keywords":"保存 AI 生成的自定义关键词","Disable Inline Emoji Picker":"禁用内联表情选择器",
 "Include Files in Root Search":"在根搜索中包含文件","Include File Content search results in Root Search":"在根搜索中包含文件内容搜索结果",
 "Include Hidden Files":"包含隐藏文件","Use ignore files":"使用忽略文件","Use NTFS Scanner":"使用 NTFS 扫描器",
 "Keep Files from Removed Volumes":"保留已移除卷中的文件","Enforce Low Disk Space Block":"强制低磁盘空间阻止",
 "Index Content on Network & Removable Drives":"索引网络和可移动驱动器上的内容","Index Network & Removable Drives":"索引网络和可移动驱动器",
 "Game Mode":"游戏模式","Auto HDR":"自动 HDR","Include Pinned Notes in Root Search":"在根搜索中包含置顶笔记",
 "Show Notes Toggle Button in Menu Bar":"在菜单栏显示笔记切换按钮","Move Checked Tasks to Bottom":"将已完成任务移到底部",
 "Show Link Previews":"显示链接预览","Prefer Existing Tabs":"优先使用现有标签页","Pass Selected Text as Argument":"将选中文本作为参数传递",
 "Create a new quicklink.":"创建新的快速链接。","Show Taskbar Window":"显示任务栏窗口","Disable Windows Taskbar":"禁用 Windows 任务栏",
 "Skip on Battery":"使用电池时跳过","Include All Media":"包含所有媒体","Allow Text Recognition for Cloud Files":"允许对云文件使用文本识别",
 "Enable Snippet Expansion":"启用片段展开","Expand within Words":"在单词内展开","Override System Snippets":"覆盖系统片段",
 "Use Selected Text as Source":"使用选中文本作为来源","Respect Stage Manager":"遵循台前调度","Auto Close Empty Desktops":"自动关闭空桌面",
 "When enabled, use the default space switching animation.":"启用后，使用默认的桌面切换动画。","Wrap Around Displays":"跨显示器环绕",
 "Keep Aspect Ratio":"保持宽高比","Bring Raycast to Your Team":"将 Raycast 带给你的团队","How would Raycast AI use this extension?":"Raycast AI 会如何使用此扩展？",
 "Delete AI Command":"删除 AI 命令","Copy Deeplink":"复制深链","Text Recognition":"文本识别",
 "Send to AI Chat":"发送到 AI 聊天","Send to Quick AI":"发送到 Quick AI","Quick AI":"Quick AI",
 "Minimize":"最小化","Maximize":"最大化","Zoom":"缩放","Center Window":"窗口居中",
 "5 minutes":"5 分钟","10 minutes":"10 分钟","1 minute":"1 分钟","3 minutes":"3 分钟","15 minutes":"15 分钟",
 "1 Hour":"1 小时","2 Hours":"2 小时","1 Day":"1 天","1 Week":"1 周","1 Month":"1 个月","3 Months":"3 个月","6 Months":"6 个月","1 Year":"1 年",
 "10 seconds":"10 秒","30 seconds":"30 秒","5 Minutes":"5 分钟","15 Minutes":"15 分钟","30 Minutes":"30 分钟","2 minutes":"2 分钟",
 "Paste to Active App":"粘贴到活动应用","Primary Action":"主要操作","Show in Finder":"在访达中显示",
 "Dismiss Notification":"关闭通知","Taskbar":"任务栏","Define Word":"定义单词","Speed":"速度","Medium":"中等",
 "Intelligence":"智能","Send Message":"发送消息","Send Focused Window to AI":"将聚焦窗口发送给 AI",
 "Quick Look":"快速查看","Center":"居中","Text":"文本","Image":"图片","Window":"窗口",
}

CORE_WORDS = {
 "Agents":"智能体","Contacts":"通讯录","Files":"文件","File Content":"文件内容","Hidden Files":"隐藏文件",
 "Pinned Notes":"置顶笔记","All Media":"所有媒体","Link Previews":"链接预览","Existing Tabs":"现有标签页",
 "Taskbar Window":"任务栏窗口","Windows Taskbar":"Windows 任务栏","Battery":"电池","Emoji Picker":"表情选择器",
 "Inline Emoji Picker":"内联表情选择器","Snippet Expansion":"片段展开","System Snippets":"系统片段",
 "Selected Text":"选中文本","Stage Manager":"台前调度","Empty Desktops":"空桌面","Displays":"显示器",
 "Aspect Ratio":"宽高比","Notes Toggle Button":"笔记切换按钮","Menu Bar":"菜单栏","Checked Tasks":"已完成任务",
 "Branches":"分支","Merged Branches":"已合并的分支","Merged Worktrees":"已合并的工作树","Chat Titles":"聊天标题",
 "Sleep":"睡眠","AI Runs":"AI 运行","Screen Area":"屏幕区域","full screen":"整个屏幕","Package Contents":"包内容",
 "Administrator":"管理员身份","Quicklinks":"快速链接","Themes":"主题","Color Conversion":"颜色转换","Flight Tracker":"航班追踪",
 "Weather":"天气","Travel Time":"行程时间","Stock Quotes":"股票行情","Node production environment":"Node 生产环境",
 "pop to root search":"弹出到根搜索","global guidance":"全局指引","custom keywords":"自定义关键词",
 "Cloud Files":"云文件","ignore files":"忽略文件","NTFS Scanner":"NTFS 扫描器","Removed Volumes":"已移除的卷",
 "Low Disk Space Block":"低磁盘空间阻止","Content":"内容","Network":"网络","Removable Drives":"可移动驱动器",
 "HDR":"HDR","Window":"窗口","window":"窗口","Selected Text as Argument":"选中文本作为参数",
 "space switching animation":"桌面切换动画","always visible":"始终可见","during development":"开发期间",
 "extension":"扩展","permissions":"权限","configuration":"配置","AI":"AI","the full screen":"整个屏幕",
}

def translate_core(s):
    s=s.strip()
    if s in CORE_WORDS: return CORE_WORDS[s]
    if s in PHRASE: return PHRASE[s]
    words=re.findall(r'[A-Za-z]+|\s+|[^A-Za-z\s]+',s)
    out=[]; changed=False
    for w in words:
        if w.isspace() or not re.match(r'[A-Za-z]',w):
            out.append(w); continue
        if w in CORE_WORDS: out.append(CORE_WORDS[w]); changed=True
        elif w.lower() in CORE_WORDS: out.append(CORE_WORDS[w.lower()]); changed=True
        else: out.append(w)
    return "".join(out) if changed else s

def translate(s):
    if s in PHRASE: return PHRASE[s]
    rules = [
        (r'^Include (.+) in Root Search$', lambda m: f"在根搜索中包含{translate_core(m.group(1))}"),
        (r'^Enable (.+)$', lambda m: f"启用{translate_core(m.group(1))}"),
        (r'^Disable (.+)$', lambda m: f"禁用{translate_core(m.group(1))}"),
        (r'^Show (.+)$', lambda m: f"显示{translate_core(m.group(1))}"),
        (r'^Hide (.+)$', lambda m: f"隐藏{translate_core(m.group(1))}"),
        (r'^Move (.+) to (.+)$', lambda m: f"将{translate_core(m.group(1))}移至{translate_core(m.group(2))}"),
        (r'^Send (.+) to AI$', lambda m: f"将{translate_core(m.group(1))}发送给 AI"),
        (r'^Add (.+)$', lambda m: f"添加{translate_core(m.group(1))}"),
        (r'^Remove (.+)$', lambda m: f"移除{translate_core(m.group(1))}"),
        (r'^Delete (.+)$', lambda m: f"删除{translate_core(m.group(1))}"),
        (r'^Open (.+)$', lambda m: f"打开{translate_core(m.group(1))}"),
        (r'^Close (.+)$', lambda m: f"关闭{translate_core(m.group(1))}"),
        (r'^Reset (.+)$', lambda m: f"重置{translate_core(m.group(1))}"),
        (r'^Copy (.+)$', lambda m: f"复制{translate_core(m.group(1))}"),
        (r'^Paste (.+)$', lambda m: f"粘贴{translate_core(m.group(1))}"),
        (r'^Create (.+)$', lambda m: f"创建{translate_core(m.group(1))}"),
        (r'^Edit (.+)$', lambda m: f"编辑{translate_core(m.group(1))}"),
        (r'^Automatically (.+)$', lambda m: f"自动{translate_core(m.group(1))}"),
        (r'^Auto (.+)$', lambda m: f"自动{translate_core(m.group(1))}"),
    ]
    for pat, fn in rules:
        mm = re.match(pat, s)
        if mm:
            try: return fn(mm)
            except: pass
    return None

result={}
for s in missing:
    t=translate(s)
    if t and t!=s:
        left=[w for w in re.findall(r'[A-Za-z]{2,}',t) if w not in {"AI","Raycast","Quick","Node","NTFS","HDR","Windows","CPU","JSON","SSL","API","Widgets","Pro","MCP","URL"}]
        if not left: result[s]=t

lines=["# -*- coding: utf-8 -*-","# 自动生成的高频缺漏地道中文映射（规则模板，已过滤英文残留）","AUTO = {"]
for k,v in sorted(result.items(), key=lambda x:-len(x[0])):
    lines.append('    "%s": "%s",' % (k.replace('"','\\"'), v.replace('"','\\"')))
lines.append("}")
open("build_auto.py","w",encoding="utf-8").write("\n".join(lines))
print("原始高频缺漏:",len(missing),"-> 可自动翻译:",len(result))
for k in list(result)[:15]: print(f"  {k} -> {result[k]}")
