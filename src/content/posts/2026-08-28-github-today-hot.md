---
title: "2026-08-28 GITHUB今日热榜"
published: 2026-08-28
category: "开源项目"
lang: "zh"
draft: false
description: "GitHub 今日 Trending 中，Firecrawl、Dify 和 Mem0 分别代表网页数据提取 API、LLM 应用开发平台和 AI 记忆层三个方向。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260828/github-today-hot.jpg"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "RAG"
  - "Agent"
---

GitHub Trending 页面在本次采集窗口显示，AI 开源项目向网页数据提取、LLM 应用开发和智能记忆层三个方向集中。本篇按 GitHub API 的直接信号筛选项目，再用仓库 README、代码结构和 LICENSE 核对项目边界。总 Stars 只用于描述项目规模，不能替代 24 小时新增 Stars。

## Firecrawl：网页数据提取 API

原仓库链接：[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)

[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) 的 README 将项目定义为搜索、抓取和交互网页的 API 服务。它声称覆盖 96% 的网页，包括 JavaScript 重度渲染的页面，P95 延迟为 3.4 秒。项目使用 TypeScript 编写，采用 AGPL-3.0 许可证，当前 Stars 为 173,622，最近一次 push 时间为 2026-08-28。

Firecrawl 提供 Search、Scrape、Interact、Crawl、Map 和 Batch Scrape 六个核心端点。Search 端点接收查询字符串，返回网页标题、URL 和 Markdown 内容。Scrape 端点将任意 URL 转换为 Markdown、HTML、截图或结构化 JSON。Interact 端点先抓取页面，再用 AI 提示词或代码与页面交互后提取结果。Crawl 端点递归抓取整个网站的所有 URL。Map 端点快速发现网站上的所有链接。Batch Scrape 支持异步批量处理数千个 URL。项目提供 Python、Node.js 和 CLI 三种客户端，CLI 命令为 `firecrawl search/scrape/crawl`。

Firecrawl 适合需要大规模网页数据提取的 AI 应用开发者和数据工程师。它的代理旋转、JavaScript 渲染和速率限制处理由服务端完成，客户端无需配置。项目支持 Media Parsing，可以提取 PDF、DOCX 等网页托管文档的内容。AGPL-3.0 许可证限制了商业 SaaS 用途，生产环境建议使用付费云服务 [firecrawl.dev](https://firecrawl.dev)。项目创建于 2024 年 4 月，发展迅速，社区 Discord 活跃。

## Dify：LLM 应用开发平台

原仓库链接：[langgenius/dify](https://github.com/langgenius/dify)

[langgenius/dify](https://github.com/langgenius/dify) 的 README 将项目定义为开源 LLM 应用开发平台。它将 AI 工作流、RAG 管道、Agent 能力、模型管理和可观测性功能整合在可视化画布中。项目使用 TypeScript 和 Python 编写，当前 Stars 为 153,773，最近一次 push 时间为 2026-08-28。

Dify 的核心功能包括 Workflow、Prompt IDE、RAG Pipeline、Agent 能力和 LLMOps。Workflow 允许用户在可视化画布上构建和测试 AI 工作流，支持条件分支、循环和工具调用。RAG Pipeline 覆盖从文档摄取到检索的全流程，支持 PDF、PPT 和常见文档格式的文本提取。Agent 能力基于 LLM Function Calling 或 ReAct 模式，内置 50+ 工具（Google Search、DALL-E、Stable Diffusion、WolframAlpha 等）。LLMOps 功能支持监控应用日志和性能，持续改进提示词、数据集和模型。后端即服务架构提供完整的 API，方便集成到现有业务逻辑。

Dify 适合需要快速构建和部署 LLM 应用的开发者和团队。它支持数百种专有和开源 LLM，涵盖 GPT、Mistral、Llama3 和任何 OpenAI API 兼容模型。安装通过 Docker Compose 完成，最小系统要求为 2 核 CPU 和 4GB 内存。项目提供 [Dify Cloud](https://dify.ai) 免费试用，包含 200 次免费 GPT-4 调用。企业版提供额外功能，需联系销售。项目创建于 2023 年 4 月，已获得 Linux Foundation 健康度认证，贡献者活跃。

## Mem0：AI 记忆层

原仓库链接：[mem0ai/mem0](https://github.com/mem0ai/mem0)

[mem0ai/mem0](https://github.com/mem0ai/mem0) 的 README 将项目定义为 AI 助手和 Agent 的智能记忆层。它记住用户偏好，适应个人需求，并随时间持续学习。项目使用 Python 编写，采用 Apache-2.0 许可证，当前 Stars 为 64,270，最近一次 push 时间为 2026-08-28。Mem0 是 Y Combinator S24 毕业生。

Mem0 提供三级记忆架构：User（用户级）、Session（会话级）和 Agent（代理级）。2026 年 4 月发布的新一代记忆算法采用单次 ADD-only 提取，每次 LLM 调用只添加新记忆，不覆盖旧记忆。算法引入实体链接（跨记忆提取、嵌入和链接实体）、多信号检索（语义、BM25 关键词和实体匹配并行评分并融合）和时间感知推理（按日期排名，区分当前状态、过去事件和未来计划）。基准测试显示 LoCoMo 得分 92.5（+21 点），LongMemEval 得分 94.4（+27 点），BEAM（1M tokens）得分 64.1。

Mem0 适合需要个性化 AI 交互的应用开发者。它提供 pip 和 npm 两种 SDK，支持 Claude、ChatGPT、OpenRouter 等多种 LLM 后端。CLI 工具 `mem0` 允许终端管理记忆，命令包括 `mem0 init`、`mem0 add` 和 `mem0 search`。Agent 可以直接注册 API key，无需邮箱或验证码。托管平台提供零运维方案，自托管版本需要 Postgres 和 Redis。项目创建于 2023 年 6 月，维护活跃，文档完善。

## 来源

- [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- [langgenius/dify](https://github.com/langgenius/dify)
- [mem0ai/mem0](https://github.com/mem0ai/mem0)
