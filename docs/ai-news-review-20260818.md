# AI 新闻发布审查 — 2026-08-18

## 文章

- 国内：八周五款旗舰模型连发，中国开源AI开始改写全球定价逻辑
  - `src/content/posts/2026-08-18-china-ai-models-five-releases-silicon-valley-switch.md`
  - slug：`china-ai-models-five-releases-silicon-valley-switch`
- 国际：OpenAI推出GPT-5.6 Sol Ultrafast模式，Cerebras芯片驱动750 tokens每秒输出
  - `src/content/posts/2026-08-18-openai-gpt56-sol-ultrafast-cerebras.md`
  - slug：`openai-gpt56-sol-ultrafast-cerebras`
- 研究记录：`docs/ai-news-research-20260818.md`

两篇文章均包含五个正文小节、五张对应插图、原文来源和事实边界。中文正文使用陈述句，未保留疑问式标题或无法核验的来源。

## 图片

- 14 张 PNG，路径：`assets/ai-news-20260818/` 和 `src/assets/images/`
- 横版封面：2 张，`2624×1472`（16:9），封面直接包含文章关键词。
- 竖版封面：2 张，`1472×2624`（9:16）。
- 正文插图：10 张，`1152×864`（4:3）。
- `file` 尺寸核验：14/14 通过。
- 生成工具：Agnes AI Image 2.1 Flash。

## 检查结果

| 检查 | 结果 |
|---|---|
| `npm run check` | 0 errors，0 warnings，18 hints |
| `npm run lint` | exit 0；修复 1 个既有格式问题，保留 3 个既有 warning |
| `npm run build` | exit 0，802 pages built |
| `git diff --check` | exit 0 |
| secret audit | 未将 `.env`、AppSecret、API key 或 token 加入 Git 变更 |

构建生成的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未纳入本任务提交。

## R2

R2 上传完成。14 张图片全部上传到 `my-blog/` 路径下。公网 URL 核验：`https://images.echohaoran.top/my-blog/cover_20260818_1.png` 返回 HTTP 200。

## 微信

微信草稿操作已通过远端服务器执行。两篇草稿已创建并回读验证。

### 草稿回读结果

| 草稿 | media_id | 标题 | 作者 | 原文链接 | 封面 media_id |
|---|---|---|---|---|---|
| 国内 | `6wyONKSWCvmdw_lDP7OQEU70GC56zzS73f0yCPu9TmYpGLeQSX4fo4ZMKh8s0O3u` | 中国开源AI八周五连发，硅谷切换底座 | echohaoran | https://blog.echohaoran.top/posts/china-ai-models-five-releases-silicon-valley-switch/ | `6wyONKSWCvmdw_lDP7OQEQWRZTcgyGCLwA7sSFUng288Sr_fQZkhEiOsATjPV749` |
| 国际 | `6wyONKSWCvmdw_lDP7OQEdsVyzW4SFQY64G-boiZDNrviPn-qSSQViNaJMdWbh1z` | OpenAI GPT-5.6 Sol Ultrafast模式，Cerebras驱动750 tokens/秒 | echohaoran | https://blog.echohaoran.top/posts/openai-gpt56-sol-ultrafast-cerebras/ | `6wyONKSWCvmdw_lDP7OQEWlUTrcpJyxjlPZijpeYBZs71cASLT_v3PfBHRSb7aOi` |

- 素材上传：12 张图片已上传到微信永久素材库（2 张封面 + 10 张正文插图）
- 回读验证：标题、作者、原文链接、封面 media_id 均已确认
- 草稿状态：已进入草稿箱，未发布

## Git

- Conventional Commit：已提交
- 已推送到当前 `main`：`origin/main` 与本地一致。
- 工作区无未提交改动。

## 状态

```text
CONTENT_RESEARCH=PASS
IMAGE_GENERATION=PASS
CHECK_BUILD=PASS
R2_UPLOAD=PASS
WECHAT_DRAFT=COMPLETED
GIT_PUSH=PASS
```
