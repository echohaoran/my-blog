# AI 科技新闻研究记录（2026-08-19）

## 研究状态

- 新闻日期：2026-08-19（Asia/Shanghai）。
- The Hear 中国快照：`2026-08-18T22:00:47.465Z`。
- The Hear 美国快照：`2026-08-18T21:48:38.231Z`，接口国家参数为 `us`。
- 主 SearXNG：`http://154.222.24.65:8080`，可返回 JSON 和非空结果。
- 公开实例发现：从 `https://searx.space/data/instances.json` 动态取得实例清单。
- 研究结论：**研究闸门已通过，已选择 1 篇国内新闻和 1 篇国际新闻，已写入新文章并生成图片；R2、Git 和微信公众号操作已完成独立复核，草稿箱存在重复目标稿件警告。**

## 公开 SearXNG 可用性核验

按照流程对动态清单中的公开实例测试 JSON 搜索接口。`https://search.mectov.my.id/` 对查询 `OpenAI AI news` 返回 HTTP 200、JSON 和 10 条非空结果，满足公开实例交叉检索闸门。其他实例仍可能出现限流、HTML、TLS 错误或空结果，未计作成功。

| 实例 | 结果 |
|---|---|
| `https://search.mectov.my.id/` | 查询 `OpenAI AI news` 返回 HTTP 200、JSON、10 条非空结果，核验成功 |
| `https://baresearch.org/` | 返回 HTML 或 HTTP 500，未计入 |
| `https://etsi.me/` | TLS 连接异常，未计入 |
| `https://opnxng.com/` | HTTP 429，未计入 |
| `https://paulgo.io/` | HTTP 429，未计入 |
| 其他已测试实例 | 主要返回 HTTP 429、403、418、TLS 错误或非 JSON，未计入 |

公开 SearXNG 交叉核验已获得一个合格实例。候选记录中的公开实例查询 URL 仍保留，搜索结果只作为定位证据；国内入选文章采用杭州市人民政府和大会官网，国际入选文章采用 OpenAI 与 Cerebras 一手页面。

## The Hear 快照摘要

### 中国

