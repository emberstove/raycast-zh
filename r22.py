# -*- coding: utf-8 -*-
# 第 21 轮（最终检查）：
#  A) 技术名/品牌名保留原文——注入层整段命中的独立文本节点不应被翻译。
#     这些词只在注入映射表里（不进源码补丁词表），整句映射（如 Wi-Fi 设置、
#     Siri 与聚焦）保持原样，不受影响。
#  B) AI Chat Playground 内置演示 label（界面可见，之前审计残留的 26 条）。
R22 = {
    # --- A) 技术名/品牌名保留原文 ---
    "Wi-Fi": "Wi-Fi",
    "Pro": "Pro",
    "Apple Shortcuts": "Apple Shortcuts",
    "Spotlight": "Spotlight",

    # --- B) Playground 演示 label（该翻未翻） ---
    "Animated reasoning": "动态推理",
    "Animated tool group": "动态工具组",
    "Check timer handling": "检查计时器处理",
    "Commentary + Deterministic Category": "评论 + 确定性分类",
    "Fetch deployment logs": "获取部署日志",
    "Immediate disclosure": "立即展示",
    "Long Labels Truncate": "长标签截断",
    "Long commentary remains readable prose": "长评论保持可读段落",
    "Long legacy list (no narration)": "长旧列表（无旁白）",
    "Model-authored commentary stays separate": "模型撰写的评论单独显示",
    "Multiple Items": "多项",
    "Progress + Multi-Call Unit": "进度 + 多次调用单元",
    "Progress + Single Call": "进度 + 单次调用",
    "Read blockers.md": "读取 blockers.md",
    "Read roadmap.md": "读取 roadmap.md",
    "Read test file": "读取测试文件",
    "Reading roadmap.md": "正在读取 roadmap.md",
    "Shimmering": "微光效果",
    "Single Item": "单项",
    "Streaming Progress": "流式进度",
    "The sentence keeps its place when activity arrives": "活动出现时句子保持原位",
    "The test uses real timers. An injected clock makes it deterministic.": "测试使用真实计时器，注入的时钟使其具有确定性。",
    "Thought: check the tests": "思考：检查测试",
    "Truncated (idle vs. shimmering)": "截断（静止与微光对比）",
    "s header: hand the open findings to the chat": "s 标题：将未决发现交给聊天",
    "Deterministic fallback (no usable commentary) — every tool shares the \"web-research\" category":
        "确定性回退（无可用评论）——所有工具共用“web-research”分类",
}

# 仅注入映射表；Playground label 走源码补丁也可，但为最小化风险只进注入层
SRC22 = {}
