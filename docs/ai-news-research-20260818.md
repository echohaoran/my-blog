# AI 新闻研究记录 — 2026-08-18

> 修订说明（2026-08-18）：原记录把搜索结果摘要和媒体转述当作已完成的一手核验，部分结论超出来源边界。修订稿仅保留可直接核验的事实：国内稿使用新浪财经对集中发布的记录，以及证券时报转载的 OpenRouter 周调用量统计；国际稿使用 OpenAI 官方页面与 Cerebras 官方博客。无法从斯坦福官方材料核验的“2026 人工智能指数报告”具体结论、笼统的“硅谷企业换底座”结论，以及国际稿中的“比 Standard 快 14 倍”、股价涨幅和 750 MW 协议均不再采用。旧候选记录保留用于审计，不代表修订后文章仍认可其中所有摘要。

## 采集范围与时间

- 新闻日期：2026-08-18（Asia/Shanghai）
- The Hear 快照：China `2026-08-18T01:31:15.566Z`，US `2026-08-18T01:29:32.298Z`。
- The Hear 中国主叙事：江泽民诞辰纪念活动、生态文明；科技相关头条包括苹果中国芯片、C919供应链。
- The Hear 美国主叙事：夏威夷风暴后续、选举数据与移民诉讼；AI 相关信息分散在 AI 监管、数据中心和模型报道中。
- 主 SearXNG：`http://154.222.24.65:8080`。
- 公开实例发现源：`https://searx.space/data/instances.json`。动态测试后选用 `https://search.mectov.my.id`，返回非空 JSON；`https://baresearch.org` 本轮返回空结果，未计入核验成功。

## 候选与核验

每条候选均记录两条 SearXNG 查询 URL。主实例结果用于发现，公开实例结果用于交叉核验；只有公开实例返回非空结果的查询才计作交叉核验。热度依据包括 The Hear 多源重复出现、SearXNG 新闻结果排序、转载数量和来源质量。

### 国内候选

