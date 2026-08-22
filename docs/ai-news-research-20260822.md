# AI 科技新闻研究记录（2026-08-22 重做批次）

研究时间：2026-08-22 08:06—08:25（Asia/Shanghai）。The Hear 中国和美国快照均为 `2026-08-22T00:07Z` 左右；英国快照为 `2026-08-22T00:07:36Z`。主 SearXNG 为 `http://154.222.24.65:8080`，独立公开实例为 `https://search.mectov.my.id`。每条候选均实际请求两端 JSON 接口；只有 HTTP 200、可解析 JSON 且 `results` 非空才计为交叉核验支持。

## 去重前置

任务开始时工作区存在用户预先暂存的删除：2026-08-21、2026-08-22 旧文章、旧图片、旧研究/审查记录和旧生成脚本均显示为 staged deletion。未执行 broad reset、未撤销这些删除，也未把旧选题恢复到新稿。旧题目包括宇树 IPO、亚太数据中心、MAZU 气象预警和美国数据中心社区反弹；本批次排除这些事件，改选机器人真实场景验证和英国 Palantir 公共数据合同争议。由于旧文件已被用户暂存删除，正文相似度对比使用 `git show HEAD` 读取旧快照完成。

## The Hear 快照

- 中国快照包含 Global Times 关于北京机器人“双线”活动的报道，核心叙事是世界机器人大会关注应用场景、世界人形机器人运动会测试机器人的承压能力；同时包含 MAZU、TikTok 和中国电动车保值率等候选。MAZU 与前一批重复，排除。
- 英国快照包含 The Economist 关于是否继续使用 Palantir 的评论，以及 New Statesman 关于反 AI 反弹的评论。美国快照继续包含数据中心反弹头条，但该主题与旧稿完全重复，排除。

## 国内候选（5 条）

### 候选 1：北京机器人“双线”活动把机器从展台推向真实场景

