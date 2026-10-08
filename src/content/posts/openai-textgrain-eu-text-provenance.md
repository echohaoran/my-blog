---
title: "OpenAI公布AI文本水印方案：能提示来源，不能判定真假"
published: 2026-10-06
updated: 2026-10-07
category: 企业AI
series: ""
lang: zh-CN
draft: false
description: "OpenAI的textGrain为部分文本提供水印来源线索；检测效果会受文本长度、语言与编辑影响。"
image: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/openai-textgrain-eu-text-provenance/cover-wide-b0802c8a21ccd87a.png"
image_portrait: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/openai-textgrain-eu-text-provenance/cover-portrait-3abdf05f880202a2.png"
image_square: "https://images.echohaoran.top/my-blog/article-covers/2026-10-06/openai-textgrain-eu-text-provenance/cover-square-a5ab47ed6beb895f.png"
tags: ["OpenAI", "文本水印", "内容溯源"]
source_url: https://openai.com/index/eu-text-provenance/
---

## textGrain如何标记文本

OpenAI的textGrain会在生成时把不可见的统计信号加入选词过程，检测器据此寻找OpenAI水印。公司计划更新技术报告，并希望之后开源。检测结果只能说明OpenAI系统可能参与生成或处理了部分文字，无法识别具体用户、衡量人的贡献，也不能证明内容准确、归属或责任。

API客户可为部分模型选择启用水印，默认关闭；欧盟符合条件的ChatGPT与Codex输出预计分阶段加入。检测器初期只向获批研究者和专家组织开放。文本水印与OpenAI已有的图像、音频验证工具分开。

![](https://images.echohaoran.top/my-blog/article-illustrations/2026-10-06/openai-textgrain-eu-text-provenance/body-01-b77b47c5827fb06a.png)

*textGrain把不可见的统计信号嵌入生成文本，检测器据此寻找水印。*

## 检测率会受哪些因素影响

OpenAI测试把目标误报率设为1%。在心理学类英文文本中，检测器约能识别80%的200-token段落和95%的400-token段落；数学等选词范围较窄的文本更难识别。针对400-token段落，同义词替换10%后检测率由约92%降至66%，替换25%后降至17%。这些数据来自OpenAI对ELI5英文回答的自测，不能代表所有语言和企业文件。缩短、编辑或翻译也会削弱信号；没有检测到水印不能证明文本由人撰写。OpenAI还称，其Astra基准测试中加水印与不加水印没有出现有意义的性能差异；这一结论只适用于公告列出的测试。

![](https://images.echohaoran.top/my-blog/article-illustrations/2026-10-06/openai-textgrain-eu-text-provenance/body-02-53915e6080834df1.png)

*短文本和编辑会削弱检测信号。*

**消息参考来源**

- OpenAI｜[Our approach to EU text provenance rules](https://openai.com/index/eu-text-provenance/)
