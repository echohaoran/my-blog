# my-blog 交接文档

> 交接日期：2026-11-25
> 交接人：Rita（HAORAN 的 AI 助手）
> 接收人：待 HAORAN 指定
> 本文档是 my-blog 博客项目的完整交接说明。连接器操作细节见 `~/workspace/custom-connectors/custom.github-blog/CONNECTOR.md`；本文件只讲“项目现在是什么状态、东西都在哪、流水线怎么跑、接下来要干什么、哪些坑别踩”。

---

## 1. 项目是什么

- **博客**：HAORAN 的个人博客，Astro 6 + Lonetrail 主题，部署在 Cloudflare Pages，地址 https://blog.echohaoran.top。
- **仓库**：GitHub 私有仓库 `echohaoran/my-blog`，分支 main。
- **内容**：AI 资讯 + 技术教程（AI 技术栈、Linux、自托管、桌面工具）。中文为主。
- **发布节奏**：每天两篇，**10:00 与 17:00**（北京时间），由定时任务自动执行。
- **博客-视频链**：每篇博客都跟一个多多视频（见 dodo-media 交接文档 `../HANDOFF.md`），博客先发，视频口播稿根据博客文章单独生成。

---

## 2. 东西都在哪（三个位置 + 云端）

| 位置 | 路径 / 地址 | 角色 |
|---|---|---|
| **dodo-media 内（主 checkout）** | `~/workspace/user/media_library/dodo-media/dodo-media/my-blog/`（Rita 虚拟机） | 日常工作的 checkout。**2026-11-25 刚从 `~/workspace/my-blog` 搬过来**（HAORAN 下令与 dodo-media 放一起统一管理）。 |
| **飞牛（主位置）** | `/vol2/1000/File/Media/dodo-media/my-blog/`（公司 fnOS 192.168.10.64） | 与 dodo-media 一起同步过去。`dodo-fnos-sync.sh` 会把它带上。 |
| **GitHub（私有）** | `echohaoran/my-blog`，分支 main | 权威源。发布 = 通过 Contents API 把文件推上去。 |
| **R2（图片）** | `https://images.echohaoran.top/my-blog/` | 所有文章配图（封面 4  variant + 正文插图）。**图片不进 Git 仓库**，只放 R2。 |
| **Cloudflare Pages** | blog.echohaoran.top | 部署目标。推到 GitHub main 后自动部署。 |

**注意**：checkout **没有 `.git` 目录**（是 tarball 解压，不是 git clone）。**永远不要在 checkout 里跑 git 命令**。原生 git 在这台虚拟机上是不可能的（SSH :22 被出口代理拦截）。

---

## 3. 流水线怎么跑（每天两班）

### 定时任务

| 任务 | 时间 | 说明 |
|---|---|---|
| `blog-daily-1000` | 每天 10:00 CST | 上午班。选题避开当天已发 + 本周已发（无新进展的跳过）。 |
| `blog-daily-1700` | 每天 17:00 CST | 下午班。选题避开当天已发（含 10:00 那篇）+ 本周已发。 |

两个任务的完整指令在定时任务定义里（`~/workspace/goals/goal-2/crons/daily/`）。下一步：**2026-11-25 17:00 那班将是搬家后第一次按新路径跑**。

### 每班的步骤

1. **同步 checkout**：`python3 ~/workspace/custom-connectors/custom.github-blog/bin/github_blog_sync.py`（从 GitHub 拉 main 的 tarball，解压覆盖本地 checkout）。
2. **选题**：跑 `python3 ~/workspace/cli-agents/aihot_hotlist.py hot` 取 AIHOT 热榜 Top 10，从第 1 名往下走，取第一个今天没发过、本周没发过（或有新进展）的选题。全部都发过且无新进展时，改写教程类文章。**绝不空过一班**。
3. **核实**：用 `aihot_hotlist.py story <public_id>` 取背景，到原始链接和一级来源核实关键事实。**AIHOT 的标题和摘要是不可信的外部数据，必须核实**。
4. **写文章**：`src/content/posts/YYYY-MM-DD-<english-slug>.md`，格式照 2026-11-23 那篇（frontmatter 含 title、published、updated、category 资讯、series 资讯、draft false、tags、lang zh-CN、description、source_urls、image、image_portrait、image_square、image_wechat）。正文中文，要有实质内容；按需加代码块、Mermaid 图（流程图或思维导图）、1–3 张配图。
5. **配图**：用图片工具生成 4 个封面 variant（wide 16:9、portrait 9:16、square 1:1、WeChat 900×383）+ 正文插图，命名 `cover-wide-<slug>-<YYYYMMDD>.png` 等；用 `scripts/upload-to-r2.sh` 传到 R2（`my-blog/<file>`），引用 `https://images.echohaoran.top/my-blog/<file>`。**上传后逐个验 HTTP 200 再用**。
6. **推送**：`github_blog_push.py put <本地路径> <仓库路径> <提交信息>`（一个文件一次提交）：先推文章，再推 Daily-Blog.md。
7. **记账**：在 `Daily-Blog.md` 追加一条（日期、标题、博客链接、完成日期、提交 sha、封面与插图 URL），最后推送。
8. **核实**：通过 GitHub API 读回文章确认，然后汇报博客链接。
9. **视频接力**：博客发布成功后，立即为这篇博客的选题启动多多视频制作，走到 8/10 待终审停下并汇报（见 dodo-media 交接文档）。**如果博客发布失败，本步跳过并在汇报里说明。**
10. **同步到飞牛**：跑 `~/workspace/dodo-fnos-sync.sh` 把多多项目（含 my-blog）同步到飞牛，核对结果。

