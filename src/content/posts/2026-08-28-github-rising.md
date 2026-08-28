---
title: "2026-08-28 GITHUB热度上升"
published: 2026-08-28
category: "开源项目"
lang: "zh"
draft: false
description: "近期活跃度信号集中在 AI 水印去除工具、多人协作 Agent 平台和多 harness 聚合框架，watermarks-remover、qm 与 Omnigent 各自展示了不同的技术方向。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260828/github-rising.jpg"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "Agent"
  - "Watermark"
---

"热度上升"需要完整时间序列才能计算精确增长率。本篇将 GitHub Events、最近 push、仓库创建时间、近期 release 和 README 资料作为活跃度筛选信号。GitHub 公开事件流覆盖有限，下面的排序属于公开信号榜单，不代表完整的 Star 增长排名。

## watermarks-remover：AI 水印检测与去除工具

原仓库链接：[guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)

[guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) 的 README 将项目定义为多厂商 AI 来源标记检测和去除工具。它针对文本和文件中的不可见水印进行处理，覆盖 Claude、Gemini/SynthID-Text、OpenAI 和开源 LLM 的绿色列表水印等多种厂商生态。项目使用 Python 编写，采用 MIT 许可证，当前 Stars 为 19,030，创建时间为 2026-08-11，最近一次 push 时间为 2026-08-28。

项目采用三层处理架构。Layer A 处理不可见 Unicode、双向字符、标签字符和空格同形字，使用确定性 Python 脚本直接扫描和删除。Layer B 处理统计类文本水印，采用 Agent 改写加可选的 `rewrite_text.py` 钩子，通过迭代候选生成和大 gram Jaccard 距离评估来绕过水印检测器。文件层处理 C2PA、EXIF、XMP 和文档属性，支持 PNG、JPEG、WebP、AVIF、HEIC、BMP、GIF、TIFF、SVG、PDF、DOCX、XLSX、PPTX、EPUB、ODT、HTML、Markdown 和多种音视频格式。项目提供 Claude Code、Cursor、Cowork 等 AI 编码工具的插件安装，支持 PostToolUse 钩子自动清洁。

watermarks-remover 适合需要处理 AI 生成内容的隐私保护用户和内容审核人员。它的确定性 Layer A 处理无需 LLM 调用，Layer B 改写质量取决于所选模型。项目已发布 v0.6.0 版本，包含完整的 CI/测试套件和 SARIF 导出功能。Docker 镜像支持完整服务部署，HTTP API 提供批量处理端点。项目创建于 2026 年 8 月，发展迅速，仅 17 天达到 19K stars。

## qm：多人协作 Agent 平台

原仓库链接：[yc-software/qm](https://github.com/yc-software/qm)

[yc-software/qm](https://github.com/yc-software/qm) 的 README 将项目定义为面向企业的多人协作 Agent 平台。它为每个员工提供隔离的工作空间，支持独立工作和 Slack/Web 协作。项目使用 TypeScript 编写，采用 MIT 许可证，当前 Stars 为 14,308，创建时间为 2026-07-29，最近一次 push 时间为 2026-08-28。

qm 的核心架构包括 Postgres 持久化层和Headless core。Postgres 存储用户数据、会话历史和队列状态。Headless core 使用 Fastify 提供 HTTP API，支持 Claude Code、Codex、Pi 和 OpenCode 等多种 Agent harness。每个 scope（个人或团队）拥有独立的 sandbox，包含持久化的文件系统和已安装工具。安全策略分为 Strict（每次工具调用需人工审批）、Auto（默认，分类器筛选外部数据）和 Dangerous（无内容筛选）。项目提供 Slack 插件和 Web UI（Vite + Lit），管理员可以设置组织级配置和安全姿态。

qm 适合需要为团队部署 AI Agent 的企业和技术领导者。它的多 harness 支持允许团队选择最合适的 Agent 工具，而共享配置和记忆层保持协作一致性。Web apps 功能允许团队创建和发布内部应用。Crons 和 watches 支持后台任务调度。项目创建于 2026 年 7 月，仅 30 天达到 14K stars，显示市场对该类工具的需求。

## Omnigent：多 Harness Agent 聚合框架

原仓库链接：[omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent)

[omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent) 的 README 将项目定义为开源元编排框架，为 Claude Code、Codex、Cursor、OpenCode、Hermes、Pi 和自定义 Agent 提供统一的编排层。项目使用 Python 编写，采用 Apache-2.0 许可证，当前 Stars 为 9,440，创建时间为 2026-06-11，最近一次 push 时间为 2026-08-28。项目状态标记为 alpha。

Omnigent 的核心价值在于 harness 互换和跨设备协作。用户可以在终端启动会话，在浏览器继续，然后在手机上查看进展，消息、子 Agent、终端和文件保持同步。它支持混合多个 Agent 类型——让一个 Agent 审查另一个的工作，或将任务分配到各有专长的 Agent。云端沙盒支持 Modal、Daytona、Blaxel、E2B、CoreWeave、Kubernetes、OpenShell、Boxlite 和 Databricks 等 provider。治理功能允许创建策略，在危险操作前暂停审批、限制支出或限制工具访问。

Omnigent 适合需要灵活编排多种 Agent 工具的高级用户和开发者。它的一键安装脚本自动处理 Python、Node.js、tmux 和 bubblewrap 等依赖。可选集成包括 Databricks、Bedrock、Vertex 模型 provider，以及 S3、Hindsight 存储。项目创建于 2026 年 6 月，处于 alpha 阶段，文档和社区仍在完善中。3 个月达到 9.4K stars显示了对多 harness 统一管理的需求。

## 来源

- [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)
- [yc-software/qm](https://github.com/yc-software/qm)
- [omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent)
