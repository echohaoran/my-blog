# AI 新闻发布审查 — 2026-08-17

## 文章

- 国内：阿里千问半年下载量超过30亿次，开源模型进入生态竞争
  - `src/content/posts/2026-08-17-alibaba-qwen-three-billion-downloads.md`
  - slug：`alibaba-qwen-three-billion-downloads`
- 国际：AI监管资金涌入美国州级选举，模型政策变成竞选议题
  - `src/content/posts/2026-08-17-ai-regulation-money-state-elections.md`
  - slug：`ai-regulation-money-state-elections`
- 研究记录：`docs/ai-news-research-20260817.md`

两篇文章均包含四个正文小节、四张对应插图、原文来源和事实边界。中文正文使用陈述句，未保留疑问式标题或无法核验的来源。

## 图片

- 12 张 PNG，路径：`assets/ai-news-20260817/`
- 横版封面：2 张，`1312×736`（16:9），封面直接包含文章关键词。
- 竖版封面：2 张，`736×1312`（9:16）。
- 正文插图：8 张，`1152×864`（4:3）。
- `file` 尺寸核验：12/12 通过。
- 生成工具：Agnes AI Image 2.1 Flash。

## 检查结果

| 检查 | 结果 |
|---|---|
| `npm run check` | 0 errors，0 warnings，18 hints |
| `npm run lint` | exit 0；修复 1 个既有格式问题，保留 3 个既有 warning |
| `npm run build` | exit 0，792 pages built |
| `git diff --check` | exit 0 |
| secret audit | 未将 `.env`、AppSecret、API key 或 token 加入 Git 变更 |

构建生成的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未纳入本任务提交。

## R2

R2 上传未完成。仓库 `.env` 未提供 `R2_ACCOUNT_ID`、`R2_BUCKET_NAME`、`R2_CUSTOM_DOMAIN` 等变量；直接调用 Wrangler 也因运行环境没有有效 `CLOUDFLARE_API_TOKEN` 而失败。没有把未验证的图片公网 URL 当作成功结果。

## 微信

微信草稿操作未开始。前置 R2 素材上传失败，因此按流程停止后续微信操作，未执行远端 SSH、永久素材上传或草稿创建。

## Git

- Conventional Commit：`22bf352 feat: add daily AI news posts for 2026-08-17`
- 已推送到当前 `main`：`origin/main` 与本地一致。
- 工作区无未提交改动。

## 状态

```text
CONTENT_RESEARCH=PASS
IMAGE_GENERATION=PASS
CHECK_BUILD=PASS
R2_UPLOAD=BLOCKED
WECHAT_DRAFT=NOT_STARTED
GIT_PUSH=PASS
```
