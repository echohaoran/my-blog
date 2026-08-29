# GitHub AI 内容独立审核记录（2026-08-29）

## 审核结论

**LOCAL_ACCEPTANCE=PASS_WITH_WARNING**

- 文章正文已完整重写，未复用旧 2026-08-29 文章正文。
- `INLINE_IMAGES=0_USER_AUTHORIZED`。
- 每篇文章 3 个仓库，两篇文章仓库交集为空。
- 每个项目标题下紧跟独立原仓库链接，每个项目有 3 个信息密度足够的正文段落。
- 每个项目正文覆盖问题、核心能力、技术或工作流机制、关键目录或入口、安装与使用、适用对象、依赖、许可证、维护状态、现实限制和事实依据。
- 文章底部均存在 `## 来源`，且仅列本篇三个 GitHub 原仓库 URL。
- 没有正文插图、Markdown 图片语法、literal escaped Unicode、替换字符、问句、自问自答或“不是……而是……”结构。
- 没有创建微信公众号草稿。

警告来自图片提供商降级。Codex/OpenAI managed `image_gen` 按要求首先尝试两次，但 Codex CLI OAuth 刷新失败并返回 401，错误为 refresh token 已被使用。按照用户授权的后备链改用 MiniMax `image-01` 生成两张全新无文字背景，再用本地 Pillow 与 Noto Sans CJK 字体渲染经过核对的 UTF-8 日期、中文榜单标签和项目名。未使用 Agnes。

## 日期与范围

用户提示前部保留了旧固定标题日期，提示末尾又明确要求文章日期、文件名、资产目录和报告日期统一使用运行时中国标准时间当前日期，并禁止沿用旧固定日期。本次运行的中国标准时间日期是 2026-08-29，因此最终统一使用 2026-08-29。

### 文章

- `src/content/posts/2026-08-29-github-today-hot.md`
  - 标题：`2026-08-29 GITHUB今日热榜`
  - 仓库：`github/spec-kit`、`Comfy-Org/ComfyUI`、`thedotmack/claude-mem`
- `src/content/posts/2026-08-29-github-rising.md`
  - 标题：`2026-08-29 GITHUB热度上升`
  - 仓库：`singula-ai/alego`、`zidniryi/unbagrnd`、`rexadbapp/io`

### 研究记录

- `docs/github-ai-research-20260829.md`
- 记录 GitHub API 精确查询 URL、响应数量、速率限制、滚动窗口、公共 SearXNG 可用性、历史去重、候选证据、许可证核验、限制和排除理由。
- `damejan80/tokentab` 因 README、包入口和实际联网执行代码严重不一致而被排除。

## 封面验收

### 今日热榜

- 最终路径：`assets/github-ai-20260829/github-today-hot.png`
- SHA-256：`3b988e356ca07491315c866b9809fda100b9fa9b188b7b8743f6d7d3eb73300e`
- 格式与尺寸：PNG，1600 × 900，16:9
- 背景提供商：MiniMax `image-01`，Codex managed `image_gen` 401 后备
- 文字层：Pillow + `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc`
- 像素检查：左侧可识别的 GitHub 风格猫形标志；右侧依次为 `2026-08-29`、`今日热榜`、`spec-kit`、`ComfyUI`、`claude-mem`。三个项目名拼写正确，没有额外文字、随机数字、伪文字、白烟、白雾、云状光晕或硬黑色面板。缩略图状态下日期、榜单标签和项目名保持可读。

### 热度上升

- 最终路径：`assets/github-ai-20260829/github-rising.png`
- SHA-256：`83a7433b327f372fc133d1f50f8dc64ad5ac236b7b9266d0fb84f537a954c6c9`
- 格式与尺寸：PNG，1600 × 900，16:9
- 背景提供商：MiniMax `image-01`，Codex managed `image_gen` 401 后备
- 文字层：Pillow + `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc`
- 像素检查：左侧可识别的 GitHub 风格猫形标志；右侧依次为 `2026-08-29`、`热度趋势榜`、`Alego`、`unbagrnd`、`io`。三个项目名拼写正确，没有额外文字、随机数字、伪文字、白烟、白雾、云状光晕或硬黑色面板。缩略图状态下文字保持可读。

