---
title: "2026-08-31 智谱 GLM-5.3-Flash：匿名测试到开源发布的完整路径"
published: 2026-08-31T06:00:00.000Z
description: "智谱 AI 于 8 月 26 日发布 GLM-5.3-Flash，此前以匿名代号 Ox Alpha 在 OpenRouter 平台引发广泛关注。模型采用 320B 总参数、18B 激活参数的 MoE 架构，以 MIT 许可证开源。"
category: "资讯"
lang: zh
draft: false
image: "https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-cover.jpg"
image_portrait: "https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-portrait.jpg"
tags:
  - "大模型"
  - "智谱"
  - "开源"
  - "GLM"
---

智谱 AI 8 月 26 日晚间正式发布 GLM-5.3-Flash，并同步开源全部权重。该模型此前以匿名代号 Ox Alpha 在 OpenRouter 平台上线，中文社区将其称为"牛来"。测试期间，Ox Alpha 单日调用量刷新平台历史纪录，并在多项第三方基准测试中位居前列。智谱在官方博客中确认，Ox Alpha 即为 GLM-5.3-Flash 的匿名测试形态。公司表示，选择先匿名后认领的方式，是为了让模型能力本身成为讨论焦点，而非依赖厂商品牌背书。

GLM-5.3-Flash 是 GLM-5 系列首款原生多模态模型，支持文本与图像输入，可直接进行视觉理解、代码生成和 Agent 任务。模型采用 320B 总参数、18B 激活参数的混合专家（MoE）架构，上下文窗口达 1M tokens，API 标准价格为输入 0.15 美元/百万 tokens、输出 0.50 美元/百万 tokens。

## 匿名测试到正式发布的完整路径

![Ox Alpha 匿名模型在 OpenRouter 平台的界面与 GLM-5.3-Flash 正式发布页面的对比示意](https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-section-1.jpg)

2026 年 8 月 20 日，一个名为 Ox Alpha 的模型在 OpenRouter 平台上线。该模型没有官方公告、没有技术报告、没有开发者署名，仅在开放接口上对外提供服务。OpenRouter 的公开数据显示，Ox Alpha 上线首日即冲到平台榜首，单日调用量超过 4 万亿 token，刷新了该平台的历史纪录。

技术社区对此迅速展开分析。Reddit、Twitter 和部分技术博客根据模型的分词器特征、响应模式和 API 行为推断其可能的来源。部分分析指向微软 MAI 系列，部分分析指向中国厂商。中文社区因"Ox"与国产动画《牛来了》的谐音梗，将之称呼为"牛来"。智谱在 8 月 26 日的官方博客中确认了这一身份，同时宣布 GLM-5.3-Flash 正式上线、开源，并在 OpenRouter 和 OpenCode 两个平台同步提供 API 服务。智谱称，Ox Alpha 测试期间产生的请求总量已进入统计，模型的性能表现已公布在官方技术文档中。

这种匿名测试再认领的策略在开源模型发布中较为罕见。它避免了传统发布模式中的品牌先行效应，让模型能力本身成为唯一讨论对象。OpenRouter 作为聚合平台，其排行榜机制天然适合这种测试方式，因为平台按 token 消耗量展示模型热度，而非厂商品牌影响力。

## MoE 架构与多模态能力的工程实现

![GLM-5.3-Flash 的 320B MoE 架构示意图，展示稀疏注意力与线性注意力的混合机制](https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-section-2.jpg)

GLM-5.3-Flash 采用 320B 总参数、18B 激活参数的混合专家架构。这种架构意味着模型在每次推理时只激活一部分参数，从而在保持大模型能力的同时显著降低计算成本和延迟。相比全参数模型，MoE 架构允许在相同算力预算下运行更大的模型，或在相同模型规模下获得更低的推理成本。

该模型是 GLM-5 系列首款原生多模态模型，原生支持文本与图像输入。这意味着模型在训练阶段就集成了视觉理解能力，而非通过后期拼接视觉编码器实现。原生多模态训练通常能够带来更好的图文对齐效果和更稳定的视觉理解能力。

模型上下文窗口为 1M tokens，适用于需要处理超长文档、长对话历史或大规模代码库的场景。智谱官方文档显示，模型在 GLM-5.2 的基础上提升了编码和 Agent 任务的表现，DeepSWE 基准达到 63.4%，接近 Claude Opus 4.8 的水平。原生多模态与长上下文的组合，使该模型在代码理解、文档分析和多轮对话等场景具有工程优势。

## MIT 许可证开源与成本策略

![Hugging Face 与 ModelScope 上的 GLM-5.3-Flash 模型卡页面截图示意](https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-section-3.jpg)

GLM-5.3-Flash 以 MIT 许可证在 Hugging Face 和 ModelScope 同步开源。MIT 许可证是宽松的开源协议之一，允许商业使用、修改和分发，无需支付许可费用或公开衍生代码。这使模型可以被企业直接集成到自有产品中，也可以被研究人员用于自由实验和修改。

智谱公布的 API 价格为输入 0.15 美元/百万 tokens、输出 0.50 美元/百万 tokens。这一价格低于同级别模型的市场平均水平，智谱称此举旨在降低开发者使用高质量模型的门槛。平台在发布首周提供免费额度，并准备了每日 100T token 的处理容量。

开源与低价策略的组合，可能影响中国大模型在全球开源生态中的份额。目前 OpenRouter 的月度排行榜上，中国开源模型已占据前列位置。GLM-5.3-Flash 的加入将进一步扩大中国模型在开发者社区中的可见度。MIT 许可证允许任何企业无需额外授权即可商业使用，这一选择反映了智谱对开源生态长期价值的判断。

## 性能边界与独立验证

![开发者在不同场景下测试 GLM-5.3-Flash 编码、Agent 和多模态能力的流程图示](https://images.echohaoran.top/my-blog/ai-news-20260831/glm53-flash-section-4.jpg)

智谱公布的基准数据主要来自官方测试和第三方公开榜单。DeepSWE 63.4%、Arena 排名前列等指标均基于标准评测协议，但不同基准的测试条件、样本量和评估维度存在差异。部分基准测试可能存在数据污染风险，即测试样本已出现在训练数据中，导致分数虚高。

模型在复杂编码任务、多步骤 Agent 工作和长上下文理解方面的实际表现，仍需通过独立复现和行业评测来验证。官方文档显示的"接近 Claude Opus 4.8"属于智谱自身的对标声明，不等于跨模型的独立对比结果。API 定价和免费额度的可持续性也待观察。智谱在推广期提供的低价和免费容量，通常会在一定时间后调整为正式价格。开发者和企业用户应关注官方公告的价格调整通知，并在长期使用前进行成本测算。

## 来源

- [智谱 AI 官方博客：GLM-5.3-Flash 发布](https://docs.bigmodel.cn/cn/update/new-releases)
- [智谱 GLM-5.3-Flash 模型卡（Hugging Face）](https://huggingface.co/ZhipuAI/GLM-5.3-Flash)
- [IT之家：Ox Alpha 现身：智谱开源 GLM-5.3-Flash 原生多模态模型](https://finance.sina.com.cn/tech/digi/2026-08-26/doc-inipsezr5981519.shtml)
- [AIHub：智谱发布 GLM-5.3-Flash：MIT 开源 320B 原生多模态模型](https://www.aihub.cn/news/glm-5-3-flash-released/)
- [The Hear：中国头条快照](https://www.thehear.org/api/country-view/china)
- [SearXNG 主端检索](http://154.222.24.65:8080/search?q=GLM-5.3-Flash+Zhipu+AI+August+26+2026&format=json&categories=news)
