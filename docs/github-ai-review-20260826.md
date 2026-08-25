# GitHub AI 项目独立质量审查（2026-08-26）

## 范围与例外

- 文章：`src/content/posts/2026-08-26-github-today-hot.md`、`src/content/posts/2026-08-26-github-rising.md`
- 研究记录：`docs/github-ai-research-20260826.md`
- 封面：`src/assets/images/github-ai-20260826-today-hot.png`、`src/assets/images/github-ai-20260826-rising.png`
- 图像 provenance：`Codex managed image_gen`；Codex 生成后仅使用 ffmpeg 做确定性的 1600×900 尺寸规范化。
- `INLINE_IMAGES=0_USER_AUTHORIZED`：每篇正文 Markdown 没有图片引用；封面通过 frontmatter 的 `image` 字段关联，正文没有 section illustration。
- 目标交接：不调用微信 API；只在所有本地、R2 和博客公网检查通过后写入 `/tmp/hermes-github-hot-trigger/20260826/READY.json`。

## 内容门禁

- 两篇标题分别为 `2026-08-26 GITHUB今日热榜`、`2026-08-26 GITHUB热度上升`。
- 每篇 3 个不同仓库，项目标题后紧跟独立 `原仓库链接` 行。
- 两篇之间没有复用仓库、组织/项目家族、核心事件或明显改写内容。
- `## 来源` 位于文章底部；每篇只保留 3 个原始 GitHub 仓库 URL。
- 没有总结段，没有疑问式标题、问句、`不是……而是……`句式或空泛商业结论。
- 没有 frontmatter 泄漏、Markdown 图片语法、字面 `\\uXXXX`、替换字符或乱码。

## 视觉和资产门禁

| 文件 | 尺寸 | 格式 | SHA-256 | 检查 |
|---|---:|---|---|---|
| `github-ai-20260826-today-hot.png` | 1600×900 | PNG RGB | `21cc0452be3accaa965fa1be9fca67e3e0f11f8d609e67d6e79ac3b15faa1cd8` | 已视觉检查 |
| `github-ai-20260826-rising.png` | 1600×900 | PNG RGB | `05267e431461c4d5bae5588771a92aad182839d384d648fe34b98f997c2ef90c` | 已视觉检查 |

- 今日封面像素检查：左侧 GitHub Logo；右侧日期 `2026-08-26`、准确标签 `今日热榜`、准确项目名 `Megatron-LM`、`InvokeAI`、`ONNX Runtime`；无额外文字、烟雾、白色雾化或浅色光晕。
- 热度封面像素检查：左侧 GitHub Logo；右侧日期 `2026-08-26`、准确标签 `热度趋势榜`、准确项目名 `Kortix`、`deco Studio`、`qwen-ui-lab`；无额外文字、烟雾、白色雾化或浅色光晕。
- 两张封面在缩略图尺寸仍保持文字可读、左右布局平衡、渐变连续、主题与文章项目一致。
- 两个封面 R2 公网地址均已上传并独立回读 HTTP 200、`content-type: image/png`。

## 构建和机械验收

- `npm run check`：通过，0 errors；保留项目已有 18 hints。
- `npm run lint`：完成；仅报告项目已有提示，未把不相关的自动修复纳入任务 allowlist。
- `npm run build`：通过，826 page(s) built。
- `git diff --check`：通过。
- 独立脚本确认：两篇文章均 3 个仓库、正文图片数 0、来源区块存在、编码检查通过、封面均为 1600×900 PNG。
- 渲染 HTML 的 `<img>` 仅为站点既有头像/页面装饰；文章 Markdown 正文没有 inline image。封面 URL 由 frontmatter 保存并用于后续发布交接。

## R2 与博客公网

- `https://images.echohaoran.top/my-blog/github-ai-20260826/github-today-hot.png`：HTTP 200，`image/png`，1394311 bytes。
- `https://images.echohaoran.top/my-blog/github-ai-20260826/github-rising.png`：HTTP 200，`image/png`，1605993 bytes。
- 博客页面 URL 将在 Git push 后独立检查：`https://blog.echohaoran.top/posts/2026-08-26-github-today-hot/`、`https://blog.echohaoran.top/posts/2026-08-26-github-rising/`。

## 发布状态

- 本地质量门禁、Git push 和 R2 验证通过。
- 固定 Git commit：`6e95dcee154d0816bb18d39c5df9cb4c8c4bf485`，已推送到 `origin/main`。
- 博客公网验证阻断：两个 canonical URL 以及两轮 cache-busted URL 均返回 HTTP 404（`text/html`，20722 bytes）。当前状态为 `DEPLOYMENT_NOT_VERIFIED`。
- 微信：本任务不调用 `draft/add`、`draft/update`，不上传微信永久素材，不修改草稿箱。
- 交接目录已原子写入 `/tmp/hermes-github-hot-trigger/20260826/BLOCKED.json`；由于博客 404，未写入 `READY.json`。
