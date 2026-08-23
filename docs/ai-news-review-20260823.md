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
- 标题：亚洲AI算力扩张重排数据中心产业链
- 主题：亚太 AI 计算与数据中心基础设施扩张
- 结构：4 个实质小节，4 张正文图，一一对应
- 底部 `## 来源`：存在，5 条可点击链接

### 国际

- 路径：`src/content/posts/2026-08-23-ai-art-copyright-brainrot.md`
- 标题：意大利脑残梗争议检验AI角色版权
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

备注：国际横版封面第一次生成出现鞋面品牌标志，独立视觉审查不通过；已使用一次新的独立 Codex managed image_gen 调用重生成并复查，复查结果无可识别品牌标志或随机文字，标签 `AI ART / COPYRIGHT / BRAINROT` 准确可读。重生成后的实际 hash 已记录为 `bf1ad6539e6629266dddbd152b58678447cb5c0be6e8f4de768181804a4549d3`。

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
- 凭据扫描：PASS；只提交显式文章、图片和审查记录 allowlist

## 博客与 R2 远端验证

- 当前 Git HEAD：`83d2544`，`origin/main` 已回读与本地一致。
- R2：12/12 文件重新上传命令成功；12/12 canonical URL 返回 HTTP 200、`content-type: image/png`。
- 代表性国际横版封面远端与本地 hash 一致：`bf1ad6539e6629266dddbd152b58678447cb5c0be6e8f4de768181804a4549d3`。
- 本地 `npm run check`：0 errors；`npm run build`：816 pages built；自定义结构、distinct hash、PNG 和编码检查 PASS。
- 博客页面此前已验证 2/2 HTTP 200；本轮未修改文章 Markdown，仅替换图片资产。

## 旧文章、旧资产和微信公众号草稿

- 旧文章/旧研究/旧审查记录/旧图片目录：本轮不是全量重做，未删除；`NOT_DELETED / NOT_REQUESTED`。
- 本次重试前远端 `draft/batchget`：0 个；因此无旧草稿需要删除。
- 本次使用白名单远端 `root@154.222.24.65`，上传 12 个永久图片素材并创建 2 个独立父草稿；随后未创建重复父草稿，全部使用 `draft/update` 原地修复。
- 国内父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEREmKK2tSbTy0q91bCgZ6r7MMChF-TdC3rjtaauk9491`。
- 国际父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEc74aWRUdxzYBQOmpPY8J2ByidzGQryHS4dHqdUNVLUV`。
- 最终远端 `draft/batchget`：`total_count=2`、`item_count=2`；标题各 1 个，无重复目标标题。
- 两条 `draft/get`：`errcode=0`、`news_item_count=1`、作者 `echohaoran`、原文链接、封面素材和 4 张正文图均回读；未发现字面 `\\uXXXX` 或 frontmatter 泄漏。
- 微信会将自定义 HTML 转换为带 `data-layout-id` 的 `<h1>` 和 `<section>`，因此不保留字面 `<h2>来源</h2>`。来源标题/文字在正文末尾仍可读回，但本次最终转换后的 `draft/get` HTML 未检出 `<a>` 标签，来源链接的可点击属性未验证。国际稿最小 `draft/update` 返回 `errcode=0`，标题结构和 4 张图已再次读回。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_WECHAT_SOURCE_LINK_READBACK_UNVERIFIED`

Codex managed image_gen 12/12、文章结构、编码、构建、R2 和微信公众号草稿主体均有实际回读证据。微信公众号草稿箱已确认 2 个目标父草稿且无重复，标题、作者、原文链接、封面和正文图片数量均匹配。需要保留的阻断性警告是：微信服务端会重写 HTML，最终 `draft/get` 未检出 `<a>` 标签，因此底部来源链接的可点击性未验证；不能宣称微信公众号质量门禁无条件通过。博客公网状态沿用此前 2/2 HTTP 200 验证；本轮未删除旧文章或旧日期资产。
