# AI 新闻发布审查记录（2026-08-25）

- 作者自审时间：2026-08-25 06:20—06:31（Asia/Shanghai）
- 独立质量审查时间：2026-08-25 06:31—06:35（Asia/Shanghai）
- 发布/远端复核时间：2026-08-25 06:36—06:48（Asia/Shanghai）
- 任务范围：国内 1 篇、国际 1 篇；本次不是全量重做，没有删除旧文章、旧研究记录或旧生成资产。
- 任务开始状态：`git status --short` 为空；分支 `main`；起始 HEAD `a0c5525`。

## 文章清单与去重

### 国内

- 路径：`src/content/posts/2026-08-25-china-bci-clinical-reality.md`
- 标题：中国脑机接口进入临床现实
- 主题：中国脑机接口从人体试验和患者案例走向注册临床验证；疗效差异、长期安全和适应症边界仍需证据确认。
- 结构：4 个实质小节，4 张正文图，一一对应。
- 底部 `## 来源`：存在，7 条可点击 Markdown 链接。

### 国际

- 路径：`src/content/posts/2026-08-25-ai-recursive-self-improvement.md`
- 标题：AI自我改进仍卡在开放式研究
- 主题：AI agent 可以在可评分窄任务中形成改进循环，但开放式研究中的方向选择、异常解释和判断力仍是瓶颈。
- 结构：4 个实质小节，4 张正文图，一一对应。
- 底部 `## 来源`：存在，7 条可点击 Markdown 链接。

去重结果：已读取 2026-08-24、2026-08-23、2026-08-22 审查/研究记录并比较标题、来源、事件、核心实体和正文主题。中国模型出海、亚太 AI 数据中心、NVIDIA AVO、机器人运动会、AI 版权标识等候选因近期重复或主题重叠排除。两篇当天文章没有共同事件、核心实体或正文论点复用。最终去重检查：PASS；重复文章：无。

## 新闻研究与核验

- The Hear 中国/美国当前快照实际读取，时间约为 `2026-08-24T22:02:07Z` / `22:02:09Z`；政务和政治头条未作为选题。
- 研究记录：`docs/ai-news-research-20260825.md`。
- 候选门槛：国内 5 条、国际 5 条，均记录来源、主 SearXNG 查询、独立公开 SearXNG 查询、HTTP 状态、JSON 类型、非空结果和排除理由。
- 主 SearXNG：`http://154.222.24.65:8080`。
- 独立公开实例：`https://search.mectov.my.id`；实例来自 `https://searx.space/data/instances.json`，并实际测试查询接口。
- 入选国内：经济观察网脑机接口患者报道；中国日报、Nature、Reuters 提供临床转化背景。
- 入选国际：MIT Technology Review 关于开放式 AI 研究限制的报道；arXiv 综述和 OpenReview 研究讨论提供技术背景。
- 研究限制：部分新闻站点正文抓取受网络访问限制，文章仅使用 web search 摘要、页面元数据和交叉来源支持的高层事实，并显式区分媒体报道、论文结论和编辑解释。

## Codex 图片生成与逐图映射

12/12 文件实际由 Codex CLI 调用 OpenAI 托管内置 `image_gen` 生成，逐图使用独立、具体提示词；实际 provenance 统一为 `Codex managed image_gen`。未使用 Pillow、本地确定性绘制、ImageMagick、ffmpeg、SVG、Canvas、Agnes、MiniMax、Stable Diffusion 或其他图片模型替代。所有文件使用 `file` 实际验证为 PNG。

