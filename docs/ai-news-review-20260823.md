# AI 新闻发布审查记录（2026-08-23）

- 作者自审时间：2026-08-23 06:08（Asia/Shanghai）
- 独立质量审查时间：2026-08-23 06:09—06:12（Asia/Shanghai）
- 远端交付回读：2026-08-23 06:13—06:15（Asia/Shanghai）
- 任务固定 Git commit：`4307e48c17c4562c856e35bcc4cc70b0e6f109b6`
- `origin/main` 回读：与固定 commit 一致
- 图片 provenance：本地 Pillow 确定性绘制与独立 UTF-8 文本层，未使用 Codex managed image_gen，按门禁记为 `PASS_WITH_WARNING_IMAGE_PROVENANCE`

## 文章清单

### 国内文章

- 路径：`src/content/posts/2026-08-23-china-ai-infrastructure-apac.md`
- 标题：亚洲 AI 算力扩张进入基础设施竞速，数据中心开始重排区域产业链
- 选题：亚太 AI 计算与数据中心基础设施扩张
- 封面：`china-ai-infrastructure-apac-cover-20260823.png`
- 竖版封面：`china-ai-infrastructure-apac-cover-portrait-20260823.png`
- 正文小节：4
- 正文插图：4，按小节顺序一一对应
- 底部 `## 来源`：存在，5 条可点击链接

### 国际文章

- 路径：`src/content/posts/2026-08-23-ai-art-copyright-brainrot.md`
- 标题：意大利脑残梗版权争议，把 AI 生成角色的所有权推到法庭
- 选题：Italian brainrot 与 AI 生成角色版权边界
- 封面：`ai-art-copyright-brainrot-cover-20260823.png`
- 竖版封面：`ai-art-copyright-brainrot-cover-portrait-20260823.png`
- 正文小节：4
- 正文插图：4，按小节顺序一一对应
- 底部 `## 来源`：存在，5 条可点击链接

## 去重结果

- 任务开始时工作区干净，近期文章包括 2026-08-22 机器人真实场景测试、Palantir 公共数据合同，以及 2026-08-20 AI 游戏玩家信任和 Waymo 安全数据。
- 机器人运动会/WRC 候选与 2026-08-22 机器人稿同一事件簇，排除。
- Palantir 候选与 2026-08-22 Palantir 稿同一事件，排除。
- 美国 AI 数据中心政治反弹与近期旧稿事件重复，排除。
- 今日两篇文章的事件、核心实体、来源和正文主题互不重复。
- 详细候选、查询 URL、结果数量、空结果和排除原因见 `docs/ai-news-research-20260823.md`。

## 图片逐图映射与 hash

横版封面均 `1312×736`，竖版封面均 `736×1312`，正文图均 `1152×864`，全部为 PNG。正文图逐篇 distinct hash 检查通过。

| 文章 | 小节 | 图片 | SHA-256 |
|---|---|---|---|
| 国内 | 算力需求把数据中心推向区域化 | `china-ai-infrastructure-apac-section-1-20260823.png` | `0211b8b18b56c456f6310071a4bb5cd302f91b92bdd1704b75140788bcd8a40c` |
| 国内 | 竞争从机房面积转向系统能力 | `china-ai-infrastructure-apac-section-2-20260823.png` | `1552ae2a3253df8178f8144232cd949c1b1d1efdf8761f521974a16424d79c7f` |
| 国内 | 芯片限制会沿着供应链传导 | `china-ai-infrastructure-apac-section-3-20260823.png` | `7cbd959c67549ad0a763810925aa7f44946804e2aaa2c8161add2896b79b0ded` |
| 国内 | 能源和治理决定扩张能否持续 | `china-ai-infrastructure-apac-section-4-20260823.png` | `6971a25924489cdab16ce85506096fdd74234b336e82df8274df48c0553acbc9` |
| 国际 | 网络热梗的创作链条很长 | `ai-art-copyright-brainrot-section-1-20260823.png` | `3fffa14f9872e80abc169bc0683abf97c8363dd2aa217bbfd9199389fb02e236` |
| 国际 | 角色概念不等于完整作品 | `ai-art-copyright-brainrot-section-2-20260823.png` | `7048c295bc1e8e396f2b91a15b7ceee407a57e47b1007836dc5fd6b9ae1518bc` |
| 国际 | 生成工具让证据保存更重要 | `ai-art-copyright-brainrot-section-3-20260823.png` | `c28d8df7da2495188227acc6015b60da57dbc204a09011b41ad66ac3a4d7dad9` |
| 国际 | 商业化会把模糊边界变成成本 | `ai-art-copyright-brainrot-section-4-20260823.png` | `c20eb7b9224784857a5c6b4295f1439a473d6c70b6c88860990008653b094a52` |

