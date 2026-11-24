---
title: 智谱发布 GLM-5.4：28 层循环跑两遍，750B 参数叫板 2–3T 模型
published: '2026-11-24'
updated: '2026-11-24'
category: 资讯
series: 资讯
draft: false
tags:
- 智谱
- GLM-5.4
- Loop Transformer
- 大模型
- 编程助手
lang: zh-CN
description: 智谱发布首个 Loop Transformer 旗舰模型 GLM-5.4：750B 参数、28 层循环两遍，声称达到 2–3T 级模型水平，已向 Coding Plan 用户开放；但旗舰基准尚未公布，权重与通用 API 也还在路上。
source_urls:
  - https://z.ai/blog/glm-5.4
  - https://venturebeat.com/technology/z-ais-glm-5-4-aims-to-match-models-up-to-four-times-its-size-by-running-28-layers-twice
  - https://decrypt.co/383851/chinas-zai-new-ai-model-glm-think-like-four-times-size
image: https://images.echohaoran.top/my-blog/cover-wide-glm-5-4-loop-transformer-20261124.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-glm-5-4-loop-transformer-20261124.png
image_square: https://images.echohaoran.top/my-blog/cover-square-glm-5-4-loop-transformer-20261124.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-glm-5-4-loop-transformer-20261124.png
---

2026 年 11 月 23 日，智谱（Z.ai）发布旗舰模型 GLM-5.4。这是该公司首个采用 Loop Transformer 架构的旗舰模型：它把 GLM-5 基座模型的 28 层共享权重循环执行两轮，在参数量不变的情况下获得更深的推理。模型规模约为 750B 参数，智谱称其智能水平达到 2–3T 级模型效果。发布当天，模型已向 GLM Coding Plan 全量用户开放，同步上线 ZCode、Trae、WorkBuddy、Qoder 等编码平台。

## Loop Transformer 是什么

标准 Transformer 里，每一层在一次前向传播中只跑一遍。Loop Transformer 则让一组权重共享的层多次迭代，逐轮打磨上一遍输出的隐藏状态。GLM-5.4 的做法是：取 GLM-5 基座的 28 层，跑两遍，相当于用 28 层权重的参数量，得到 56 层的计算深度。这个思路可以追溯到 2018 年的 Universal Transformer，近期又有多家实验室重新拾起。值得注意的是，这是 11 月 20 日 Thinking Machines Lab 的 Inkling 2 Mini 之后，一周内出现的第二个循环 Transformer 模型。

```mermaid
flowchart LR
    A[输入 hidden state] --> B[28 层共享权重 · 第 1 遍]
    B --> C[门控写回残差流]
    C --> D[28 层共享权重 · 第 2 遍]
    D --> E[复用第 1 遍 KV 缓存 + 滑动窗口]
    E --> F[输出：更深的网络，参数量不变]
```

![两座层堆对比示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-glm-5-4-loop-transformer-20261124-01.png)

*示意图。循环不是把模型做大，而是把同一组层再跑一遍。*

智谱没有从零训练一个循环模型。官方博客写道，从零预训练的循环模型在同等算力下仍落后于非共享架构，因此 GLM-5.4 是把已经预训练好的 GLM-5 基座通过继续训练改造成循环结构。架构先在 1B、4B、30B 和 750B 四种规模的基座上做过验证。

要把循环做到 750B 规模，有三个工程关口要过。智谱在博客里列了三项改动：一是逐 token 门控，控制每一遍写回残差流的量，避免隐藏状态范数在多轮迭代中失控，第一遍谨慎写回、第二遍完整写回；二是混合 KV 缓存，第二遍复用第一遍的稀疏 KV，只为自己保留一个滑动窗口的新 KV，额外循环只多花一个窗口的显存，而不是整份上下文缓存；三是稀疏索引复用，第二遍直接沿用第一遍的稀疏注意力索引，不再重复建索引。这三项合起来，是它能在 1M 上下文下保持速度的前提：官方称非高峰可达 200 tokens/秒，高峰 70–80 tokens/秒——这是厂商自报数字。

## 唯一有对照组的数据来自 30B 模型

GLM-5.4 旗舰本身没有公布任何基准分数。发布里唯一带对照组的定量结果，来自一个 30B 的同参数消融实验：循环版与非循环版在同样参数量下对比，循环版多花约 10% 的总训练算力，五项基准全部更高，同时输出更短。

| 基准 | 非循环基线 | 循环版（+Loop） | 提升 |
| --- | ---: | ---: | ---: |
| AIME25 | 19.17 | 30.42 | +11.25 |
| GPQA-Diamond | 47.58 | 56.26 | +8.68 |
| AA-LCR | 40.33 | 47.67 | +7.34 |
| MMLU-Pro | 71.65 | 75.05 | +3.40 |

数学与科学推理上的提升最大，输出平均缩短约 10–14%，智谱的解读是：部分推理从写出来的思维链，挪进了循环带来的隐式深度里。但要分清两件事：这张表测的是 30B 试验模型，不是 750B 的 GLM-5.4；「达到 2–3T 级模型水平」是智谱对旗舰的主张，目前没有任何独立评测佐证。Artificial Analysis、ARC Prize、LMArena、SWE-bench 等机构的榜单截至发稿仍停在 GLM-5.3。Hacker News 上的讨论帖当天冲到 1,084 分、351 条评论，热度不低，但热度不是证据。

