# -*- coding: utf-8 -*-
import json, re, os

items = json.load(open('store_all.json'))
descs = []
for e in items:
    d = (e.get('description') or '').strip()
    if d and d not in descs:
        descs.append(d)

# 品牌 / 产品 / 技术名保护（避免被意译成普通词）
BRANDS = [
 "Raycast","Raycast Pro","Raycast AI","Raycast Store","Quick AI","AI Chat","Raycast Notes","Raycast Focus",
 "Linear","Arc","Slack","Notion","Spotify","Google Translate","Google","Google Meet","Google Calendar","Google Drive","Google Cloud",
 "Visual Studio Code","VS Code","VSCodium","Cursor","Windsurf","JetBrains","IntelliJ","PyCharm","WebStorm","Sublime Text","Neovim","Vim","Emacs","Zed","Nova",
 "ChatGPT","OpenAI","Claude","Anthropic","Claude Code","Gemini","Perplexity","Mistral","Ollama","Groq","OpenRouter","DeepSeek","Hugging Face","GitHub Copilot","Copilot",
 "GitHub","GitLab","Bitbucket","Gitea","Jira","Confluence","Trello","Asana","ClickUp","Monday","Basecamp","Airtable","Notion","Coda","Height","Todoist","Things","TickTick","Fantastical","Obsidian","Logseq","Evernote","Bear","Craft","Apple Notes","Apple","iCloud","Siri","Shortcuts","Homebrew","Brew",
 "1Password","Bitwarden","LastPass","Dashlane","KeePass","Proton","ProtonMail","Thunderbird","Spark","Outlook","Gmail","Microsoft Teams","Microsoft","Teams","Zoom","Discord","Telegram","WhatsApp","Skype","Webex","FaceTime","Signal","Mattermost",
 "Spotify","Apple Music","YouTube Music","SoundCloud","YouTube","Vimeo","Loom","VLC","IINA","QuickTime","ffmpeg","ImageMagick","Pixelmator","Photoshop","Figma","Sketch","Canva","Excalidraw","Miro",
 "Stripe","PayPal","Shopify","WooCommerce","Magento","Salesforce","HubSpot","Zendesk","Intercom","Freshdesk","Sentry","Datadog","New Relic","Grafana","Prometheus","PagerDuty","Statuspage",
 "Docker","Kubernetes","npm","Yarn","pnpm","Node.js","Node","Python","Ruby","Rust","Java","Swift","Xcode","Supabase","Firebase","Vercel","Netlify","Cloudflare","AWS","Amazon","Azure","DigitalOcean","Hetzner","Railway","Render","Fly.io","Tailscale","ngrok","Postman","Insomnia","Hoppscotch",
 "MCP","Model Context Protocol","API","CLI","JSON","YAML","CSV","Markdown","HTML","CSS","JavaScript","TypeScript","LaTeX","OAuth","SSO","SAML","Okta","2FA","TOTP","OTP","SFTP","SSH","FTP","REST","GraphQL","SQL","macOS","Mac","Windows","iOS","iPadOS","Android","Linux","Safari","Chrome","Firefox","Edge","Brave","DuckDuckGo","Bing","Kagi","Wikipedia","Reddit","Bluesky","Mastodon","Twitter","Instagram","Facebook","TikTok","LinkedIn","Hacker News","Product Hunt","CleanShot X","CleanShot","Moom","Magnet","BetterTouchTool","Ray.so","OpenAI","Cohere","xAI","Warp","Terminal","iTerm","tmux","Mermaid","PlantUML","Shazam","Philips Hue","Hue","Sonos","HomeKit","Home Assistant","IFTTT","Zapier","Make","n8n","WooCommerce","Klaviyo","Mailchimp","ConvertKit","Substack","Ghost","Hashnode","Dev.to","Medium","X","Bluesky","Threads","Mastodon","Discord","Telegram","WhatsApp","Slack","Feishu","Lark","DingTalk","WeChat","Alipay","Weibo","Xiaohongshu","Bilibili","Youdao","Baidu","DeepL","Linguee","Anki","Quizlet","Khan Academy","Coursera","Udemy","Notion","Readwise","Instapaper","Pocket","Raindrop","Matter","Omnivore","Feedly","Inoreader","NetNewsWire","Reeder","Unread"
]
# 长词优先，避免 Span 匹配到 Linear 子串等
BRANDS = sorted(set(BRANDS), key=len, reverse=True)

# 专业短语保护 -> 直接给定中文（保证术语地道）
PHRASES = [
 (r"Homebrew formulae and casks", "Homebrew 软件包与 Cask"),
 (r"formulae and casks", "软件包与 Cask"),
 (r"services and taps", "服务与软件源"),
 (r"Command Palette commands", "命令面板命令"),
 (r"Command Palette", "命令面板"),
 (r"snooze notifications", "稍后提醒通知"),
 (r"pull requests", "拉取请求"),
 (r"pull request", "拉取请求"),
 (r"merge requests", "合并请求"),
 (r"time tracking", "工时记录"),
 (r"time tracker", "工时记录"),
 (r"stand-up meetings", "站会"),
 (r"stand-up", "站会"),
 (r"command-line interface", "命令行界面"),
 (r"menu bar", "菜单栏"),
 (r"keyboard shortcuts?", "键盘快捷键"),
 (r"hotkeys?", "快捷键"),
 (r"quicklinks?", "快速链接"),
 (r"README", "README"),
]

def protect(text):
    tokens = []
    def add(zh, src):
        i = len(tokens)
        tokens.append(zh)
        return f"[[{i}]]"
    # phrases first (case-insensitive)
    for pat, zh in PHRASES:
        text = re.sub(pat, lambda m: add(zh, m.group(0)), text, flags=re.I)
    # brands (word-ish boundaries to avoid matching inside words for short names)
    for b in BRANDS:
        if len(b) <= 2 and b not in ("AI",):
            continue
        pat = r'(?<![A-Za-z0-9])' + re.escape(b) + r'(?![A-Za-z0-9])'
        text = re.sub(pat, lambda m, b=b: add(b, m.group(0)), text)
    return text, tokens

def restore(text, tokens):
    def rep(m):
        i = int(m.group(1))
        return tokens[i] if i < len(tokens) else m.group(0)
    return re.sub(r'\[\[(\d+)\]\]', rep, text)

if __name__ == '__main__':
    prot = []
    for d in descs:
        p, toks = protect(d)
        prot.append({'src': d, 'prot': p, 'tokens': toks})
    json.dump([x['prot'] for x in prot], open('/tmp/store_in.json', 'w'), ensure_ascii=False)
    json.dump(prot, open('/tmp/store_prot.json', 'w'), ensure_ascii=False)
    print('unique descs', len(descs), 'avg tokens', sum(len(x['tokens']) for x in prot)/len(prot))
