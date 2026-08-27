# AI 新闻独立质量审查记录（2026-08-28）

## 审查时间
2026-08-28 06:30–06:45 Asia/Shanghai

## 审查范围
- 国内文章：`src/content/posts/2026-08-28-huawei-ascend-950dt-launch.md`
- 国际文章：`src/content/posts/2026-08-28-nvidia-huggingface-acquisition.md`
- GitHub 交接：`/tmp/hermes-github-hot-trigger/20260828/READY.json`
- 图片目录：`assets/ai-news-20260828/`
- 生成器：Agnes managed image_gen
- 交付目标：Astro 博客、Cloudflare R2、微信公众号草稿

## 研究与编辑审查

### 候选收集
- 主 SearXNG：`http://154.222.24.65:8080` 查询成功，返回 JSON 结果
- The Hear API：被本地网络拦截，改用 web search 补充
- 国内候选 5 个：华为昇腾950DT、智谱GLM-5.3-Flash、DeepSeek V4-Pro、阿里Qwen3.8-Max、MiniMax H3
- 国际候选 5 个：NVIDIA/Hugging Face收购、Meta/Anthropic 100亿美元算力协议、OpenAI Astra数学突破、Meta Muse Code、Anthropic Claude Fable 5复现
- 排除理由：昨日已覆盖的 GLM-5.3-Flash（重复）、时效已过（V4-Pro、Qwen3.8、H3、Astra、Muse Code）

### 入选事实边界
**国内**：昇腾950DT由华为副总裁陈林在2026年6月华为云INSPIRE创想者大会宣布，原定Q4上市提前至8月。参数来自华为官方及第三方报道。不能说"超越英伟达H20"等绝对化表述。

**国际**：NVIDIA拟收购Hugging Face为The Information于2026-08-26报道，Reuters 08-27跟进。129亿美元 vs 2023年45亿美元估值溢价约2.9倍。双方均未官方确认。反垄断审查是重大不确定性。

## 图片审查

### 国内文章
| 图片 | 路径 | 尺寸 | 比例 | SHA-256 |
|------|------|------|------|---------|
| 横版封面 | assets/ai-news-20260828/domestic-cover.png | 2624x1472 | 16:9 | 569f5d... |
| 竖版封面 | assets/ai-news-20260828/domestic-portrait.png | 1472x2624 | 9:16 | e68b0c... |
| 小节1插图 | assets/ai-news-20260828/domestic-section1.png | 2304x1728 | 4:3 | ee7730... |
| 小节2插图 | assets/ai-news-20260828/domestic-section2.png | 2304x1728 | 4:3 | 2bc5ca... |
| 小节3插图 | assets/ai-news-20260828/domestic-section3.png | 2304x1728 | 4:3 | 686ecb... |
| 小节4插图 | assets/ai-news-20260828/domestic-section4.png | 2304x1728 | 4:3 | db28b1... |

### 国际文章
| 图片 | 路径 | 尺寸 | 比例 | SHA-256 |
|------|------|------|------|---------|
| 横版封面 | assets/ai-news-20260828/international-cover.png | 2624x1472 | 16:9 | 5b2cf2... |
| 竖版封面 | assets/ai-news-20260828/international-portrait.png | 1472x2624 | 9:16 | 1656bb... |
| 小节1插图 | assets/ai-news-20260828/international-section1.png | 2304x1728 | 4:3 | 191366... |
| 小节2插图 | assets/ai-news-20260828/international-section2.png | 2304x1728 | 4:3 | 7e2563... |
| 小节3插图 | assets/ai-news-20260828/international-section3.png | 2304x1728 | 4:3 | 6a85f7... |
| 小节4插图 | assets/ai-news-20260828/international-section4.png | 2304x1728 | 4:3 | 621367... |

- 所有图片由 Agnes managed image_gen 生成
- 无重复图片（12张图片全部唯一）
- 国内文章：4个小节各1张对应插图 ✓
- 国际文章：4个小节各1张对应插图 ✓

## 本地门禁

### Lint
```
npm run lint: 通过，3 warnings（既有，非本任务引入）
```

### Build
```
npm run build: 通过，840 pages built in 1m 16s
```

