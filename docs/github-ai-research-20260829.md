# GitHub AI 开源项目研究记录（2026-08-29）

## 采集范围与证据边界

- 任务开始：2026-08-29 00:00:00 CST（2026-08-28 16:00:00 UTC）
- 24 小时窗口：2026-08-28 16:00:00 UTC 至 2026-08-29 16:00:00 UTC
- GitHub Repository Search（主题 AI + 排序 stars）：https://api.github.com/search/repositories?q=topic:ai+stars:>5000&sort=stars&order=desc&per_page=40；HTTP 200；返回 532 条
- GitHub Repository Search（活跃推送 + stars）：https://api.github.com/search/repositories?q=topic:ai+stars:>10000&pushed:>2026-08-20&sort=stars&order=desc&per_page=30；HTTP 200；返回 209 条
- GitHub API 速率限制：公开 API，limit=60，remaining=58

## 去重说明

- 2026-08-28 已有文章包含：unslothai/unsloth、infiniflow/ragflow、Fission-AI/OpenSpec、koala73/worldmonitor、shanraisshan/claude-code-best-practice、Lucas-Xi/IntentRoute-AI
- 本次任务完全排除上述 6 个仓库，选取全新组合

## 今日热榜候选

| 候选 | stars | 推送时间 | 许可证 | AI/开源核验 | 处理 |
|---|---|---|---|---|---|
| bytedance/deer-flow | 81056 | 2026-08-28 | MIT | 字节跳动字节超级 Agent 框架；LangGraph 架构；Python/Node.js；MCP Server；Skills 系统；README 完整 | 入选 |
| google-gemini/gemini-cli | 106735 | 2026-08-28 | Apache-2.0 | Google 官方 AI 终端编码助手；支持 Gemini 3 模型；MCP 扩展；npm 包；GitHub Actions 集成；README 完整 | 入选 |
| langchain-ai/langgraph | 40637 | 2026-08-28 | MIT | LangChain 官方低级别 Agent 编排框架；持久执行、人工介入、内存管理；Python/JS 双版本；README 完整 | 入选 |

## 热度上升候选

| 候选 | stars | 创建时间 | 推送时间 | 许可证 | 活跃度证据 | 处理 |
|---|---|---|---|---|---|---|
| openai/openai-agents-python | 29044 | 2025-03-11 | 2026-08-28 | MIT | OpenAI 官方多 Agent 框架；Python；Sandbox/Voice/Realtime 支持；npm/pip 安装；README 完整 | 入选 |
| AstrBotDevs/AstrBot | 39737 | 2022-12-08 | 2026-08-28 | AGPL-3.0 | 开源多平台 AI 聊天机器人平台；Python；QQ/Telegram/微信等 15+ 平台；1000+ 插件；Docker/uv 安装；README 完整 | 入选 |
| khoj-ai/khoj | 36758 | 2021-08-16 | 2026-08-02 | AGPL-3.0 | 自托管 AI 第二大脑；Python；支持 Obsidian/Emacs/Web；Deep Research 能力；Docker/pip 安装；README 完整 | 入选 |

## 最终分配

- `GITHUB今日热榜`：bytedance/deer-flow、google-gemini/gemini-cli、langchain-ai/langgraph
- `GITHUB热度上升`：openai/openai-agents-python、AstrBotDevs/AstrBot、khoj-ai/khoj
- 两篇文章不复用任何仓库

## 官方事实资料

### bytedance/deer-flow
- 仓库：https://github.com/bytedance/deer-flow
- README：DeerFlow 2.0 是字节跳动推出的超级 Agent 编排框架，采用 LangGraph 架构，支持 sub-agents、memory、sandboxes、skills 和 MCP Server。
- 许可证：MIT
- 语言：Python 3.12+ / Node.js 22+
- 安装：make setup（交互式向导）或 Docker Compose；config.yaml 配置 LLM 提供商
- 依赖：LangGraph、Pydantic、可选 Tavily/DuckDuckGo
- 维护：2025-05-07 创建，2026-08-28 最近推送；81K stars
- 限制：需 API key（OpenAI/Anthropic/Codex CLI 等）；Linux + Docker 为推荐部署目标；macOS/Windows 仅作开发环境

### google-gemini/gemini-cli
- 仓库：https://github.com/google-gemini/gemini-cli
- README：Google 官方开源 AI 终端编码助手，内置 Google Search grounding、文件操作、shell 命令、MCP 扩展。
- 许可证：Apache-2.0
- 语言：TypeScript
- 安装：npx @google/gemini-cli 或 npm install -g @google/gemini-cli；支持 Homebrew、MacPorts、Anaconda
- 依赖：Node.js 18+；Google Cloud API key
- 维护：2025-04-17 创建，2026-08-28 最近推送；106K stars
- 限制：免费版限额 60 请求/分钟、1000 请求/天；部分高级功能需付费 API

### langchain-ai/langgraph
- 仓库：https://github.com/langchain-ai/langgraph
- README：LangChain 官方低级别 Agent 编排框架，支持持久执行、人工介入、长期内存、LangSmith 调试。
- 许可证：MIT
- 语言：Python（另有 JS/TS 版 langgraphjs）
- 安装：pip install -U langgraph
- 依赖：LangChain、Pydantic、可选 LangSmith
- 维护：2023-08-09 创建，2026-08-28 最近推送；40K stars
- 限制：需理解图结构概念；生产部署需配合 LangSmith 或自托管

### openai/openai-agents-python
- 仓库：https://github.com/openai/openai-agents-python
- README：OpenAI 官方轻量级多 Agent 框架，支持 Sandbox Agent、Voice Agent、Realtime Agent、Handoffs、Guardrails。
- 许可证：MIT
- 语言：Python 3.10+
- 安装：pip install openai-agents 或 uv add openai-agents
- 依赖：openai SDK；可选 voice/docker/redis 扩展
- 维护：2025-03-11 创建，2026-08-28 最近推送；29K stars
- 限制：主要支持 OpenAI 模型；部分功能需付费 API key

### AstrBotDevs/AstrBot
- 仓库：https://github.com/AstrBotDevs/AstrBot
- README：全平台 AI Agent 聊天机器人平台，集成 QQ、Telegram、微信、飞书、钉钉等 15+ IM 平台，1000+ 插件市场。
- 许可证：AGPL-3.0
- 语言：Python 3.12+
- 安装：uv tool install astrbot；Docker Compose；RainYun 一键部署
- 依赖：选填 LLM API（OpenAI/DeepSeek/Ollama 等）；插件系统
- 维护：2022-12-08 创建，2026-08-28 最近推送；39K stars
- 限制：AGPL 许可证限制商业 SaaS 用途；部分 IM 平台需单独配置

### khoj-ai/khoj
- 仓库：https://github.com/khoj-ai/khoj
- README：自托管 AI 第二大脑，支持浏览器/Obsidian/Emacs/Desktop/WhatsApp 访问，可自定义 Agent、调度自动化、深度研究。
- 许可证：AGPL-3.0
- 语言：Python
- 安装：pip install khoj；Docker；自托管部署指南齐全
- 依赖：可选本地 LLM（Ollama）或在线 API（GPT/Claude/Gemini/DeepSeek）
- 维护：2021-08-16 创建，2026-08-02 最近推送；36K stars
- 限制：AGPL 许可证限制商业用途；部分高级功能需付费云服务