| 文章/角色 | 文件 | 尺寸 | SHA-256 | provenance |
|---|---|---:|---|---|
| 国内/横版封面 | `china-bci-clinical-cover-20260825.png` | 1672×941 | `912c33ccb49295ca8abe15c46365f1e9e4a9669e8e900d21eaae084774be830e` | Codex managed image_gen |
| 国内/竖版封面 | `china-bci-clinical-cover-portrait-20260825.png` | 941×1672 | `a18b86642c1d31e5726891c251dc47619762fef0e58260f8bc869592ee161677` | Codex managed image_gen |
| 国内/小节 1 | `china-bci-clinical-section-1-20260825.png` | 1448×1086 | `98ae2ebf6c7c8c96e13c5c5cdf55bbee31e94a50d9325f01932f1a79c7f4fa27` | Codex managed image_gen |
| 国内/小节 2 | `china-bci-clinical-section-2-20260825.png` | 1448×1086 | `437a876cbd9355a7315fb41f80fa3d22089050a9cf353fe306a6e6a615fdb2d4` | Codex managed image_gen |
| 国内/小节 3 | `china-bci-clinical-section-3-20260825.png` | 1448×1086 | `3ce2cd0a14c264fa7713c27e925ffeb99b6d60357f5f0cd9774b5645f64c0bdb` | Codex managed image_gen |
| 国内/小节 4 | `china-bci-clinical-section-4-20260825.png` | 1448×1086 | `022ffdfc58e873d1248ded63a58949899d672a90e3b2908591de23409ec638e2` | Codex managed image_gen |
| 国际/横版封面 | `ai-recursive-improvement-cover-20260825.png` | 1672×941 | `3870d0d9daa8859c7b017b931e7d6b2117f5338a4ebbf9dd66463317bc988014` | Codex managed image_gen |
| 国际/竖版封面 | `ai-recursive-improvement-cover-portrait-20260825.png` | 941×1672 | `a8f13ec69332547c0f14228f613e1d6c96c44952a8828499baf7a86999d74785` | Codex managed image_gen |
| 国际/小节 1 | `ai-recursive-improvement-section-1-20260825.png` | 1448×1086 | `5f09fbab26b257ecb21270f254e7100b7777eb27e66e14bc8a0ac43a97c9c239` | Codex managed image_gen |
| 国际/小节 2 | `ai-recursive-improvement-section-2-20260825.png` | 1448×1086 | `f555ee98d08141599b0064f461a95c4d6f48c2f6d66e872523af0f7dacf210cf` | Codex managed image_gen |
| 国际/小节 3 | `ai-recursive-improvement-section-3-20260825.png` | 1448×1086 | `cc0b55a69835b7c7eacb0e806ab84eeb760e10cc7170757e00821531661deeb1` | Codex managed image_gen |
| 国际/小节 4 | `ai-recursive-improvement-section-4-20260825.png` | 1448×1086 | `376968aaf385feebc3cf41706dfd9637c58ba71111d52d8f46725c6428cb174a` | Codex managed image_gen |

### 视觉检查

- 国内横版封面：16:9，`BRAIN COMPUTER` / `CLINICAL REALITY` 准确可读；左侧关键词、右侧临床脑机接口主题、非黑色平滑渐变、无随机文字或标志，PASS。
- 国内竖版封面：9:16，关键词准确可读，临床康复主题清晰，无乱码，PASS。
- 国际横版封面：16:9，`AI RESEARCH` / `SELF IMPROVEMENT` 准确可读；研究实验室主体、左右分区和非黑色渐变清晰，无随机文字或标志，PASS。
- 国际竖版封面：9:16，关键词准确可读，研究循环主题匹配，无乱码，PASS。
- 8 张正文图逐张检查；国内 4 张分别匹配辅助行走、神经信号评估、信号管线和临床告知；国际 4 张分别匹配分支假设、人机判断、基准测试边界和人工监督。无随机文字、Logo 或乱码，PASS。

## 作者自审与独立质量门禁

