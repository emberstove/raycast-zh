# -*- coding: utf-8 -*-
# 第 14 轮源码级补丁：key 转成 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX 大写十六进制）。
from build_round15 import ROUND15, LITERAL_ROUND15_KEYS, RAW_LITERALS


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND15 = {_js_src_key(k): v for k, v in ROUND15.items()}

LITERAL_ROUND15 = {}
for _k in LITERAL_ROUND15_KEYS:
    if _k in ROUND15:
        LITERAL_ROUND15[_js_src_key(_k)] = ROUND15[_k]
for _k, _v in ROUND15.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24 and _kk not in LITERAL_ROUND15:
        LITERAL_ROUND15[_kk] = _v
LITERAL_ROUND15.update(RAW_LITERALS)
