---
title: "2026-08-29 GITHUB今日热榜"
published: 2026-08-29
category: "开源项目"
lang: "zh"
draft: false
description: "GitHub 热榜 AI 项目集中在超级 Agent 框架、终端编码助手和 Agent 编排引擎，deer-flow、gemini-cli 和 langgraph 分别代表字节跳动、Google 和 LangChain 的最新开源成果。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260829/github-today-hot.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "Agent"
  - "LLM"
---

GitHub Trending 页面在本次采集窗口显示，AI 开源项目向超级 Agent 编排、终端编码助手和长周期工作流框架三个方向集中。本篇按 GitHub 公开 Star 排序信号筛选项目，再用仓库 README、代码结构和 LICENSE 核对项目边界。总 Stars 只用于描述项目规模，不能替代 24 小时新增 Stars。

## DeerFlow：字节跳动的超级 Agent 编排框架

原仓库链接：[bytedance/deer-flow](https://github.com/bytedance/deer-flow)

[bytedance/deer-flow](https://github.com/bytedance/deer-flow) 的 README 将 DeerFlow（Deep Exploration and Efficient Research Flow）定义为开源超级 Agent 编排框架，由字节跳动火山引擎团队维护。框架以 LangGraph 为基础架构，通过 sub-agents、memory、sandboxes、skills 和 MCP Server 等核心组件，协调多个子代理完成从几分钟到几小时的长周期任务。项目使用 MIT 许可证，当前 Stars 为 81,056，最近一次 push 时间为 2026-08-28。

DeerFlow 2.0 是完全重写版本，与 v1 无共享代码。核心功能包括：Skills 系统（按需加载的模块化能力单元）、MCP Server 集成、IM 通道支持（Telegram、Discord 等）、手动上下文压缩、长期记忆存储和沙盒执行环境。项目提供两种部署模式：Docker Compose（推荐用于持久服务器）和本地开发模式（热重载）。安装通过交互式向导 `make setup` 完成，生成 `config.yaml` 和 `.env` 文件，过程约 2 分钟。配置支持多种 LLM 提供商：OpenAI、Anthropic Claude、Gemini、OpenRouter、vLLM 以及 Codex CLI 和 Claude Code OAuth。

DeerFlow 适合需要构建复杂多步骤 AI 工作流的研究团队和开发者。它的沙盒模式和子代理架构能够隔离高风险操作，适合执行代码生成、报告撰写、深度研究等任务。项目推荐配置为 8 vCPU、16 GB RAM（开发环境）或 16 vCPU、32 GB RAM（生产环境）。限制包括：需有效 API key（部分功能需付费）、Linux + Docker 为推荐部署目标、macOS 和 Windows 仅适用于开发评估、混合货币定价会被禁用成本估算。

## Gemini CLI：Google 官方终端 AI 编码助手

原仓库链接：[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)

[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) 的 README 将项目定义为开源 AI 终端编码助手，由 Google 官方维护。它直接将 Gemini 3 系列模型的能力带到命令行，支持文件操作、shell 命令、Web Fetch、MCP 扩展和 Google Search grounding。项目使用 Apache-2.0 许可证，当前 Stars 为 106,735，最近一次 push 时间为 2026-08-28。

Gemini CLI 提供多种安装方式：npx 免安装运行、npm 全局安装、Homebrew、MacPorts 和 Anaconda。免费版（个人 Google 账号）提供 60 请求/分钟和 1,000 请求/天的限额。核心功能包括代码理解与生成、大规模代码库查询、多模态输入（PDF/图片/草图转应用）、自定义上下文文件（GEMINI.md）和会话检查点保存。项目还集成了 GitHub Actions，可在 Pull Request 评审、Issue 分类和按需协助中直接调用 `@gemini-cli`。MCP 服务器支持扩展媒体生成能力（Imagen、Veo、Lyria）。

Gemini CLI 适合习惯命令行工作流的开发者，尤其是需要实时搜索 grounding 和多模态代码理解的场景。它的 Google 生态集成（Search、GitHub、Vertex AI）是独特优势。限制包括：免费版有明确速率限额、高级模型需付费 API key、部分 MCP 服务器需额外配置。项目采用 preview/stable/nightly 三通道发布策略，production 环境建议使用 stable 通道。

## LangGraph：LangChain 的低级别 Agent 编排框架

原仓库链接：[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)

[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) 的 README 将项目定义为低级别编排框架，用于构建、管理和部署长周期、有状态的 Agent。它由 LangChain Inc 开发，受 Google Pregel 和 Apache Beam 启发，支持持久执行、人工介入（human-in-the-loop）、全面内存管理和 LangSmith 调试可视化。项目使用 MIT 许可证，当前 Stars 为 40,637，最近一次 push 时间为 2026-08-28。

LangGraph 提供图结构的工作流定义方式：节点代表 LLM 调用或工具执行，边代表状态转移。核心特性包括：Durable Execution（失败后自动恢复）、Interrupts（人工检查点干预）、Memory（短期工作记忆和长期持久记忆）、LangSmith 集成（轨迹可视化、指标监控）和生产级部署。Python 版本通过 `pip install -U langgraph` 安装，JS/TS 版本作为独立包 `langgraphjs` 维护。项目与 LangChain 生态深度集成，可与 Deep Agents（高层封装）配合使用。

LangGraph 适合需要精确控制 Agent 执行流程和状态管理的工程师。它的图模型适合复杂的多步骤工作流，如需要人工审批的审批链、长时间运行的研究任务、多阶段数据处理管道。限制包括：需理解图结构和状态机概念、生产部署需配合 LangSmith 或自托管基础设施、调试复杂图时需要一定学习成本。项目社区活跃，文档完善，被 Klarna、Replit、Elastic 等公司信任使用。

## 来源

- [bytedance/deer-flow](https://github.com/bytedance/deer-flow)
- [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)
- [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
