# GitHub AI 项目发布审查记录（2026-08-25）

## 文章

- `2026-08-25 GITHUB今日热榜`
  - 文件：`src/content/posts/2026-08-25-github-today-hot.md`
  - 封面：`https://images.echohaoran.top/my-blog/github-ai-20260825/github-today-hot.png`
  - 项目：`freestylefly/awesome-gpt-image-2`、`Alishahryar1/free-claude-code`、`NousResearch/hermes-agent`
- `2026-08-25 GITHUB热度上升`
  - 文件：`src/content/posts/2026-08-25-github-rising.md`
  - 封面：`https://images.echohaoran.top/my-blog/github-ai-20260825/github-rising.png`
  - 项目：`apache/maka`、`anthropics/claude-plugins-community`、`VoltAgent/awesome-agent-skills`

## 本地验收

- `INLINE_IMAGES=0_USER_AUTHORIZED`
- 每篇文章 3 个项目；项目标题下方均有原仓库链接。
- 文章末尾没有总结。
- `## 来源` 只保留项目 GitHub 仓库地址。
- 没有“不是”“而是”句式，没有问句。
- 封面由 `Codex managed image_gen` 生成并完成逐张视觉检查。
- R2 两个公网 URL 均返回 HTTP 200 和 `image/png`。
- `npm run check`：0 errors。
- `npm run lint`：完成；仅有项目已有提示。
- `npm run build`：通过。
- `git diff --check`：通过。

## R2

- `my-blog/github-ai-20260825/github-today-hot.png`
- `my-blog/github-ai-20260825/github-rising.png`
- 公网域名：`images.echohaoran.top`

## 微信素材与草稿

- 微信 API 请求通过白名单远端执行。
- 两张封面已上传到微信永久素材库，分别作为两篇草稿的封面素材。
- `2026-08-25 GITHUB今日热榜`
  - 草稿父 `media_id`：`6wyONKSWCvmdw_lDP7OQESI9pLrhaKzT48r0_fM5L-mwvTCqEDHY-dnq-4iJLFGM`
  - 封面 `thumb_media_id`：`6wyONKSWCvmdw_lDP7OQEeecj63d5igfMNi8zdJA5uIQgJrTp_C76Hg1MjBDEdXx`
  - 状态：更新并回读通过
- `2026-08-25 GITHUB热度上升`
  - 草稿父 `media_id`：`6wyONKSWCvmdw_lDP7OQEecL18szuWFibg8lctnbCfF1XkAnjWMfiqfX4B9m35Z_`
  - 封面 `thumb_media_id`：`6wyONKSWCvmdw_lDP7OQEcaB3_NABy0gdpGEJbH-5lEIV9frP1Ya0RknARZ_cdt4`
  - 状态：创建并回读通过

回读核对项目：

- 标题：通过；
- 作者 `echohaoran`：通过；
- 原文链接：通过；
- 对应封面 `thumb_media_id`：通过；
- frontmatter：未泄漏；
- Markdown 标记：无；
- 完整 GitHub 仓库 URL：每篇至少 3 个；
- 正文图片数量：0；
- 来源区块：存在。

## 警告

- 原草稿箱中的 2 个定时发布草稿按用户要求保留，未删除、未修改。
- 当前微信草稿总数为 4，其中 2 个为本次新 GitHub 草稿，2 个为保留的定时发布草稿。
- 本记录不包含任何 AppSecret、access token 或其他凭据。
