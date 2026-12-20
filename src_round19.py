# -*- coding: utf-8 -*-
# 第 18 轮源码级补丁：省略号类 UI 文案（源码中以 \u2026 转义出现）
from r19 import R19


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND19 = {_js_src_key(k): v for k, v in R19.items()}

LITERAL_ROUND19 = {}
for _k, _v in R19.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24:
        LITERAL_ROUND19[_kk] = _v
