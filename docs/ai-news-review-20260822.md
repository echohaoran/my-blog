# AI 新闻发布审查记录（2026-08-22）

审查时间：2026-08-22 06:00—06:40（Asia/Shanghai）

## 范围与固定版本

- 文章：`src/content/posts/2026-08-22-china-mazu-ai-weather.md`、`src/content/posts/2026-08-22-us-ai-datacenter-backlash.md`
- 研究：`docs/ai-news-research-20260822.md`
- 图片目录：`assets/ai-news-20260822/`
- 固定验收 Git commit（最终 R2/微信修复写入前）：`c7c1fa53d04d3a947a60888196e7fa641761bac9`
- 任务开始时工作区干净；构建产生的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未混入任务提交。

## 编辑与结构验收

- 国内选题：MAZU AI 气象预警平台的海外部署与本地化限制。正文区分已经部署、未来计划、系统方披露和独立可验证事实，没有把覆盖计划写成已完成覆盖。
- 国际选题：美国 AI 数据中心扩张与社区反弹。正文区分项目规划、民调、抗议、地方政策反应和公共收益，没有把抗议数量写成全国性政策结果。
- 两篇均排除政府会议、政府活动、会议开幕和纯政务宣传类主题。
- 两篇各 4 个实质小节，每个小节恰好 1 张正文图，共 8 张正文图；每篇都有唯一底部 `## 来源` 区块和可点击来源链接。
- 两篇正文均无问号、无字面 `\\uXXXX`、无替换字符；Markdown 图片 URL 全部指向本轮 R2 资产。
- Codex CLI 独立只读审查：未发现结构、编码、选题或图片尺寸问题。

## 图片验收

- 2 张横版封面：`1312×736`，16:9。
- 2 张竖版封面：`736×1312`，9:16。
- 8 张正文插图：`1152×864`，4:3。
- 12 张图全部为 PNG，文件存在且通过 Pillow 与 `file` 尺寸检查。
- 8 张正文插图的文件哈希在每篇文章内均互不重复；修复了初版确定性插图在同一文章内重复哈希的问题，并重新生成、上传和回读了 8 张正文图。
- 横版、竖版封面已逐张进行视觉检查：关键词准确、可读，左侧关键词组与右侧主题图垂直居中且平衡，渐变非纯黑，无随机文字或乱码，主题分别匹配 AI 气象预警和 AI 数据中心社区反弹。
- 图片 provenance：本轮使用本地 Pillow 确定性生成插图和独立 UTF-8 文本层，未使用 Codex managed image_gen。状态：`PASS_WITH_WARNING_IMAGE_PROVENANCE`。

## 本地命令

- 自定义结构与尺寸断言：PASS；两篇均为 4 个小节、4 张正文图。
- `npm run check`：退出 0，0 errors，18 hints。
- `npm run lint`：退出 0，3 warnings；仅产生既有 lint 提示，产生的 `src/data/taxonomies.ts` 已恢复。
- `npm run build`：退出 0，816 pages built；产生的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复。
- `git diff --check`：PASS。
- 任务提交前显式 allowlist 只包含 16 个任务文件，凭据扫描未发现敏感材料。

## R2 交付与逐张回读

上传使用 `./scripts/upload-to-r2.sh`，12 张图片均完成上传。每个公网 URL 均通过 `curl -fsSIL --retry 2` 回读，全部 HTTP 200、`content-type: image/png`。

- `https://images.echohaoran.top/my-blog/mazu-ai-weather-cover.png`
- `https://images.echohaoran.top/my-blog/mazu-ai-weather-cover-portrait.png`
- `https://images.echohaoran.top/my-blog/mazu-ai-weather-section-1.png` 至 `section-4.png`
- `https://images.echohaoran.top/my-blog/us-ai-datacenter-backlash-cover.png`
- `https://images.echohaoran.top/my-blog/us-ai-datacenter-backlash-cover-portrait.png`
- `https://images.echohaoran.top/my-blog/us-ai-datacenter-section-1.png` 至 `section-4.png`

R2 状态：`PASS`。

## 微信独立草稿与回读

所有微信 token、永久素材上传、草稿创建/更新和回读均从白名单远端 `root@154.222.24.65` 执行。第一轮本地 HTML 预检在创建草稿前因校验器自身的条件错误停止；没有创建父草稿。随后检查确认仅已有永久素材副作用，并通过远端 `material/batchget` 复用匹配文件名的素材。修复正文插图哈希重复后，重新上传 8 张正文永久素材，并使用 `draft/update` 更新两个既有父草稿；第一次 `draft/update` 的数组参数返回 `47001`，未改变草稿，改用官方对象参数后更新成功。最终远端临时目录已清理。

### 国内稿

- 标题：MAZU 走向全球：AI 气象预警的价值取决于本地化落地
- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEVyha-QkzETHGuO39EpFJvOHhYg1ppc6A3gHjbJ1zp5h`
- 回读：标题匹配；作者 `echohaoran`；原文链接 `https://blog.echohaoran.top/posts/2026-08-22-china-mazu-ai-weather/` 匹配；封面存在；正文 `<img>` 数量 4；来源区块存在；无 frontmatter；无 Markdown 图片和原始 `##` 标记；父草稿 `news_item_count=1`。

### 国际稿

- 标题：美国 AI 数据中心扩张撞上社区反弹，水电成本进入选举账本
- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEYkNobcdWH-qRTc09MsfczdiUATxwttFM0I0nzroRPW5`
- 回读：标题匹配；作者 `echohaoran`；原文链接 `https://blog.echohaoran.top/posts/2026-08-22-us-ai-datacenter-backlash/` 匹配；封面存在；正文 `<img>` 数量 4；来源区块存在；无 frontmatter；无 Markdown 图片和原始 `##` 标记；父草稿 `news_item_count=1`。

`draft/batchget` 回读匹配到两个目标标题，各 1 个父草稿；没有合并父草稿，也没有本轮产生的重复目标标题。返回的 `batchget_total` 字段为空，已以逐项标题和父 `media_id` 匹配结果作为当前草稿箱验证证据。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_IMAGE_PROVENANCE`
