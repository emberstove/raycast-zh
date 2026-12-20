# -*- coding: utf-8 -*-
# 第 19 轮源码级补丁：商店分类标签、命令动作面板、返回按钮、日期
from r20 import SRC20, R20


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND20 = {_js_src_key(k): v for k, v in SRC20.items()}
LITERAL_ROUND20 = {}
