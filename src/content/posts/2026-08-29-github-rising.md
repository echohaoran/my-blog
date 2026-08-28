---
title: "2026-08-29 GITHUB热度上升"
published: 2026-08-29
category: "开源项目"
lang: "zh"
draft: false
description: "近期活跃度信号集中在官方多 Agent 框架、全平台聊天机器人和自托管第二大脑，openai-agents-python、AstrBot 和 khoj 分别展示了 OpenAI、中国社区和欧洲团队的最新开源进展。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260829/github-rising.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "Agent"
  - "多代理"
  - "自托管"
---

"热度上升"需要完整时间序列才能计算精确增长率。本篇将 GitHub 仓库的最近更新、Star 增长趋势、社区活跃度和 README 资料作为活跃度筛选信号。GitHub 公开事件流覆盖有限，下面的排序属于公开信号榜单，不代表完整的 Star 增长排名。

## OpenAI Agents SDK：轻量级多 Agent 工作流框架

原仓库链接：[openai/openai-agents-python](https://github.com/openai/openai-agents-python)

[openai/openai-agents-python](https://github.com/openai/openai-agents-python) 的 README 将项目定义为轻量级但功能强大的多 Agent 工作流框架，由 OpenAI 官方维护。它支持 OpenAI Responses API 和 Chat Completions API，同时兼容 100+ 其他 LLM 提供商。项目使用 MIT 许可证，当前 Stars 为 29,044，最近一次 push 时间为 2026-08-28。

SDK 提供四个主要 Agent 类型：Text Agent（标准文本工作流）、Sandbox Agent（容器化工作空间，支持文件检查、命令执行、patch 应用）、Realtime Agent（WebSocket 低延迟语音交互）和 Voice Pipeline（STT-Agent-TTS 完整语音链路）。核心概念包括：Agent 配置（指令、工具、守卫、移交）、Handoffs（Agent 间任务委派）、Guardrails（输入输出安全校验）、Sessions（跨会话历史管理）和 Tracing（运行轨迹追踪）。安装通过 `pip install openai-agents` 或 `uv add openai-agents` 完成，可选扩展包括 `[voice]`、`[docker]`、`[redis]`。

OpenAI Agents SDK 适合需要构建多 Agent 协作系统的开发者。它的官方维护和与 OpenAI 模型的深度集成是最大优势，Sandbox Agent 为长时间任务提供隔离执行环境。限制包括：主要优化 OpenAI 模型体验、部分高级功能（如 Realtime）需付费 API、Docker 沙盒在 Windows 上需额外配置。项目创建于 2025-03-11，发展迅速，文档齐全。

## AstrBot：全平台 AI 聊天机器人平台

原仓库链接：[AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot)

[AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot) 的 README 将项目定义为开源全能 Agent 聊天机器人平台，集成主流即时通讯应用。它提供可靠可扩展的对话式 AI 基础设施，支持个人 AI 伴侣、智能客服、自动化助手和企业知识库等场景。项目使用 AGPL-3.0 许可证，当前 Stars 为 39,737，最近一次 push 时间为 2026-08-28。

AstrBot 支持 15+ IM 平台官方适配：QQ、OneBot v11、Telegram、企业微信、微信订阅号、飞书、钉钉、Slack、Discord、LINE、KOOK、Misskey、Mattermost，社区维护 Matrix 和 Rocket.Chat 适配。内置 Agent 沙箱实现代码、shell 调用的隔离安全执行，支持会话级资源复用。插件市场提供 1000+ 插件一键安装，集成 Dify、阿里云百炼、Coze 等平台。支持的 LLM 服务包括 OpenAI、Anthropic、Google Gemini、Moonshot、智谱 AI、DeepSeek、Ollama、LM Studio 等。

AstrBot 适合需要在多个 IM 平台部署 AI 助手的企业和个人开发者。它的一键部署选项（RainYun、Docker、uv）降低了运维门槛，插件系统提供了丰富的扩展能力。限制包括：AGPL-3.0 许可证限制商业 SaaS 用途、部分 IM 平台需单独配置和认证、企业微信和微信订阅号需要官方账号权限。项目创建于 2022-12-08，社区活跃，中文文档完善。

## Khoj：自托管 AI 第二大脑

原仓库链接：[khoj-ai/khoj](https://github.com/khoj-ai/khoj)

[khoj-ai/khoj](https://github.com/khoj-ai/khoj) 的 README 将项目定义为个人 AI 应用，可从设备端扩展到云规模企业 AI。它支持浏览器、Obsidian、Emacs、桌面客户端、手机和 WhatsApp 多端访问，能直接与任何在线或本地 LLM（GPT、Claude、Gemini、LLaMA、Qwen、Mistral）对话。项目使用 AGPL-3.0 许可证，当前 Stars 为 36,758，最近一次 push 时间为 2026-08-02。

Khoj 的核心功能包括：基于文档和网络的语义搜索、自定义 Agent 构建（独立知识、人设、聊天模型和工具配置）、定时自动化研究、个人简报邮件推送、图像生成和语音合成。它支持 PDF、Markdown、Notion、Word、org-mode 等多种文档格式。企业版提供云、本地和混合部署方案。项目还衍生出 Pipali（开源 AI 同事应用），运行在用户计算机上。

Khoj 适合需要自托管 AI  assistant、重视隐私和数据主权的用户。它的 Obsidian/Emacs 集成对知识工作者特别有用，自定义 Agent 功能允许为不同角色配置专用助手。限制包括：AGPL-3.0 许可证限制商业 SaaS 用途、自托管需要一定运维知识、高级功能需付费云服务。项目创建于 2021-08-16，是较早的自托管 AI 项目之一，文档和 Discord 社区活跃。

## 来源

- [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
- [AstrBotDevs/AstrBot](https://github.com/AstrBotDevs/AstrBot)
- [khoj-ai/khoj](https://github.com/khoj-ai/khoj)
