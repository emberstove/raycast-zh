# -*- coding: utf-8 -*-
# 扩展设置页源码级补丁：key 转成 JS 源码形态（非 ASCII 字符 -> 字面 \uXXXX）。
# 注意：运行时转换，避免 .py 源文件里的 \u 被 Python 二次解释。
from build_ext import EXT

def _js_src_key(s):
    out = []
    for ch in s:
        o = ord(ch)
        if o > 127:
            out.append('\\u%04X' % o)   # 源码里是大写十六进制（如 \u201C）
        else:
            out.append(ch)
    return ''.join(out)

SRC_EXT = {_js_src_key(k): v for k, v in EXT.items()}

# 无字段锚点的裸字面量（children 文本 / 模板字符串 / toast），用整句全局精确替换。
# 只收长句和带标点的独特句子，短词交给 DOM 层整段匹配，避免误伤代码逻辑。
LITERAL_EXT = {}
for _k, _v in SRC_EXT.items():
    if len(_k) >= 24 or _k == 'Last updated: Never' or _k == 'Migrate From\\u2026':
        LITERAL_EXT[_k] = _v
