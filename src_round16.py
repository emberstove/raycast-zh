# -*- coding: utf-8 -*-
# 第 15 轮源码级补丁：key 转成 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX 大写十六进制）。
from r16 import R16, LITERAL_ROUND16_KEYS


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND16 = {_js_src_key(k): v for k, v in R16.items()}

LITERAL_ROUND16 = {}
for _k in LITERAL_ROUND16_KEYS:
    if _k in R16:
        LITERAL_ROUND16[_js_src_key(_k)] = R16[_k]
for _k, _v in R16.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24 and _kk not in LITERAL_ROUND16:
        LITERAL_ROUND16[_kk] = _v
