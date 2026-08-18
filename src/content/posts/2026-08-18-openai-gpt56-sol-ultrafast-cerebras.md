---
title: "OpenAI 预览 GPT-5.6 Sol Ultrafast，Cerebras 称输出最高达每秒 750 Token"
published: "2026-08-18T02:00:00.000Z"
description: "OpenAI 与 Cerebras 预览 Ultrafast API 服务层；Cerebras 官方称 GPT-5.6 Sol 输出最高达每秒 750 Token，首批仅向部分客户开放。"
category: "资讯"
lang: "zh"
draft: false
image: "/images/ai-news-20260818/openai-ultrafast-codex.png"
tags:
  - "OpenAI"
  - "Cerebras"
  - "GPT-5.6"
  - "推理速度"
slug: "openai-gpt56-sol-ultrafast-cerebras"
---

2026 年 8 月 13 日，OpenAI 与 Cerebras 公布了 Ultrafast 模式的早期预览。Cerebras 官方博客称，这一服务层首先在 OpenAI API 中推出，由 Cerebras 提供算力，GPT-5.6 Sol 的输出速度最高可达每秒 750 Token。初期访问仅面向部分客户，容量增加后再逐步扩大。

![晶圆级处理器与高速数据流，示意 Ultrafast 推理架构](/images/ai-news-20260818/openai-ultrafast-codex.png)

## 750 Token 每秒是供应商公布的峰值

“最高每秒 750 Token”来自 Cerebras 官方公告，适合描述其公布的峰值能力，不应写成每个请求都能稳定达到的速度。实际体验还会受提示长度、推理强度、输出长度、系统负载和访问容量影响。

原稿称 Ultrafast 比 Standard 模式快 14 倍，但当前可核验的一手页面没有给出这一通用倍数，因此已删除。Cerebras 页面列出的 11 倍、5 倍和端到端 5.6 倍分别对应特定模型或特定测试，也不能替代普遍性能结论。

## 晶圆级架构减少权重搬运

Cerebras 称，其 Wafer-Scale Engine 在每块晶圆级芯片上集成 44 GB SRAM，让权重保留在芯片上，并让 Token 流经跨晶圆流水线。其目标是减少传统推理中片上内存与片外存储之间的数据移动。

这是 Cerebras 对自家架构的技术说明。它可以解释为何该公司强调低延迟，但不能单独证明在所有模型、任务和成本条件下都优于 GPU。

## 有限预览不等于公开可用

Cerebras 官方页面明确把 Ultrafast 描述为 limited preview，并称最初只向选定客户开放。页面没有给出公开价格、通用配额或全面开放日期。因此，普通 API 用户不应据此假定自己的账户已经可以选择该服务层。

## 仍待独立验证的部分

Cerebras 公布了若干内部评测，但这些结果由供应商执行。要判断 Ultrafast 的实际价值，还需要可复现的独立测试，包括首 Token 延迟、持续输出速度、任务质量、并发容量和价格。

原稿中关于 Cerebras 股价涨幅、750 MW 合作协议、OpenAI 已形成延迟分层定价策略等内容，未能从本次核验的一手材料中得到充分支持，现已删除。

*来源：[OpenAI：Previewing Ultrafast](https://openai.com/index/previewing-ultrafast/)、[Cerebras 官方博客](https://www.cerebras.ai/blog/accelerating-gpt-5-6-sol-ultrafast-with-openai)。*