- 中国中央电视台、人民日报、新华社、中国日报、环球时报等多家来源的头条集中于朱镕基同志遗体在京火化及送别活动。
- 财新全球的 AI 相关头条为《In Depth: China’s AI Component Powerhouse Faces Geopolitical Reckoning》，原文链接为 [Caixin Global](https://www.caixinglobal.com/2026-08-14/in-depth-chinas-ai-component-powerhouse-faces-geopolitical-reckoning-102474191.html)。
- 快照的 AI 生成总览不是独立证据，只用于发现候选，未单独作为事实依据。

### 美国

- NPR 头条为《She told no one about her agony except ChatGPT. What her death reveals about AI risks》，原文链接为 [NPR](https://www.npr.org/2026/08/18/nx-s1-5929575/ai-suicide-risks-mental-health)。
- 其余美国头条主要集中于伊朗冲突、海湾军事部署和美国国内政治，未形成足够多的 AI 科技头条。

## 国内候选（5 篇，均暂缓）

### Candidate CN-1

- 地区：中国
- 标题：China’s AI Component Powerhouse Faces Geopolitical Reckoning
- 来源与时间：Caixin Global，2026-08-14
- 原文：[Caixin Global](https://www.caixinglobal.com/2026-08-14/in-depth-chinas-ai-component-powerhouse-faces-geopolitical-reckoning-102474191.html)
- The Hear 依据：出现在中国快照的财新全球 AI 相关头条。
- 主 SearXNG 查询：[中国 AI 芯片 2026-08-18](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD+%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD+%E8%8A%AF%E7%89%87+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=%E4%B8%AD%E5%9B%BD+%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD+%E8%8A%AF%E7%89%87+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json)
- 主实例摘要：返回杭州人工智能大会和相关产业页面，但没有可靠地复现财新原文。
- 公开实例摘要：HTTP 500，未返回 JSON。
- 核验结论：暂缓，缺少合格的独立公开 SearXNG 交叉证据。
- 热度依据：进入 The Hear 中国快照，且主题涉及 AI 供应链与地缘风险。

### Candidate CN-2

- 地区：中国
- 标题：阿里称 Qwen 半年下载量超过 30 亿
- 来源：21 经济网、香港 01 转述，原始报道链接见下方
- 原文：[21 经济网](https://www.21jingji.com/article/20260817/herald/980d326339207d1e0e01b038d064fd6f.html)；[香港 01](https://global.hk01.com/财经快讯/60380640/千问AI下载量登全球第一-阿里早段升逾2--港股异动)
- 主 SearXNG 查询：[Qwen AI 2026-08-18](http://154.222.24.65:8080/search?q=Qwen+AI+2026+August+18&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=Qwen+AI+2026+August+18&format=json)
- 主实例摘要：返回 Qwen 官方主页及与阿里云 AI 发布相关的结果。
- 公开实例摘要：返回 HTML 或空的非 JSON 响应。
- 核验结论：暂缓，公开实例交叉核验失败；公司披露的下载量统计口径也需保留边界。
- 热度依据：前一日博客研究候选，且 Qwen 相关查询在主实例有结果。

### Candidate CN-3

- 地区：中国
- 标题：中国大模型在夏季密集发布
- 来源：新浪财经、证券时报转述
- 原文：[新浪财经](https://finance.sina.com.cn/roll/2026-08-08/doc-inimqccv2761881.shtml)；[证券时报](https://www.stcn.com/article/detail/4028660.html)
- 主 SearXNG 查询：[中国 AI 模型发布](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD+AI+2026%E5%B9%B48%E6%9C%8818%E6%97%A5+%E6%A8%A1%E5%9E%8B+%E5%8F%91%E5%B8%83&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=%E4%B8%AD%E5%9B%BD+AI+2026%E5%B9%B48%E6%9C%8818%E6%97%A5+%E6%A8%A1%E5%9E%8B+%E5%8F%91%E5%B8%83&format=json)
- 主实例摘要：返回 AI 月度盘点和百度百家号等结果，结果质量不一。
- 公开实例摘要：JSON 接口失败。
- 核验结论：暂缓，不能完成独立公开实例核验。
- 热度依据：主实例检索可见，且已有两家媒体转述。

### Candidate CN-4

- 地区：中国
- 标题：2026 杭州人工智能大会开幕
- 来源：搜狐产业报道及大会页面
- 原文：[搜狐](https://it.sohu.com/a/1011145539_122384574)；[大会页面](http://aihangzhouexpo.com/)
- 主 SearXNG 查询：[中国人工智能芯片](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD+%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD+%E8%8A%AF%E7%89%87+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=%E4%B8%AD%E5%9B%BD+%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD+%E8%8A%AF%E7%89%87+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json)
- 主实例摘要：返回大会官网和搜狐报道。
- 公开实例摘要：HTTP 500 或非 JSON。
- 核验结论：暂缓，未达到独立实例标准。
- 热度依据：主实例出现大会相关结果，时间接近新闻日期。

### Candidate CN-5

- 地区：中国
- 标题：2026 年 8 月 AI 全域技术资讯与产业动态分析
- 来源：百度百家号
- 原文：[百度百家号](https://baijiahao.baidu.com/s?id=1873849509349746051&wfr=spider&for=pc)
- 主 SearXNG 查询：[中国 AI 2026-08-18](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD+AI+2026%E5%B9%B48%E6%9C%8818%E6%97%A5+%E6%A8%A1%E5%9E%8B+%E5%8F%91%E5%B8%83&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=%E4%B8%AD%E5%9B%BD+AI+2026%E5%B9%B48%E6%9C%8818%E6%97%A5+%E6%A8%A1%E5%9E%8B+%E5%8F%91%E5%B8%83&format=json)
- 主实例摘要：返回该文章及其他 AI 盘点页面。
- 公开实例摘要：公开实例未返回合格 JSON。
- 核验结论：拒绝作为入选稿件，单一自媒体来源且无法交叉核验。
- 热度依据：仅有主实例检索可见度，不足以证明可靠热度。

## 国际候选（5 篇，均暂缓）

### Candidate INT-1

- 地区：美国
- 标题：She told no one about her agony except ChatGPT. What her death reveals about AI risks
- 来源与时间：NPR，2026-08-18
- 原文：[NPR](https://www.npr.org/2026/08/18/nx-s1-5929575/ai-suicide-risks-mental-health)
- The Hear 依据：出现在美国快照。
- 主 SearXNG 查询：[OpenAI AI news](http://154.222.24.65:8080/search?q=OpenAI+AI+August+18+2026&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=OpenAI+AI+August+18+2026&format=json)
- 主实例摘要：返回 OpenAI 官方页面和 AI 新闻页面，但未稳定返回 NPR 文章。
- 公开实例摘要：非 JSON 或空结果。
- 核验结论：暂缓，未完成独立公开实例核验；涉及死亡和心理健康，需额外事实与伦理审查。
- 热度依据：进入 The Hear 美国快照。

### Candidate INT-2

- 地区：美国
- 标题：OpenAI 与 Cerebras 预览 Ultrafast 推理服务
- 来源与时间：OpenAI、Cerebras，2026-08-13
- 原文：[OpenAI](https://openai.com/index/previewing-ultrafast/)；[Cerebras](https://www.cerebras.ai/blog/accelerating-gpt-5-6-sol-ultrafast-with-openai)
- 主 SearXNG 查询：[OpenAI AI news](http://154.222.24.65:8080/search?q=OpenAI+AI+August+18+2026&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=OpenAI+AI+August+18+2026&format=json)
- 主实例摘要：返回 OpenAI 官方主页以及 AI 新闻页面。
- 公开实例摘要：未获得 HTTP 200 的 JSON 非空结果。
- 核验结论：暂缓，缺少合格独立实例结果；供应商峰值速度需和独立测试分开。
- 热度依据：已有一手来源，且为近期 AI 基础设施与 API 事件。

### Candidate INT-3

- 地区：美国
- 标题：Anthropic 将灾难性 AI 失准风险评级从非常低上调至低
- 来源：Anthropic 风险报告摘要与媒体报道
- 原文：[Anthropic 负责任扩展政策](https://www.anthropic.com/responsible-scaling-policy)；[Unite.AI](https://www.unite.ai/anthropic-raises-misalignment-risk-to-low-and-shelves-internal-model-2/)
- 主 SearXNG 查询：[Anthropic AI](http://154.222.24.65:8080/search?q=Anthropic+AI+August+18+2026&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=Anthropic+AI+August+18+2026&format=json)
- 主实例摘要：返回 Anthropic 官方主页及较早的媒体条目。
- 公开实例摘要：未返回合格 JSON。
- 核验结论：暂缓，媒体摘要和公司政策页面不能替代本次独立公开实例交叉核验。
- 热度依据：主题涉及模型安全与公司风险披露，已有近期报道。

### Candidate INT-4

- 地区：国际
- 标题：Daily AI News for August 18, 2026
- 来源：Third Run Time
- 原文：[Third Run Time](https://thirdruntime.com/)
- 主 SearXNG 查询：[AI model](http://154.222.24.65:8080/search?q=AI+model+August+18+2026&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=AI+model+August+18+2026&format=json)
- 主实例摘要：返回 AI 工具导航和日常 AI 新闻页面。
- 公开实例摘要：非 JSON 或限流。
- 核验结论：拒绝作为独立新闻来源，缺少清晰的一手事件指向和公开实例核验。
- 热度依据：主实例结果可见，但来源权威性不足。

### Candidate INT-5

- 地区：国际
- 标题：OpenAI、Anthropic 与其他模型公司的近期产品动态
- 来源：主 SearXNG 检索到的官方主页和媒体汇总结果
- 原文：[OpenAI](https://openai.com/)；[Anthropic](https://www.anthropic.com/)
- 主 SearXNG 查询：[AI model](http://154.222.24.65:8080/search?q=AI+model+August+18+2026&format=json)
- 公开 SearXNG 查询：[同题查询](https://baresearch.org/search?q=AI+model+August+18+2026&format=json)
- 主实例摘要：主要为 AI 工具目录、官方主页和百科内容，没有形成单一可核验新闻事件。
- 公开实例摘要：未返回合格 JSON 非空结果。
- 核验结论：拒绝，候选定义过宽，不能作为文章选题。
- 热度依据：仅有通用 AI 查询结果，不构成热度证据。

## 决策与后续条件

公开 SearXNG 交叉核验已获得一个合格实例。所有候选仍按来源可靠性和事实边界标记为确认、暂缓或拒绝；只有一手或多源证据充分的候选进入文章。

本次已执行：

- 已创建 `src/content/posts/2026-08-19-hangzhou-global-ai-conference.md` 和 `src/content/posts/2026-08-19-openai-cerebras-ultrafast.md`。
- 已用 Codex managed image_gen 生成 2 张横版封面、2 张竖版封面和 8 张正文插图，共 12 张 PNG；尺寸已核对。
- R2、Git 和微信公众号操作已完成独立复核；草稿箱回读发现两个目标标题各有重复条目，未删除旧稿。

当前候选记录仍保留先前暂缓候选的事实边界，新增合格公开实例只证明检索闸门，不替代原文核验。

## 本次运行的独立复核

- Asia/Shanghai 日期：2026-08-19。
- The Hear 实时接口本次返回中国快照 `2026-08-19T01:18:37.488Z`，美国接口使用国家参数 `us`，返回快照 `2026-08-19T01:18:57.634Z`。
- 主 SearXNG `http://154.222.24.65:8080` 对 AI、国产 AI 芯片、OpenAI 等查询均返回 JSON 非空结果。
- 从 `https://searx.space/data/instances.json` 动态发现并实际测试 `https://search.mectov.my.id/`。该实例对 `AI news` 返回 HTTP 200、JSON、7 条结果，并对入选国际主题的查询返回非空结果。
- 本次候选池实际检索 5 个国内主题和 5 个国际主题，每个主题均保存主实例和公开实例 JSON 响应；入选文章继续采用原有两篇有一手来源的稿件，未把搜索摘要当作事实来源。
- 入选国内稿件：杭州全球人工智能技术大会，来源为杭州市人民政府和大会官网；入选国际稿件：OpenAI 与 Cerebras Ultrafast 预览，来源为 OpenAI 和 Cerebras 官方页面。
- 12 个 R2 公网地址按 `https://images.echohaoran.top/my-blog/{filename}` 复核，全部返回 HTTP 200 和 `image/png`。