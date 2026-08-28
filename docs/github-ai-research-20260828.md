# GitHub AI 开源项目研究记录（2026-08-28）

## 采集范围与证据边界

- 任务开始：2026-08-28 06:00:00 CST（2026-08-27 22:00:00 UTC）
- 24 小时窗口：2026-08-27 22:00:00 UTC 至 2026-08-28 22:00:00 UTC
- GitHub Repository Search（主题 AI + 推送窗口）：https://api.github.com/search/repositories?q=topic:ai+pushed:%3E%3D2026-08-27&sort=stars&order=desc&per_page=30；HTTP 200；返回 7877 条
- GitHub Repository Search（创建窗口，5天）：https://api.github.com/search/repositories?q=created:%3E%3D2026-08-23+topic:ai&sort=stars&order=desc&per_page=20；HTTP 200；返回 1050 条
- GitHub API 速率限制：公开 API，limit=60，remaining=49

## 去重说明

- 2026-08-28 已有文章包含：santifer/career-ops、google-gemini/gemini-cli、headroomlabs-ai/headroom、damejan80/tokentab、Merit-Systems/OpenInstinct、LuxorLabs/jardinero
- 本次任务完全排除上述 6 个仓库，选取全新组合

## 今日热榜候选

| 候选 | stars | 推送时间 | 许可证 | AI/开源核验 | 处理 |
|---|---|---|---|---|---|
| unslothai/unsloth | 75011 | 2026-08-28 | Apache-2.0 | 桌面端 LLM 训练 UI；支持 Qwen3.8/Kimi K3/Gemma 4/DeepSeek-V4 等；含 RL/QLoRA/DPO/FP8；npm/pip/brew 安装；README 完整 | 入选 |
| infiniflow/ragflow | 89445 | 2026-08-28 | Apache-2.0 | RAG 引擎 + Agent 能力；支持 DeepSeek v4/Gemini 3 Pro/GPT-5；MCP/流式工作流；Docker 部署；README 完整 | 入选 |
| Fission-AI/OpenSpec | 66491 | 2026-08-27 | MIT | 规约驱动开发（SDD）工具；slash commands 集成 30+ AI 编码助手；openspec/ 目录结构；TypeScript；npm install -g 安装；README 完整 | 入选 |

## 热度上升候选

| 候选 | stars | 创建时间 | 推送时间 | 许可证 | 活跃度证据 | 处理 |
|---|---|---|---|---|---|---|
| koala73/worldmonitor | 84606 | 2026-01-08 | 2026-08-28 | AGPL-3.0 | 持续活跃；MCP Server；npm/ruby/go/python SDK；多语言 UI；Tauri 桌面端；README 完整 | 入选 |
| shanraisshan/claude-code-best-practice | 65276 | 2025-10-31 | 2026-08-28 | MIT | 持续更新；agentic-engineering 实践指南；tag 分章节；Claude Code 命令/技能示例 | 入选 |
| Lucas-Xi/IntentRoute-AI | 58 | 2026-08-26 | 2026-08-28 | MIT | 新建仓库；AI 辅助 Windows 网络路由；sing-box TUN；OpenAI/Ollama provider；README 详细 | 入选 |

## 最终分配

- `GITHUB今日热榜`：unslothai/unsloth、infiniflow/ragflow、Fission-AI/OpenSpec
- `GITHUB热度上升`：koala73/worldmonitor、shanraisshan/claude-code-best-practice、Lucas-Xi/IntentRoute-AI
- 两篇文章不复用任何仓库

## 官方事实资料

### unslothai/unsloth
- 仓库：<https://github.com/unslothai/unsloth>
- README：桌面端 LLM 训练 UI；支持 Qwen3.8/Kimi K3/MiniMax-H3/Gemma 4/DeepSeek-V4/FLUX 等模型；含本地 Agent 集成（Claude Code/Codex/MCP）；搜索/RAG/视频生成
- 许可证：Apache-2.0
- 安装：Unsloth Desktop（exe/dmg/deb/AppImage）；pip install unsloth；Docker
- 依赖：Python 3.13；PyTorch；可选 CUDA/AMD/Vulkan
- 维护：2023-11-29 创建，2026-08-28 最近推送；75K stars
- 限制：需 GPU；部分模型需付费 API key；Windows/macOS/Linux 兼容

### infiniflow/ragflow
- 仓库：<https://github.com/infiniflow/ragflow>
- README：开源 RAG 引擎；融合 Agent 能力；DeepDoc 文档理解；模板化 chunking；可追溯引用；多数据源（Word/Excel/图片/网页）；Agentic workflow + MCP
- 许可证：Apache-2.0
- 安装：Docker Compose；cloud.ragflow.io 云服务
- 依赖：Docker >= 24.0.0；Python >= 3.13；CPU >= 4核；RAM >= 16GB
- 维护：2023-12-12 创建，2026-08-28 最近推送；89K stars
- 限制：仅 x86 Docker 镜像（ARM64 需自构建）；需 Elasticsearch；付费模型 API

### Fission-AI/OpenSpec
- 仓库：<https://github.com/Fission-AI/OpenSpec>
- README：规约驱动开发（SDD）框架；slash command 集成 Claude Code/Cursor/Codex/Gemini 等 30+ 工具；openspec/ 目录结构（specs/、changes/）；跨仓库共享规划（Stores beta）
- 许可证：MIT
- 安装：npm install -g @fission-ai/openspec；Node.js >= 20.19.0
- 依赖：Node.js；npm/pnpm/yarn/bun
- 维护：2025-08-05 创建，2026-08-27 最近推送；66K stars
- 限制：Stores 功能为 beta；部分 AI 工具集成路径不同

### koala73/worldmonitor
- 仓库：<https://github.com/koala73/worldmonitor>
- README：实时全球情报仪表板；AI 新闻聚合；地缘政治监控；基础设施追踪；MCP Server；多站点变体（world/tech/finance/commodity/happy/energy）；Tauri 桌面端
- 许可证：AGPL-3.0
- 安装：npm install && npm run dev；Docker；Vercel；桌面二进制
- 依赖：Node.js；TypeScript；globe.gl + Three.js；deck.gl + MapLibre；Redis
- 维护：2026-01-08 创建，2026-08-28 最近推送；84K stars
- 限制：部分数据源需 API key；AGPL 许可证限制商业使用；ARM 支持需确认

### shanraisshan/claude-code-best-practice
- 仓库：<https://github.com/shanraisshan/claude-code-best-practice>
- README：Claude Code 最佳实践指南；从 vibe coding 到 agentic engineering；按 tag 分章节（agents/commands/skills/orchestration）；社区贡献维护
- 许可证：MIT
- 安装：阅读文档；无代码依赖
- 维护：2025-10-31 创建，2026-08-28 最近推送；65K stars
- 限制：社区维护非官方；实践随 Claude Code 版本演进可能过时

### Lucas-Xi/IntentRoute-AI
- 仓库：<https://github.com/Lucass-Xi/IntentRoute-AI>
- README：Windows AI 网络路由控制面；自然语言意图 → sing-box TUN 配置草稿；OpenAI Responses API / Ollama 本地模型；AI Policy Intelligence / Route Decision Simulator
- 许可证：MIT
- 安装：下载 Windows x64 预编译包；独立安装 sing-box v1.13+
- 依赖：Windows 10/11 x64；.NET 8 SDK（源码构建）；sing-box 二进制
- 维护：2026-08-26 创建，2026-08-28 最近推送；58 stars；v0.9.0 preview
- 限制：仅 Windows；预览版；需管理员权限；sing-box 需单独安装
