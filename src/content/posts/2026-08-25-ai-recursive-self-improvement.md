---
title: "AI自我改进仍卡在开放式研究"
published: 2026-08-25
category: "资讯"
lang: "zh"
draft: false
description: "MIT Technology Review 援引一项新研究称，AI agent 还不能稳定完成需要判断力和创造性的开放式 AI 研究。可评分的窄任务可以形成改进循环，但真正的研究方向选择仍然需要人类参与。"
image: "https://images.echohaoran.top/my-blog/ai-recursive-improvement-cover-20260825.png"
image_portrait: "https://images.echohaoran.top/my-blog/ai-recursive-improvement-cover-portrait-20260825.png"
tags:
  - "AI Agent"
  - "AI 研究"
  - "模型能力"
---

递归自我改进经常被用来描述 AI 系统改进自身代码、训练方法或评测流程，并由此获得更强能力。MIT Technology Review 8 月 18 日援引一项研究称，现有 AI agent 还不能稳定开展真正开放式的 AI 研究。这类研究没有预先写好的答案，需要研究者判断哪些方向值得追踪、哪些异常值得解释，以及何时应该放弃原来的假设。

这个结论并不意味着 AI 无法自我改进。模型可以在代码修复、数学题、搜索和有明确评分器的实验中生成候选方案，并根据反馈选择更好的方案。问题在于，窄任务中的可测量进步不一定能自动转化为发现新研究方向的能力。递归改进真正的瓶颈，可能不是让系统多运行几轮，而是让系统知道下一轮应该研究什么。

## 可评分任务容易形成改进闭环

一个典型的自动改进流程包含生成、执行、评估和筛选几个步骤。系统提出多个代码或实验方案，运行测试，再根据分数保留更好的版本。只要任务目标清晰、反馈及时、评估器可靠，这个循环就能在一定范围内提升结果。

这种方法对工程任务很有价值。软件测试、定理验证、模型压缩和数据清洗都可以建立相对明确的验收条件，系统能够在失败后重试并积累经验。但评分器只会测量已经被定义的目标，无法保证系统没有忽略更重要的问题。一个模型可能不断优化局部指标，却没有发现目标本身设置错误。

![AI agent 在实验室中沿着多个分支探索假设与未完成的实验路径](https://images.echohaoran.top/my-blog/ai-recursive-improvement-section-1-20260825.png)

## 开放式研究需要方向判断

开放式 AI 研究的难点在于，研究者通常不能提前列出所有有效路径。一个看似失败的实验可能暴露了新的机制，一个不起眼的异常可能值得重新设计实验，某个领域外的想法也可能成为突破口。研究者需要在信息不完整的情况下分配时间，并判断哪些结果具有解释价值。

AI agent 可以帮助搜索文献、生成假设和运行实验，但它是否能独立完成方向选择仍然没有得到充分证明。MIT Technology Review 提到的研究把“判断力和品味”视为关键变量，这些能力难以通过单一分数表达。只要人类还必须决定研究问题和评价意外结果，改进循环就没有完全闭合。

![研究人员在工作站前判断候选实验，AI 系统并行比较不同方案](https://images.echohaoran.top/my-blog/ai-recursive-improvement-section-2-20260825.png)

## 评测设计决定自我改进的边界

评测器是自我改进系统的方向盘。形式化验证器、可重复实验和独立测试能够提供较强反馈，主观自评和单一模型打分则更容易让系统陷入自我确认。系统如果只由自己判断自己的答案，就可能不断生成看似合理但没有外部证据支持的改进。

这也是近期递归自我改进研究反复强调验证层级的原因。一个可靠的循环需要区分训练集和隐藏测试，记录每次改动的真实收益，防止评测污染，并检查不同随机种子和不同任务分布下的稳定性。基准分数上升只能说明系统更适应该基准，不能自动说明它获得了更广泛的研究能力。

![可重复测试装置与开放式探索空间被透明边界分隔的研究评测实验室](https://images.echohaoran.top/my-blog/ai-recursive-improvement-section-3-20260825.png)

## 人类仍是研究循环的控制点

在完全自动化的想象中，AI 会提出研究问题、修改自身、验证结果并继续下一轮。但实际系统更像人机协作的研究平台：AI 负责扩大搜索范围、执行重复实验和整理证据，人类负责确定目标、检查假设和批准高风险方向。这样的系统已经能够提高研究效率，但它与完全自主的递归自我改进仍有明显距离。

对企业和实验室而言，这个边界决定了投入方式。短期更可靠的路径是把 agent 放进有明确权限、日志和回滚机制的研究流程，逐步测量它在新任务、异常结果和跨领域迁移上的表现。只有当系统能够在外部验证下稳定发现有价值的新问题，递归自我改进才可能从工程口号变成可观察的研究能力。当前证据更支持“自动化研究助手正在变强”，而不是“AI 已经能够自主推动 AI 研究”。

![人类科学家在透明玻璃外监督自动化实验系统，体现研究边界与人工审查](https://images.echohaoran.top/my-blog/ai-recursive-improvement-section-4-20260825.png)

## 来源

- [MIT Technology Review：AI’s recursive self-improvement might not come so quickly after all](https://www.technologyreview.com/2026/08/18/1142188/ai-recursive-self-improvement/)
- [MIT Technology Review：The Download: AI’s self-improvement problem](https://www.technologyreview.com/2026/08/19/1140195/the-download-ai-recursive-self-improvement-problem-heatwave-causes/)
- [arXiv：Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663)
- [OpenReview：AI with Recursive Self-Improvement Workshop](https://openreview.net/forum?id=OsPQ6zTQXV)
- [The Hear：美国头条快照](https://www.thehear.org/api/country-view/us)
- [SearXNG 主端检索：AI recursive self improvement Technology Review August 2026](http://154.222.24.65:8080/search?q=AI+recursive+self+improvement+Technology+Review+August+2026&format=json&categories=news)
- [SearXNG 独立公开实例检索：AI recursive self improvement Technology Review August 2026](https://search.mectov.my.id/search?q=AI+recursive+self+improvement+Technology+Review+August+2026&format=json&categories=news)
