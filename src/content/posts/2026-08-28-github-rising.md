---
title: "2026-08-28 GITHUB热度上升"
published: 2026-08-28
category: "开源项目"
lang: "zh"
draft: false
description: "近期活跃度信号集中在 Token 成本统计、iMessage 个人助手和 Always-on AI 工程师，tokentab、OpenInstinct 与 Jardinero 各自展示了不同的上升方向。"
image: "https://images.echohaoran.top/github-ai-20260828/github-rising.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI Agent"
  - "MCP"
---

"热度上升"需要完整时间序列才能计算精确增长率。本篇将 GitHub Events、最近 push、仓库创建时间、近期 release 和 README 资料作为活跃度筛选信号。GitHub 公开事件流覆盖有限，下面的排序属于公开信号榜单，不代表完整的 Star 增长排名。

## tokentab：本地运行的 AI 编码成本统计器

原仓库链接：[damejan80/tokentab](https://github.com/damejan80/tokentab)

[damejan80/tokentab](https://github.com/damejan80/tokentab) 的 README 将项目定义为读取 Claude Code、Codex、Gemini CLI 会话日志的 CLI 工具，按模型、项目和日期统计 token 用量和成本。它纯本地运行，不需要 API key，也不上传任何数据。

仓库使用 Python 编写，topics 包含 ai、claude、claude-code、cursor、token-optimization、token-usage。README 提供三种运行方式：CLI 命令输出、JSON 管道输出、以及内置 Web Dashboard（`python cli.py -web`，绑定 localhost:4747）。价格表维护在 `tokentab/pricing/prices.py`，匹配逻辑为模糊匹配，找不到匹配的模型会显示 `$0.00` 并提示用户添加。项目创建于 2026-08-27，当前 Stars 为 211，使用 MIT 许可证。

tokentab 适合需要跟踪 AI 编码工具成本的开发者和团队。价格表需要手动更新，模型命名变化可能导致匹配失败。活动分类（coding/debugging/refactor/testing）基于首次消息的启发式规则，准确性有限。

## OpenInstinct：自托管的 iMessage 个人助手

原仓库链接：[Merit-Systems/OpenInstinct](https://github.com/Merit-Systems/OpenInstinct)

[Merit-Systems/OpenInstinct](https://github.com/Merit-Systems/OpenInstinct) 的 README 将项目定位为自托管的 iMessage 个人助手和密码保险箱。它可以执行浏览器自动化任务——订票、购物、处理日常事务——同时保持用户对密码和敏感数据的控制权。

仓库使用 TypeScript 编写，topics 包含 agent、ai、ai-agents、imessage。部署依赖 Vercel、Kernel（云浏览器）、Neon（Postgres）、Linq（iMessage 线路）和 Vercel AI Gateway。敏感数据在写入数据库前加密，模型无法直接访问。README 提供了完整的 Vercel Deploy 按钮和 Google Workspace 集成指南。项目创建于 2026-08-25，当前 Stars 为 95，使用 MIT 许可证。

OpenInstinct 适合希望在 iMessage 环境中引入 AI 助手且重视数据隐私的用户。iMessage 功能受苹果生态限制，需要 Linq 账户。密钥轮换需要重新加密现有数据，Vercel 部署产生持续费用。

## Jardinero：Always-on AI 工程师

原仓库链接：[LuxorLabs/jardinero](https://github.com/LuxorLabs/jardinero)

[LuxorLabs/jardinero](https://github.com/LuxorLabs/jardinero) 的 README 将项目定义为始终在线的 AI 工程师。它watch生产日志、实现工单、推进 PR，每项工作在独立沙盒中运行，结果以 PR 形式返回供人工审核。

仓库使用 TypeScript 编写，topics 包含 ai-agent、autonomous-agents、code-review、devtools、github-app、linear、observability、openai-codex、self-hosted。项目通过 Discord、Linear、GitHub 或 Dashboard 访问。README 列出了完整依赖：Node 24、Tenki 账户（沙盒运行时）、GitHub App、Codex 认证，以及可选的 Grafana/Loki 集成。项目创建于 2026-08-25，当前 Stars 为 15，使用 MIT 许可证。

Jardinero 适合拥有持续运行服务、希望 AI 辅助运维和开发的团队。它本身不运行 Agent，而是编排 Codex 等工具。Tenki 沙盒和 Codex token 均产生费用，无免费额度。Grafana 适配器仅支持 Kubernetes + Loki 栈。

## 来源

- [damejan80/tokentab](https://github.com/damejan80/tokentab)
- [Merit-Systems/OpenInstinct](https://github.com/Merit-Systems/OpenInstinct)
- [LuxorLabs/jardinero](https://github.com/LuxorLabs/jardinero)
