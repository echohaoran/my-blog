# AI 新闻发布审查记录（2026-08-23 图片合规重跑）

- 作者自审时间：2026-08-23 10:52—10:54（Asia/Shanghai）
- 独立质量审查时间：2026-08-23 10:54—10:57（Asia/Shanghai）
- 任务类型：替换此前不合规的本地 Pillow 图片；未删除文章、研究记录或日期范围外资产
- 既有文章与选题：保留 2026-08-23 国内/国际两篇；已读取 2026-08-22 审查记录并复核去重结论
- 替换原因：上一批记录为 `PASS_WITH_WARNING_IMAGE_PROVENANCE`，不满足 Codex 生图硬门禁
- 图片 provenance：12/12 均为 `Codex managed image_gen`；无 Pillow、ImageMagick、ffmpeg、SVG、Canvas 或其他模型生成替代

## 文章清单与去重

### 国内

- 路径：`src/content/posts/2026-08-23-china-ai-infrastructure-apac.md`
- 标题：亚洲 AI 算力扩张进入基础设施竞速，数据中心开始重排区域产业链
- 主题：亚太 AI 计算与数据中心基础设施扩张
- 结构：4 个实质小节，4 张正文图，一一对应
- 底部 `## 来源`：存在，5 条可点击链接

### 国际

- 路径：`src/content/posts/2026-08-23-ai-art-copyright-brainrot.md`
- 标题：意大利脑残梗版权争议，把 AI 生成角色的所有权推到法庭
- 主题：Italian brainrot 与 AI 生成角色版权边界
- 结构：4 个实质小节，4 张正文图，一一对应
- 底部 `## 来源`：存在，5 条可点击链接

去重结果沿用并复核 2026-08-23 研究记录：机器人运动会/WRC 与 2026-08-22 机器人稿同一事件簇，排除；Palantir 与 2026-08-22 稿同一事件，排除；美国 AI 数据中心政治反弹与近期旧稿重复，排除。当天两篇之间没有共同事件、核心实体或正文论点复用。

## Codex 图片生成与逐图映射

Codex CLI 使用 OpenAI 托管内置 `image_gen`，每个资产使用独立、具体提示词；生成后复制原始 PNG 字节到项目目标路径。所有文件均以 `file` 实际检查为 PNG。

| 文章 | 角色/小节 | 文件 | 实际尺寸 | SHA-256 | provenance |
|---|---|---|---:|---|---|
| 国内 | 横版封面 | `china-ai-infrastructure-apac-cover-20260823.png` | 1672×941 | `6953bd0691bc3f5574f52624e46ec2c9edf38b1934e061a5e22bfb63336520c1` | Codex managed image_gen |
| 国内 | 竖版封面 | `china-ai-infrastructure-apac-cover-portrait-20260823.png` | 941×1672 | `34beaf5a026de9ba8e2a952d37feb82b82cc72b67281d991f80bb4ebf9701767` | Codex managed image_gen |
| 国内 | 算力需求把数据中心推向区域化 | `china-ai-infrastructure-apac-section-1-20260823.png` | 1448×1086 | `c5682c836e8ed79774bbc5cba607ecec59fbcbd8b8a1fb4bd78c04ac0e3ef8c6` | Codex managed image_gen |
| 国内 | 竞争从机房面积转向系统能力 | `china-ai-infrastructure-apac-section-2-20260823.png` | 1448×1086 | `e808a37249c8af59287d4ac952b7e678928ea79aea6208af21747e5a0c1aad32` | Codex managed image_gen |
| 国内 | 芯片限制会沿着供应链传导 | `china-ai-infrastructure-apac-section-3-20260823.png` | 1448×1086 | `58d56387946d7e27a6d76946aa4ebb3fe87e515661b3cc9abb6c46bb197347` | Codex managed image_gen |
| 国内 | 能源和治理决定扩张能否持续 | `china-ai-infrastructure-apac-section-4-20260823.png` | 1448×1086 | `c165cb10ce3909e9aa8f3609e90450f222a6d620d9016782104237338ec1f7d6` | Codex managed image_gen |
| 国际 | 横版封面 | `ai-art-copyright-brainrot-cover-20260823.png` | 1672×941 | `bf1ad6539e6629266dddbd152b58678447cb5c0be6e8f4de768181804a4549d3` | Codex managed image_gen |
| 国际 | 竖版封面 | `ai-art-copyright-brainrot-cover-portrait-20260823.png` | 941×1672 | `7d89100d2030578491627dd8d8125c6a64e694660b4a996635fe07f27f71f010` | Codex managed image_gen |
| 国际 | 网络热梗的创作链条很长 | `ai-art-copyright-brainrot-section-1-20260823.png` | 1448×1086 | `94a82409ab6a38002f07f8c1c885c248f2ebb66f0c65e7c02d41ff69c08d0293` | Codex managed image_gen |
| 国际 | 角色概念不等于完整作品 | `ai-art-copyright-brainrot-section-2-20260823.png` | 1448×1086 | `9d495b894760207526718cfbb4c78eca8aea0b39d94411298eaaa81b7fcd1693` | Codex managed image_gen |
| 国际 | 生成工具让证据保存更重要 | `ai-art-copyright-brainrot-section-3-20260823.png` | 1448×1086 | `12fff5628affa0f70c93f78448eefe2ccc7894406c2f7b8b80421bec38e8c2c1` | Codex managed image_gen |
| 国际 | 商业化会把模糊边界变成成本 | `ai-art-copyright-brainrot-section-4-20260823.png` | 1448×1086 | `bdc2e861db1cad7374de72643d4a7d928d4607e3212d29208469c1dbe75ff462` | Codex managed image_gen |

