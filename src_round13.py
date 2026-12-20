# -*- coding: utf-8 -*-
# 第 12 轮源码级补丁：key 转成 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX 大写十六进制）。
# 运行时转换，避免 .py 源文件里的 \u 被 Python 二次解释。
from build_round13 import ROUND13, LITERAL_ROUND13_KEYS


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND13 = {_js_src_key(k): v for k, v in ROUND13.items()}

# 无字段锚点的裸字面量，整句全局精确替换
LITERAL_ROUND13 = {}
for _k in LITERAL_ROUND13_KEYS:
    if _k in ROUND13:
        LITERAL_ROUND13[_js_src_key(_k)] = ROUND13[_k]
