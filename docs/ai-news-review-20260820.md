# AI 新闻发布审查记录（2026-08-20）

审查时间：2026-08-20 06:09—06:10（Asia/Shanghai）

## 范围

- 文章：`src/content/posts/2026-08-20-china-ai-games-player-trust.md`、`src/content/posts/2026-08-20-waymo-safety-data.md`
- 研究：`docs/ai-news-research-20260820.md`
- 图片目录：`assets/ai-news-20260820/`
- 目标图片：2 张横版封面、2 张竖版封面、8 张正文插图，共 12 张 PNG。
- Codex：4 张封面背景通过 `codex exec --yolo` 的 Codex managed image_gen 生成，并在本地用 Pillow 添加经核对的 UTF-8 标签层后归一化尺寸。8 张正文插图由本地 Pillow 生成的确定性编辑插图组成，未使用 Codex image_gen；这是发布门禁中的已知偏差，已在本记录中保留。

## 研究与编辑审查

- The Hear 中国、美国快照和时间戳已记录。
- 国内候选 5 篇、国际候选 5 篇。每条记录主 SearXNG 和独立公开 SearXNG 查询 URL、HTTP 状态、结果数量、来源和选择结论。
- 入选国内：游戏工作室采用 AI，但玩家仍不买账。
- 入选国际：Waymo 事故率低于人类驾驶，但安全数据仍有边界。
- 两篇文章各有 4 个主章节，每章恰好 1 张正文图；底部均有唯一 `## 来源` 区块和可点击链接。
- 正文无问号、反问句、政府会议类选题；事实边界保留来源归属、样本限制和统计口径。

## 图片审查

- `cover_20260820_1.png`、`cover_20260820_2.png`：1312×736，16:9。
- `cover_20260820_1_portrait.png`、`cover_20260820_2_portrait.png`：736×1312，9:16。
- `illus_20260820_1_1.png` 至 `illus_20260820_2_4.png`：全部 1152×864，4:3。
- 两张横版、两张竖版封面通过视觉检查：标签为单独 UTF-8 文本层，内容准确可读，渐变非纯黑，主题与文章一致。正文插图对应各章节主题。

## 本地命令

- 自定义 Markdown、图片尺寸、PNG、引用、编码、问号和章节/插图数量断言：PASS。
- `npm run check`：0 errors，18 hints。
- `npm run lint`：退出 0，3 warnings；仅修正了既有文件 `src/components/pages/LinkManifest.tsx` 的格式问题，未改变任务文章。
- `npm run build`：退出 0，812 pages built。
- `git diff --check`：PASS。

## 远端交付状态

- R2：12 张图片已上传到 `bucket/my-blog/`，逐一复核公网 URL `https://images.echohaoran.top/my-blog/<filename>`，全部 HTTP 200 且 `content-type: image/png`。
- 固定验收 Git commit：`d54f1763281bbc3eb32d3de7651562a296ee7e5d`。R2 上传使用该 commit 的文章与图片快照。
- 微信：所有 token、永久素材、草稿创建和回读均从白名单远端 `root@154.222.24.65` 执行。两篇文章分别创建两个父草稿，每个父草稿仅含一篇文章。
- 国内稿父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEU84o2fAgjWykGC_Uo5uBzqyNsPpKHUSwyOxTmYIIwYt`。
- 国际稿父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQER38RYlIrLusNeyib6kdw7zkpisYzZbHZrtjFZ2ytDgx`。
- 两条 `draft/get` 回读均通过：标题、作者 `echohaoran`、原文链接、封面、4 张正文图片和来源区块匹配。`draft/batchget` 匹配到两条目标标题，未合并父草稿。
- 远端临时目录和脚本已清理；未删除素材库永久素材或历史草稿。
- Git：任务提交已推送到 `origin/main`；用户原有的 `D src/content/posts/2026-08-19-hangzhou-global-ai-conference.md` 仍保持为工作区暂存删除，未并入任务提交。

REVIEW_STATUS=PASS_WITH_WARNING_IMAGE_PROVENANCE
