---
title: "2026-08-26 GITHUB热度上升"
published: 2026-08-26
category: "开源项目"
lang: "zh"
draft: false
description: "近期活跃度信号集中在 Agent 工作区、MCP 私有 AI 协作空间和截图到前端代码工作流，Kortix、deco Studio 与 qwen-ui-lab 各自展示了不同的上升方向。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260826/github-rising.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI Agent"
series: "其他"
---

“热度上升”需要完整时间序列才能计算精确增长率。本篇将 GitHub Events、最近 push、仓库更新时间、近期 release 和 README 资料作为活跃度筛选信号。GitHub 公开事件流覆盖有限，下面的排序属于公开信号榜单，不代表完整的 Star 增长排名。

## Kortix：把 Agent 任务执行放进开源管理系统

原仓库链接：[kortix-ai/suna](https://github.com/kortix-ai/suna)

[kortix-ai/suna](https://github.com/kortix-ai/suna) 的 README 将项目称为 Kortix，并定位为开源 AI Management System。仓库 topics 包含 ai、ai-agents 和 llm，最近 push 时间为 2026-08-25 22:00:44 UTC，最近更新时间为 22:01:10 UTC，2026-08-24 发布了 v0.13.5。这些时间点构成近期活跃度信号，公开数据不足以给出精确新增 Stars。

仓库使用 TypeScript、Python、Shell、HCL 和 PL/pgSQL，README 提供本地运行、部署和文档入口。项目把 Agent、模型、工具和任务工作流组织在一个可部署的软件工程中，使用者需要根据仓库当前版本配置模型、数据库和相关外部服务。仓库包含 LICENSE 文件，但 GitHub API 的 SPDX 字段返回 NOASSERTION，文章不把外部平台条款扩展为仓库许可证结论。

Kortix 适合希望研究或部署完整 Agent 工作区的开发者和团队。项目持续迭代，模型供应商、数据库、浏览器工具和部署配置都会影响实际运行，本轮没有执行部署、安全审计或性能测试。

## deco Studio：用 MCP 和工作流连接组织内部工具

原仓库链接：[decocms/studio](https://github.com/decocms/studio)

[decocms/studio](https://github.com/decocms/studio) 的 README 将 deco Studio 定位为 TypeScript-first 的开源私有 AI workspace。topics 包含 agents、ai、mcp、mcp-client、mcp-server 和 workflows。仓库在 2026-08-25 连续发布 v4.267.3、v4.267.4 和 v4.267.5，最近 push 时间为 21:59:38 UTC，显示出明确的近期维护活动。

项目包含 TypeScript、Rust、Go、JavaScript、MDX 和 Shell 代码，README 提供文档、npm 和部署入口。它把组织内部的工具、MCP 服务和工作流放进一个可部署的协作空间，开发者可以从仓库文档和包入口开始配置。LICENSE.md 明确使用 MIT 许可证。

deco Studio 适合需要连接内部系统、MCP 工具和 AI 工作流的团队。实际权限由接入的服务、模型供应商和部署平台决定，MCP 工具的网络访问和写入能力需要单独审查。本轮没有完成安装和安全测试。

## qwen-ui-lab：从界面截图生成可检查的前端导出包

原仓库链接：[Iron-Mark/qwen-ui-lab](https://github.com/Iron-Mark/qwen-ui-lab)

[Iron-Mark/qwen-ui-lab](https://github.com/Iron-Mark/qwen-ui-lab) 的 README 描述了一个浏览器优先的 UI 截图到 React 与 Tailwind 导出包工作流。用户可以上传截图，检查识别出的界面结构，修正检测框，预览组件草稿，再下载包含代码、设计说明、tokens、recipe JSON 和检测笔记的导出包。仓库 topics 包含 qwen3-vl、screenshot-to-code 和 ui-to-code。

项目使用 JavaScript、TypeScript、CSS 和 HTML，README 同时提供线上预览与本地开发入口。最近 push 时间为 2026-08-25 22:01:32 UTC，MIT LICENSE 也能在仓库中核对。它把视觉识别、结构修正和前端导出串成一条浏览器工作流，适合前端评审、设计系统整理和原型转换。

截图识别与代码导出仍需要人工复核，检测框错误、组件语义缺失、样式差异和模型输出偏差都可能传递到最终代码。模型、浏览器和前端构建依赖也会改变结果，本轮没有执行代码生成准确率测试。

## 来源

- [kortix-ai/suna](https://github.com/kortix-ai/suna)
- [decocms/studio](https://github.com/decocms/studio)
- [Iron-Mark/qwen-ui-lab](https://github.com/Iron-Mark/qwen-ui-lab)
