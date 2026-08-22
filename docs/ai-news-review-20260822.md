# AI 新闻发布审查记录（2026-08-22 重做批次）

- 作者自审时间：2026-08-22 08:12（Asia/Shanghai）
- 独立质量审查时间：2026-08-22 08:13—08:15（Asia/Shanghai）
- 远端交付回读：2026-08-22 08:16—08:20（Asia/Shanghai）
- 最终审查状态：`PASS_WITH_WARNING_PREEXISTING_STAGED_DELETIONS`

## 范围与固定版本

- 国内文章：`src/content/posts/2026-08-22-robot-realworld-testing.md`
- 国际文章：`src/content/posts/2026-08-22-palantir-public-data.md`
- 研究记录：`docs/ai-news-research-20260822.md`
- 图片目录：`assets/ai-news-20260822-rerun/`
- 图片 provenance：本地 Pillow 绘制的确定性编辑插图与独立 UTF-8 文本层，未使用 Codex managed image_gen。按质量门禁记为图片 provenance warning，不掩盖结构和内容检查结果。
- 固定验收 Git commit：`a99e0d2e637d407c3eb1023c1f8f21bb82b77750`
- GitHub `origin/main` 已读回并指向同一 commit。

## 任务开始时的旧文件与去重

任务开始前工作区已有用户暂存删除，涉及 2026-08-21、2026-08-22 旧文章、旧图片、旧研究/审查记录和旧生成脚本。本轮没有执行 broad reset、没有撤销这些 staged deletion，也没有把旧文章内容恢复到新稿。

使用 `git show HEAD` 读取旧快照建立去重清单。旧事件包括宇树 IPO、亚太数据中心扩张、MAZU 气象预警和美国数据中心社区反弹。本批次明确排除这些事件：

- 国内新稿：北京机器人“双线”活动与真实场景测试，重点是应用验证、压力测试和连续运行；与宇树 IPO、机器人资本市场定价和旧稿的产业主题不同。
- 国际新稿：英国 Palantir 公共数据合同与数据主权争论，重点是公共数据平台、供应商锁定和本土替代；与数据中心、电力和社区反弹事件不同。
- 两篇新稿之间实体、事件、来源和正文主张不重合，没有发现标题改写或轻微改写旧事件的情况。
- 研究记录中保留了 5 条国内候选和 5 条国际候选、查询 URL、结果数量、选入/排除理由；空结果没有计为交叉核验支持。

## 文章与排版验收

### 国内稿

- 标题：北京机器人双线测试把机器从展台推向真实场景
- 小节：4 个实质小节
- 正文插图：4 张，按小节顺序对应 `section-1` 至 `section-4`
- 封面：`robot-realworld-cover-20260822.png`
- 竖版封面：`robot-realworld-cover-portrait-20260822.png`
- 底部来源：存在唯一 `## 来源` 区块，包含 4 条可点击链接

### 国际稿

- 标题：英国争论是否继续使用 Palantir，AI 公共数据合同进入主权审查
- 小节：4 个实质小节
- 正文插图：4 张，按小节顺序对应 `section-1` 至 `section-4`
- 封面：`palantir-public-data-cover-20260822.png`
- 竖版封面：`palantir-public-data-cover-portrait-20260822.png`
- 底部来源：存在唯一 `## 来源` 区块，包含 4 条可点击链接

两篇 Markdown 均有 frontmatter、标题、描述、段落空行和 meaningful `##` 小节。正文没有问号、字面 `\\uXXXX`、替换字符、原始 HTML 泄漏或前言字段泄漏。

## 图片验收与逐图映射

- 横版封面：2 张，均 `1312×736`，16:9，PNG。
- 竖版封面：2 张，均 `736×1312`，9:16，PNG。
- 正文插图：8 张，均 `1152×864`，4:3，PNG。
- 两张横版封面已在缩略图比例视觉检查：关键词准确可读，左侧关键词组与右侧主题图垂直居中，渐变为深蓝/青色而非纯黑硬面板，主题分别匹配机器人真实场景和公共数据平台。
- 代表性正文图已视觉检查：机器人压力测试图匹配国内稿第二节；数据主权审计图匹配国际稿第三节。所有正文图均有不同 SHA-256，未用重复图冒充不同小节。

| 文章 | 小节 | 图片 | SHA-256 |
|---|---|---|---|
| 国内 | 应用场景 | `robot-realworld-section-1-20260822.png` | `2df1bd51d68243fd4e5923dbc000c6bb086f980c22ee1d1e84200f003baebb4b` |
| 国内 | 压力测试 | `robot-realworld-section-2-20260822.png` | `e464acb7c9ff1ac6c81150ee51bdcae697842ae222167307d31a8f743dc2fdc0` |
| 国内 | 连续运行 | `robot-realworld-section-3-20260822.png` | `aacacd94d036ec7f3776a53eaf1bd33239024ec129b8f52352c1db5d9e851585` |
| 国内 | 客户回报 | `robot-realworld-section-4-20260822.png` | `e92dbd82fae19217c867aa71c3c3b4cb80a295950de7fd7fcf884939c669e634` |
| 国际 | 流程整合 | `palantir-public-data-section-1-20260822.png` | `3b25a6e33ddb52486fdbf4687b907ba66b6e9917bb5bd17363d58e1c2e9fc249` |
| 国际 | 本土替代 | `palantir-public-data-section-2-20260822.png` | `4f529ae0040b3d6de215ccf0177d0419a5da07eda4f5c1cc53b9690a7136b7ea` |
| 国际 | 数据主权 | `palantir-public-data-section-3-20260822.png` | `c67a504450c5d255fae81bfd4839d94ac0fc8cf4aae90ef7896b243744941424` |
| 国际 | 降低锁定 | `palantir-public-data-section-4-20260822.png` | `c3b4e2513c3653c681d3adca4f73d3eb6a17b2918e5ea2ff897c8909ae836b93` |

