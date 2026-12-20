# -*- coding: utf-8 -*-
# 第 16 轮源码级补丁：非锚点整句（含 toast / 校验 / 数组映射）
from r17 import R17


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND17 = {_js_src_key(k): v for k, v in R17.items()}

LITERAL_ROUND17 = {}
for _k, _v in R17.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24:
        LITERAL_ROUND17[_kk] = _v
