# -*- coding: utf-8 -*-
# 第 17 轮源码级补丁：小组件 / Apple 快捷指令 / 账户页 / 后端内置命令与操作
from r18 import R18


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND18 = {_js_src_key(k): v for k, v in R18.items()}

LITERAL_ROUND18 = {}
for _k, _v in R18.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24:
        LITERAL_ROUND18[_kk] = _v

# 仅用于后端 index.mjs 的精确整段替换（天气条件：不能全局把 Clear 译成「晴」，否则会影响「清除」按钮）
WEATHER_OLD = (
    'function e$a(e){if(!e)return`Cloudy`;let t=e.replace(/_(day|night|polartwilight)$/,``);'
    'return t.includes(`clearsky`)?`Clear`:t.includes(`fair`)?`Mostly Clear`:'
    't.includes(`partlycloudy`)?`Partly Cloudy`:t===`cloudy`?`Overcast`:'
    't.includes(`fog`)?`Fog`:t.includes(`thunder`)?`Thunderstorm`:'
    't.includes(`sleet`)?`Sleet`:t.includes(`snow`)?`Snow`:t.includes(`rain`)?`Rain`:`Cloudy`}'
)
WEATHER_NEW = (
    'function e$a(e){if(!e)return`多云`;let t=e.replace(/_(day|night|polartwilight)$/,``);'
    'return t.includes(`clearsky`)?`晴`:t.includes(`fair`)?`大致晴朗`:'
    't.includes(`partlycloudy`)?`局部多云`:t===`cloudy`?`阴`:'
    't.includes(`fog`)?`雾`:t.includes(`thunder`)?`雷暴`:'
    't.includes(`sleet`)?`雨夹雪`:t.includes(`snow`)?`雪`:t.includes(`rain`)?`雨`:`多云`}'
)
RAW_BACKEND = {WEATHER_OLD: WEATHER_NEW}
# 小组件文案在后端多以「函数参数 / 三元表达式」中的裸反引号字面量出现，
# 字段锚点和引号配对都覆盖不到（模板字符串嵌套会错位），这里做精确整段替换。
RAW_BACKEND.update({
    '`No flight added`': '`尚未添加航班`',
    '`Add a Flight`': '`添加航班`',
    '`Flight Settings`': '`航班设置`',
    '`Check flight settings`': '`检查航班设置`',
    '`Flight not found`': '`未找到航班`',
    '`Check the flight number`': '`检查航班号`',
    '`Checking usage\\u2026`': '`正在检查用量…`',
    '`No limits selected`': '`未选择限额`',
    '`No providers added`': '`尚未添加提供商`',
    '`Select a provider`': '`选择提供商`',
    '`No usage to show`': '`暂无可显示的使用情况`',
    '`Widget failed to load.`': '`小组件加载失败。`',
    '`Ready to focus?`': '`准备好专注了吗？`',
    '`Start a focus session`': '`开始专注会话`',
    '`Start Focus Session`': '`开始专注会话`',
    '`Focus Session`': '`专注会话`',
    '`Pause Session For…`': '`暂停会话…`',
    '`Pause Session`': '`暂停会话`',
    '`Pause Focus Session`': '`暂停专注会话`',
    '`Open AI Chat to get started`': '`打开 AI 聊天开始使用`',
    'title:i?`Pause`:`Play`': 'title:i?`暂停`:`播放`',
})
