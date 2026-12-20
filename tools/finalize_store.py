# -*- coding: utf-8 -*-
import json, re, subprocess, os, sys

prot = json.load(open('/tmp/store_prot.json'))
out = json.load(open('/tmp/store_out.json'))

def restore(text, tokens):
    def rep(m):
        i = int(m.group(1))
        return tokens[i] if i < len(tokens) else ''
    return re.sub(r'\[{1,2}\s*(\d+)\s*\]{1,2}', rep, text)

restored = [restore(t, p['tokens']) for p, t in zip(prot, out)]
# 繁转简
json.dump(restored, open('/tmp/store_restored.json', 'w'), ensure_ascii=False)
subprocess.run(['/tmp/trad2simp', '/tmp/store_restored.json', '/tmp/store_simp.json'], check=True, stdout=subprocess.DEVNULL)
simp = json.load(open('/tmp/store_simp.json'))

# 台湾用语 / 机翻毛病统一修正
REPL = [
    ("人工智能", "AI"), ("人工智慧", "AI"),
    ("您的", "你的"), ("您", "你"),
    ("帐户", "账户"), ("帐号", "账号"), ("帐单", "账单"),
    ("选项卡", "标签页"), ("分页", "标签页"),
    ("剪贴簿", "剪贴板"), ("搜寻", "搜索"), ("设定", "设置"), ("荧幕", "屏幕"),
    ("网路", "网络"), ("档案", "文件"), ("资料夹", "文件夹"), ("程式", "程序"),
    ("连结", "链接"), ("载入", "加载"), ("登入", "登录"), ("登出", "退出登录"),
    ("侦测", "检测"), ("支援", "支持"), ("汇入", "导入"), ("汇出", "导出"),
    ("批次", "批量"), ("最佳化", "优化"), ("预设", "默认"), ("滑鼠", "鼠标"),
    ("记忆体", "内存"), ("晶片", "芯片"), ("讯息", "消息"), ("资讯", "信息"),
    ("网域", "域名"), ("伺服器", "服务器"), ("丛集", "集群"),
    ("储存", "存储"), ("储存库", "仓库"), ("代码库", "仓库"), ("存储库", "仓库"),
    ("一次性代码", "一次性验证码"), ("一次性口令", "一次性验证码"),
    ("拉取请求", "拉取请求"), ("合并请求", "合并请求"),
    ("提交", "提交"), ("问题单", "Issue"),
    ("插件", "扩展"), ("扩充功能", "扩展"), ("扩充", "扩展"),
    ("人工智能工具", "AI 工具"), ("AI工具", "AI 工具"),
    ("天然气费用", "Gas 费用"), ("最高涨跌者和跌者", "涨幅榜和跌幅榜"),
    ("正常化", "归一化"), ("修剪静音", "裁剪静音"),
    ("无头CMS", "无头 CMS"), ("API键", "API 密钥"), ("API 键", "API 密钥"),
    ("按姓名或类别", "按名称或类别"),
    ("小Arc", "Little Arc"),
    ("将注释捕获到", "将笔记保存到"), ("快速将注释", "快速将笔记"),
    ("询问图像", "询问图片相关问题"),
    ("附加到你的每日笔记中", "追加到每日笔记"),
    ("像咖啡因", "类似 Caffeine"),
    ("操作工作流程", "Actions 工作流"),
    ("工作流程", "工作流"),
    ("浏览器选项卡", "浏览器标签页"),
    ("您的库", "你的资料库"), ("你的库", "你的资料库"),
    ("提示词", "提示词"),
    ("菜单栏中保持重点任务", "在菜单栏中置顶重点任务"),
    ("AI 提示", "AI 提示词"), ("自定义提示", "自定义提示词"),
    ("和 Windows 上", "和 Windows 上"),
    ("访问你的", "访问你的"),
    ("创建、搜索和更新 Linear 问题", "创建、搜索和更新 Linear 事项"),
    ("查看 Linear 通知", "查看 Linear 通知"),
    ("集成", "集成"),
]

def polish(v):
    for a, b in REPL:
        if a in v:
            v = v.replace(a, b)
    # 中英文之间补空格，提升可读性
    v = re.sub(r'([\u4e00-\u9fff])([A-Za-z0-9])', r'\1 \2', v)
    v = re.sub(r'([A-Za-z0-9])([\u4e00-\u9fff])', r'\1 \2', v)
    v = re.sub(r'\s{2,}', ' ', v)
    v = re.sub(r'\s+([，。；：、！？）])', r'\1', v)
    v = re.sub(r'([（])\s+', r'\1', v)
    return v.strip()

