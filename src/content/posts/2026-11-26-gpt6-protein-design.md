---
title: GPT-6 不靠专用生物模型也能设计蛋白质：322 个设计有 35 个在湿实验里结合成功，但端到端还差一步
published: '2026-11-26'
updated: '2026-11-26'
category: 资讯
series: 资讯
draft: false
tags:
- GPT-6
- 蛋白质设计
- AI4Science
- OpenAI
- 湿实验
- 基础模型
lang: zh-CN
description: OpenAI 发布预印本称 GPT-6 系列仅凭推理和通用编码工具即可设计新蛋白的形状与序列，无需调用专用生物模型生成设计；与 Onava 合作的湿实验里 322 个 minibinder 有 35 个结合成功（10.9%）。但候选筛选仍用到 Boltz-2、ESMFold2 等专用模型，从序列预测完整结构也明显落后，作者把结论定位为概念验证。
source_urls:
  - https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/
  - https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf
  - https://aihot.news/items/yg04c9d5qnwzitqstg19c6ow2
image: https://images.echohaoran.top/my-blog/cover-wide-gpt6-protein-design-20261126.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-gpt6-protein-design-20261126.png
image_square: https://images.echohaoran.top/my-blog/cover-square-gpt6-protein-design-20261126.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-gpt6-protein-design-20261126.png
---

2026 年 11 月 24 日，OpenAI 发布预印本《GPT‑6 as a Universal Foundation Model for Protein Biology: Beyond Specialized Models》，称 GPT‑6 系列模型**仅凭推理和通用编码工具，就能设计新蛋白的三维形状与氨基酸序列，不必调用专用生物学模型来生成设计**。与研究伙伴 Onava 合作的湿实验中，基于 GPT‑6.2 设计的 322 个迷你结合蛋白（minibinder）里，35 个（10.9%）在实验室里显示与目标结合；重新设计的抗体片段也保留了结合能力。

这是把通用大模型往蛋白质设计这类高度专业化任务上推的一次尝试。值得注意的不是单个漂亮的数字，而是它试图改变工作流：过去要做蛋白设计，得把结构生成、序列设计、结构预测等一整套专用模型编排起来；OpenAI 想验证的是，一个通用模型能否靠自然语言提示和写代码完成其中关键环节。