- 实际 Markdown 回读：PASS。
- 小节/正文图计数：国内 4/4，国际 4/4，PASS。
- 正文图 SHA-256 distinct：国内 4/4、国际 4/4，PASS。
- 12 张图片存在、PNG、尺寸和文件名映射：PASS。
- frontmatter、标题、段落空行、meaningful `##` 小节：PASS。
- 本地唯一底部 `## 来源` 区块及可点击 Markdown 链接：PASS。
- 字面 `\\uXXXX`、乱码、替换字符、原始 Markdown 图片和 frontmatter 泄漏：PASS，未发现。
- 渲染 HTML：两页均 `h1=1`、`h2=5`、`img=6`（横版/竖版封面加 4 张正文图）；底部来源文字存在；PASS。
- `npm run check`：PASS，0 errors，18 hints。
- `npm run lint`：退出 0，3 个既有 warning；lint 产生的无关修改已按路径恢复。
- `npm run build`：PASS，821 pages built；构建产生的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未混入提交。
- `git diff --check`：PASS。
- 凭据扫描和显式 allowlist：PASS；提交仅包含 12 张图片、2 篇文章和 1 份研究记录。

## Git、博客和 R2

- 最终内容提交：`8e61275173143934628ccb6cb329e24a9ea75b5d`。
- `git push origin main`：PASS。
- `origin/main` 回读与本地 HEAD 一致：PASS。
- R2：12/12 图片上传成功。
- 12/12 canonical URL 实际返回 HTTP 200、`content-type: image/png`，URL 基础为 `https://images.echohaoran.top/my-blog/`。
- 博客公网页面实际读回：
  - `https://blog.echohaoran.top/posts/2026-08-25-china-bci-clinical-reality/`：HTTP 200，标题匹配。
  - `https://blog.echohaoran.top/posts/2026-08-25-ai-recursive-self-improvement/`：HTTP 200，标题匹配。

## 微信草稿箱与远端读回

- 使用白名单远端 `root@154.222.24.65` 执行全部微信 API 请求。
- 上传前 `draft/batchget`：`total_count=0`、`item_count=0`。
- 删除数量：0；删除结果为空，表示没有旧父草稿。
- 删除后再次 `draft/batchget`：`total_count=0`、`item_count=0`，空箱验证 PASS。
- 上传 12 个永久图片素材；每个返回 `media_id` 和微信图片 URL，未发生失败后盲目重试。
- 最终创建 2 个独立父草稿，每个 `news_item_count=1`：
  - 国内父草稿 media_id：`6wyONKSWCvmdw_lDP7OQESxFy6whuhS2kQdfbJkrCLyluCVwt2hrGBBSfchwHaMx`
  - 国际父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEdAQ6weayay7nmOYqmAAugYdmAb8YlZqX9aHupVASqIQ`
- `draft/batchget` 最终：`total_count=2`、`item_count=2`；两个目标标题各 1 个，无重复、未合并。
- 两条 `draft/get` 实际回读：标题、作者 `echohaoran`、原文链接、封面、4 张正文图、来源文字均匹配；无字面 `\\uXXXX`、frontmatter 泄漏；每篇 `img_count=4`。
- 微信服务端重写 HTML 后，最终 `draft/get` 未检出 `<a>` 标签，因此来源链接的可点击属性未验证；来源区块文字存在。该项保留为警告，不能报告为无条件来源链接 PASS。
- 远端临时 staging、runner 和凭证传输文件已清理；永久素材未删除。

## 旧文章、旧资产和旧草稿

- 旧文章、旧研究记录、旧审查记录和旧图片目录：未删除，状态 `NOT_DELETED / NOT_REQUESTED`，因为本次不是全量重做。
- 旧草稿：清空前数量为 0，无旧草稿可删除；清空后再次验证为 0。
- 当前目标草稿无重复；无待修复的图片身份或文章结构问题。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_WECHAT_SOURCE_LINK_READBACK_UNVERIFIED`

新闻研究、去重、洗稿、排版、Codex managed image_gen 生图、封面和正文逐图检查、作者自审、独立质量审查、Git push、R2 上传、博客公网读回和微信草稿主体读回均有实际证据。唯一保留警告是微信服务端最终 HTML 未保留 `<a>` 标签，因此来源链接的可点击属性未验证；来源文字区块和文章主体已读回。旧文章、旧资产和旧草稿的状态已明确记录。