# 热门扩展手工润色（按下载量前 12）
TOP = {
 "Translate text with Google Translate and auto-detect the language, translate selected text and copy or paste it, or translate into several languages.":
   "使用 Google 翻译来翻译文本，自动检测语言，翻译所选文本并复制或粘贴，还支持翻译成多种语言。",
 "Control Spotify playback and volume, search songs, albums and podcasts, browse your library, find lyrics and see what's playing in the menu bar.":
   "控制 Spotify 播放和音量，搜索歌曲、专辑和播客，浏览你的资料库，查找歌词，并在菜单栏中查看正在播放的内容。",
 "Open recent projects in VS Code, Cursor, Windsurf, VSCodium and other compatible editors, run Command Palette commands, and manage extensions.":
   "在 VS Code、Cursor、Windsurf、VSCodium 等兼容编辑器中打开最近的项目，运行命令面板命令并管理扩展。",
 "Create, search and update Linear issues, browse projects, cycles, documents and custom views, and see Linear notifications in the menu bar.":
   "创建、搜索和更新 Linear 事项，浏览项目、周期、文档和自定义视图，并在菜单栏中查看 Linear 通知。",
 "Search Slack channels and messages, open chats, send messages, see unread messages, snooze notifications and set your Slack status.":
   "搜索 Slack 频道和消息，打开聊天、发送消息、查看未读消息、暂时屏蔽通知，并设置你的 Slack 状态。",
 "Search, install, upgrade and uninstall Homebrew formulae and casks on your Mac, manage services and taps, run brew doctor and check for vulnerabilities.":
   "在 Mac 上搜索、安装、升级和卸载 Homebrew 软件包与 Cask，管理服务和软件源，运行 brew doctor 并检查漏洞。",
 "Search, create and update Notion pages and databases, add text to pages, and quickly capture notes to Notion.":
   "使用 Raycast AI 工具搜索、创建和更新 Notion 页面和数据库，向页面添加文本，并快速将笔记保存到 Notion。",
 "Search your 1Password vaults, copy passwords, usernames and one-time codes, open logins in your browser, and generate secure passwords.":
   "搜索你的 1Password 保险库，复制密码、用户名和一次性验证码，在浏览器中打开登录信息，并生成安全密码。",
 "Ask ChatGPT and OpenAI models questions, chat in conversations, ask about images, summarize websites and YouTube videos, and run custom AI Commands.":
   "向 ChatGPT 和 OpenAI 模型提问，在对话中聊天，询问图片相关问题，总结网站和 YouTube 视频，并运行自定义 AI 命令。",
 "Search Arc browser tabs, spaces, history and downloads, switch to any open tab, and open new windows, Little Arc and private windows.":
   "搜索 Arc 浏览器标签页、空间、历史记录和下载内容，切换到任意打开的标签页，并打开新窗口、Little Arc 和隐身窗口。",
 "Search GitHub repositories, create and merge pull requests, manage issues and Actions workflows, and track your GitHub notifications.":
   "搜索 GitHub 仓库，创建和合并拉取请求，管理 Issue 和 Actions 工作流，并跟踪你的 GitHub 通知。",
 "Search, open, create and edit Obsidian notes from the menu bar, append to your daily notes, add tasks, open vaults, and pin notes.":
   "在菜单栏中搜索、打开、创建和编辑 Obsidian 笔记，追加到每日笔记，添加任务，打开仓库并固定笔记。",
}

items = json.load(open('store_all.json'))
desc_by_title = {}
for e in items:
    desc_by_title.setdefault(e.get('title'), (e.get('description') or '').strip())

mapping = {}
changed = 0
for p, s in zip(prot, simp):
    src = p['src'].strip()
    zh = polish(s)
    if p['src'] in TOP:
        zh = TOP[p['src']]
    if not zh or zh == src:
        continue
    mapping[src] = zh
# 加入手工润色（即使原文带尾随空格）
for k, v in TOP.items():
    mapping[k.strip()] = v

with open('store_zh.py', 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n# 商店扩展描述中文映射（自动翻译 + 品牌术语保护 + 人工润色热门条目）\nSTORE_MAP = {\n')
    for k in sorted(mapping):
        f.write('    %s: %s,\n' % (json.dumps(k, ensure_ascii=False), json.dumps(mapping[k], ensure_ascii=False)))
    f.write('}\n')
print('STORE_MAP entries:', len(mapping), 'chars:', sum(len(k)+len(v) for k,v in mapping.items()))
print('sample:')
for k in list(TOP)[:4]:
    print(' ', mapping.get(k.strip(), '')[:100])