## 本地独立质量门禁

- 自定义结构断言：PASS；两篇均 4 小节、4 张正文图。
- 正文图文件存在、PNG、尺寸和文章关联：PASS。
- 每篇正文图 hash distinct：PASS，国内 4/4、国际 4/4。
- 编码扫描：PASS；无字面 `\\uXXXX`、乱码或替换字符。
- `git diff --check`：PASS。
- `npm run check`：PASS，0 errors，0 warnings，18 hints。
- `npm run lint`：退出 0，3 warnings；为既有代码检查提示，生成的工作区修改已恢复，没有混入无关 lint 改动。
- `npm run build`：PASS，814 pages built；构建产生的 `public/search-index.json` 和 `src/data/taxonomies.ts` 已恢复，未混入任务提交。
- 任务固定 commit：PASS；显式提交新文章、研究记录和新图片目录，未使用 `git add -A`。

## 博客与 R2

- GitHub push：PASS；`origin/main` 已验证为 `a99e0d2e637d407c3eb1023c1f8f21bb82b77750`。
- 博客 URL：
  - `https://blog.echohaoran.top/posts/2026-08-22-robot-realworld-testing/`：HTTP 200，`text/html`。
  - `https://blog.echohaoran.top/posts/2026-08-22-palantir-public-data/`：HTTP 200，`text/html`。
- R2 上传：PASS；12 张新图片均由 `scripts/upload-to-r2.sh` 上传。
- 公网 URL：`https://images.echohaoran.top/my-blog/<filename>`，12/12 HTTP 200，`content-type: image/png`。

## 微信草稿清空、上传与回读

清空动作在白名单远端 `root@154.222.24.65` 执行。清空前 `draft/batchget` 返回父草稿数量 0，删除数量 0；清空后再次 `draft/batchget` 返回数量 0，验证通过。因此满足本轮上传前清空草稿箱的硬性门槛。

随后所有 token、永久图片素材上传、草稿创建和读回仍从同一白名单远端执行。上传 12 个永久图片素材，分别创建 2 个父草稿；每个父草稿仅 1 篇文章。

### 国内稿

- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEVvC0vURZWsk6dqMZc5aqBf467X28esz_7etGd0lIYJs`
- 标题、作者 `echohaoran`、原文链接、封面素材：回读匹配。
- 正文 `<img>`：4 张。
- `<h1>`、`<h2>`、段落边界和底部 `<h2>来源</h2>`：存在。
- frontmatter、原始 Markdown 图片、原始 `##` 标记、字面转义 Unicode：均不存在。
- `news_item_count=1`。

### 国际稿

- 父草稿 `media_id`：`6wyONKSWCvmdw_lDP7OQEc3GkC6BQgI_hY6IS_NvflDY8x6SaS7OYfIivMiiDm12`
- 标题、作者 `echohaoran`、原文链接、封面素材：回读匹配。
- 正文 `<img>`：4 张。
- `<h1>`、`<h2>`、段落边界和底部 `<h2>来源</h2>`：存在。
- frontmatter、原始 Markdown 图片、原始 `##` 标记、字面转义 Unicode：均不存在。
- `news_item_count=1`。

最终 `draft/batchget` 按标题枚举到 2 个目标父草稿，各 1 个，未合并、无重复目标标题。远端临时目录、脚本和凭据文件已清理。

## 旧文章和旧生成资产状态

- 本地旧文章与旧图片：任务开始时已经处于用户预先暂存删除状态；本轮没有撤销，当前 `git status` 仍显示这些 staged deletion。
- 旧 R2 对象：已按旧批次明确文件名删除 24 个旧图片对象，Wrangler 对 24/24 个删除请求返回成功。删除后通过公开自定义域名回读时仍返回 HTTP 200，疑似 CDN/边缘缓存尚未失效，因此远端公开 URL 删除状态记为 `DELETE_REQUESTED / PUBLIC_CACHE_NOT_VERIFIED`，不能宣称已完全不可访问。
- 旧微信草稿：本轮上传前已验证草稿箱为空，因此不存在需要额外清理的旧父草稿。

## 最终状态

`REVIEW_STATUS=PASS_WITH_WARNING_PUBLIC_OLD_URLS_STALE`

新博客文章、R2 新图片和微信草稿均已实际上传并读回；未发现新稿重复或待修复的结构、排版、编码和逐图身份问题。旧文章已从 Git 仓库删除并推送，旧 R2 对象已发起 24/24 删除请求，但旧博客 URL 仍由线上部署返回旧页面，旧图片公开 URL 仍返回 HTTP 200，说明线上部署/边缘缓存尚未完成清理。因此旧博客和旧图片的公网删除尚未完全验证。
