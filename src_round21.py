# -*- coding: utf-8 -*-
# 第 20 轮源码级补丁：商店扩展操作面板 + Close 按钮
from r21 import SRC21


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND21 = {_js_src_key(k): v for k, v in SRC21.items()}
LITERAL_ROUND21 = {}
