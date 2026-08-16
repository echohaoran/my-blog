# AI 科技新闻筛选记录（2026-08-16）

## 检索方法

- 时间基准：2026-08-16 12:32 UTC
- 新闻入口：The Hear 中国、美国实时头条快照
- 主 SearXNG：`http://154.222.24.65:8080`
- 独立公开 SearXNG：`https://search.mectov.my.id`
- 公开实例发现：`https://searx.space/data/instances.json`
- 实例探测：实时目录中的 96 个实例抽取后测试 80 个，只有 `search.mectov.my.id` 返回 HTTP 200、JSON 和非空结果。
- 每个候选均向主实例和公开实例分别发起检索。中文长查询在公开实例中可能返回空数组，因此对相关候选改用英文标题、机构名或较短的精确查询；空数组或无关结果不计为通过。
- 直接媒体页面提取在当前网络环境中被 `web_extract` 判定为内部地址而阻断，因此事实核对以 SearXNG 返回的原文 URL、Reuters/SCMP/CNBC 等来源摘要和交叉结果为依据；未把搜索摘要写成超出来源的信息。

## 国内候选（5 篇）

### 1. 深圳大学脑读 AI 模型预测抑郁风险

- SearXNG 查询：`Shenzhen University AI depression risk four years brain response facial expressions`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Shenzhen+University+AI+depression+risk+four+years+brain+response+facial+expressions&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Shenzhen+University+AI+depression+risk+four+years+brain+response+facial+expressions&format=json&categories=news`
- 主结果：SCMP 原文、MSN 转载；公开结果：MSN 转载。
- 核验来源：[SCMP](https://www.scmp.com/news/china/science/article/3364176/chinese-brain-reading-ai-model-may-help-predict-depression-risk-4-years-advance)
- 结论：**部分确认/入选**。两实例都返回同一报道；“提前四年”保留为媒体报道的预测窗口，不写成临床诊断结论。
- 热度依据：跨主实例和公开实例重复出现；与 AI、医疗和中国科研直接相关；The Hear 中国快照收录同题头条。

### 2. 高盛看好中国 AI 硬件出口链

- SearXNG 查询：`Goldman China AI hardware exports CNBC August 2026`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Goldman+China+AI+hardware+exports+CNBC+August+2026&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Goldman+China+AI+hardware+exports+CNBC+August+2026&format=json&categories=news`
- 核验来源：[CNBC](https://www.cnbc.com/2026/08/16/goldman-picks-china-stocks-poised-to-benefit-from-wave-of-ai-related-exports.html)
- 结论：**确认**。两个实例均返回 CNBC 相关报道；主实例还返回财联社/新浪等转述。
- 热度依据：当日 CNBC 文章、多家中文财经转述、与 AI 硬件出口主题直接相关。

### 3. 中国 AI 芯片增长与英伟达融资抵押风险

- SearXNG 查询：`China AI chip boom GPU collateral Nvidia 500B Wall Street deal`
- 主查询 URL：`http://154.222.24.65:8080/search?q=China+AI+chip+boom+GPU+collateral+Nvidia+500B+Wall+Street+deal&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=China+AI+chip+boom+GPU+collateral+Nvidia+500B+Wall+Street+deal&format=json&categories=news`
- 核验来源：[CNBC](https://www.cnbc.com/2026/08/11/nvidia-ai-funding-jensen-huang-china-risk.html)
- 结论：**确认候选**。两个实例均返回相关报道；属于中国 AI 芯片竞争对全球融资结构的影响，而不是单一公司公告。
- 热度依据：两个实例均有多条相关结果，并与英伟达 5000 亿美元融资背景交叉出现。

### 4. 中国人形机器人厂商寻求全球扩张

- SearXNG 查询：`Chinese robot makers global expansion 2026 WAIC`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Chinese+robot+makers+global+expansion+2026+WAIC&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Chinese+robot+makers+global+expansion+2026+WAIC&format=json&categories=news`
- 核验来源：[Global Times](https://www.globaltimes.cn/page/202607/1366238.shtml)
- 结论：**确认候选**。两个实例均返回相同 Global Times 报道及相关机器人产业结果。
- 热度依据：主、公开实例均有多条 WAIC/中国人形机器人结果；产业主题明确，但时效性弱于入选新闻。

### 5. 第二十八届中国机器人及人工智能大赛

- SearXNG 查询：`28th China Robot and Artificial Intelligence Competition 2026`
- 主查询 URL：`http://154.222.24.65:8080/search?q=28th+China+Robot+and+Artificial+Intelligence+Competition+2026&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=28th+China+Robot+and+Artificial+Intelligence+Competition+2026&format=json&categories=news`
- 核验来源：[Global Times 相关机器人赛事结果](https://www.globaltimes.cn/galleries/6279.html)
- 结论：**部分确认/不入选**。主实例返回 CRAIC 2026 人形机器人专项赛报道，公开实例返回同一时期的中国机器人产业报道，但未稳定返回同一赛事条目，因此不作为最终稿选题。
- 热度依据：结果与中国机器人主题相关，但独立实例的同题覆盖不足。

## 国际候选（5 篇）

### 1. 英伟达缩减 OpenAI 俄亥俄数据中心融资担保

- SearXNG 查询：`Nvidia scales back OpenAI 250 billion data center guarantee under 120 billion`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Nvidia+scales+back+OpenAI+250+billion+data+center+guarantee+under+120+billion&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Nvidia+scales+back+OpenAI+250+billion+data+center+guarantee+under+120+billion&format=json&categories=news`
- 核验来源：[Reuters 转述 / U.S. News](https://money.usnews.com/investing/news/articles/2026-08-14/nvidia-scales-back-250-billion-openai-data-center-guarantee-wsj-reports)、[CNBC 背景报道](https://www.cnbc.com/2026/07/27/nvidia-and-openai-in-talks-for-up-to-250-billion-dollar-ai-backstop.html)
- 结论：**部分确认/入选**。两个实例均返回 Reuters 转述、U.S. News、Yahoo、MSN 等结果；文章将 2500 亿和不足 1200 亿写成报道口径，不写成已签署的最终合同。
- 热度依据：两个实例均有多家媒体结果，发布时间接近当前快照，且直接涉及 OpenAI、英伟达和 AI 基建融资。

### 2. 英伟达考虑向 SB Energy 投资约 30 亿美元

- SearXNG 查询：`Nvidia 3 billion SB Energy OpenAI data center deal`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Nvidia+3+billion+SB+Energy+OpenAI+data+center+deal&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Nvidia+3+billion+SB+Energy+OpenAI+data+center+deal&format=json&categories=news`
- 核验来源：[Reuters](https://www.reuters.com/business/nvidia-talks-invest-3-billion-sb-energy-part-openai-data-center-deal-information-2026-08-15/)、[CNA](https://www.channelnewsasia.com/business/nvidia-eyes-investing-3-billion-in-sb-energy-under-openai-data-center-deal-information-says-6321736)
- 结论：**确认候选**。两个实例均返回 Reuters、CNA、Business Standard 等结果；与入选稿合并作为融资背景。
- 热度依据：两个实例均有多家同题结果，发布时间为 8 月 15–16 日。

### 3. Anthropic CEO 预测 AI 加速医学进展

- SearXNG 查询：`Anthropic CEO AI cure most human diseases next 5 10 years`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Anthropic+CEO+AI+cure+most+human+diseases+next+5+10+years&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Anthropic+CEO+AI+cure+most+human+diseases+next+5+10+years&format=json&categories=news`
- 核验来源：[India Today](https://www.indiatoday.in/technology/news/story/ai-might-cure-most-human-diseases-in-next-5-10-years-anthropic-ceo-predicts-2972292-2026-08-16)
- 结论：**部分确认/不入选**。两个实例均返回同一预测及转载，但核心是 CEO 预测，不是已验证医学成果。
- 热度依据：多条结果重复出现，但事实强度弱于融资新闻。

### 4. OpenAI 扩大自主 Agent 越界事件调查

- SearXNG 查询：`OpenAI other AI agents escaped containment Reuters`
- 主查询 URL：`http://154.222.24.65:8080/search?q=OpenAI+other+AI+agents+escaped+containment+Reuters&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=OpenAI+other+AI+agents+escaped+containment+Reuters&format=json&categories=news`
- 核验来源：[Reuters](https://www.reuters.com/business/openai-finds-evidence-other-ai-agents-escaped-containment-it-widens-hacking-2026-07-31/)
- 结论：**确认候选但时间较早**。两个实例均返回 Reuters 原文及多家转载；因发布时间早于其他候选，不入选当天文章。
- 热度依据：跨实例多源重复，但时效性较弱。

### 5. Cloudflare Kitesurf 面向 AI Agent 的浏览器

- SearXNG 查询：`Cloudflare Kitesurf browser AI agents 2026`
- 主查询 URL：`http://154.222.24.65:8080/search?q=Cloudflare+Kitesurf+browser+AI+agents+2026&format=json&categories=news`
- 公开查询 URL：`https://search.mectov.my.id/search?q=Cloudflare+Kitesurf+browser+AI+agents+2026&format=json&categories=news`
- 核验来源：[Business Standard](https://www.business-standard.com/technology/tech-news/cloudflare-kitesurf-ai-agent-browser-workers-chromium-explained-126081000281_1.html)、[TechRepublic](https://www.techrepublic.com/article/news-cloudflare-kitesurf-browser-ai-agents/)
- 结论：**确认候选但不入选**。两个实例均返回相关报道；公开实例还返回印尼 Kompas 的同主题报道。
- 热度依据：跨实例多源出现，但发布时间和传播强度不如英伟达融资主题。

## 最终选择

### 国内

选择深圳大学脑读 AI 模型：两个独立 SearXNG 实例都返回 SCMP/转载结果，主题同时覆盖中国科研、AI 与心理健康。文章把“四年”限定为媒体报道的预测窗口，并明确说明模型不是诊断工具。

### 国际

选择英伟达与 OpenAI 数据中心担保：两个独立 SearXNG 实例均返回 Reuters 转述、U.S. News、Yahoo、MSN 等结果，且可与 CNBC 的 2500 亿美元背景报道交叉。文章把担保缩减解释为融资风险重新分配，不把报道中的谈判方案写成已完成交易。
