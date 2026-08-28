# GitHub AI 开源项目质量审查记录（2026-08-28）

## 审查时间
2026-08-28 14:45 CST（2026-08-28 06:45 UTC）

## 审查范围
- 文章：`src/content/posts/2026-08-28-github-today-hot.md`、`src/content/posts/2026-08-28-github-rising.md`
- 封面：`assets/github-ai-20260828/github-today-hot.png`、`assets/github-ai-20260828/github-rising.png`
- 研究记录：`docs/github-ai-research-20260828.md`

## 编辑审核

### 标题前缀
- [x] 今日热榜：`2026-08-28 GITHUB今日热榜`
- [x] 热度上升：`2026-08-28 GITHUB热度上升`

### 风格检查
- [x] 无疑问式标题
- [x] 无反问句
- [x] 无"不是……而是……"结构
- [x] 使用直接陈述句
- [x] 无宣传性空话

### 来源区块
- [x] 今日热榜底部有 `## 来源` 区块
- [x] 热度上升底部有 `## 来源` 区块
- [x] 来源仅包含选定项目的 GitHub 仓库链接

## 结构审核

### 今日热榜
- 项目数：3（career-ops、gemini-cli、headroom）
- 每个项目标题下有独立仓库链接
- 无正文图片引用（封面模式）

### 热度上升
- 项目数：3（tokentab、OpenInstinct、jardinero）
- 每个项目标题下有独立仓库链接
- 无正文图片引用（封面模式）

### 重复检测
- 两篇文章无共用仓库
- 与历史文章（2026-08-27、2026-08-26）无重复项目

## 编码审核
- [x] 无字面 `\uXXXX` 转义序列
- [x] 无替换字符
- [x] 无乱码
- [x] UTF-8 编码正确

## 图片审核

### 封面路径
| 文章 | 本地路径 | 尺寸 | SHA-256 |
|---|---|---|---|
| 今日热榜 | `assets/github-ai-20260828/github-today-hot.png` | 2624x1472 (16:9) | 3f35e3dbd5807a254d3d5331ae300299ad1a020115564117e9ba91958552d85e |
| 热度上升 | `assets/github-ai-20260828/github-rising.png` | 2624x1472 (16:9) | 6f39319aaa1e4e7d3450e2bba460b8e07c831c9a5d79ae3b3385b075740bb5bd |

### R2 公网 URL
- 今日热榜：`https://images.echohaoran.top/github-ai-20260828/github-today-hot.png` — HTTP 200, content-type: image/png
- 热度上升：`https://images.echohaoran.top/github-ai-20260828/github-rising.png` — HTTP 200, content-type: image/png

### Provenance
- 两幅封面均通过 Agnes managed image_gen 生成

## 构建审核
- [x] `npm run build` 成功（16.07s，840 页面）
- [x] `npm run lint` 通过（3 warnings，非错误）
- [x] 搜索索引已更新（public/search-index.json）

## 部署验证
- [x] 今日热榜页面：`https://echohaoran.top/posts/2026-08-28-github-today-hot/` — 标题匹配，内容正确
- [x] 热度上升页面：`https://echohaoran.top/posts/2026-08-28-github-rising/` — 标题匹配，内容正确

## 交付状态
- 状态：READY
- Git commit：cac9431
- INLINE_IMAGES：0_USER_AUTHORIZED
- 微信草稿箱：未修改（由 daily-ai-news-blog-wechat 负责）
