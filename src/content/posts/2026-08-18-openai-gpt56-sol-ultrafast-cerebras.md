---
title: "OpenAI推出GPT-5.6 Sol Ultrafast模式，Cerebras芯片驱动750 tokens每秒输出"
published: "2026-08-18T02:00:00.000Z"
description: "OpenAI推出Ultrafast服务层，由Cerebras晶圆级引擎驱动，GPT-5.6 Sol输出速度最高可达750 tokens/秒，比Standard模式快14倍，目前处于有限预览阶段。"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260818_2.png"
image_portrait: "https://images.echohaoran.top/my-blog/cover_20260818_2_portrait.png"
tags:
  - "OpenAI"
  - "Cerebras"
  - "GPT-5.6"
  - "推理速度"
slug: "openai-gpt56-sol-ultrafast-cerebras"
---

2026 年 8 月 13 日，OpenAI 推出名为 Ultrafast 的新服务层。同一旗舰模型 GPT-5.6 Sol 被按延迟能力切入了新的 API 产品分层。这个服务层由 Cerebras 的晶圆级芯片驱动，输出速度最高可达 750 tokens/秒，相当于 Standard 模式的 14 倍。

## Ultrafast 模式解决什么问题

![AI推理速度与延迟对比示意图](https://images.echohaoran.top/my-blog/illus_20260818_2_1.png)

大语言模型的推理速度长期受到显存带宽限制。传统 GPU 架构需要反复在显存和计算单元之间搬运数据，这道瓶颈直接制约了输出速度。

Ultrafast 模式把 GPT-5.6 Sol 的模型权重直接放入 Cerebras 芯片上 44GB 的 SRAM 中，绕开了传统显存带宽的限制。OpenAI 的官方博客称，这种架构让 GPT-5.6 Sol 在不降低输出质量的前提下实现了速度提升。

这个速度对哪些场景有实际意义。实时语音 AI、金融研究和事件响应是对延迟敏感的应用类型。750 tokens/秒的输出速度已经接近人类阅读速度的上限，使得模型输出可以和用户的实时交互同步。

## Cerebras 晶圆级引擎的技术路径

![Cerebras晶圆级芯片架构示意图](https://images.echohaoran.top/my-blog/illus_20260818_2_2.png)

Cerebras 的技术路线与主流 GPU 不同。它的晶圆级引擎把整块晶圆做成一颗芯片，计算单元和内存在同一物理基板上，减少了数据传输的距离和延迟。

OpenAI 和 Cerebras 的合作早有铺垫。两家在 2026 年初签署了一份多年协议，计划部署 750MW 规模的计算基础设施。Ultrafast 模式是这份协议落地后的第一个公开产品。

Business Insider 报道，Cerebras 在 8 月 13 日宣布为 OpenAI 的 GPT-5.6 Sol 提供 Ultrafast 模式支持，消息发布后 Cerebras 股价在随后的交易日上涨约 15.3%。

## 有限预览意味着什么

![API服务的有限预览与正式商用之间的阶段](https://images.echohaoran.top/my-blog/illus_20260818_2_3.png)

Ultrafast 目前处于有限预览阶段。OpenAI 只向一组选定客户开放，没有公布正式价格，也没有给出全面上线的日期。

Tech Times 报道指出，这个服务层的目标是面向对时间敏感的关键任务场景。但有限预览意味着普通开发者暂时无法通过公开 API 访问这个速度档位。

从产品策略看，OpenAI 开始按延迟能力对同一旗舰模型进行分层定价。Standard 模式面向常规应用，Ultrafast 面向高端实时场景。这种分层可能成为大模型 API 定价的新模式。

## 对推理芯片竞争格局的影响

![不同AI芯片架构在推理速度上的竞争](https://images.echohaoran.top/my-blog/illus_20260818_2_4.png)

Cerebras 股价在消息发布后大幅波动，反映了市场对晶圆级引擎在推理场景中的关注。Wedbush Securities 的分析报告称，Ultrafast 模式展现了 OpenAI 与 Cerebras 合作的"递进"，两家公司的绑定程度在加深。

但一个速度档位不能代表整体推理市场的格局。NVIDIA 仍然主导着训练和大部分推理市场，其他芯片公司也在追赶。Ultrafast 模式证明了非 GPU 架构在特定推理场景中的可行性，但没有改变整体市场份额分布。

## 不确定性仍然存在

![芯片架构与推理速度的技术路线图](https://images.echohaoran.top/my-blog/illus_20260818_2_5.png)

750 tokens/秒的输出速度来自 Cerebras 的官方公告和多家媒体的重复报道，数字口径一致。但有限预览的约束意味着这个速度还不是所有用户都能获得的体验。

正式价格、全面上线日期和实际可用容量都尚未公布。模型输出质量是否在所有任务类型上都与 Standard 模式完全一致，也需要更多独立测试来验证。

本文依据 Cerebras 官方博客、IBTimes Singapore、Tech Times、Unite.AI 和 Business Insider 的公开报道改写。事实边界是 OpenAI 推出 Ultrafast 服务层，由 Cerebras 驱动，速度最高可达 750 tokens/秒，目前处于有限预览阶段。本文不延伸为所有用户已获得该速度或推理芯片竞争格局已经改变。

*来源：[Cerebras Blog](https://www.cerebras.ai/blog/accelerating-gpt-5-6-sol-ultrafast-with-openai)、[IBTimes Singapore](https://www.ibtimes.sg/openai-gpt-5-6-sol-hits-750-tokens-per-second-cerebras-92214)、[Tech Times](https://www.msn.com/en-us/news/technology/gpt-5-6-sol-now-runs-at-real-time-speed-openai-s-ultrafast-preview-offers-no-price-or-date/ar-AA2a6XWE)、[Business Insider](https://markets.businessinsider.com/news/stocks/cerebras-powers-ultrafast-mode-for-openai-s-gpt-5-6-sol-1036455066)。*
