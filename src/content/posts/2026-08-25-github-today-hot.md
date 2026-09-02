---
title: "2026-08-25 GITHUB今日热榜"
published: 2026-08-25
category: "开源项目"
lang: "zh"
draft: false
description: "GitHub 今日 Trending 页面中的 AI 相关项目显示，图像提示词工程、终端编码 Agent 和可持续学习型 Agent 正在成为开发者关注的三个方向。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260825/github-today-hot.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI Agent"
  - "AI图像生成"
series: "其他"
---

GitHub 今日 Trending 页面显示，AI 项目的竞争已经从单纯提供模型接口，扩展到提示词工程、统一编码工具和持续运行的 Agent 系统。本篇从今日榜单中选择三个 AI 相关开源项目：`awesome-gpt-image-2`、`free-claude-code` 和 `NousResearch/hermes-agent`。文章按 GitHub 页面显示的今日新增 Stars 排序，总 Stars 只作为项目规模参考。

## GPT-Image2：把提示词整理成可复用资产

原仓库链接：[freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2)

[`freestylefly/awesome-gpt-image-2`](https://github.com/freestylefly/awesome-gpt-image-2) 是一个围绕 GPT-Image2 建立的 Prompt-as-Code 项目。仓库 README 将它描述为工业级提示词引擎与模板库，当前包含 500 多个逆向整理案例和 20 多套工业模板。GitHub Trending 页面在本次采集时显示，它当天新增 2,449 个 Stars，是本组选取项目中最高的数值。

这个项目专注于整理更稳定地使用图像模型的方法。README 将主题、光线、材质、布局和视觉细节拆成可组合的结构，并把案例放进图库和模板文档中。仓库还提供 GPT-Image2 风格库 Agent Skill，目标是让这些提示词可以被 Agent、脚本和自动化工作流重复使用。

仓库包含案例图库、模板文档、Agent Skill 和一个用于浏览案例的可视化网站。GPT-Image2 模型和 API 能力来自外部服务，模板在不同输入和版本中的效果也会变化。README 同时包含外部网站、付费社区和赞助服务信息，这些内容属于仓库关联资源，MIT 许可证只对应仓库本身。

## Free Claude Code：把多个编码 Agent 放进统一入口

原仓库链接：[Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)

[`Alishahryar1/free-claude-code`](https://github.com/Alishahryar1/free-claude-code) 是一个把 Claude Code、Codex、Pi、OpenCode 等编码 Agent 接入统一界面的开源项目。GitHub Trending 页面在本次采集时显示，它当天新增 891 个 Stars。项目使用 MIT 许可证，并明确声明与 Anthropic 没有隶属或背书关系。

README 列出的功能包括统一模型目录、多个 provider、故障转移、终端输出过滤、终端/桌面/IDE/Discord/Telegram 入口，以及本地 Whisper 或 NVIDIA NIM 语音转录。项目提供 macOS/Linux 安装脚本和 Windows PowerShell 安装脚本，Linux 用户可以启动 `fcc-server`，再通过 Admin UI 配置模型 provider。

它解决多工具和多模型切换问题，项目定位集中在统一入口和 provider 管理。用户可以在同一个本地管理入口中选择不同编码 Agent 和模型，provider 发生故障时，系统可以尝试下一个已配置模型。免费额度、模型可用性和服务商政策会变化，README 中的 token 数量属于项目方当前声明，不能当作独立测量结果。

## Hermes Agent：把学习、记忆和调度放在同一个 Agent 中

原仓库链接：[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

[`NousResearch/hermes-agent`](https://github.com/NousResearch/hermes-agent) 是 Nous Research 发布的通用 AI Agent，README 的定位是“会和用户一起成长的 Agent”。GitHub Trending 页面在本次采集时显示，它当天新增 896 个 Stars。仓库使用 MIT 许可证，最新 release 为 `v2026.8.19`，对应 Hermes Agent v0.20.5。

Hermes Agent 的功能范围比单次对话更宽。README 列出的能力包括终端 TUI、多平台网关、跨会话记忆、从经验创建和改进 skills、内置 cron 调度、并行子 Agent，以及本地、Docker、SSH、Singularity、Modal、Daytona 和 Vercel Sandbox 等终端后端。它还提供用于研究和训练的 trajectory 生成与压缩能力。

这些功能让 Hermes 接近一个可以长期运行的 Agent 工作环境，使用范围覆盖终端和多平台网关。用户可以在终端中使用它，也可以从 Telegram、Discord、Slack、WhatsApp 和 Signal 等平台访问同一个 Agent。跨会话记忆、自动创建 skills 和远程执行能力会扩大数据保存、权限管理和错误传播的范围，部署时需要配置边界、日志和回滚机制。

## 来源

- [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2)
- [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
