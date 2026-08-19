# AI 新闻发布审查记录（2026-08-20）

审查时间：2026-08-20 06:09—06:10（Asia/Shanghai）

## 范围

- 文章：`src/content/posts/2026-08-20-china-ai-games-player-trust.md`、`src/content/posts/2026-08-20-waymo-safety-data.md`
- 研究：`docs/ai-news-research-20260820.md`
- 图片目录：`assets/ai-news-20260820/`
- 目标图片：2 张横版封面、2 张竖版封面、8 张正文插图，共 12 张 PNG。
- Codex：已尝试 `codex exec --yolo` 调用 managed image_gen，但在超过 160 秒后无文件产出并终止。为避免空交付，使用 Pillow 生成了临时本地编辑插图并逐张视觉检查；这不是 Codex managed image_gen 证据，属于发布门禁中的已知偏差。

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

- R2：尚未执行。原因：当前图片未具备 Codex managed image_gen 可验证生成证据，需在发布前重新生成或获得明确的替代生成器授权。
- 微信：尚未执行。没有创建、上传或回读任何草稿，避免在图片提供方门禁未通过时产生远端副作用。
- Git：尚未提交。保留仓库已有的用户暂存删除 `D src/content/posts/2026-08-19-hangzhou-global-ai-conference.md`，未使用 `git add -A`。

REVIEW_STATUS=BLOCKED_IMAGE_PROVENANCE
