# -*- coding: utf-8 -*-
# 第 13 轮源码级补丁：key 转成 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX 大写十六进制）。
# 运行时转换，避免 .py 源文件里的 \u 被 Python 二次解释。
from build_round14 import ROUND14, LITERAL_ROUND14_KEYS


def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)
        else:
            out.append(ch)
    return ''.join(out)


SRC_ROUND14 = {_js_src_key(k): v for k, v in ROUND14.items()}

# 无字段锚点的裸字面量，整句全局精确替换：
# 1) 显式列出的短 key；2) 所有长度 >= 24 的 key（长句基本都独特，不会误伤代码）
LITERAL_ROUND14 = {}
for _k in LITERAL_ROUND14_KEYS:
    if _k in ROUND14:
        LITERAL_ROUND14[_js_src_key(_k)] = ROUND14[_k]
for _k, _v in ROUND14.items():
    _kk = _js_src_key(_k)
    if len(_k) >= 24 and _kk not in LITERAL_ROUND14:
        LITERAL_ROUND14[_kk] = _v
