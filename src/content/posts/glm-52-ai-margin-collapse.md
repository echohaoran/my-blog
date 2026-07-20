---
title: "GLM 5.2来了，AI的暴利时代要结束了"
published: "2026-07-08T23:55:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260708_1.png"
tags:
  - "News"
---

## 90%的毛利率，还能撑多久？

![illustration](https://images.echohaoran.top/my-blog/xh_illust_20260708_glm-collapse_0.png)

Martin Alderson最近做了一个实验。他把Claude Code里的API地址改成了GLM 5.2，然后继续用它写代码、读文档、回复消息。几天后他停下来想了想，发现自己几乎分不清现在用的和之前用的Opus有什么区别。

除了慢一点。以及不能看图。

这个实验背后藏着一个让整个AI行业坐立不安的问题：如果开源模型的质量已经追平闭源旗舰，那Anthropic和OpenAI凭什么还收25美元/百万token？作者算了一笔账，按照他的粗略估算，这个定价背后的毛利率大约是90%。哪怕算上支付手续费、客服支持、以及其他运营成本，OpenAI的财报也显示毛利率在60%左右。这不是做AI，这是印钞。

训练是固定成本，一锤子买卖。推理才是真正的边际成本，随着用户量线性增长。而这个边际成本，正在被开源模型以肉眼可见的速度击穿。

## 第一个真正够格的对手

![illustration](https://images.echohaoran.top/my-blog/xh_illust_20260708_glm-collapse_1.png)

GLM 5.2来自智谱AI，通过Z.ai和Fireworks两家平台对外提供服务。它可能不是第一个宣称对标GPT/Opus的开源模型，但作者认为它是第一个真正够格的。在日常使用中，几乎感觉不到差距。

当然短板也非常明显。首先是速度，GLM 5.2的思考token太多，交互起来有点钝，像是一个每次回复前都要深思熟虑的人。对于后台跑代码审查这类非实时任务来说不是问题，但你要跟它实时聊天，耐心得够用。

更大的痛点是视觉理解不行。作者说他自己都没意识到，自从Opus 4.7引入了高分辨率视觉能力后，他已经完全习惯了用AI看图，读PDF截图、看设计稿、分析界面原型。现在换成GLM 5.2，这些全砍了。

还有一个意想不到的硬伤：网络搜索。几乎每个agent session都会大量用到在线搜索查资料。Z.ai提供了一个MCP搜索接口，但作者的评价是"又烂又慢"。Fireworks那边更是连个正经方案都没有。这个短板某种程度上比缺乏视觉能力更致命，因为智能体场景下搜索几乎是刚需。好消息是，这只是一个时间问题，第三方搜索API的生态正在成熟，只需要合适的合作和工程对接就能解决。

## 改个URL，省几十倍的钱

![illustration](https://images.echohaoran.top/my-blog/xh_illust_20260708_glm-collapse_2.png)

真正让前沿AI实验室感到恐惧的，是GLM 5.2带来的超低切换成本。

Z.ai和Fireworks同时提供OpenAI兼容和Anthropic兼容的API endpoint。这意味着你不需要改任何代码，只需要把base URL换一下，填上新API Key，告诉工具"用GLM 5.2"，就完成了迁移。

这不是微软或者Salesforce那种锁定。换后者意味着你过去几年构建的整个技术栈要推倒重来。这是改一行配置的事。

这个场景有多真实？Anthropic不久前刚刚宣布要对claude p这样的非交互式agent使用单独收费，但很快又因为用户强烈反弹而撤回了。如果很多开发者发现，把同一个agent的底层模型换成GLM 5.2就能获得几乎相同的结果，成本却只有原来的几十分之一，那定价策略的问题已经不重要了。这是整个商业模式的根本危机。

## 暴利的终结

![illustration](https://images.echohaoran.top/my-blog/xh_illust_20260708_glm-collapse_3.png)

这不是一篇预测文章。这是正在发生的事情。

Martin Alderson在文章里反复强调一个观点：很多人误解了DeepSeek R1冲击的真正含义。当时市场恐慌是因为大家以为训练成本降低意味着整个AI投资逻辑崩塌。但这是错的。训练是固定成本，真正养着整个行业的是推理的暴利。Anthropic和OpenAI的训练投入确实巨大，但如果推理收入无法维持高毛利率，那这笔账就算不过来了。

开源权重模型的真正竞争力就在这里：当任何人都可以部署GLM 5.2在自有硬件上运行，或者以接近边际成本的价格从第三方供应商购买推理服务时，25美元/百万token这个定价就失去了合理性。

现在GLM 5.2已经跨过了那个质量门槛。视觉和搜索的短板是暂时的，下一代版本几乎必然补齐。当这些短板被填上之后，AI labs手里剩下的唯一护城河，就是品牌和惯性了。

而在这个行业里，惯性从来撑不了太久。

*来源：Hacker News*