## 机械验收

- `2026-08-29-github-today-hot.md`
  - 项目二级标题：3
  - 独立原仓库链接：3
  - Markdown 正文图片：0
  - UTF-8 字节数：7439
- `2026-08-29-github-rising.md`
  - 项目二级标题：3
  - 独立原仓库链接：3
  - Markdown 正文图片：0
  - UTF-8 字节数：7580
- 两篇仓库交集：0
- 两张封面均为 PNG 1600 × 900。
- 构建产物存在两个文章路由；渲染 HTML 均包含来源标题与三个对应原仓库 URL，正文内容区没有项目内联图片。

## 构建验收

执行命令与结果：

1. `npm run check`：PASS，0 errors；项目原有 18 hints。
2. `npm run lint`：PASS，Biome 检查 101 个文件；保留项目原有 3 warnings。命令报告修复 1 个文件，但最终工作区状态相对测试前没有新增任务外修改。
3. `npm run build`：PASS，构建 832 个页面；两个新文章路由均生成。
4. `git diff --check`：PASS。

运行 lint/build 前保存了 `public/search-index.json` 和 `src/data/taxonomies.ts` 的现状，完成后按字节恢复，避免覆盖预先存在的用户暂存修改。没有执行 broad reset、clean 或 `git add -A`。

## Git 与工作区隔离

运行开始时存在大量已暂存删除，以及 `public/search-index.json`、`src/data/taxonomies.ts` 的已暂存修改。这些内容视为用户所有。本任务只允许提交以下六个路径：

- `src/content/posts/2026-08-29-github-today-hot.md`
- `src/content/posts/2026-08-29-github-rising.md`
- `assets/github-ai-20260829/github-today-hot.png`
- `assets/github-ai-20260829/github-rising.png`
- `docs/github-ai-research-20260829.md`
- `docs/github-ai-review-20260829.md`

提交使用显式路径和 `git commit --only`，不纳入其他已暂存删除或修改。

## 远程交付

- 本地验收快照提交：`43a7367f9e98fd8c358fee5b2f8026aace3e6203`
- R2 今日热榜封面：`https://images.echohaoran.top/my-blog/github-ai-20260829/github-today-hot.png`
  - HTTP 200，`Content-Type: image/png`
  - 缓存破坏下载文件 SHA-256 与本地文件一致：`3b988e356ca07491315c866b9809fda100b9fa9b188b7b8743f6d7d3eb73300e`
- R2 热度上升封面：`https://images.echohaoran.top/my-blog/github-ai-20260829/github-rising.png`
  - HTTP 200，`Content-Type: image/png`
  - 缓存破坏下载文件 SHA-256 与本地文件一致：`83a7433b327f372fc133d1f50f8dc64ad5ac236b7b9266d0fb84f537a954c6c9`
- R2 上传对象与本地已提交封面逐字节一致。
- Git push 已验证：`origin/main` 与本地均指向 `6cec92d51d465188970b026f686d4b43a339419e`。
- Terminal-Blog 已收到调度并生成提交 `627b8865897cc12178fe644e78ba172443b3080a`，提交说明引用源提交 `6cec92d51d465188970b026f686d4b43a339419e`。
- `PASS_WITH_WARNING_PUBLIC_TEMPLATE_DEFAULT_OG`：Terminal-Blog 调度后的初始检查仍显示旧内容；后续正常请求和缓存破坏请求均返回 HTTP 200，并已读回新正文。今日热榜页面包含 `spec-kit`、`ComfyUI`、`claude-mem`，热度上升页面包含 `singula-ai/alego`、`zidniryi/unbagrnd`、`rexadbapp/io`，旧仓库集合不再出现，来源链接经站点 `/go/?url=` 跳转包装后仍对应六个原仓库。Terminal-Blog 公共模板没有把文章 frontmatter 的 `image` 字段输出到页面或 Open Graph，而是继续使用站点默认 `sticker_03.png`；两张任务封面已通过独立 R2 URL 的 HTTP、MIME、尺寸和字节哈希验证。正文部署已验证，模板的默认 OG 行为作为交付警告保留。
- 微信公众号：按任务要求不创建草稿，后续由新闻任务合并发布。
