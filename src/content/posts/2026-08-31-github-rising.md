---
title: "2026-08-31 GITHUB热度上升"
published: 2026-08-31
category: "开源项目"
lang: "zh"
draft: true
description: "本期 GitHub 热度上升聚焦近期创建的 token 成本追踪工具 tokentab、多提供商 AI 网关 my-free-code，以及 iMessage 个人助手 OpenInstinct，核对各自的实现入口、依赖、许可证和现实边界。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260831/github-rising.jpg"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "Agent"
  - "本地AI"
---

"热度上升"需要连续快照才能计算精确的 24 小时 Star 增量。本期没有把 GitHub Events 的不完整事件数换算成新增 Stars，而是从 2026 年 8 月 25 日以后创建、采用明确开源许可证且在采集窗口仍有代码更新的 AI 仓库中选择三个项目。累计 Stars、创建时间与最近推送时间只作为公开活跃信号，排序不代表完整的增长率榜单。

## tokentab：本地 AI 编码代理 Token 成本追踪器

原仓库链接：[damejan80/tokentab](https://github.com/damejan80/tokentab)

tokentab 解决开发者在使用 Claude Code、Codex 和 Gemini CLI 等 AI 编码代理时无法直观了解实际花费的问题。工具读取各代理在本地磁盘上留下的会话日志，按模型、项目和日期汇总 Token 用量与费用，所有数据完全在本地处理，无需账户、API Key 或网络上传。它理解三种代理的原生日志格式，对 Claude 的缓存读写拆分和 Gemini 的输入包含缓存 Token 的报告方式做了去重处理，避免重复计费。活动分类（编码/调试/重构/测试等）基于工具使用记录和首次消息措辞做确定性推断，不发起模型调用，速度快且结果可人工核查。

仓库结构紧凑，核心逻辑位于 `tokentab/providers/` 目录下，每个代理对应一个暴露 `collect()` 函数的模块，返回平铺的 `UsageRecord` 列表。定价表集中在 `tokentab/pricing/prices.py`，以美元每百万 Token 为单位手工维护，模型名通过模糊匹配，找不到时 CLI 会明确提示 `$0.00`。Web 仪表板基于 Python 标准库 HTTP 服务器实现，绑定 localhost，不引用 CDN 字体，不依赖 Flask 或其他框架。安装方式为 `pip install .`，CLI 命令为 `tokentab`，Web 模式通过 `python cli.py -web` 启动，默认端口 4747。许可证为 MIT。采集时仓库创建于 2026-08-27，累计 399 Stars，最近一次推送时间为 2026-08-27。Cursor 支持目前仅为存根，尚未完成。现实限制包括：定价表需要手工更新，供应商改名或推出新模型时可能出现匹配失败；活动分类是启发式推断，不是确凿结果；仅支持三种代理的本地日志，云端 API 直接调用的费用不在此覆盖范围。

## my-free-code：多提供商 AI 网关，绕过单一厂商限制

原仓库链接：[hkqr/my-free-code](https://github.com/hkqr/my-free-code)

my-free-code 解决开发者依赖单一 AI 提供商（如 Anthropic）时面临的价格波动、访问限制和故障单点问题。项目提供独立的多提供商网关，覆盖 Anthropic Messages API、OpenAI Responses 兼容接口、模型发现和健康检查，支持 40 余种模型提供商，包括 NVIDIA NIM、OpenRouter、Groq、OpenAI、xAI、QwenCloud、Together、DeepInfra、DeepSeek、Mistral、Azure OpenAI、Google AI Studio、Ollama Cloud、LM Studio 等。网关实现流式 SSE、工具定义与调用、图像支持、推理/thinking 元数据透传、Claude 层级路由（Fable/Opus/Sonnet/Haiku）、有序模型降级和每提供商并发控制，提供稳定的公开模型标识符，不因后端切换而改变。

架构分为三层：编码代理启动层（Claude Code、Codex、Pi、OpenCode、Cline、Hermes、DeepSeek Harness、Grok Build、Muse Code 等适配器）、网关协议层（Anthropic Messages / OpenAI Responses）和提供商运行时层。后端使用 FastAPI，管理端 UI 位于 `/admin`，管理端 API 位于 `/api/admin/*`。项目声明为独立实现，不与 Anthropic 有关联或背书关系。许可证为 MIT。采集时仓库创建于 2026-08-27，累计 392 Stars，最近一次推送时间为 2026-08-28。现实限制包括：特殊认证协议的提供商需要单独适配器，不在通用 OpenAI 兼容传输范围内；网关本身是中间层，引入额外延迟；`v0.8` 版本的功能和接口仍可能调整；提供商健康检查退避策略和速率窗口控制在高并发场景下可能影响响应速度。

## OpenInstinct：自托管的 iMessage 个人助手与密码库

原仓库链接：[Merit-Systems/OpenInstinct](https://github.com/Merit-Systems/OpenInstinct)

OpenInstinct 解决个人 AI 助手需要访问敏感账户信息（密码、信用卡、日程）时，数据通常暴露在第三方云服务或云端模型的问题。项目运行在用户自己的 Vercel 账户下，密钥在写入数据库前加密，模型永远看不到明文凭据。它能像人一样使用浏览器完成订票、购物等操作，同时通过 iMessage 渠道与用户保持对话。项目提供一键 Vercel 部署，自动配置 Kernel（云端浏览器）、Neon（Postgres）和 Vercel Blob 存储。本地开发环境使用 Eve，内存模式存储数据，不依赖外部服务。

应用使用 TypeScript 编写，数据库 schema 和版本化迁移位于 `db/` 目录，使用 Drizzle ORM，运行 `pnpm db:migrate` 完成迁移。Better Auth 管理认证与会话，保留独立的迁移路径。密钥材料（`SECRET_ENCRYPTION_KEY` 和 `BETTER_AUTH_SECRET`）需单独备份，轮换密钥需要重新加密已有值。Linq 服务提供 iMessage 接入，但需要额外配置。许可证为 MIT。采集时仓库创建于 2026-08-25，累计 219 Stars，最近一次推送时间为 2026-08-28。现实限制包括：Vercel 部署涉及 Kernel、Neon 和 Blob 的按量计费，成本计入用户账户；iMessage 功能依赖 Linq 服务，需要额外设置；密钥轮换操作具有破坏性，需谨慎执行；项目处于早期阶段，部分功能仍在完善中。

## 来源

- [https://github.com/damejan80/tokentab](https://github.com/damejan80/tokentab)
- [https://github.com/hkqr/my-free-code](https://github.com/hkqr/my-free-code)
- [https://github.com/Merit-Systems/OpenInstinct](https://github.com/Merit-Systems/OpenInstinct)
