# -*- coding: utf-8 -*-
# 第 14 轮（自主审计 D）：JSX 拆分句段（源码级逐段翻译后自然拼成整句）、文件搜索说明长句
R15_D = {
    # ---------- 登录 / 试用提示（JSX 由多段文本 + <br> 拼成，必须每段都译） ----------
    "If you’re new to Raycast, your ": "若你是 Raycast 新用户，你的 ",
    "If you’re new to Raycast,": "若你是 Raycast 新用户，",
    "Cloud Sync is part of Pro. Sign in to continue. If you’re new to Raycast,": "云同步是专业版功能。登录即可继续。若你是 Raycast 新用户，",
    "Translator is part of Pro. Sign in to continue. If you’re new to Raycast, your": "翻译器是专业版功能。登录即可继续。若你是 Raycast 新用户，你的",
    "AI is part of Pro. Sign in to continue. ": "AI 是专业版功能。登录即可继续。",
    "Dictation is part of Pro. Sign in to continue. ": "听写是专业版功能。登录即可继续。",
    "7-day free Pro trial": "7 天免费专业版试用",
    " starts automatically, no credit card required.": "将自动开始，无需信用卡。",
    "Start your ": "开始你的 ",
    ". No credit card required.": "，无需信用卡。",

    # ---------- 文件搜索忽略规则（descriptionLines 多段长句） ----------
    "By default, the index excludes all files and folders excluded via .gitignore, .ignore, and Git’s global and local exclude configuration. Ignore files are processed hierarchically: they can reside at any level and patterns apply relative to the location of the ignore file.":
        "默认情况下，索引会排除所有被 .gitignore、.ignore 以及 Git 全局和本地排除配置排除的文件和文件夹。忽略文件按层级处理：可以位于任意层级，其中的模式相对于该忽略文件所在位置生效。",
    "If you wish to apply specific rules for Raycast’s file search only, you can put a .rayignore":
        "如果只想为 Raycast 的文件搜索应用特定规则，可以在该文件夹中放置一个 .rayignore ",
    "file in that folder or maintain a single file higher up, for example in your user folder, e.g. ~/.rayignore.":
        "文件，或在上层目录维护单个文件，例如放在用户文件夹中：~/.rayignore。",
    "You can specify filenames or directories separated by comma to ignore them globally":
        "可以指定以逗号分隔的文件名或目录，使其在全局范围内被忽略",
}