视觉检查确认两张横版和两张竖版封面标签准确、可读，关键词作为独立文本层渲染；左右结构平衡，渐变非纯黑，主题分别匹配 AI 数据中心和 AI 角色版权争议。正文图逐张匹配对应小节，没有用重复图冒充不同主题。

## 本地独立质量门禁

- 实际 Markdown 回读：PASS
- 小节/正文图计数：国内 4/4，国际 4/4，PASS
- frontmatter、标题、段落空行和 meaningful `##` 小节：PASS
- 底部唯一 `## 来源` 区块及可点击链接：PASS
- 字面 `\\uXXXX`、乱码、替换字符、原始 Markdown 图片和 frontmatter 泄漏：PASS（均未发现）
- 正文问号/反问句检查：PASS
- 图片文件存在、PNG、尺寸和文章关联：PASS，12/12
- 正文图 hash distinct：PASS，国内 4/4、国际 4/4
- `npm run check`：PASS，0 errors，0 warnings，18 hints
- `npm run lint`：退出 0，3 warnings；为既有代码问题，构建生成的 `src/data/taxonomies.ts` 和 `public/search-index.json` 已恢复，未混入任务提交
- `npm run build`：PASS，816 pages built
- `git diff --check`：PASS
- staged 文件凭据扫描：PASS
- 固定版本提交和显式 allowlist：PASS，未使用 `git add -A`

## 博客与 R2

- GitHub push：PASS；`origin/main` 已回读为 `4307e48c17c4562c856e35bcc4cc70b0e6f109b6`
- R2：PASS；12/12 图片上传成功
- 公网图片：PASS；12/12 canonical URL 返回 HTTP 200，`content-type: image/png`
- 博客公网页面：`INCOMPLETE`。以下两个 URL 在 2026-08-23 06:14 回读均为 HTTP 404：
  - `https://blog.echohaoran.top/posts/2026-08-23-china-ai-infrastructure-apac/`
  - `https://blog.echohaoran.top/posts/2026-08-23-ai-art-copyright-brainrot/`
- 因此 GitHub 推送已验证，但部署站点尚未验证新页面可访问，不能宣称博客公网发布完成。

## 微信草稿清空、上传与回读

所有 token、素材上传、草稿创建和读回均从白名单远端 `root@154.222.24.65` 执行。

- 清空前 `draft/batchget`：父草稿 2 个
- 删除数量：2
- 删除返回：2/2 `errcode=0`
- 清空后 `draft/batchget`：0 个，验证通过
- 新上传永久图片素材：12 个
- 新建父草稿：2 个，每个 `news_item_count=1`
- 国内父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEcHkaOWuSJBnmNPMcVldYUNQw2p4vVE5jPFgqELXDc6X`
- 国际父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEeLzZ5Z9DIq9fO3wf8AB8aHZb_Nv_Ctt2W4kHHzeIVJg`
- 两条 `draft/get` 回读：标题、作者 `echohaoran`、原文链接、封面、`<h1>`、`<h2>`、底部来源区块和 4 张正文图均匹配
- 最终 `draft/batchget`：2 个目标父草稿，标题各 1 个，无重复目标标题
- 远端临时目录和脚本：已删除并验证 `REMOTE_TEMP_CLEAN`

## 旧文章和旧生成资产

- 本次不是全量重做请求，没有删除旧文章、旧研究记录、旧审查记录或旧图片目录。
- 旧文章和旧生成资产：`NOT_DELETED / NOT_REQUESTED`
- 旧微信草稿已按本次上传前清空授权删除：2 个旧父草稿删除并验证草稿箱为空。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_BLOG_PUBLIC_404_IMAGE_PROVENANCE`

新闻收集、候选核验、洗稿、排版、图片生成、自审、独立审查、GitHub 推送、R2 上传和微信公众号草稿创建均已完成并有实际回读证据。微信公众号草稿已清空后重新创建并验证。博客 Git 版本和图片公网 URL 已验证，但博客页面公网 URL 当前仍为 404，部署刷新尚未完成，因此博客公网发布状态为未完成/待修复，不宣称全链路无条件发布成功。