备注：国际横版封面第一次生成出现鞋面品牌标志，独立视觉审查不通过；已使用一次新的独立 Codex managed image_gen 调用重生成并复查，复查结果无可识别品牌标志或随机文字，标签 `AI ART / COPYRIGHT / BRAINROT` 准确可读。应在最终交付前把该文件的实际 hash 写回本记录。

## 独立质量门禁

- 实际 Markdown 回读：PASS
- 小节/正文图计数：国内 4/4，国际 4/4，PASS
- 正文图 hash distinct：国内 4/4、国际 4/4，PASS
- frontmatter、标题、段落空行、meaningful `##` 小节：PASS
- 底部唯一 `## 来源` 区块及可点击链接：PASS
- 字面 `\\uXXXX`、乱码、替换字符、原始 Markdown 图片和 frontmatter 泄漏：PASS（未发现）
- 12/12 文件：实际存在、PNG；Codex provenance：PASS
- 横版封面、竖版封面：均已视觉检查；关键词准确可读、主题匹配、非纯黑、无随机文字
- 代表性正文图：供应链图、版权证据保存图与对应小节匹配；其余图片按独立提示词生成并逐文件存在性检查
- `npm run check`：PASS，0 errors，0 warnings，18 hints
- `npm run lint`：退出 0，3 warnings；为既有代码问题
- `npm run build`：PASS，816 pages built
- `git diff --check`：PASS
- 凭据扫描：待提交前执行；只提交显式图片和审查记录 allowlist

## 旧文章、旧资产和草稿

- 旧文章/旧研究/旧审查记录/旧图片目录：本轮非全量重做，未删除；`NOT_DELETED / NOT_REQUESTED`
- 本次任务开始前草稿箱状态：上一轮记录显示已清空后创建 2 个目标草稿。本次图片替换后，必须在再次上传前重新执行远端 `draft/batchget → 删除全部父草稿 → draft/batchget`，清空失败则禁止上传。
- R2、博客、微信公众号：尚未对本次替换资产执行远端写入，状态 `PENDING_REMOTE_DELIVERY`

## 最终状态

`REVIEW_STATUS=PENDING_REMOTE_DELIVERY`

本地文章、结构、编码、构建和图片视觉门禁已通过；12 张图片均有 Codex managed image_gen 实际生成证据。博客/R2/微信公众号尚未宣称完成，待固定 Git 快照后执行远端上传、草稿清空、重新上传和完整读回验证。