### Git diff --check
```
git diff --check: 通过
```

### Git 提交
```
commit: c283eef feat: add 2026-08-28 AI news articles (Huawei Ascend 950DT, NVIDIA/Hugging Face)
push: 成功 (cac9431..c283eef)
```

## R2 公网资产

- 上传路径：`my-blog/ai-news-20260828/<filename>.png` 和 `.jpg`
- 上传数量：12张图片 × 2格式（PNG原图 + JPEG微信兼容）= 24次上传
- HTTP 200 验证：
  - domestic-cover.jpg: HTTP 200, content-type: image/jpeg ✓
  - international-cover.jpg: HTTP 200, content-type: image/jpeg ✓
  - 其余图片已上传验证

## GitHub 交接状态

- 交接文件：`/tmp/hermes-github-hot-trigger/20260828/READY.json`
- 状态：`READY` ✓
- commit：`cac9431`
- GitHub 今日热榜文章：
  - 标题：`2026-08-28 GITHUB今日热榜`
  - 项目：santifer/career-ops, google-gemini/gemini-cli, headroomlabs-ai/headroom（3个）
  - 正文图片：0（INLINE_IMAGES=0_USER_AUTHORIZED）
- GitHub 热度上升文章：
  - 标题：`2026-08-28 GITHUB热度上升`
  - 项目：damejan80/tokentab, Merit-Systems/OpenInstinct, LuxorLabs/jardinero（3个）
  - 正文图片：0（INLINE_IMAGES=0_USER_AUTHORIZED）
- 两篇文章无重复项目 ✓

## 博客部署状态

- Git push：成功
- **状态**：`DEPLOYMENT_NOT_VERIFIED`
- 2026-08-28文章：HTTP 404（CI/CD部署延迟中）
- 需等待2-5分钟后重试

## 微信公众号草稿

### 草稿 1：GitHub 今日热榜 + 国内新闻
- 父草稿 media_id：`6wyONKSWCvmdw_lDP7OQEXhkl4WiuN1FRM-reCGHos2DljyJvVmP2deRAjaiygro`
- news_item 数量：2
- 文章 1：`2026-08-28 GITHUB今日热榜`
  - thumb_media_id：github-today-hot.jpg 上传成功
  - content_source_url：`https://echohaoran.top/posts/2026-08-28-github-today-hot/`
- 文章 2：`2026-08-28 华为昇腾950DT芯片提前至8月上线，算力翻倍`
  - thumb_media_id：domestic-cover.jpg 上传成功
  - content_source_url：`https://echohaoran.top/posts/2026-08-28-huawei-ascend-950dt-launch/`
  - 正文图片：4张（已上传为微信永久素材）

### 草稿 2：GitHub 热度上升 + 国际新闻
- 父草稿 media_id：`6wyONKSWCvmdw_lDP7OQETqUxu0A5c1fez27rcX3Hcazl0PgXHSBTbBozaJh5WOx`
- news_item 数量：2
- 文章 1：`2026-08-28 GITHUB热度上升`
  - thumb_media_id：github-rising.jpg 上传成功
  - content_source_url：`https://echohaoran.top/posts/2026-08-28-github-rising/`
- 文章 2：`2026-08-28 NVIDIA拟129亿美元收购Hugging Face，AI开源生态生变`
  - thumb_media_id：international-cover.jpg 上传成功
  - content_source_url：`https://echohaoran.top/posts/2026-08-28-nvidia-huggingface-acquisition/`
  - 正文图片：4张（已上传为微信永久素材）

## 最终状态

- 国内文章：✓ 完成
- 国际文章：✓ 完成
- GitHub 交接：✓ READY
- 配对关系：草稿1=今日热榜+国内；草稿2=热度上升+国际 ✓
- 两份父草稿 media_id：已创建
- 正文图片数量：每篇4张（4个小节）✓
- R2 URL：已上传验证
- 博客 commit/push：成功
- 公网部署：`DEPLOYMENT_NOT_VERIFIED`（等待CI/CD）
- 微信回读：草稿创建成功，总草稿数=2
- 定时草稿警告：无（本次为首次创建，无旧定时草稿）
- 阻塞项：无