![封面示意图：通用 AI 的推理流组装出蛋白质结构（非软件界面截图）](https://images.echohaoran.top/my-blog/cover-wide-gpt6-protein-design-20261126.png)

*示意图。本文配图均为概念示意，不是软件界面或实验照片。*

## 三类湿实验：数字到底说什么

论文的关键证据来自三组实验室验证，把"能不能设计"拆成了三个具体任务。数字均出自 OpenAI 官方页面与预印本，是研究者自行公布的实验结果。

| 实验 | 做法 | 结果 | 该怎么读 |
| --- | --- | --- | --- |
| 设计小蛋白结合靶点 | 针对 5 个靶点设计 minibinder | 322 个中 35 个结合成功（10.9%）：PD-L1 5、IL-7Rα 3、TrkA 1、VEGF-A 8、IL-17A 18 | 五个靶点都有命中，但命中率不高 |
| 为给定三维结构重设计序列 | 3 个形状（PD-L1 两个、IL-7Rα 一个），专用模型 ProteinMPNN 各给过一条已验证结合的序列 | GPT‑6.2 新序列做出 107 个蛋白，14 个（13.1%）结合 | 换序列后仍能结合，说明序列设计能力是真的 |
| 改造抗体结合部位 | 隐藏抗体识别靶点的 loop，让模型重新设计序列 | 182 个设计中 128 个（70%）结合 IL-4Rα；另有 272 个源自五种治疗性抗体的片段，179 个（66%）保留对 PD-1 或 PD-L1 的结合 | 改造成功率明显高于从头设计 |

```mermaid
flowchart LR
    A[自然语言提示<br/>指定结合位置与形状] --> B[GPT-6.2 推理 + 写代码]
    B --> C[设计蛋白骨架 / 重设计序列]
    C --> D[专用模型辅助筛选<br/>Boltz-2 / ESMFold2 / ProteinMPNN]
    D --> E[Onava 实验室合成并测试]
    E --> F{是否结合靶点}
    F -->|322 测 35 命中| G[概念验证成立]
    F -->|仍需筛选| H[端到端尚未证明]
```

![机制示意图：从提示到推理编码、专用模型筛选，再到湿实验验证（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-gpt6-protein-design-20261126-01.png)

*示意图。通用模型负责的是设计与推理环节，候选筛选与实验验证仍在流程里。*

## 为什么说"有内在能力"，而不是"取代专用模型"

论文的说法很克制：GPT‑6 系列在两类任务上表现出与专用模型相当或更好的能力——一是骨架生成（传统上用 RFdiffusion），二是序列重设计（传统上用 ProteinMPNN）。模型写下的推理过程和代码显示，它把数学、物理、化学和生物学知识一起用上：比如设计结合 IL-7Rα 的小蛋白时，先推演两个蛋白如何相互作用，再写代码探索能支撑这种作用的蛋白形状和氨基酸选择。

研究者还能用提示做细粒度控制：指定蛋白该在哪里结合靶点、要包含多少股螺旋或折叠链。在一个未发表的结构上，GPT‑6.2 给出两条差别很大的序列，两条都显示与同一靶点结合。这类"用一句话切换任务、不必重新训练"的灵活性，是通用模型相对专用模型的潜在优势。

![场景示意图：左侧为通用推理模型，右侧为多个专用工具，中间由代码流连接（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-gpt6-protein-design-20261126-02.png)

*示意图。"通用"指设计与推理这一环，不等于整条流水线都能甩开专用模型。*

## 争议与未证实之处

论文自己列出的边界，比部分转述要谨慎得多，这些限定条件不该被省掉：

- **没有甩开专用模型。** 论文明确写道，整个蛋白设计流程仍依赖 Boltz-2、OpenDDE、ESMFold2 等专用结构预测模型来筛选候选。实验证明的是 GPT 模型在骨架生成和序列重设计两个环节有内在能力，**不能证明它能在没有这些模型帮助的情况下端到端设计蛋白**。
- **从序列预测完整结构仍是短板。** 用 TM-score 衡量（1 为完美，0.5 以上一般算抓住整体折叠），内部模型从序列预测完整结构的平均分是 0.38，ESMFold2 是 0.93，差距明显。
- **命中率不高，且来自自报数据。** 10.9% 的湿实验结合率说明多数设计没成功；所有结合数据由 OpenAI 自行公布，尚缺独立第三方复现。
- **结合不等于有用。** 论文把工作定位为概念验证：这些蛋白能否真正执行期望的功能（比如催化某个反应）、能否攻克更难的靶点，都还要后续实验室验证。
- **标题里的版本号要留意。** AIHOT 选题条目把这件事写成"GPT-6 内在蛋白质设计能力"，官方页面正文涉及 GPT‑6.2 与一个内部研究模型；引用时应以官方页面和预印本为准。

![对比示意图：左侧粗糙的结构预测与右侧精确结构之间的差距（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-gpt6-protein-design-20261126-03.png)

*示意图。"能设计结合物"和"能从序列可靠预测完整结构"是两件事，后者仍有明显差距。*

## 不同读者该拿走什么

- **做 AI4Science 的研究者**：把这篇当成一个工作流信号——通用模型开始能承担骨架生成和序列重设计，值得试用作"少几轮设计—测试循环"的工具，但候选筛选和实验验证暂时还不能省。
- **做药物发现的团队**：70% 与 66% 的抗体改造保留率很有吸引力，不过 10.9% 的从头设计命中率提醒你，距离"一句话设计可用药物"还有相当距离，湿实验仍是瓶颈。
- **关注 AI 能力边界的人**：这是"通用模型吃掉专用工具"叙事的一个真实进展，但论文的自我限定——依赖专用模型筛选、结构预测落后——恰好说明边界还没被突破。

OpenAI 把下一步概括为：测试这些蛋白结合后能否发挥有用功能、攻克更难靶点、并扩展到其他分子类型。在那之前，把 10.9% 读成"起点"比读成"终点"更准确。

## 参考来源

1. [OpenAI 官方页面：GPT‑6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/)
2. [预印本 PDF：GPT‑6 as a Universal Foundation Model for Protein Biology: Beyond Specialized Models](https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf)
3. [AIHOT 选题条目（仅作线索，关键数字已回原文核对）](https://aihot.news/items/yg04c9d5qnwzitqstg19c6ow2)

*本文所列数字均来自上述一手来源；文中配图为示意图，非软件界面截图或实验照片。*