- 快照来源：[Global Times：Robot 'double bill' turns Beijing into a proving ground for real-world machines](https://www.globaltimes.cn/page/202608/1368730.shtml)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=China+robot+double+bill+Beijing+proving+ground+real-world+machines&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=China+robot+double+bill+Beijing+proving+ground+real-world+machines&format=json&categories=news)
- 结果：主端 2 条，公开端 1 条；均返回 Global Times 原文。结论：`confirmed`，选入国内稿。文章只采用“应用场景与压力测试并行”的报道事实，不把会议活动扩写成政策成就。

### 候选 2：WRC 展示机器人开始进入工作场景

- 快照关联来源：[经济观察网：机器人请假来出差？WRC上最不像展品的机器人](https://www.eeo.com.cn/2026/0820/1005572.shtml)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=China+WRC+robots+real+world+robot+competition+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=China+WRC+robots+real+world+robot+competition+August+2026&format=json&categories=news)
- 结果：主端 9 条，公开端 16 条；结果包含 Global Times、36Kr 等相关报道。结论：`confirmed`，作为候选 1 的多源补充，不单独成稿。

### 候选 3：TikTok 因儿童隐私案支付 4 亿美元和解金

- 快照来源：[SCMP：TikTok, ByteDance agree to US$400 million settlement](https://www.scmp.com/news/china/diplomacy/article/3364895/tiktok-bytedance-agree-us400-million-settlement-us-over-childrens-privacy-suit)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=TikTok+ByteDance+400+million+settlement+US+children+privacy+China+company&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=TikTok+ByteDance+400+million+settlement+US+children+privacy+China+company&format=json&categories=news)
- 结果：主端 21 条，公开端 25 条；均返回 Channel NewsAsia 等多源结果。结论：`confirmed`，保留为平台治理候选，但因本批次需要 AI 产品/基础设施主线，不选入。

### 候选 4：中国电动车在欧洲的保值率压力

- 快照来源：[Caixin Global：For Chinese EVs in Europe, Success Hinges on Holding Their Value](https://www.caixinglobal.com/2026-08-14/analysis-for-chinese-evs-in-europe-success-hinges-on-holding-their-value-102474196.html)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=Chinese+EV+Europe+residual+value+leasing+depreciation+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=Chinese+EV+Europe+residual+value+leasing+depreciation+August+2026&format=json&categories=news)
- 结果：主端 2 条，公开端 1 条；结果与 2026 年旧报道混杂，未形成对 The Hear 头条的充分当期支持。结论：`insufficient`，排除。

### 候选 5：中国与美国在东南亚竞争 AI 生态伙伴

- 快照来源：[SCMP：Waico vs Pax Silica](https://www.scmp.com/news/china/diplomacy/article/3364853/china-and-us-push-southeast-asia-over-their-ai-blocs-will-it-test-regions-non-alignment)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=China+AI+race+Southeast+Asia+WAICO+Pax+Silica+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=China+AI+race+Southeast+Asia+WAICO+Pax+Silica+August+2026&format=json&categories=news)
- 结果：主端 0 条，公开端 6 条；主端空结果不计为支持。结论：`insufficient`，排除。

## 国际候选（5 条）

### 候选 6：英国争论是否继续使用 Palantir

- 快照来源：[The Economist：Britain would be bonkers to ditch Palantir](https://www.economist.com/leaders/2026/08/20/britain-would-be-bonkers-to-ditch-palantir)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=Britain+Palantir+AI+public+data+contract+debate+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=Britain+Palantir+AI+public+data+contract+debate+August+2026&format=json&categories=news)
- 结果：主端 3 条，公开端 2 条；主端包含 Politico 等关于英国公共合同和本土替代承诺的结果，公开端返回相同议题的独立报道。结论：`confirmed`，选入国际稿。正文区分评论观点、合同事实和推论，不把“继续使用”写成政府已经作出的决定。

### 候选 7：英国反 AI 反弹扩大

- 快照来源：[New Statesman：The anti-AI revolt is here](https://www.newstatesman.com/politics/society/2026/08/the-anti-ai-revolt-is-here)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=UK+anti-AI+revolt+New+Statesman+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=UK+anti-AI+revolt+New+Statesman+August+2026&format=json&categories=news)
- 结果：两端均 HTTP 200、JSON 可解析，但 `results` 均为空。结论：`insufficient`，不计为核验支持。

### 候选 8：AI 生成的极右翼说唱人物被调查

- 快照关联来源：[TBIJ：Danny Bones: the men behind far-right AI rapper revealed](https://www.thebureauinvestigates.com/stories/2026-08-21/revealed-the-music-producer-and-animator-behind-far-right-ai-rapper-danny-bones)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=AI+rapper+far+right+music+producer+UK+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=AI+rapper+far+right+music+producer+UK+August+2026&format=json&categories=news)
- 结果：主端 1 条，公开端 0 条。结论：`insufficient`，排除。

### 候选 9：美国 AI 数据中心遭遇社区反弹

- 快照来源：[Vox：The week the data center backlash exploded](https://www.vox.com/today-explained-newsletter/500158/data-centers-2026-election-texas-ohio-michigan)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=AI+data+center+backlash+United+States+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=AI+data+center+backlash+United+States+August+2026&format=json&categories=news)
- 结果：主端 1 条，公开端 9 条。结论：`confirmed`，但与已删除的 2026-08-22 旧稿同一事件，按去重规则排除。

### 候选 10：乌克兰计划使用 AI 无人机攻击机场

- 快照来源：[Firstpost：Ukraine planned 1,000 AI drones](https://www.firstpost.com/world/ukraine-planned-1000-ai-drones-to-cripple-moscow-airports-as-russia-pounds-kyiv-14039932)
- 主查询：[SearXNG](http://154.222.24.65:8080/search?q=Ukraine+planned+1000+AI+drones+Moscow+airports+August+2026&format=json&categories=news)
- 公开查询：[SearXNG](https://search.mectov.my.id/search?q=Ukraine+planned+1000+AI+drones+Moscow+airports+August+2026&format=json&categories=news)
- 结果：主端 0 条，公开端 5 条；主端空结果且公开结果主要为转载，未达到双端独立支持。结论：`insufficient`，排除。

## 选题结论

- 国内入选：**北京机器人“双线”活动把机器从展台推向真实场景**。采用 Global Times、经济观察网和 The Hear 中国快照。文章重点写应用测试、压力测试、可靠性和商业化边界，避免把会议开幕本身写成新闻主角。
- 国际入选：**英国争论是否继续使用 Palantir，AI 公共数据合同进入主权审查**。采用 The Economist、Politico 和 The Hear 英国快照。文章重点写数据平台的部署价值、供应商依赖、本土替代和公共数据治理边界。
- 排除：MAZU、美国数据中心反弹、亚太数据中心、宇树 IPO均与近两日旧稿事件重复；反 AI 反弹、AI 说唱和 AI 无人机候选未达到双端非空交叉核验；常规政府会议和活动类内容不进入默认选题。

## 研究限制

SearXNG 用于候选发现与交叉核验，不替代原始报道。The Economist 等页面存在付费墙或反爬，正文只采用标题、摘要、公开交叉检索和可复核合同争议，不把评论文章中的判断升级为事实。所有数量和归因均保留来源边界。
