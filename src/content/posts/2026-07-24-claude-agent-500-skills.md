---
title: "Claude Agent狂塞500个技能"
published: "2026-07-24T08:00:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260724_2.png"
tags:
  - "AI"
  - "Claude"
  - "Anthropic"
---

过去45天，Anthropic几乎没停过手。Fable 5和Mythos 5同时落地，Sonnet 5降价抢市场，Claude Code的更新日志几乎每天都有新条目。Cowork刚迭代完，CMA上又一口气推出六项更新。竞争对手按季度规划路线图时，Anthropic已经跑完了马拉松。

## 一个会话装下整座企业知识库

CMA的技能上限从20直接拉到500。20个技能勉强够一个部门的日常知识检索，500个技能意味着一个会话可以装下整座企业知识库。法务文档、产品手册、销售话术、运维runbook，全部压缩进一个agent的认知边界内。过去需要分工给几十个专业agent的活，现在一个会话就能消化。Anthropic的想法很直接：让智能体的认知范围超过人类的组织边界，企业不再需要为每个部门建一个独立agent。

![illustration](https://images.echohaoran.top/my-blog/illus_20260724_2_1.png)

## 五档调速让token花在刀刃上

思考力度不再是开或关的二选一。CMA新推出的五档调速，让开发者能在轻量路由和深度推理之间自由切换。前端客服回答天气问题，一档足矣，几乎不消耗token。后端工程师排查微服务故障，五档全开，翻遍所有日志推演根因。同一个agent、同一个会话，按场景选档位，算力用在真正需要的地方。种子会话同步上线，一步创建就带上50条初始事件，冷启动时不再对着空白面板发呆。

![illustration](https://images.echohaoran.top/my-blog/illus_20260724_2_2.png)

## 子agent从黑盒变成透视窗

子agent不再是放出去就不管了的黑匣子。CMA把实时流下探到线程级，每个子agent的执行过程、中间输出、决策路径全部透明可见。配合7种新webhook覆盖从环境创建到记忆存储的全生命周期，开发者像搭乐高一样编排agent集群。哪个子agent卡在循环里，哪个webhook触发了告警指标，看一眼就清楚。智能体的协作方式从单体脚本进化到了分布式系统。

![illustration](https://images.echohaoran.top/my-blog/illus_20260724_2_3.png)

## 语音战场与智能体操作系统

![illustration](https://images.echohaoran.top/my-blog/illus_20260724_2_4.png)

IT之家透露，Claude语音模式即将支持调用Opus和Sonnet的更强模型，目前统一使用Haiku 4.5。从技能上限翻25倍到思考力度五档可调，从种子会话到线程级实时流，Anthropic用45天走完了别人一年的路。产品矩阵越织越密，但缝隙也越来越多。当每一个数字都翻倍、每一档都到位、每一条流都可见，一个真正的智能体操作系统才刚刚露出水面。

*来源：36氪/TechCrunch*
