#!/usr/bin/env python3
# 生成纯中文映射表（幂等：可重复运行不产生双重转义）
# 源：dist/zh-CN.mapping.js（当前已生成的映射）+ build_extra.EXTRA（增量条目）
import re
import json

src = open("dist/zh-CN.mapping.js", encoding="utf-8").read()
m = re.search(r'window\.__RAYCAST_ZH_MAP__\s*=\s*\{', src)
body = src[m.end():]
body = body[:body.rfind('};')]

def parse_pair(line):
    # 用 JSON 解析器正确还原 \" \\ \uXXXX，避免反复读取时转义累积爆炸
    line = line.strip()
    mm = re.match(r'^("(?:[^"\\]|\\.)*")\s*:\s*("(?:[^"\\]|\\.)*")\s*,?$', line)
    if not mm:
        return None
    try:
        k = json.loads(mm.group(1))
        v = json.loads(mm.group(2))
    except Exception:
        return None
    # 过滤历史畸形 key（反斜杠累积）：界面文案 key 正常不应含反斜杠。
    # 含 \" 的（如 Show \"What's New\"）是历史转义残留，干净版本由词库文件提供。
    if '\\' in k:
        return None
    # 历史双重转义的中文值：再解一次 \u
    if '\\u' in v:
        try:
            v = v.encode('utf-8').decode('unicode_escape')
        except Exception:
            pass
    return k, v

entries = []
for line in body.split('\n'):
    p = parse_pair(line)
    if p:
        entries.append(p)

def to_plain(val):
    v = re.sub(r'（[^（）]*[A-Za-z][^（）]*）\s*$', '', val)
    v = re.sub(r'\s*\([^()]*[A-Za-z][^()]*\)\s*$', '', v)
    return v

merged = {}
for k, v in entries:
    merged[k] = to_plain(v)

from build_extra import EXTRA
# EXTRA 优先覆盖（用户最新修正）
for k, v in EXTRA.items():
    merged[k] = v

from build_core import CORE
# CORE 通用词库（修正误映射 + 补齐高频通用词）
for k, v in CORE.items():
    merged[k] = v

from build_sentences import SENTENCES
# SENTENCES 整句/长短语（解决命令名与描述句半英半中）
for k, v in SENTENCES.items():
    merged[k] = v

try:
    from build_settings_extra import SETTINGS_EXTRA
    # Settings 高频缺漏（语言名 + 设置项），最后覆盖确保生效
    for k, v in SETTINGS_EXTRA.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_auto import AUTO
    for k, v in AUTO.items():
        merged[k] = v
except ImportError:
    pass
try:
    from build_auto2 import AUTO2
    for k, v in AUTO2.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_ui_v4 import UI_V4
    # v4 轮：截图翻译腔整句地道映射
    for k, v in UI_V4.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_ui_v5 import UI_V5
    # v5 轮：20:57-20:59 截图缺漏词与地道整句
    for k, v in UI_V5.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_advanced import ADVANCED
    # 高级设置页全量地道译文，最后覆盖确保生效
    for k, v in ADVANCED.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_ext import EXT
    # 内置扩展设置页（AI/快捷指令/浏览器/计算器/日历/剪贴板/通讯录/开发者/听写/词典）
    for k, v in EXT.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_round13 import ROUND13
    # 第 12 轮：窗口管理/打字练习/翻译器/系统操作/片段/脚本命令/截图/
    # Raycast 设置/笔记/团队/专注等扩展页，最后覆盖确保生效
    for k, v in ROUND13.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_round14 import ROUND14
    # 第 13 轮：截图/Widgets/快速链接/导航/MCP/文件搜索/表情/剪贴板/日历/
    # AI/听写/键盘/启动器/通用等设置页
    for k, v in ROUND14.items():
        merged[k] = v
except ImportError:
    pass

try:
    from build_round15 import ROUND15
    # 第 14 轮：自主审计全量 UI 残留（设置/扩展设置/命令/操作/下拉选项/主题/内置扩展）
    for k, v in ROUND15.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r16 import R16
    # 第 15 轮：命令注册表 / 主题工作室 / 语言列表 / 颜色与尺寸
    for k, v in R16.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r17 import R17
    # 第 16 轮：非锚点整句（toast / 校验 / 数组映射 / 审查 / 云同步 / 沙盒等）
    for k, v in R17.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r18 import R18
    # 第 17 轮：小组件 / Apple 快捷指令 / 账户页 / 后端内置命令与操作
    for k, v in R18.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r19 import R19
    # 第 18 轮：省略号类 UI 文案（源码中为 \u2026 转义形式）
    for k, v in R19.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r20 import R20
    # 第 19 轮：商店分类下拉 / 命令动作面板 / 返回 / 日期 / 系统设置面板名
    for k, v in R20.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r21 import R21
    # 第 20 轮：商店扩展操作面板详情/安装/开发者 + Close 按钮
    for k, v in R21.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r22 import R22
    # 第 21 轮（最终检查）：技术名保留原文 + Playground 演示 label
    for k, v in R22.items():
        merged[k] = v
except ImportError:
    pass

try:
    from r23 import SRC23
    # 第 23 轮：账户/订阅设置页静态文案
    for k, v in SRC23.items():
        merged[k] = v
except ImportError:
    pass

# 统一术语：Widget / Widgets -> 小组件
def _fix_widget(v):
    v = re.sub(r'\bWidgets\b', '小组件', v)
    v = re.sub(r'\bWidget\b', '小组件', v)
    return v

for _k in list(merged.keys()):
    merged[_k] = _fix_widget(merged[_k])

# 排序：长串优先
items = sorted(merged.items(), key=lambda x: (-len(x[0]), x[0]))

lines = []
lines.append("// ============================================================")
lines.append("// Raycast 简体中文汉化映射表（通用注入式·纯中文版）")
lines.append("// 格式：'英文原文' -> '中文'")
lines.append("// 覆盖：主界面、设置、商店、搜索、扩展操作、菜单栏等通用界面文案")
lines.append("// ============================================================")
lines.append("")
lines.append("window.__RAYCAST_ZH_MAP__ = {")
for k, v in items:
    # ensure_ascii=False：中文保持可读，不转 \u
    lines.append('  "%s": "%s",' % (json.dumps(k, ensure_ascii=False)[1:-1], json.dumps(v, ensure_ascii=False)[1:-1]))
lines.append("};")
lines.append("")

open("dist/zh-CN.mapping.js", "w", encoding="utf-8").write("\n".join(lines))
print("✅ 已生成纯中文映射表，总条目:", len(merged))