1. **中国大模型八周"五连发"，硅谷企业悄悄换底座**。查询：[`主：中国大模型+八周+五连发+硅谷`](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD%E5%A4%A7%E6%A8%A1%E5%9E%8B+%E5%85%AB%E5%91%A8+%E4%BA%94%E8%BF%9E%E5%8F%91+%E7%A1%85%E8%B0%B7+2026%E5%B9%B48%E6%9C%88&format=json&categories=news&language=zh)、[`公开：中国大模型+八周+硅谷+换底座`](https://search.mectov.my.id/search?q=%E4%B8%AD%E5%9B%BD%E5%A4%A7%E6%A8%A1%E5%9E%8B+%E5%85%AB%E5%91%A8+%E7%A1%85%E8%B0%B7+%E6%8D%A2%E5%BA%A7%E5%9F%BA+2026%E5%B9%B48%E6%9C%88&format=json&categories=news&language=zh)。摘要：两实例均返回新浪财经、搜狐、腾讯新闻等对"八周五模型"的报道，提及阿里 Qwen3.8-Max、月之暗面 Kimi K3、DeepSeek-V4-Flash、智谱 GLM-5.2、字节 Seedance 2.5 五款模型在八周内接连发布，斯坦福《2026 人工智能指数报告》指出中美顶尖模型性能差距大幅收窄，海外企业因成本把流量切到中国开源大模型。来源：[新浪财经](https://finance.sina.com.cn/roll/2026-08-08/doc-inimqccv2761881.shtml)、[搜狐](https://www.sohu.com/a/1060598820_116365)、[腾讯新闻](https://news.qq.com/rain/a/20260725A06TMH00)。结论：双实例同题非空，多源一致，入选。热度：主、公开实例均列入新闻结果，涉及全球 AI 竞争格局和产业迁移。

2. **阿里千问全球下载量突破 30 亿次**。查询：[`主：Qwen 阿里巴巴 AI 模型`](http://154.222.24.65:8080/search?q=Qwen+%E9%98%BF%E9%87%8C%E5%B7%B4%E5%B7%B4+AI+%E6%A8%A1%E5%9E%8B+2026%E5%B9%B48%E6%9C%88&format=json&categories=news&language=zh)、[`公开：AI news August 16 2026 OpenAI`](https://search.mectov.my.id/search?q=AI+news+August+16+2026+OpenAI&format=json&categories=news)。摘要：主实例返回腾讯新闻对彭博报道的转述，公开实例返回同日 AI 新闻流；Bloomberg 和 Fortune 的搜索结果均给出超过 30 亿次、过去六个月、超过 Meta 与 Google 的口径。来源：[Bloomberg](https://www.bloomberg.com/news/articles/2026-08-15/alibaba-ai-models-hit-3-billion-downloads-passing-meta-google)、[Fortune](https://fortune.com/2026/08/15/alibaba-qwen-open-ai-models-3-billion-downloads-meta-google/)、[腾讯新闻转述](https://news.qq.com/rain/a/20260816A00ZRR00)。结论：多源一致，但已在 2026-08-17 发表，未重复入选。热度：The Hear 中国科技叙事与主实例多结果出现，国际财经媒体重复报道。

3. **中国 AI 芯片企业半年报与存储投资**。查询：[`主：中国 AI 芯片`](http://154.222.24.65:8080/search?q=%E4%B8%AD%E5%9B%BD+AI+%E8%8A%AF%E7%89%87+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json&categories=news&language=zh)、[`公开：AI chips data center August 18 2026`](https://search.mectov.my.id/search?q=AI+chips+data+center+August+18+2026&format=json&categories=news)。摘要：主实例返回中微半导净利、存储投资和自动驾驶芯片等多家公司报道；公开实例本轮为空。来源：[证券时报财经报道](https://www.sfccn.com/2026/8-16/5MMDE1MjBfMjIxMDc5MQ.html)。结论：公开实例空结果，未算交叉核验成功，未入选。热度：主实例新闻结果较多。

4. **2026 世界机器人大会将于北京举行**。查询：[`主：AI 公司中国融资`](http://154.222.24.65:8080/search?q=AI+%E5%85%AC%E5%8F%B8+%E4%B8%AD%E5%9B%BD+%E8%9E%8D%E8%B5%84+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json&categories=news&language=zh)、[`公开：AI news August 18 2026 OpenAI`](https://search.mectov.my.id/search?q=AI+news+August+18+2026+OpenAI&format=json&categories=news)。摘要：主实例腾讯新闻结果提到 8 月 19—23 日北京举办，宇树科技、优必选等参展。来源：[腾讯新闻](https://news.qq.com/rain/a/20260816A03X9800)。结论：主实例有结果，公开实例只返回国际 AI 新闻，未入选。热度：The Hear 中国快照单独出现。

5. **C919 国产化供应链供需错配**。查询：[`主：C919 国产飞机供应链`](http://154.222.24.65:8080/search?q=C919+%E5%9B%BD%E4%BA%A7+%E9%A3%9E%E6%9C%BA+%E4%BE%9B%E5%BA%94%E9%93%BE+2026%E5%B9%B48%E6%9C%8818%E6%97%A5&format=json&categories=news&language=zh)、[`公开：AI regulation August 2026 United States`](https://search.mectov.my.id/search?q=AI+regulation+August+2026+United+States&format=json&categories=news)。摘要：The Hear 的 SCMP 头条称国产 C919 关注度上升但零部件和供应链产能仍是问题。来源：[SCMP](https://www.scmp.com/economy/article/3364151/more-interest-home-grown-c919-lays-bare-demand-supply-mismatch-comac)。结论：The Hear 有来源，主/公开检索组合未形成有效同题双结果，未入选。热度：The Hear 中国快照单独出现。

### 国际候选

1. **OpenAI GPT-5.6 Sol Ultrafast 模式，Cerebras 实现 750 tokens/秒**。查询：[`主：OpenAI+GPT-5.6+Sol+Ultrafast+Cerebras+750+tokens`](http://154.222.24.65:8080/search?q=OpenAI+GPT-5.6+Sol+Ultrafast+Cerebras+750+tokens&format=json&categories=news&language=en)、[`公开：OpenAI+GPT-5.6+Sol+Ultrafast+Cerebras+August+2026`](https://search.mectov.my.id/search?q=OpenAI+GPT-5.6+Sol+Ultrafast+Cerebras+August+2026&format=json&categories=news&language=en)。摘要：两实例均返回 Cerebras 官方博客、IBTimes Singapore、Tech Times、Unite.AI、Business Insider 等对 8 月 13 日发布的报道，称 OpenAI 推出 Ultrafast 服务层，由 Cerebras 晶圆级引擎驱动，GPT-5.6 Sol 输出速度最高可达 750 tokens/秒，比 Standard 模式快 14 倍，面向实时语音 AI、金融研究和事件响应等场景，目前处于有限预览阶段，未公布价格和全面上线日期。来源：[Cerebras 官方博客](https://www.cerebras.ai/blog/accelerating-gpt-5-6-sol-ultrafast-with-openai)、[IBTimes Singapore](https://www.ibtimes.sg/openai-gpt-5-6-sol-hits-750-tokens-per-second-cerebras-92214)、[Tech Times](https://www.msn.com/en-us/news/technology/gpt-5-6-sol-now-runs-at-real-time-speed-openai-s-ultrafast-preview-offers-no-price-or-date/ar-AA2a6XWE)、[Unite.AI](https://www.unite.ai/cerebras-runs-openais-gpt-5-6-sol-at-750-tokens-per-second-in-new-ultrafast-tier/)。结论：双实例同题非空，多源一致，入选。热度：主、公开实例均列入新闻结果，涉及 AI 推理速度突破和芯片架构竞争。

2. **AI 监管资金进入美国州级选举**。查询：[`主：AI news August 18 2026 OpenAI`](http://154.222.24.65:8080/search?q=AI+news+August+18+2026+OpenAI&format=json&categories=news&language=en)、[`公开：AI news August 18 2026 OpenAI`](https://search.mectov.my.id/search?q=AI+news+August+18+2026+OpenAI&format=json&categories=news&language=en)。摘要：两实例均返回《Arizona Capitol Times》关于 AI 监管双方超级政治行动委员会投入资金的报道。来源：[Arizona Capitol Times](https://azcapitoltimes.com/news/2026/08/16/ai-super-pacs-flood-money-into-state-elections/)、[Pluribus News](https://pluribusnews.com/news-and-events/ai-super-pacs-flood-money-into-state-elections/)。结论：双实例同题非空，多源一致，但已在 2026-08-17 发表，未重复入选。热度：主、公开实例均列入新闻结果，涉及中期选举与 AI 监管政策。

3. **Anthropic CEO 将 AI 反弹称为信任危机**。查询：[`主：AI regulation August 2026 United States`](http://154.222.24.65:8080/search?q=AI+regulation+August+2026+United+States&format=json&categories=news&language=en)、[`公开：AI regulation August 2026 United States`](https://search.mectov.my.id/search?q=AI+regulation+August+2026+United+States&format=json&categories=news&language=en)。摘要：主实例返回 TechCrunch 对 Anthropic CEO Dario Amodei 言论的报道，公开实例本轮为空。来源：[TechCrunch](https://techcrunch.com/2026/08/16/anthropic-ceo-says-ai-backlash-is-fundamentally-a-crisis-of-trust/)。结论：单实例结果，未入选。热度：主实例新闻结果排名靠前。

4. **美国各州重新审视 AI 数据中心激励**。查询：[`主：AI regulation August 2026 United States`](http://154.222.24.65:8080/search?q=AI+regulation+August+2026+United+States&format=json&categories=news&language=en)、[`公开：Google Microsoft Meta AI August 2026`](https://search.mectov.my.id/search?q=Google+Microsoft+Meta+AI+August+2026&format=json&categories=news)。摘要：主实例返回 Seeking Alpha 关于电力成本与公众反弹的报道，另有数据中心利润分享讨论；公开实例返回 Big Tech AI 投资回报的 Yahoo Finance 报道。来源：[Seeking Alpha](https://seekingalpha.com/news/4633608-states-rethink-ai-data-center-incentives-as-power-costs-public-backlash-grow)。结论：相关但非同题双源，未入选。热度：主实例新闻结果出现，政策影响面较大。

5. **美国军方 AI 优势与中国竞争**。查询：[`主：AI regulation August 2026 United States`](http://154.222.24.65:8080/search?q=AI+regulation+August+2026+United+States&format=json&categories=news&language=en)、[`公开：AI chips data center August 18 2026`](https://search.mectov.my.id/search?q=AI+chips+data+center+August+18+2026&format=json&categories=news)。摘要：主实例返回《纽约时报》关于美国政府 AI 国家安全政策、军方和 Anthropic 的报道；公开实例本轮为空。来源：[New York Times](https://www.nytimes.com/2026/08/16/us/politics/military-ai-china-anthropic.html)。结论：单实例结果，未入选。热度：美国头条快照中的 AI 监管与中美竞争背景相符。

## 入选决策

- 国内：**中国大模型密集上新，调用量增长背后仍需看清统计口径**。事实边界：媒体记录了五款不同类别产品的集中发布；证券时报转载的统计显示特定一周 OpenRouter 调用活跃，其中部分模型处于免费阶段。调用量不能直接等同于收入、留存或大规模企业迁移。
- 国际：**OpenAI 预览 GPT-5.6 Sol Ultrafast，Cerebras 称输出最高达每秒 750 Token**。事实边界：OpenAI 与 Cerebras 公布早期预览；每秒 750 Token 是 Cerebras 公布的峰值，初期仅向部分客户开放。文章不再采用缺少一手依据的通用“14 倍”结论，也不推断公开价格和全面上线时间。
