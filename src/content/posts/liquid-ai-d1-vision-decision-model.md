---
title: "Liquid AI决策模型d1新增看图能力：适合做判断，不负责解释"
published: 2026-10-06
updated: 2026-10-08
category: 企业AI
series: ""
lang: zh-CN
draft: false
description: "Liquid AI的d1决策模型增加图像输入，可返回结构化分类概率；公开结果来自有限的厂商测试。"
image: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/liquid-ai-d1-vision-decision-model/cover-wide-fea96b3c862af43b.png"
image_portrait: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/liquid-ai-d1-vision-decision-model/cover-portrait-835c1aee27abe026.png"
image_square: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/liquid-ai-d1-vision-decision-model/cover-square-973412e1315ced25.png"
tags: ["Liquid AI", "视觉识别", "企业AI"]
source_url: https://www.liquid.ai/blog/d1-decision-model
---

## d1如何回答结构化问题

Liquid AI的d1决策模型可接收文本、图片和问题，返回是/否、选项或量表分数的概率，不生成自然语言解释。一次请求可对同一材料提出多个问题。官方称一次文本决策约需200至300毫秒。

![](https://images.echohaoran.top/my-blog/article-illustrations/2026-10-06/liquid-ai-d1-vision-decision-model/body-01-97858e8c876d76ae.png)

*d1读取图片后返回结构化概率判断。*

## 厂商公布的演示结果

Liquid AI将d1与GPT-6.1 Sol、Claude Opus 5.5放在六类任务中比较，包含工单筛选、零件检查、文件归类、网页操作、游戏和编码会话压缩。公司称d1在四项任务中达到或超过GPT-6.1 Sol，成本低19至200倍。每种模型每项只测试一次，部分代码题在流程设定后编写。

视觉检查使用公开VisA数据集中的电路板、蜡烛、腰果和口香糖图片。Liquid AI报告良品与缺陷分类准确率为85%至97%。游戏演示中，加入画面后俄罗斯方块得分从70升至81行；Wordle截图测试12局平均3.8次猜测完成。以上均为厂商指定数据和测试设定下的结果，不能直接推算为工厂实际准确率。

![](https://images.echohaoran.top/my-blog/article-illustrations/2026-10-06/liquid-ai-d1-vision-decision-model/body-02-b24854c25f25368a.png)

*厂商用多种产品样本演示视觉检查与分类。*

## 使用入口与计费

d1可通过Liquid AI API调用，也可在Playground试用。图像按输入token计费：每个32×32像素块为1.5 token，1024×1024图像约1536 token；每个问题单独计费。Vercel与OpenRouter当时只支持文本，视觉功能尚未接入。

![](https://images.echohaoran.top/my-blog/article-illustrations/2026-10-06/liquid-ai-d1-vision-decision-model/body-03-e9f3fce1f2f6a2c3.png)

*图像按像素块折算输入token，产生相应费用。*

**消息参考来源**

- Liquid AI 模型与工程博客｜[Introducing d1: The most capable decision model, now with vision](https://www.liquid.ai/blog/d1-decision-model)
