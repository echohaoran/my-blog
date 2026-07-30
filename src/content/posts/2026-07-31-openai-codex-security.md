---
title: "OpenAI开源安全神器"
published: "2026-07-31T06:00:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260731_3.png"
tags:
  - "News"
  - "OpenAI"
  - "开源"
  - "安全"
---

7月最后一天的前夜，Hacker News上突然出现了一条帖子，标题看起来平平无奇，写着"OpenAI开源自研安全工具"。但程序员们嗅到了不寻常的味道。几十条评论、几百次转载之后，GitHub仓库的星星数冲破了1200。OpenAI终于不再沉默，官方账号转发了这条消息，语气里带着一丝藏不住的得意。

## 悄然登顶GitHub热榜

![](https://images.echohaoran.top/my-blog/illus_20260731_3_1.png)

这个名为Codex Security CLI的工具，官方将其定位为"应用安全代理"。它既是一个命令行工具，也是一套完整的TypeScript SDK，能够自动发现代码风险、验证漏洞真实性、并给出具体的修复建议。使用方式极其简洁，三行命令即可开启完整安全审查：先用npm install @openai/codex-security安装依赖，再用npx codex-security login绑定身份令牌，最后执行npx codex-security scan .扫描整个项目目录。运行环境要求Node.js 22以上和Python 3.10以上，对现代开发栈来说门槛不高，但能做到的安全检测深度和精准度却令人惊讶。

## 三行命令的安全卫士

![](https://images.echohaoran.top/my-blog/illus_20260731_3_2.png)

Codex Security CLI的真正实力来自其深厚的数据积累。它脱胎于代号Aardvark的私有项目，早在2025年10月就已秘密启动内部测试，次年3月正式更名为Codex Security并对外开放。在长达数月的beta阶段，它默默扫描了超过120万次代码提交记录，从中精准揪出了792个严重漏洞。这种量级的数据训练，让它的安全检测引擎具备了罕见的实战敏锐度，不仅能发现已知模式，更能从代码逻辑的微妙异常中嗅到风险，绝非纸上谈兵。

## 从Aardvark到开源布道

![](https://images.echohaoran.top/my-blog/illus_20260731_3_3.png)

有趣的是，就在OpenAI开源的前几天，英伟达CEO黄仁勋在公开场合力挺开源AI。他在演讲中强调，开源才是推动AI生态繁荣的核心力量，封闭只会让行业陷入各自为战的泥潭。这番话似乎触动了AI巨头的敏感神经，几天后OpenAI便以实际行动回应了这一号召，将旗下最实用的全栈安全工具之一完全对外开放。这不仅是单纯的技术决策，更是一种行业姿态的明确表态。当AI安全成为全行业共识时，闭门造车反而是最不安全的选择。

## 开源生态的回响

![](https://images.echohaoran.top/my-blog/illus_20260731_3_4.png)

OpenAI的开源举动给整个开发者社区释放了一个积极信号。即便是最前沿的AI公司，也已意识到安全工具的开源化是不可逆转的行业共识。当应用安全成为AI落地的最大瓶颈之一，开放核心安全能力反而能让整个生态跑得更快更稳。Codex Security CLI自称"应用安全代理"，这个定位意味深长。它把自己定位为嵌入开发流程的持续守护者，在每一个commit背后默默把关，让安全不再是事后补救的环节。

从Aardvark到Codex Security，从闭源到开源，这不仅是产品名称的更迭，更是一家AI公司对安全治理理念的深刻进化。当安全工具不再锁在保险柜里，而是成为每个开发者触手可及的力量，真正的安全感才开始在每一行代码中悄然生根。

*来源：36氪*
