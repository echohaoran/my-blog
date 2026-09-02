---
title: "2026-08-29 GITHUB热度上升"
published: 2026-08-29
category: "开源项目"
lang: "zh"
draft: false
description: "本期 GitHub 热度上升聚焦近期创建并持续更新的 Agent Harness、跨平台本地去背景工具和单文件分发编码代理，核对 Alego、unbagrnd 与 io 的代码、依赖和限制。"
image: "https://images.echohaoran.top/my-blog/github-ai-20260829/github-rising.png"
tags:
  - "GitHub"
  - "开源项目"
  - "AI"
  - "Agent"
  - "本地AI"
series: "其他"
---

“热度上升”需要连续快照才能计算精确的 24 小时 Star 增量。本期没有把 GitHub Events 的不完整事件数换算成新增 Stars，而是从 2026 年 8 月 22 日以后创建、采用明确开源许可证且在采集窗口仍有代码更新的 AI 仓库中选择三个项目。累计 Stars、创建时间与最近推送时间只作为公开活跃信号，排序不代表完整的增长率榜单。

## Alego：以插件组合 Agent Harness

原仓库链接：[singula-ai/alego](https://github.com/singula-ai/alego)

Alego 解决 Agent 应用底层能力难以替换和组合的问题。项目把模型适配器、工具、会话记录、Agent Loop 和界面都实现为插件，开发者可以通过 Profile、Bundle、外部插件和 `cordis.patch.yml` 组装不同形态的 Agent。现有能力包括 Web UI、一次性 Headless Agent、文件读写、Shell、计划、Todo、Skills、Web、MCP、后台任务、子 Agent、会话恢复与分叉、上下文压缩、遥测和权限审批。它源自 DeepSeek Harness fork，README 明确声明后续已独立开发，与 DeepSeek 没有关联或背书关系。

技术底座是 Cordis。插件向共享 Context 注册服务、类型化事件和可逆 effect，卸载时可以回滚注册；启动配置按 Bundle、Profile patch、用户目录 patch 和命令行 patch 叠加。每个模型 step 先组装系统提示与工具 schema，再发起流式模型请求并执行工具，一个 turn 可以包含多个 step。会话采用 append-only `SessionEvent` 日志，模型上下文、恢复、分叉、回放和遥测都从日志投影得到。CLI 入口位于 `apps/cli/src/bin.ts`，Web 前端位于 `apps/web/`，Agent 核心集中在 `packages/core/`，`packages/llm/`、`packages/fs/`、`packages/shell/`、`packages/subagent/` 和 `packages/mcp/` 分别提供可插拔能力。

最简运行方式是 `npx @singula-ai/alego web`，默认打开本地 3080 端口；源码运行需要 Node.js 22.19 或 24 及以上版本、pnpm 11.7 和 TypeScript，执行 `pnpm install`、`pnpm run build` 与 `pnpm alego web`。项目适合 Agent 框架开发者、插件作者和需要 Web 或 Headless 编码代理的团队，实际模型调用仍需对应服务凭据。许可证为 MIT，并附带第三方许可证清单。采集时仓库未归档，累计 79 Stars，创建于 2026-08-22T17:19:45Z，最近推送为 2026-08-27T08:30:57Z。README 将当前版本标为 Developer Preview，明确提示未来会发生破坏兼容性的变更；Profile patch 按行替换而非深度合并，Plan mode 也只是提示约束，需要另行配置沙盒和审批才能形成强隔离。

## unbagrnd：在桌面端本地执行图片去背景

原仓库链接：[zidniryi/unbagrnd](https://github.com/zidniryi/unbagrnd)

unbagrnd 解决在线去背景服务需要上传图片、注册账号和持续付费的问题。它提供单图与批量处理，输出保持原分辨率的透明 PNG，并允许用户在 Silueta、U2-Net、BiRefNet Lite、人像、服装和动漫等六类 ONNX 模型之间选择。模型首次使用时下载并缓存，随后可以离线推理；界面还提供处理进度、前后对比、主题切换和模型缓存管理。项目适合重视图片不出设备的普通桌面用户，也适合需要一次处理多个产品图或人物图的个人和小型团队。

应用使用 Tauri 2 封装桌面界面，前端由 `src/index.html`、`src/main.js` 和 `src/styles.css` 构成，Rust 后端通过 `ort` 调用 ONNX Runtime。`src-tauri/src/bg_remove.rs` 实现图片解码、缩放、归一化、ONNX 推理、mask 处理、恢复原尺寸和写入 alpha 通道，`models.rs` 负责模型下载、SHA-256 校验与缓存，`commands.rs` 提供单图、批量和模型管理命令，`lib.rs` 注册 Tauri 状态与命令。模型文件先写入临时路径，校验成功后再进入缓存，这一流程降低了下载中断造成损坏文件的风险。

用户可从 Releases 下载 macOS、Windows 和 Linux 安装包；开发环境要求 Node.js 20 及以上版本、Rust 1.88 及以上版本和 Tauri 平台依赖，执行 `npm install` 与 `npm run tauri dev`。主要依赖包括 Tauri、`ort`、ONNX Runtime、`ndarray`、Rust `image`、`reqwest`、Tokio 和 SHA-256 库，应用许可证为 MIT。采集时仓库未归档，累计 40 Stars，创建于 2026-08-24T14:30:32Z，最近推送为 2026-08-28T10:40:40Z，并已有 v0.1.0 标签。首次使用每个模型仍需联网下载约 44 MB 至 224 MB 的权重；macOS 发布包只覆盖 Apple Silicon 且未签名，批量任务逐张串行执行，文件夹扫描不递归，CPU 推理速度和边缘质量也会随模型与输入图片变化。

## io：用 Zig 构建单二进制编码代理

原仓库链接：[rexadbapp/io](https://github.com/rexadbapp/io)

io 解决终端编码代理运行时依赖多、分发体积大和模型提供商切换复杂的问题。项目用 Zig 构建单一可执行文件，提供流式对话、文件读写与编辑、目录与文本搜索、Shell、Web 搜索和抓取、会话持久化及首次运行配置。Provider 注册表覆盖 OpenAI、Anthropic、Google、Groq、Mistral、DeepSeek、OpenRouter、Together 等 OpenAI-compatible 服务，并支持本地 Ollama。会话自动写入 `~/.ai/sessions.jsonl`，上下文接近窗口限制时可以自动压缩旧消息，也可通过 `/compact` 手动触发。

代码结构保持紧凑。`src/main.zig` 负责命令行解析和 `ask`、`resume`、`sessions`、`providers`、`models`、`setup` 等子命令，`chat.zig` 实现交互式 REPL 与流式界面，`tools.zig` 执行 Agent 工具，`response.zig` 解析 SSE 与工具调用，`session.zig` 保存 JSONL 会话，`provider.zig` 维护服务地址、认证和默认模型，`registry.zig` 从 models.dev 获取模型目录。HTTP 层在 macOS 使用系统 libcurl，在 Linux 和 Windows 使用 Zig 标准库客户端；Linux 产物采用 musl 静态链接，仓库的 `build.zig.zon` 没有声明第三方 Zig 包依赖。

推荐安装脚本从 GitHub Release 下载对应平台二进制到 `~/.local/bin/io`，源码构建需要 Zig 0.16.0 及以上版本并执行 `zig build -Doptimize=ReleaseFast`。它适合需要轻量终端代理、希望在多个模型服务之间切换或需要把工具代理放入精简环境的开发者。项目采用 MIT 许可证，当前版本为 0.1.0；采集搜索快照显示累计 11 Stars，创建于 2026-08-26T15:25:57Z，代码浅克隆的最新提交时间为 2026-08-27T16:44:10+03:00。现实限制包括项目非常新、缺少长期维护记录和稳定性数据；除 Ollama 外的大多数 Provider 需要外部 API key，Web 能力依赖网络，工具集包含 Shell 和文件写入，使用者仍需在受控目录中运行并自行承担模型兼容性与命令执行风险。

## 来源

- [https://github.com/singula-ai/alego](https://github.com/singula-ai/alego)
- [https://github.com/zidniryi/unbagrnd](https://github.com/zidniryi/unbagrnd)
- [https://github.com/rexadbapp/io](https://github.com/rexadbapp/io)
