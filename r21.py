# -*- coding: utf-8 -*-
# 第 20 轮：商店扩展操作面板（显示详情 / 安装扩展 / 复制扩展链接 / 查看开发者）
# 以及命令设置右下角 Close 按钮。
R21 = {
    # 软件/扩展名保留原文（覆盖历史误译“线性”和本地扩展标题“表情搜索”）
    "Linear": "Linear",
    "Emoji Search": "Emoji Search",
    "Close": "关闭",
    "Show Details": "显示详情",
    "Install Extension": "安装扩展",
    "Install Extension Anyway": "仍然安装扩展",
    "Copy Extension URL": "复制扩展链接",
    "View Developer": "查看开发者",
}

# 全部进入源码级字段/整段替换（Linear 仅作文本保护，不进源码替换）
SRC21 = {k: v for k, v in R21.items() if k not in ("Linear", "Emoji Search")}

# 三元表达式 / 动态拼接中字段正则覆盖不到的 Close 写法
RAW_FRONTEND_21 = {
    'title:n?`Install Extension Anyway`:`Install Extension`':
    'title:n?`仍然安装扩展`:`安装扩展`',
    'label:x===``?`Close`:`Clear`': 'label:x===``?`关闭`:`清除`',
    '?`Close`:`Getting Ready\\u2026`': '?`关闭`:`正在准备\\u2026`',
    'title:t?`Close `+t:`Close`': 'title:t?`关闭 `+t:`关闭`',
}
