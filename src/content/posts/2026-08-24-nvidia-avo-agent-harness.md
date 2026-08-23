---
title: "NVIDIA AVO把Agent系统设计推到评测前台"
published: 2026-08-24
category: "资讯"
lang: "zh"
draft: false
description: "NVIDIA 称其 AVO agent harness 将 Claude Opus 5 在 ARC-AGI-3 上的模型基线从约 30% 提升到完整系统 100%。结果说明长程任务的表现不只由底层模型决定，也取决于搜索、反馈和工具编排。"
image: "https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-cover-20260824.png"
image_portrait: "https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-cover-portrait-20260824.png"
tags:
  - "AI Agent"
  - "NVIDIA"
  - "ARC-AGI-3"
---

NVIDIA 8 月 21 日在官方博客介绍 AVO（Agentic Variation Operators）系统，并称它把 Claude Opus 5 在 ARC-AGI-3 上约 30% 的模型基线提升到完整 agent 系统 100%。TechCrunch 将这次结果概括为 harness 设计的重要性上升，ARC Prize 则把 ARC-AGI-3 定义为面向前沿智能体能力的挑战。

这个结果首先是一次特定评测中的系统结果。100% 代表 AVO 配合模型、工具和流程在该基准上的表现，不代表 Claude Opus 5 在所有任务上都达到 100%，也不代表系统已经具备通用智能。它的价值在于把一个常被忽略的变量放到台前：长程 agent 的效果取决于模型之外的工作循环。

## 模型分数不等于系统分数

传统模型评测通常把输入交给模型，再比较输出是否正确。长程 agent 的任务更像一个持续运行的程序，系统需要理解目标、拆分步骤、调用工具、检查中间结果，并在失败后改变策略。底层模型仍然重要，但它只是整个闭环的一部分。

NVIDIA 的对比把这一点具体化。官方博客把 Claude Opus 5 的模型基线和完整 AVO 系统分开报告，说明同一个底层模型在不同外部结构下可以产生不同结果。这个差异不能直接归因于模型能力提升，也提醒使用者在比较 agent 产品时要同时看模型、工具和控制循环。

![底层模型、工具调用、反馈循环和最终任务结果组成的 AI agent 系统架构无文字插图](https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-section-1-20260824.png)

## Harness负责搜索和反馈

AVO 的核心启发是让 agent 在任务空间中尝试不同的行动和变体，再利用反馈筛选更有希望的路径。对于 ARC-AGI-3 这类需要在陌生环境中理解规则的任务，系统不能只依赖一次直觉式回答，而要保留假设、执行实验并比较结果。

这种架构更接近搜索程序和实验循环的结合。它可能通过并行尝试、结果记录和策略选择减少一次错误对全局任务的影响，但也会增加计算、延迟和工程复杂度。一个 harness 在 benchmark 上有效，不代表它在真实业务中一定值得承担相同成本。

![AI agent 在多个陌生任务环境中并行尝试、记录反馈并选择下一步策略的无文字流程插图](https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-section-2-20260824.png)

## 评测结果需要看边界

ARC-AGI-3 关注 agent 在交互环境中的推理和适应能力。ARC Prize 技术报告提供了评测背景，但任何 benchmark 都只覆盖预先设计的任务分布。系统在其中拿到高分，能证明它适合这些任务结构，不能自动证明它在企业数据库、软件仓库或开放式研究中同样可靠。

还需要区分官方成绩和外部复现。NVIDIA 的 100% 是公司对完整系统的报告，TechCrunch 提供了独立媒体语境，二者都不能替代对代码、运行配置、随机种子和隐藏测试集的完整审计。更谨慎的使用方式是把结果当作系统设计方向的证据，而不是把它当作所有 agent 的统一排行榜。

![评测实验室中的隐藏任务、公开任务、运行配置和外部复现环节被分层检查的无文字插图](https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-section-3-20260824.png)

## Agent产品会更像系统工程

如果 harness 持续影响长程任务表现，企业采购 agent 时就不能只问底层模型叫什么。系统是否能恢复失败、怎样限制工具权限、如何记录轨迹、怎样评估成本和延迟，都会决定产品能否进入生产环境。模型升级也可能要求重新调整提示、工具接口和反馈策略。

这会把 agent 竞争从参数规模推向系统工程。模型厂商需要提供更稳定的工具调用和评测接口，应用开发者需要掌握状态管理、观察性和安全控制，用户则需要把 benchmark 成绩与自己的任务成功率分开记录。AVO 的结果最现实的影响，是让“模型能力”和“系统能力”这两个概念不再被混为一谈。

![企业 AI agent 在权限控制、日志观察、工具调用和任务成功率之间进行系统评估的无文字场景插图](https://images.echohaoran.top/my-blog/nvidia-avo-agent-harness-section-4-20260824.png)

## 来源

- [NVIDIA 官方博客：NVIDIA AVO Reaches 100% on ARC-AGI-3](https://developer.nvidia.com/blog/nvidia-avo-reaches-100-on-arc-agi-3-demonstrating-a-frontier-level-general-purpose-architecture-for-long-horizon-autonomous-agents/)
- [ARC Prize：ARC-AGI-3 Technical Report](https://arcprize.org/media/ARC_AGI_3_Technical_Report.pdf)
- [TechCrunch：Nvidia just showed that the harness, not the AI model, is now the real hero](https://techcrunch.com/2026/08/21/nvidia-just-showed-that-the-harness-not-the-ai-model-is-now-the-real-hero/)
- [SearXNG 主端检索：NVIDIA AVO ARC-AGI-3 Claude Opus 5](http://154.222.24.65:8080/search?q=NVIDIA+AVO+ARC-AGI-3+Claude+Opus+5&format=json&categories=news)
- [SearXNG 独立公开实例检索：NVIDIA AVO ARC-AGI-3 Claude Opus 5](https://search.mectov.my.id/search?q=NVIDIA+AVO+ARC-AGI-3+Claude+Opus+5&format=json&categories=news)
