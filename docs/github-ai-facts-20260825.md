# GitHub AI 项目 Step 3 事实资料

- 执行日期：2026-08-25
- 任务：为两篇 GitHub AI 开源项目推荐文章准备事实资料
- 本记录只保存官方 GitHub 仓库核验结果，不是发布文章
- 数据来源：各仓库 GitHub API 元数据、README、顶层目录、语言统计、许可证字段和 release 接口

## 文章一候选：今日最热

### 1. freestylefly/awesome-gpt-image-2

- 仓库：https://github.com/freestylefly/awesome-gpt-image-2
- 描述：Prompt as Code；GPT-Image2 工业级提示词引擎与模板库，README 当前展示 500+ 逆向案例和 20+ 工业模板。
- README 事实：项目目标是将 GPT-Image2 图像生成案例整理为可复用的结构化 Prompt-as-Code 资产；强调原子化结构、工作流适配和可控的布局/文案/信息层级。
- 已明确功能：案例图库；按 UI、信息图、海报等类别组织案例；工业提示词模板；GPT-Image2 风格库 Agent Skill；可视化网站用于浏览案例、复制完整提示词、按风格/场景筛选。
- 仓库结构：`data/`、`docs/`、`agents/`、`api/`、`scripts/`、`src/`、`supabase/`、`index.html`、`package.json`、`vite.config.js`。
- 主要语言：JavaScript、CSS、PLpgSQL、HTML。
- 许可证：MIT（API 元数据与 README Quick Links 均指向 LICENSE）。
- GitHub 元数据（采集时）：15,538 stars；1,648 forks；12 open issues；默认分支 `main`；创建于 2026-04-25；最近 push 2026-08-24 10:55 UTC；最近更新 2026-08-25 01:10 UTC。
- 限制/注意：README 同时包含网站、付费社区和赞助信息；文章必须区分开源仓库功能与外部网站/商业服务，不能把赞助方能力写成仓库自带能力。

### 2. NousResearch/hermes-agent

- 仓库：https://github.com/NousResearch/hermes-agent
- 描述：The agent that grows with you。
- README 事实：自我改进型 AI Agent；有内置学习循环，可从经验创建和改进 skills，维护跨会话知识，并支持多模型/多平台。
- 已明确功能：终端 TUI；Telegram、Discord、Slack、WhatsApp、Signal 和 CLI 网关；技能创建与改进；记忆和 FTS5 会话搜索；内置 cron 调度；并行子 Agent；本地、Docker、SSH、Singularity、Modal、Daytona、Vercel Sandbox 等终端后端；研究用 trajectory 生成和压缩。
- 安装入口：README 提供 Linux/macOS/WSL2/Termux 安装命令，以及 Windows PowerShell 安装命令。
- 仓库结构：`agent/`、`gateway/`、`cron/`、`tools/`、`skills/`、`hermes_cli/`、`tests/`、`docs/`、`apps/`、`plugins/`、`providers/` 等。
- 主要语言：Python、TypeScript、JavaScript、Shell、Rust 等。
- 许可证：MIT。
- 最新 release：`v2026.8.19`，名称 Hermes Agent v0.20.5，发布时间 2026-08-21 12:16 UTC。
- GitHub 元数据（采集时）：235,812 stars；47,579 forks；35,461 open issues；默认分支 `main`；创建于 2025-07-22；最近 push 2026-08-24 22:18 UTC；最近更新 2026-08-25 01:09 UTC。
- 限制/注意：README 的“唯一”“built-in learning loop”等属于项目方自我描述，正文需要归因于 README 或拆分为可核验功能，不能写成独立行业结论。

### 3. Alishahryar1/free-claude-code

- 仓库：https://github.com/Alishahryar1/free-claude-code
- 描述：通过统一界面使用 Claude Code、Codex、Pi、OpenCode 等编码 Agent，项目方声称提供免费、付费、订阅和本地模型的统一接入。
- README 事实：支持 9 个 coding agents；统一模型目录；提供故障转移；可选 RTK 减少终端输出 token；支持终端、桌面、IDE、Discord、Telegram；支持 Whisper/NVIDIA NIM 语音转录；支持流式响应、工具、图像和多模型路由。
- 安装入口：macOS/Linux 使用 `scripts/install.sh`；Windows 使用 `scripts/install.ps1`；Linux 启动 `fcc-server` 并通过 Admin UI 配置 provider。
- 仓库结构：`src/`、`scripts/`、`tests/`、`e2e/`、`smoke/`、`assets/`、`ARCHITECTURE.md`、`pyproject.toml`。
- 主要语言：Python、PowerShell、Shell、JavaScript、CSS、TypeScript、HTML。
- 许可证：MIT；README 明确声明与 Anthropic 无隶属或背书关系。
- GitHub 元数据（采集时）：48,992 stars；8,003 forks；346 open issues；默认分支 `main`；创建于 2026-01-28；最近 push 2026-08-24 21:33 UTC；最近更新 2026-08-25 01:10 UTC。
- 限制/注意：免费额度和 provider 限制由各服务商决定且会变化；README 的 1.3B+ tokens 等数字属于项目方当前声明，写作时必须标注来源和时间，不得当作独立测量结果。