## 泛 Coding：从写代码扩到视频、游戏与 CAD

GLM-5.4 新增视觉能力，模型列表标注「1M」与「视觉」，支持 1M token 上下文，最长输出 128K tokens。智谱把这次发布定位为「泛 Coding」的起点：代码不再只服务软件开发，而是成为视频、游戏、3D 着色器与 CAD 建模等任务的执行层。官方演示包括一段自述旁白的 Hello World 音乐视频、FreeCAD 里的六轴机械臂、一个带物理、地图与战斗系统的完整游戏，以及用几何与自定义 GLSL 着色器生成的交互式 3D 观鸟场景。

使用方式上，模型随 GLM Coding Plan（Lite 起价 18 美元/月）提供，在 ZCode 与 Z.ai Chat 中可用，模型名按工具而异：

```bash
# Claude Code 中选用（1M 上下文）
glm-5.4[1m]

# 其他支持的工具中选用
glm-5.4
```

ZCode 同日发布 4.0.0 版，预置 GLM-5.4，覆盖 macOS、Windows 与 Linux（beta）。Coding Plan V2、V3 及团队版用户使用 GLM-5.4 的额度提升至 1.5 倍；按信用消耗算，GLM-5.4 每 token 比 GLM-5.3 便宜约 33%（输出倍率从 24 降到 16）。但有两个「还没」：通用 API 要等安全评估完成后才开放，模型权重计划在完成必要安全加固后以负责任的方式开源。Simon Willison 11 月 24 日实测后证实，目前只能通过 Coding Plan 订阅调用，常规 API 走不通，开放权重也没有；他为此写了一个 llm-glm 插件，用鹈鹕 SVG 生成做了对比，认为画质与 GLM-5.3 相近。

![编程场景扩展示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-glm-5-4-loop-transformer-20261124-02.png)

*示意图。泛 Coding 把代码从软件开发扩到视频、游戏、3D 与机械设计。*

## 争议与未证实之处

先说官方自己承认的局限：模型有时会陷入过长的「马拉松式思考」循环。智谱称这种额外自我纠正仍能提升准确率，但对使用者来说，这意味着长推理任务可能更慢、更贵。

再说数字的口径。发布里「2–3T 级」没有说明测量方式，博客中的两张图表是无可读数值的扁平图片。第三方复核也还缺席：11 月 22 日刚提交的一篇单作者论文《Loop-Count Schedules in Looped Transformers》在 46M–110M 的小模型上测得，循环在同等算力下只能恢复约 24–35% 的真实深度收益——规模差了四个数量级，不能直接反驳 750B 的发布，但它是目前唯一一份关于该机制的实测记录，方向与宣传相反。结论应留给旗舰基准出炉之后。

![放大镜与榜单示意图（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-glm-5-4-loop-transformer-20261124-03.png)

*示意图。旗舰的性能主张目前只有厂商自己的说法，缺少独立基准对照。*

## 不同读者怎么用这组信息

已经订阅 Coding Plan 的开发者，可以直接在 ZCode、Claude Code 或 Z.ai Chat 里把模型名设为 `glm-5.4`（Claude Code 里是 `glm-5.4[1m]`）试用，重点看两点：视觉编码任务是否真比 GLM-5.3 稳，以及长推理会不会触发马拉松式思考。额度上，同样订阅下可用量比 GLM-5.3 多一半，试错成本更低。

还在观望的读者，不必为「2–3T 级」这个说法做采购决策。等三样东西：通用 API 的定价、开放权重的自托管硬件要求、以及 Artificial Analysis 或 LMArena 这类独立评测的 GLM-5.4 分数。在此之前，30B 消融表是唯一可引用的硬数字，而且它证明的是架构方向，不是旗舰实力。

关注模型架构的读者，可以把 GLM-5.4 和 Inkling 2 Mini 放在一起看：循环 Transformer 正在从论文概念变成旗舰产品的共同选择，但两条路线都还在回答同一个问题——省下来的参数，到底能换回多少真实深度。

## 参考来源

- Z.ai，《[GLM-5.4: Toward Generalized Coding with Our First Loop Transformer](https://z.ai/blog/glm-5.4)》，2026 年 11 月 23 日，官方发布博客，含架构说明与 30B 消融数据。
- VentureBeat，《[Z.ai's GLM-5.4 aims to match models up to four times its size by running 28 layers twice](https://venturebeat.com/technology/z-ais-glm-5-4-aims-to-match-models-up-to-four-times-its-size-by-running-28-layers-twice)》，2026 年 11 月 23 日。
- Decrypt，《[China's Z.ai Says Its New AI Model Can Think Like One Four Times Its Size](https://decrypt.co/383851/chinas-zai-new-ai-model-glm-think-like-four-times-size)》，2026 年 11 月 23 日。
- Simon Willison，《Z.ai releases GLM-5.4, its first looped transformer model》，2026 年 11 月 24 日实测，见 AIHOT 事项页：https://aihot.news/items/v355zd1rteoz5jcwvhklvmeyq
