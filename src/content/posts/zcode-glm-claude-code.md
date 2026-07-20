---
title: "GLM团队做了个Claude Code：国产编程Agent ZCode来了"
published: "2026-07-02T23:56:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260702_2.png"
tags:
  - "News"
---

Claude Code 火了这么久，中国终于有厂商接住了这杆接力棒。

7月初，智谱（Zhipu AI）低调上线了 ZCode —— 一款深度融合 GLM-5.2 模型的编程 Agent 工具。网站上的 slogan 很直白：「简单、迅捷、氛围十足」。打开页面，熟悉的配方扑面而来：左侧任务面板、中间对话窗口、底部内嵌终端、右侧文件浏览器。用过 Claude Code 的人不会感到陌生。

但 ZCode 不是简单的复刻。它的产品思路和落地逻辑，有不少值得聊的地方。

## Claude Code 有了国产对手

![Claude Code 有了国产对手](https://images.echohaoran.top/my-blog/xh_illust_20260702_zcode-glm-claude-code_sec0.png)

Claude Code 这款产品在海外开发者社区的热度，从年初一直烧到年中。Anthropic 把这套东西做成了终端里的编程助手——你在终端里敲一句自然语言指令，Claude 就能规划任务、读代码、写代码、调 bug，整个流程行云流水。

问题是，中国开发者用 Claude Code 得越过好几道坎。网络访问要折腾，API 费用用美金结算，中文场景的优化优先级不高。更关键的是，底层模型不是自家的，想深度定制？没门。

ZCode 就是冲着这个空白来的。

它由智谱出品，底层跑的是 GLM-5.2 —— 智谱目前最强大的模型。这意味着从模型层到应用层，整条链路都由一家公司掌控。对于企业用户来说，这种「全栈自主」的价值太大了：数据不用出境，模型可以微调，功能迭代不需要看上游脸色。

这不是「谁抄谁」的叙事。这是两个生态各自长出了形态相似但基因完全不同的产物。

## 不只是 IDE 皮肤，是多 Agent 协作

![不只是 IDE 皮肤，是多 Agent 协作](https://images.echohaoran.top/my-blog/xh_illust_20260702_zcode-glm-claude-code_sec1.png)

如果只看界面截图，ZCode 和 Claude Code 确实很像。但深入使用会发现，两者的工作流设计有本质区别。

Claude Code 的核心哲学是「一个人 + 一个超级模型」—— 一个会话窗口，一个 Claude，一路干到底。而 ZCode 引入了多 Agent 协作的能力。一个复杂任务可以拆解给多个 Agent 并行处理，有的负责需求分析，有的负责代码生成，有的负责代码审查。它们在一个工作区内协同，互相传递上下文。

这听起来像是用了点「工程化」的思路来弥补纯模型能力上的差异，但我认为这恰恰是正确的方向。单模型再强也有 token 窗口和注意力瓶颈，多 Agent 分工天然更适合复杂软件工程的现实——真实项目就是多个人协作的，Agent 之间的协作也是这个逻辑。

ZCode 的界面里，任务面板会清晰展示每个 Agent 的状态、分配的任务和当前进展。对开发者来说，这不是一个「黑盒生成器」，而是一个「可管理的编码舰队」。

## 做了很多 Claude Code 不愿意做的事

![做了很多 Claude Code 不愿意做的事](https://images.echohaoran.top/my-blog/xh_illust_20260702_zcode-glm-claude-code_sec2.png)

讲真，ZCode 的可贵之处在于它做了很多「Claude Code 不愿意做」的事情。

Claude Code 是个极简主义者：一个终端，一个 prompt，完事。ZCode 选择了「重一些」的路线：完整的 IDE 风格界面，中文原生支持，Linux 版本通过社区灰度测试。

Linux 支持这件事值得单独说。Claude Code 的 Linux 版本体验一言难尽，依赖问题层出不穷，很多中国开发者跑不起来。ZCode 直接把 Linux 作为一个一等公民来对待——虽然目前还是 beta，需要通过智谱的私域社区申请。

这种选择的背后是用户画像的差异。Claude Code 的核心用户是硅谷的独立开发者，MacBook Pro 是标配。ZCode 服务的是中国开发者群体，Linux 服务器是日常，对中文交互的依赖度高，对命令行工具的稳定性要求更苛刻。

另一个差异在商业模式上。Claude Code 走的是 API 按量计费，对于重度用户来说月账单可能很可观。ZCode 的定价策略尚未完全公开，但考虑到智谱在国内的竞争环境，大概率会走「模型调用 + 企业订阅」的混合路线。在国产大模型卷价格的大背景下，ZCode 的使用成本大概率会友好得多。

## 生态卡位战，刚开了个头

![生态卡位战，刚开了个头](https://images.echohaoran.top/my-blog/xh_illust_20260702_zcode-glm-claude-code_sec3.png)

ZCode 的出现标志着中国 AI 编程工具进入了一个新阶段。

此前，中国市场上的 AI 编程插件基本是 GitHub Copilot 的天下，加上百度的 Comate、阿里的通义灵码等。但它们本质上都是「代码补全 + 简单对话」的增强版 IDE 插件。真正意义上的「编程 Agent」——能自主规划、执行、调试的完整工作流工具——这个品类一直空缺。

ZCode 把这个位置占住了。

而且它是「模型 + 产品」双位一体的打法。GLM-5.2 为 ZCode 提供推理能力，ZCode 为 GLM-5.2 提供落地场景和用户反馈。这个闭环一旦转起来，迭代速度会远超那些只做插件层的竞品。

当然，挑战也不小。Claude Code 背后是 Anthropic 在编程场景上多年的积累，从模型能力到产品细节都有深厚积淀。GLM-5.2 在通用推理上已经追得很近，但编程任务的实际表现还有待社区验证。

另外，多 Agent 协作虽然理念先进，但使用门槛不低。ZCode 需要找到一种方式，让「多 Agent」在实际工作中真正比「单 Agent」好用，而不是变成一个需要反复配置的噱头。

无论如何，智谱迈出了这一步。对于中国开发者来说，多一个选择总是好事。ZCode 现在开放了官网，感兴趣的直接去 zcode.z.ai/cn 就能体验。国产 Claude Code 的牌局，总算有人开局了。
