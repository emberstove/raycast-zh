# -*- coding: utf-8 -*-
# 高级设置页源码级补丁：key 转为 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX 六字符）
# 注意：必须运行时用函数转换，不能把 \uXXXX 写进 .py 源文件（会被 Python 二次解释成真实字符）。
from build_advanced import ADVANCED

def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04x' % o)
        else:
            out.append(ch)
    return ''.join(out)

SRC_ADVANCED = {_js_src_key(k): v for k, v in ADVANCED.items()}
