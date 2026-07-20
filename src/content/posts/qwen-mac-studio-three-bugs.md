---
title: "修三个bug，让Qwen 3.5 122B在Mac Studio上跑成日常主力"
published: "2026-07-13T23:58:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/cover_20260713_2.png"
tags:
  - "AI"
  - "Local LLM"
  - "Apple Silicon"
  - "Qwen"
  - "MLX"
---

买了台Mac Studio Ultra，想跑个大模型。结果呢？

Andryo Marzuki在陪产假期间冲动下单了一台M3 Mac Studio Ultra（96GB统一内存），目标很简单：把最前沿的模型跑在本地，保持常驻内存，拥有一个真正理解上下文的对话式AI。但几周用下来，他发现"模型能装进内存"和"模型能日常用"之间，隔着好几个深坑。

这个故事不是跑个分、发个图就完事。它讲的是一个人怎么从DS4 Flash换到Qwen 3.5 122B，又怎么在serving stack里连杀三个bug，才把长上下文agentic coding从"等一杯咖啡"变成"秒回"。

## 为什么换掉DS4 Flash？不是它差，是不合适

![插图](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260713_qwen-mac_0.png)

DS4 Flash是antirez的实验项目，能把大模型塞进消费级硬件。Marzuki一开始就用的它，而且承认它工程上很精彩。但对他的工作流来说，有个致命问题：上下文超过5万token后，每次追问都要等3到5分钟才出第一个token。

注意，不是出完整答案，是第一个token。这种延迟在pair programming里无法接受。模型还在prefill，人已经去看下一个问题了。

于是他转向Qwen 3.5 122B。这是一个122B参数的MoE模型，每次前向大约只激活100亿参数。对M3 Ultra的内存带宽来说，这个active-param规模刚好落在甜点区：GPU喂得饱计算单元，不会stall。同时96GB统一内存还能给deep KV cache留出头room，让长上下文不必频繁换页。

## 真正的硬仗：三个藏在缓存里的bug

![插图](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260713_qwen-mac_1.png)

换成Qwen只是第一步。真正让模型可用的，是修复rapid-mlx分支里三个彼此掩盖的bug。他把修复后的fork叫做qMLX。

问题根源在于hybrid attention架构：GatedDeltaNet（SSM）层和dense attention层混在一起。SSM的循环状态不能回退或修剪，所以内存中的prefix cache只要包含这些层就会被整体丢弃。实测里，内存缓存命中率是零，109次全是磁盘命中。换句话说，磁盘KV restore不是后备方案，而是整套缓存系统的全部。

第一个bug是系统提示里的时间戳。KV复用是字节级精确匹配。只要prompt有一处不同，从那里开始全部重算。而agent框架每次都在系统提示里塞一个唯一message ID，位置又很靠前。结果就是13万token的prompt每轮都从前端开始冷启动。修复方法很简单：删掉那行。这个ID没人读回去，应该放在每轮会变的那部分prompt里，而不是缓存前缀里。

第二个bug在打断路径上。模型还在回答时，用户发新消息，agent会打断当前生成。这本身是对的，但实现上它直接break出循环，没有保存已经流式输出的回复。推理服务器已经把那些token写进KV cache，对话历史里却少了assistant这一轮。下一次prompt就在一个"缺了回复"的状态上继续，缓存自然从深处断开。修复方式是在退出前把已生成的回复持久化，和断网重连时的恢复逻辑一样。

第三个bug更隐蔽：checkpoint store里有两种写入。一种是正常checkpoint，带token key，下一轮能恢复。另一种是后台每生成256个token就写一次的"全量快照"，不带key，永远匹配不上，却占着磁盘配额。长工具调用场景会触发大量这种垃圾写入，把 oldest-first 的淘汰策略挤爆，连唯一有用的checkpoint也被一起清掉。修复是优先淘汰无key的junk checkpoint，并在需要restore时直接关掉后台全量写入。

## 修好之后的体验，完全是两回事

![插图](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260713_qwen-mac_2.png)

同一串对话，以前每轮都冷填3万token，修复后从3万增长到5万多token，每一轮几乎都是cache hit：prefill只剩几十到一千多个新token，耗时从分钟降到秒级。

Marzuki还做了一个诚实对比：同样32k token的重复prompt，不开缓存每次prefill要88秒，开缓存只要0.64秒。这个差距会随上下文长度放大。缓存不是锦上添花，而是让长上下文对话成立的前提。

他特别强调数字不能骗人。很多benchmark会把prefill token和decode token混在一起算"总吞吐"，这样你发一个超长prompt就能让数字很好看，但用户实际感受到的回复速度完全没变。所以他坚持把prefill和decode分开测。在M3 Ultra上，短上下文decode大约55 tok/s，64k上下文还能维持在28 tok/s左右。q4量化约27 tok/s，q8约15 tok/s。

这个解码曲线本身也说明hybrid attention的价值：75%的DeltaNet层携带固定大小的循环状态，不随上下文变慢；只有25%的dense attention层会随KV增长减速。所以上下文从1k涨到64k，decode速度只是温和地下降约2倍，而不是断崖式崩塌。

## 这对你我有什么意义

![插图](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260713_qwen-mac_3.png)

qMLX现在已经开源在GitHub上，但它不是魔法。Marzuki自己也说清楚：它只在M3 Ultra 96GB这台机器上测过，没有跑过减配版Ultra，也没有跑过其他内存配置。里面甚至还有一个过于保守的内存guard，默认被他关掉了，因为会误报可用空间。

真正值得记住的是他修bug的思路：本地大模型不是模型能跑就行，而是缓存、恢复、淘汰、打断每一条路径都要稳定。只要prompt里有一点点每轮都变的东西，只要打断时少写一轮回复，只要磁盘里混进无法恢复的checkpoint，用户体验就会从"接近零延迟"跌回"泡杯咖啡等结果"。

如果你也在Mac上跑Qwen 3.5或类似的hybrid MoE，并且被cold prefill折磨，不妨先看看这三个地方。很可能你已经踩到了同样的坑，只是还没意识到是缓存出了问题。

*来源：mrzk.io*
