# AI 新闻发布审查记录 — 2026-08-19

## 选题与文件

- 国内：`src/content/posts/2026-08-19-hangzhou-global-ai-conference.md`
- 国际：`src/content/posts/2026-08-19-openai-cerebras-ultrafast.md`
- 研究记录：`docs/ai-news-research-20260819.md`
- Git 分支：`main`；任务开始时本地落后 `origin/main` 2 个提交，工作区已有用户删除、修改和未跟踪文件，均未覆盖。

## 图片

- 目录：`public/images/ai-news-20260819/`
- 共 12 张 PNG：2 张 16:9 横版封面、2 张 9:16 竖版封面、8 张 4:3 正文插图。
- 横版尺寸：1672×941；竖版尺寸：945×1680；正文尺寸：1448×1086。
- 生成方式：Codex managed image_gen；图片存在性、PNG 格式和尺寸已用 `file` 核验。
- 每篇文章 4 个主章节，每章紧随 1 张对应正文插图；文章末尾有可点击的 `## 来源` 列表。

## 新闻核验

- 研究记录包含 5 篇国内候选和 5 篇国际候选。
- 主 SearXNG 可返回 JSON 和非空结果。
- 动态发现的公开实例 `https://search.mectov.my.id/` 对测试查询返回 HTTP 200、JSON 和 10 条非空结果，满足公开实例检索闸门。
- 国内文章使用杭州市人民政府和大会官网核对活动事实；国际文章使用 OpenAI 与 Cerebras 一手页面核对 Ultrafast 预览、峰值速度和服务边界。
- 文章明确区分供应商披露、活动组织方信息和独立验证，不把宣传材料或峰值指标扩展成市场份额、收入或普遍性能结论。

## 命令结果

| 命令 | 结果 | 说明 |
|---|---:|---|
| `npm run check` | 通过 | exit 0，0 errors，0 warnings，18 hints |
| `npm run lint` | 通过 | exit 0；Biome 自动修改了既有生成相关文件，未将其纳入本任务范围 |
| `npm run build` | 通过 | exit 0，812 pages built |
| `git diff --check` | 通过 | exit 0，无空白错误 |

## R2 上传与公网验证

- 已上传本任务 12 张图片到 `my-blog/` 素材路径。
- 12/12 公网 URL 返回 HTTP 200，`Content-Type: image/png`。
- 未在 Git 中写入 `.env`、AppSecret、access_token、API key、私钥或其他凭据。

## 微信公众号

- 所有微信请求均从 `root@154.222.24.65` 发起。
- 已上传 12 张永久素材，保留原始文件名；素材上传数量：12。
- 历史执行记录返回合并草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEWz73CGdXmGUCQghvOXJtnV7j1snZG2ZgROp5NH54lXd`。
- 本次从远端重新回读 `draft/batchget`：接口返回 `total_count=3`。两篇目标标题各出现 2 个条目；每个条目均验证到作者 `echohaoran`、正确原文链接、封面、4 张正文图片和来源段落。
- 草稿箱存在重复目标稿件警告。未在没有明确删除授权的情况下删除旧稿；永久素材未删除，远端临时文件已清理。

## Git

- 已只暂存本任务新增的 16 个文件，未包含工作区原有删除、修改和未跟踪文件。
- 初次 push 因远端在任务期间新增提交而被拒绝；随后暂存并恢复用户改动，rebase 到最新 `origin/main` 后成功推送。
- 最终提交：`751e5c8 feat: add AI news update for 20260819`。
- 推送结果：`origin/main` 已更新，工作区仍保留原有用户改动。

## 审查结论

```text
CONTENT_CHECK=PASS
BUILD_CHECK=PASS
R2_UPLOAD=PASS
WECHAT_DRAFT=PASS_WITH_WARNING
GIT_COMMIT=PASS
GIT_PUSH=PASS
REVIEW_STATUS=PASS_WITH_WARNING
```

阻塞项：无。工作区仍保留任务开始前的用户改动，未混入本次提交。
