---
title: "2026-08-25 GITHUB热度上升"
published: 2026-08-25
category: "开源项目"
lang: "zh"
draft: false
description: "结合 GitHub Trending、GitHub Events 和仓库活跃度，Apache Maka、Claude 社区插件市场和 Awesome Agent Skills 显示出近期较强的开发者关注度。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260825/github-rising.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI Agent"
  - "开发工具"
series: "其他"
---

判断 GitHub 项目的“热度上升”，需要同时看总 Stars、今日新增 Stars、GitHub Events、仓库最近更新时间和项目资料。本篇选择三个近期活跃的 AI 开源项目：Apache Maka、Claude Plugins Community 和 Awesome Agent Skills。它们的增长信号分别来自今日新增 Stars、近期代码和目录更新，以及开发者对 Agent 工作流基础设施的关注。

GitHub Events 属于公开事件流，覆盖范围有限，事件数量无法代表完整的新增 Stars。本文将项目列为基于公开信号筛选的候选榜单，GitHub 没有为这组项目发布完整的增长率排名。

## Apache Maka：把 Agent 执行过程保存下来

原仓库链接：[apache/maka](https://github.com/apache/maka)

[`apache/maka`](https://github.com/apache/maka) 是 Apache Software Foundation 孵化中的本地优先 AI Agent 工作区。仓库 README 将它描述为一个面向真实工作的 Agent workspace，重点是让模型消息、工具调用、工具结果、权限决定和任务结束状态都被记录为可恢复的执行事实。

Maka 的核心结构是 Runtime Host。桌面端使用 Electron 和 React，终端入口包括 `maka` 和 `maka run`，评测系统则用来执行可重复的 benchmark 实验。README 列出的内置工具包括 Read、Write、Edit、Bash、Glob 和 Grep；离开沙箱边界的工具需要用户批准，运行也可以被中止，失败会被分类。

这个项目与普通聊天界面的区别在于，它把执行记录当成系统的一部分。旧的工具输出可以从下一次模型上下文中省略，但不会从保存的证据中删除；发生崩溃或中断时，系统可以尝试恢复执行。当前版本仍处于早期阶段，macOS Apple Silicon 是主要公开桌面版本，Windows 还是预览版，Linux 支持尚未完成，命令和数据格式也可能变化。

## Claude Plugins Community：把插件目录变成可安装入口

原仓库链接：[anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community)

[`anthropics/claude-plugins-community`](https://github.com/anthropics/claude-plugins-community) 为 Claude Cowork 和 Claude Code 提供社区插件市场。仓库以只读镜像形式保存插件目录，`.claude-plugin/marketplace.json` 记录可安装的社区插件列表。

README 说明，这个目录由 Anthropic 的内部审核流程每晚同步，插件需要通过提交入口进入审核流程，并在仓库方描述中经过自动安全扫描后分发。Claude Cowork 用户可以从 `claude.com/plugins` 使用插件，Claude Code 用户则可以把该仓库添加为 marketplace，再按名称安装插件。

这个仓库降低了 Agent 能力扩展的发现和安装成本。开发者可以通过统一目录找到面向不同任务的扩展。插件需要通过提交入口进入审核流程，插件列表的同步和审核由仓库背后的流程控制，使用时应把它理解为插件目录和分发入口。

## Awesome Agent Skills：为多个编码工具整理可复用技能

原仓库链接：[VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)

[`VoltAgent/awesome-agent-skills`](https://github.com/VoltAgent/awesome-agent-skills) 是一个 Agent Skills 集合，兼容 Claude Code、Codex、Gemini CLI、Cursor、GitHub Copilot、OpenCode 和其他工具。README 当前徽章显示集合包含 1497 个以上的 skills，并按照官方团队和社区来源整理索引。

这个仓库的重点是目录和可发现性。README 按团队和来源列出 Anthropic、Google Labs、Vercel、Stripe、Cloudflare、Netlify、Trail of Bits、Sentry、Figma、Hugging Face 等分类，并提供 Firecrawl、OpenAI、Vercel、Cloudflare 和其他项目的 skill 入口。开发者可以根据工具链或任务类型寻找已有技能，再阅读对应文档决定是否采用。

这个仓库提供目录和索引，VoltAgent 不负责实现集合中的全部 skills。集合中的每个 skill 可能来自不同团队，质量、许可证、依赖、更新频率和适用范围需要分别核验。README 提高了发现效率，安装前仍需完成代码审查、权限审查和版本固定。对于会调用终端、网络或外部服务的 Agent Skill，用户需要明确它能访问什么以及会产生什么副作用。

## 来源

- [apache/maka](https://github.com/apache/maka)
- [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community)
- [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)
