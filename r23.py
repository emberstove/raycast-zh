# -*- coding: utf-8 -*-
# 第 23 轮源码级补丁：账户 / 订阅设置页 + 设置页动态下拉选项
# 两类：
#   SRC23 —— 静态 UI 字面量，进源码词表 + 注入映射表
#   RAW_FRONTEND_23 —— 含 ${} 的动态模板，只能靠精确整段替换（注入引擎整段匹配够不到）
# 术语：credits -> 额度；Pro / Raycast AI / Claude / ChatGPT / API 等品牌技术名保留原文。

SRC23 = {
    # --- Pro 订阅权益描述 ---
    "Access to Raycast AI, Bring Your Own Key, Dictation, unlimited Clipboard History, Translator, Themes, and more.":
        "可使用 Raycast AI、自带密钥、听写、无限剪贴板历史、翻译器、主题等功能。",
    "Everything in Raycast Pro, with access to top-tier models and more AI credits every month.":
        "包含 Raycast Pro 全部功能，可使用顶级模型，每月获得更多 AI 额度。",
    "Everything in Raycast Pro, with access to top-tier models.":
        "包含 Raycast Pro 全部功能，可使用顶级模型。",
    # --- 升级选项里的条目 ---
    "Bring Your Own Key for your existing AI subscriptions":
        "为现有 AI 订阅自带密钥",
    "Access to all AI models": "可使用所有 AI 模型",
    "Fast and powerful AI models": "快速且强大的 AI 模型",
    "Cloud Sync across Mac, Windows, and iOS": "在 Mac、Windows 和 iOS 间云同步",
    "Unlimited Clipboard History, Translator, Themes, and more":
        "无限剪贴板历史、翻译器、主题等功能",
    "Upgrade Options": "升级选项",
    # --- AI 订阅区块 ---
    "Connect AI subscriptions to Raycast": "将 AI 订阅连接到 Raycast",
}

# 含 ${} 的模板：键为源码里的精确片段（含反引号），值为替换后的中文模板。
# 保留所有 ${...} 变量占位符原样，仅翻译静态文字。
RAW_FRONTEND_23 = {
    # 额度用量："${z(re(A,j))} out of ${z(j)} credits used"
    'title:j>0||!_?`${z(re(A,j))} out of ${z(j)} credits used`:`你的额度正在到账`':
        'title:j>0||!_?`已用 ${z(re(A,j))} / 共 ${z(j)} 额度`:`你的额度正在到账`',
    # 额度到期 / 续订
    '`Trial credits expire on ${M}`:`Credits renew on ${M}`':
        '`试用额度将于 ${M} 到期`:`额度将于 ${M} 续订`',
    # 团队方案管理
    'C?`Manage the ${O.name} team plan or purchase a top-up package.`:`Manage the ${O.name} team plan.`':
        'C?`管理 ${O.name} 团队方案或购买额度包`:`管理 ${O.name} 团队方案`',
    'C?`Your plan is managed by ${O.name}. Purchase a top-up package if you need more credits.`:`Your plan is managed by ${O.name}.`':
        'C?`你的方案由 ${O.name} 管理。如需更多额度，请购买额度包。`:`你的方案由 ${O.name} 管理。`',
    # 升级选项里的月度用量
    '{label:`${R(c)} of AI usage every month`}':
        '{label:`每月 ${R(c)} 的 AI 用量`}',
    # 企业/团队方案包含说明
    '`Included in the ${l.name} enterprise plan.`:c===null?`Included in the ${l.name} team plan.`:`Included in the ${l.name} team plan, with ${R(c)} every month.`':
        '`已包含在 ${l.name} 企业方案中。`:c===null?`已包含在 ${l.name} 团队方案中。`:`已包含在 ${l.name} 团队方案中，每月 ${R(c)}。`',
    # AI 订阅描述："Connect your ${dt} subscriptions, add API keys, custom providers, and local models."
    'description:`Connect your ${dt} subscriptions, add API keys, custom providers, and local models.`':
        'description:`连接你的 ${dt} 订阅，添加 API 密钥、自定义提供商和本地模型。`',
    # "弹出到根搜索"超时下拉：[5,15,30,60,90,120,180].map 生成的 "After N seconds"
    # 按钮上显示的 "After 90 seconds" 已被词库译成"90 秒后"，但下拉选项靠此模板动态渲染，需改模板
    '.map(e=>({value:e,title:`After ${e} seconds`}))':
        '.map(e=>({value:e,title:`${e} 秒后`}))',
    # 卸载扩展确认框标题：动态扩展名保留英文，只翻静态框架
    'title:`Uninstall "${e.title}" extension`':
        'title:`卸载扩展“${e.title}”`',
    'title:`Uninstall "${n}" extension`':
        'title:`卸载扩展“${n}”`',
    'title:`Uninstall "${d.title}" extension`':
        'title:`卸载扩展“${d.title}”`',
    # 卸载扩展确认框正文：保留 extension's/reinstall 语义，地道中文
    "let t=`Would you like to keep the extension's settings and data in case you want to reinstall it later?`":
        "let t=`是否保留该扩展的设置和数据，以便日后重新安装时继续使用？`",
}
