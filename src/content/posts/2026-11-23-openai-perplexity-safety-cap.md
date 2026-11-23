---
title: OpenAI 首席科学家提议设共同安全上限：建议以困惑度衡量预训练进展
published: '2026-11-23'
updated: '2026-11-23'
category: 资讯
series: 资讯
draft: false
tags:
- OpenAI
- 人工智能安全
- 困惑度
lang: zh-CN
description: OpenAI 首席科学家建议用困惑度比较预训练进展，为共同安全上限提供依据，并公开了在内部代码库固定快照上测得的数据。
source_urls:
  - https://techcrunch.com/2026/11/22/openais-chief-scientist-has-thoughts-on-how-to-limit-ai-development/
  - https://openai.com/index/perplexity-and-intelligence/
image: https://images.echohaoran.top/my-blog/cover-wide-openai-perplexity-safety-cap-20261123.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-openai-perplexity-safety-cap-20261123.png
image_square: https://images.echohaoran.top/my-blog/cover-square-openai-perplexity-safety-cap-20261123.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-openai-perplexity-safety-cap-20261123.png
---

2026 年 11 月 22 日，OpenAI 首席科学家 Pachocki 发文建议，模型开发者可以用困惑度作为共同度量，比较预训练进展，并结合其他测量指标讨论共同安全上限。TechCrunch 在美国太平洋时间同一天报道了这项提议。OpenAI 随文公开了在内部代码库固定快照上测得的一组数据。

## 共同安全上限怎么设

困惑度衡量模型平均而言能多好地预测下一个 token。困惑度越低，预测表现越好。Pachocki 写道，OpenAI 通常在留出的评估数据上记录困惑度的对数，也就是交叉熵损失。随着模型能力变化，面向具体任务的基准会较快过时。他认为，持续观察预训练的进展仍能提供有用信息。

提议包含两个需要开发者共同约定的条件。一是用困惑度等指标确定首个开发上限，二是明确跨过上限前须达到什么监测里程碑。Pachocki 举的例子是开发出思维链监测器的后继方案。他还建议开发者协调评估和透明度规范，并对安全论证开展红队测试。

```mermaid
flowchart LR
    A[约定可跨实验室比较的度量] --> B[结合困惑度等指标设定共同上限]
    B --> C[开发者承诺在达到监测里程碑前守住上限]
    C --> D[达到约定里程碑后才可跨过上限]
```

![轨道上的限位与旁侧的观察装置示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-openai-perplexity-safety-cap-20261123-01.png)

*示意图。提议要求把开发上限与跨过上限前要达到的监测条件一起约定。*

## OpenAI 公开了哪些测量值

图表测量的是基础模型在 OpenAI 内部代码库固定快照上的 log-perplexity。表内月份和模型名称沿用图表标注，数值保留页面图表配置给出的三位小数。最后一项是图中单独标记的内部模型。

| 图表月份 | 模型 | log-perplexity | 图表系列 |
| --- | --- | ---: | --- |
| 2022 年 3 月 | GPT-3.5 | 0.986 | 已发布模型 |
| 2023 年 3 月 | GPT-4 | 0.913 | 已发布模型 |
| 2023 年 11 月 | GPT-4 Turbo | 0.909 | 已发布模型 |
| 2024 年 5 月 | GPT-4o / o1 | 0.904 | 已发布模型 |
| 2025 年 2 月 | GPT-4.5 | 0.876 | 已发布模型 |
| 2025 年 4 月 | GPT-4.1 / o3 | 0.902 | 已发布模型 |
| 2025 年 8 月 | GPT-5 / 5.1 | 0.893 | 已发布模型 |
| 2025 年 12 月 | GPT-5.2 | 0.888 | 已发布模型 |
| 2026 年 2 月 | GPT-5.3-Codex / 5.4 | 0.871 | 已发布模型 |
| 2026 年 4 月 | GPT-5.5 | 0.848 | 已发布模型 |
| 2026 年 7 月 | GPT-5.6 Sol | 0.828 | 已发布模型 |
| 2026 年 9 月 | GPT-6 Astra | 0.783 | 已发布模型 |
| 2026 年 11 月 | GPT-6.2 Astra | 0.761 | 已发布模型 |
| 2026 年 11 月 | Internal model | 0.732 | 内部模型 |

Pachocki 在正文用约数叙述观察结果。他写道，GPT-3.5 在约 0.99 时已能流畅对话，GPT-4 在约 0.91 时已能有效利用思维链推理。他称，损失低于 0.8 后，团队观察到模型在网络安全和数学领域出现新的能力，并提到约 0.76 的模型开始产出突破性的数学结果。文中也说明，这些能力及其出现时对应的数值难以事先预测。

原文将约 0.68 至 0.70 作为作者依据近期进展推测的区间。Pachocki 预计进入这个区间后，模型可能出现影响显著的新能力，具体能力仍未知。他另行判断，预训练算法研究最快可能在 2027 年出现一批基础性进展。这两点都属于作者对未来的判断。共同上限的具体数值仍待开发者约定。

![同一份固定样本供多次测量的示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-openai-perplexity-safety-cap-20261123-02.png)

*示意图。表中的数值来自同一份内部代码库快照。*

## 不同读者怎么用这组信息

做模型评估的读者，可以先看原文关于数据集和跨实验室比较的说明。原文指出，各实验室的评估数据集和训练数据配比存在差异。这组内部测量值的解读应限于该评估口径。需要比较不同实验室的基础模型时，先确认它们是否在可以直接对照的条件下测量。

关注模型应用的读者，可以把预训练困惑度与实际任务的评估分开记录。前者反映预测表现，后者回答模型能否完成特定任务。Pachocki 举例说，思维链推理可以显著提高能力，同时基础模型已经达到的困惑度保持原值。需要了解某项能力时，查对应的任务评估更直接。

跟进行业安全标准的读者，可以留意共同度量、首个上限和监测里程碑是否写入同一份约定。目前这两篇来源记录的是公开倡议。判断是否已有行业承诺，应以开发者共同公布的约定为准。

![下一 token 预测与特定任务评估的示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-openai-perplexity-safety-cap-20261123-03.png)

*示意图。预测表现和具体任务表现需要各自的评估。*

## 参考来源

- TechCrunch，《[OpenAI’s chief scientist has thoughts on how to limit AI development](https://techcrunch.com/2026/11/22/openais-chief-scientist-has-thoughts-on-how-to-limit-ai-development/)》，页面日期为 2026 年 11 月 22 日。
- OpenAI，《[Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/)》，2026 年 11 月 22 日，含基础模型数据图表和评估口径说明。
