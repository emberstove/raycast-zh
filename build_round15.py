# -*- coding: utf-8 -*-
# 第 14 轮（自主审计）：全量 UI 位置残留补齐。
# 数据源：audit_ui.py 自动扫描原始 JS 中 title/text/children/label/placeholder/subtitle/
# description/name/message/tooltip 等 UI 字段，与现有词库比对出的残留英文。
# key 用真实字符书写，src_round15.py 会转成 JS 源码里的 \uXXXX 形态。
from r15_a import R15_A
from r15_b import R15_B
from r15_c import R15_C
from r15_d import R15_D

ROUND15 = {}
ROUND15.update(R15_A)
ROUND15.update(R15_B)
ROUND15.update(R15_C)
ROUND15.update(R15_D)

# 需要作为「裸字面量」全局精确替换的短 key（不在 UI 字段锚点内、且长度较短的）
LITERAL_ROUND15_KEYS = [
    "Stays open for 90 seconds after each dictation. ${H}",
    "Stays open while Raycast is running. ${H}",
    "The microphone opens when you start dictating.",
    "Allow Raycast to control Shortcuts Events to load richer metadata such as icons and folders.",
    "It won't be excluded again. Re-index File Search to pick up its contents.",
    "Cloud Sync couldn't verify your account. Sign in again and",
    "Cloud Sync hit a problem with local data. Restart Raycast or",
    "Create a filter from a clipboard history entry to tag future copies from that application automatically.",
    "Enter expression: tomorrow at 10am",
    "Raycast v1 devices sync through legacy Cloud Sync and can't be shown individually.",
    "Stays open for 90 seconds after each dictation.",
    "If you’re new to Raycast, your ",
    "If you’re new to Raycast,",
    "Start your ",
    ". No credit card required.",
    "By default, the index excludes all files and folders excluded via .gitignore, .ignore, and Git’s global and local exclude configuration. Ignore files are processed hierarchically: they can reside at any level and patterns apply relative to the location of the ignore file.",
    "If you wish to apply specific rules for Raycast’s file search only, you can put a .rayignore",
    "file in that folder or maintain a single file higher up, for example in your user folder, e.g. ~/.rayignore.",
    "You can specify filenames or directories separated by comma to ignore them globally",
    "Cloud Sync is part of Pro. Sign in to continue. If you’re new to Raycast,",
    "Translator is part of Pro. Sign in to continue. If you’re new to Raycast, your",
]

# 原始 JS 片段级替换（带反引号，避免误伤包含同词的更长句子）
RAW_LITERALS = {
    "`Search\\u2026`": "`搜索…`",
    "`Detected`": "`已检测到`",
    "`Measuring\\u2026`": "`正在测量…`",
    "`Verifying\\u2026`": "`正在验证…`",
    "`Verify`": "`验证`",
    "`Fastest`": "`最快`",
}
