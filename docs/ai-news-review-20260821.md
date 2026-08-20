# AI 新闻发布审查记录（2026-08-21）

审查时间：2026-08-21 06:01—06:20（Asia/Shanghai）

## 范围与固定版本

- 文章：`src/content/posts/2026-08-21-unitree-robotics-ipo.md`、`src/content/posts/2026-08-21-apac-ai-data-centers.md`
- 研究：`docs/ai-news-research-20260821.md`
- 图片目录：`assets/ai-news-20260821/`
- 固定验收 Git commit（远端写入前）：`2f8a8f626a45429a114bbcb056f556ccbcc7f5a9`
- 本轮没有检测到任务开始前的用户工作区改动；构建产生的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未混入提交。

## 编辑与结构验收

- 国内选题：宇树科技登陆科创板。正文区分盘中 629%、收盘涨幅、公司披露和商业化进度，没有把股价当成经营增长。
- 国际选题：AI 算力推动亚太数据中心扩张。正文区分规划管线、在建容量和已投运容量，保留土地、电网、能源和设备供应链限制。
- 两篇均排除政府会议、政府活动、会议开幕和纯政务宣传类主题。
- 两篇各 4 个实质小节，每个小节恰好 1 张正文图，共 8 张正文图；每篇都有唯一底部 `## 来源` 区块和可点击链接。
- 两篇正文均无问号、无字面 `\\uXXXX`、无替换字符；Markdown 图片 URL 全部指向本轮新生成资产。

## 图片验收

- 2 张横版封面：`1312×736`，16:9。
- 2 张竖版封面：`736×1312`，9:16。
- 8 张正文插图：`1152×864`，4:3。
- 图片全部为 PNG，文件存在且通过 Pillow 尺寸检查。
- 横版、竖版封面及代表性正文插图已在缩略图比例视觉检查：主题匹配，封面左侧关键词与右侧主题图平衡，关键词由独立 UTF-8 文本层渲染，渐变非纯黑，无随机文字或乱码。
- 图片 provenance：Codex CLI 用于文章生成；图片为本地 Pillow 确定性编辑插图和独立文本层，未使用 Codex managed image_gen。状态：`PASS_WITH_WARNING_IMAGE_PROVENANCE`。

## 本地命令

- `npm run check`：退出 0，0 errors，18 hints。
- `npm run lint`：退出 0，3 warnings；仅产生既有 lint 提示，未保留无关生成改动。
- `npm run build`：退出 0，814 pages built。
- `git diff --check`：PASS。

## R2 交付与逐张回读

上传使用 `./scripts/upload-to-r2.sh`，12 张图片均返回 Upload complete。公网 URL 逐一 GET 回读，全部 HTTP 200、`content-type: image/png`。

- `https://images.echohaoran.top/my-blog/unitree-robotics-ipo-cover.png`
- `https://images.echohaoran.top/my-blog/unitree-robotics-ipo-cover-portrait.png`
- `https://images.echohaoran.top/my-blog/unitree-robotics-ipo-section-1.png` 至 `section-4.png`
- `https://images.echohaoran.top/my-blog/apac-ai-data-centers-cover.png`
- `https://images.echohaoran.top/my-blog/apac-ai-data-centers-cover-portrait.png`
- `https://images.echohaoran.top/my-blog/apac-ai-data-centers-section-1.png` 至 `section-4.png`

R2 状态：`PASS`。

## 微信独立草稿与回读

所有微信 token、永久素材上传、草稿创建和回读均从白名单远端 `root@154.222.24.65` 执行。两篇分别创建两个父草稿，每个父草稿只含 1 篇文章。远端临时目录已在回读后清理。

### 国内稿

- 标题：宇树登陆科创板：629% 涨幅之外，人形机器人开始接受资本市场检验
- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEZr1w_n8pev_XAa93NydAinGTQT_GSMHQTJQ2TrB7Mce`
- 回读：标题匹配；作者 `echohaoran`；原文链接匹配；封面存在；正文 `<img>` 数量 4；`来源` 区块存在；无 frontmatter；无 Markdown 图片和 `##` 原始标记。

### 国际稿

- 标题：AI 算力把亚太数据中心推向新走廊，电力与供应链决定扩张速度
- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEYMrhXOJOIhBf3Z06c4o-A08y9PR__qu3vOxFzZ_XySh`
- 回读：标题匹配；作者 `echohaoran`；原文链接匹配；封面存在；正文 `<img>` 数量 4；`来源` 区块存在；无 frontmatter；无 Markdown 图片和 `##` 原始标记。

`draft/batchget` 回读：当前草稿总数 2；两个目标标题各匹配 1 个父草稿；没有合并父草稿，也没有本轮产生的重复标题。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_IMAGE_PROVENANCE`