## 文章二候选：热度上升最快

### 4. apache/maka

- 仓库：https://github.com/apache/maka
- 描述：Apache Maka（Incubating）是 local-first AI Agent workspace；模型消息、工具调用、工具结果、权限决定和终止事件记录为 append-only log。
- README 事实：项目在 Apache Incubator 中；macOS Apple Silicon 桌面版为早期公开版本；Windows 为 preview；Linux 尚未支持。
- 已明确功能：Runtime Host；桌面 Electron + React；TUI/CLI（`maka`、`maka run`）；文件和 Artifact 工作流；多模型连接；Read、Write、Edit、Bash、Glob、Grep 工具；沙箱外工具需要批准；持久执行记录、崩溃恢复和中断 turn 恢复；评测实验和结果内核。
- 仓库结构：`apps/`、`packages/`、`packages` 相关工程配置、`skills/`、`experiments/`、`docs/`、`ARCHITECTURE.md`、`DESIGN.md`、`CHANGELOG.md`。
- 主要语言：TypeScript、JavaScript、CSS、Rust、Python、Swift 等。
- 许可证：Apache-2.0；README 同时包含 Apache Incubator 免责声明。
- 最新 release：`v0.1.11`，Maka 0.1.11，发布时间 2026-08-18 14:22 UTC。
- GitHub 元数据（采集时）：2,909 stars；305 forks；251 open issues；默认分支 `main`；创建于 2026-05-27；最近 push 2026-08-25 01:06 UTC；最近更新 2026-08-25 01:07 UTC。
- 限制/注意：项目处于孵化和早期开发阶段；数据格式、CLI 命令和实验能力可能变化；不能写成已经成熟稳定的 Apache 正式发行版。

### 5. anthropics/claude-plugins-community

- 仓库：https://github.com/anthropics/claude-plugins-community
- 描述：Claude Cowork 和 Claude Code 的社区插件市场；仓库是只读镜像。
- README 事实：`.claude-plugin/marketplace.json` 是可安装社区插件列表；仓库由 Anthropic 内部审核流程每晚同步；README 声称插件经过自动安全扫描并获准分发。
- 使用方式：Claude Cowork 使用 `claude.com/plugins`；Claude Code 可执行 `claude plugin marketplace add anthropics/claude-plugins-community` 和 `claude plugin install <plugin-name>@claude-community`。
- 提交流程：不能直接向该仓库提交 PR；需通过 `clau.de/plugin-directory-submission` 提交。
- 仓库结构：`.claude-plugin/`、`.github/`、`eli5/`、`quickdesign/`、`testdino/`、`tres-finance-plugin/`、`LICENSE`、`README.md`。
- 主要语言：Python、HTML。
- 许可证：Apache-2.0。
- GitHub 元数据（采集时）：1,357 stars；153 forks；39 open issues；默认分支 `main`；创建于 2026-03-20；最近 push 2026-08-24 17:07 UTC；最近更新 2026-08-25 01:07 UTC。
- 限制/注意：这是只读镜像和插件目录，不是插件开发框架；“通过审核”和“安全扫描”是 README 的项目方说明，文章应明确归因。

### 6. VoltAgent/awesome-agent-skills

- 仓库：https://github.com/VoltAgent/awesome-agent-skills
- 描述：兼容 Claude Code、Codex、Gemini CLI、Cursor 等工具的 Agent Skills 集合。
- README 事实：项目主张收集真实工程团队和社区创建的 skills，强调不是批量 AI 生成；当前徽章显示 1497+ skills；包含 Anthropic、Google Labs、Vercel、Stripe、Cloudflare、Netlify、Trail of Bits、Sentry、Figma、Hugging Face 等团队分类。
- 已明确功能：按团队/来源分类的 skills 目录；包含 Firecrawl、OpenAI、Vercel、Cloudflare、Hugging Face 等条目；面向多个 coding-agent/CLI 工具提供路径和文档索引。
- 仓库结构：主要为 `README.md`、`CONTRIBUTING.md`、`LICENSE`；skill 内容和链接集中在 README 中。
- 许可证：MIT。
- 主要语言统计：GitHub Languages API 没有返回语言统计，不能强行标注主要编程语言。
- GitHub 元数据（采集时）：31,879 stars；3,399 forks；14 open issues；默认分支 `main`；创建于 2025-10-28；最近 push 2026-08-24 06:19 UTC；最近更新 2026-08-25 01:06 UTC。
- 限制/注意：项目是 curated collection/索引，不是单一运行时软件；不能把集合中的第三方 skill 功能写成 VoltAgent 自己实现的功能，也不能把 README 的 skills 数量徽章当作独立审计结果。

## Step 3 证据边界

- 所有功能描述必须回指对应仓库 README、目录或官方文档。
- README 中的宣传性表述、数量徽章、token 数和安全审核声明必须保留归因，不得改写成独立测量事实。
- 本资料没有执行本地安装、代码运行、性能测试或安全审计；文章不能声称已完成这些验证。
- 本资料只完成官方仓库核验，尚未执行新的历史查重复核，也尚未生成文章或封面。