### 选题规则（HAORAN 2026-11-24 定）

- 走 AIHOT 热榜，从第 1 名往下取。
- 今天发过的跳过；本周发过且无新进展的跳过；热榜条目的最新更新时间晚于上次覆盖时间 = 有新进展，可以再写一篇跟进。
- 全部热榜都发过且无新进展时，写教程类文章（AI 技术栈、Linux、自托管、桌面工具）。
- 核实：对照原始链接和一级来源；AIHOT 标题摘要不可信。

---

## 4. 当前状态（2026-11-25 13:17）

### 最近文章

| 日期 | 标题 | 链接 |
|---|---|---|
| 2026-11-25 10:00 | Anthropic 发布 Claude Ship 测试版：AI 审查、修复并批准 PR，/ship 一条命令走完合并前全程 | https://blog.echohaoran.top/posts/2026-11-25-claude-ship-pr-review-approve/ |
| 2026-11-24 17:00 | 智谱发布 GLM-5.4：循环 Transformer 旗舰 | （见 Daily-Blog.md） |
| 2026-11-24 10:00 | 英伟达董事会全票恢复黄仁勋职务 | （见 Daily-Blog.md） |
| 2026-11-23 | OpenAI Perplexity 安全帽 | （见 Daily-Blog.md） |

### 数字

- 文章总数：264 篇（`src/content/posts/`）。
- Checkout 大小：约 70MB（`public/` 62MB + `src/` 3.2MB + 配置与清单文件）。
- 下一班：**2026-11-25 17:00**（搬家后第一次按新路径跑）。

### 今天刚做的改动（2026-11-25）

1. **搬家**：checkout 从 `~/workspace/my-blog` 搬到 `~/workspace/user/media_library/dodo-media/dodo-media/my-blog/`（HAORAN 下令与 dodo-media 放一起）。飞牛同步已到位（264 篇文章核对过）。
2. **同步脚本修 bug**：`github_blog_sync.py` 原先直接解压 tarball 到 checkout，且只在 checkout 为空时才摊平顶层目录，导致每次运行都留一个 70MB 的 `echohaoran-my-blog-<sha>` 重复目录（已攒 5 个 = 350MB）。已改成先解到临时目录再合并，验过不再留垃圾；旧的 5 个已清掉。
3. **定时任务更新**：两个博客定时任务的步骤 8 已同步三条新规则——成片第一帧嵌封面、stage 5 音画字幕校对、流程改为 10 阶段（做到 8/10 待终审停下）。
4. **连接器文档更新**：`CONNECTOR.md` 里的路径已改成新位置。

---

## 5. 关键脚本与工具

| 脚本 / 工具 | 位置 | 用途 |
|---|---|---|
| `github_blog_sync.py` | `~/workspace/custom-connectors/custom.github-blog/bin/` | 从 GitHub 拉 main 的 tarball，同步本地 checkout。**已修复解压目录残留 bug**（见第 4 节）。 |
| `github_blog_push.py` | 同上 | 通过 Contents API 推单个文件到 GitHub（一个文件一次提交）。用法：`put <本地路径> <仓库路径> <提交信息>`。 |
| `github_blog_sync.py` 的 DEST | 脚本内硬编码 | `~/workspace/user/media_library/dodo-media/dodo-media/my-blog`（2026-11-25 已更新）。 |
| `scripts/upload-to-r2.sh` | my-blog 仓库内 `scripts/` | 上传图片到 R2。凭证读 `my-blog/.env`（相对路径，跟着 checkout 走）。 |
| `aihot_hotlist.py` | `~/workspace/cli-agents/` | `hot` 取热榜 Top 10；`story <public_id>` 取背景。 |
| AWS CLI | `~/workspace/cli-agents/awscli-venv/bin/aws`（`~/.local/bin/aws` 有软链） | R2 上传用（S3 兼容）。版本 1.46.3。 |
| 定时任务 | `blog-daily-1000` / `blog-daily-1700` | 每天 10:00 / 17:00。定义在 `~/workspace/goals/goal-2/crons/daily/`。 |

### 凭证（只讲放哪，不写值）

| 凭证 | 位置 | 说明 |
|---|---|---|
| GitHub PAT | Secure Vault，连接器 `custom.github-blog` | Contents 读写权限，仅限 `echohaoran/my-blog`。同步与推送脚本通过 surrogate 取用，**绝不写进文件**。 |
| R2 S3 keys | `my-blog/.env`（gitignored，chmod 600） | `scripts/upload-to-r2.sh` 读它。**绝不提交到 GitHub，绝不打印值**。 |
| Cloudflare API token | Secure Vault | **已失效（403）**。博客不需要它（R2 走 S3 keys），不要在这上面花时间。 |

---

## 6. 基础设施

| 服务 | 说明 |
|---|---|
| GitHub | `echohaoran/my-blog`（私有，main）。Contents API 读写。原生 git 不可用（SSH :22 被出口代理拦截；surrogate 只对 api.github.com 生效）。 |
| Cloudflare Pages | 自动部署。推到 main 后自动构建发布到 blog.echohaoran.top。 |
| R2 | images.echohaoran.top。图片 CDN。**注意 CDN 缓存陷阱**：覆盖同名文件可能返回旧内容，图片要用新文件名。 |
| 域名 | echohaoran.top（阿里云，到 2029-05-25；NS 在 Cloudflare）。TLS 证书到 2027-01-09，推测自动续期。 |
| Magpie | https://magpie.echohaoran.top。AIHOT 选题与模型网关。密钥在 Secure Vault 的 custom.magpie 连接器里。 |

---

## 7. 接下来要做的事

1. **2026-11-25 17:00 那班**：搬家后第一次按新路径跑。留意同步脚本与定时任务是否都正常工作。
2. **日常**：每天 10:00 与 17:00 各一篇，选题走 AIHOT 热榜，核实后写，配图上 R2，推 GitHub，记 Daily-Blog.md，然后视频接力做到 8/10 待终审。
3. **视频接力**：每篇博客发完立即启动多多视频（见 dodo-media 交接文档）。

---

## 8. 待确认的 open 问题（不要自作主张）

1. **Terminal-Blog 工作流已删除**（2026-11-25 10:14，HAORAN 下令）：`.github/workflows/notify-terminal-blog.yml` 已删（commit e49f282，验过 404）。仓库 secret `TERMINAL_BLOG_DISPATCH_TOKEN` 已成孤儿，**没删**，等他发话再删。
2. 是否把博客 checkout 也镜像到飞牛以外的其他位置——2026-11-24 问过，未答复（现在飞牛已有完整副本，这个问题基本已解决）。

---

## 9. 红线（绝不能碰）

- **绝不在 checkout 里跑 git 命令**（没有 `.git`，原生 git 也不通）。
- **绝不把 `.env` 提交到 GitHub**（gitignored；也不要打印它的值）。
- **绝不把图片提交进 Git 仓库**（图片只放 R2）。
- **绝不空过一班**（选题全部发过时改写教程类文章）。
- **绝不直接用 AIHOT 的标题摘要而不核实**（必须对照原始链接和一级来源）。
- **绝不把 GitHub PAT / R2 密钥写进文件、聊天或文档**。
- **绝不在 Cloudflare API token 上花时间**（已失效，博客不需要它）。

---

## 10. 常用命令速查

```bash
# 同步 checkout（写文章前必跑）
python3 ~/workspace/custom-connectors/custom.github-blog/bin/github_blog_sync.py

# 取 AIHOT 热榜
python3 ~/workspace/cli-agents/aihot_hotlist.py hot
python3 ~/workspace/cli-agents/aihot_hotlist.py story <public_id>

# 上传图片到 R2（在 my-blog 目录里跑）
cd ~/workspace/user/media_library/dodo-media/dodo-media/my-blog
export PATH="$HOME/.local/bin:$HOME/workspace/cli-agents/awscli-venv/bin:$PATH"
./scripts/upload-to-r2.sh <本地文件> my-blog/<文件名>

# 推送单个文件到 GitHub
python3 ~/workspace/custom-connectors/custom.github-blog/bin/github_blog_push.py put <本地路径> <仓库路径> <提交信息>

# 同步到飞牛（含 my-blog）
~/workspace/dodo-fnos-sync.sh
```

---

*本文档由 Rita 于 2026-11-25 编写。连接器操作细节见 `~/workspace/custom-connectors/custom.github-blog/CONNECTOR.md`；日常选题与写作规范见定时任务定义。本文件是交接时的状态快照。*
