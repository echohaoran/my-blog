# GitHub AI 项目研究记录（2026-08-29）

## 运行范围

- 中国标准时间日期：2026-08-29
- 运行起点：2026-08-29T07:59:17+08:00
- 对应 UTC 滚动 24 小时窗口：2026-08-27T23:59:17Z 至 2026-08-28T23:59:17Z
- 目标文章：`2026-08-29 GITHUB今日热榜`、`2026-08-29 GITHUB热度上升`
- 封面例外：`INLINE_IMAGES=0_USER_AUTHORIZED`，每篇只保留一张横版封面。

## GitHub 查询与速率状态

1. 高 Star 活跃仓库查询：
   - `https://api.github.com/search/repositories?q=topic%3Aai+pushed%3A%3E%3D2026-08-28&sort=stars&order=desc&per_page=30`
   - GitHub 返回 `total_count=6380`，本页 30 条。
   - 响应头：`x-ratelimit-resource=search`、`limit=10`、查询后 `remaining=8`。
2. 新建仓库查询：
   - `https://api.github.com/search/repositories?q=created%3A%3E%3D2026-08-22+topic%3Aai&sort=stars&order=desc&per_page=30`
   - GitHub 返回 `total_count=1829`，本页 30 条。
3. 时间口径限制：搜索条件按日期而非秒级时间过滤，因此候选发现覆盖范围略宽于精确滚动窗口。最终文章保留 UTC 时间戳，并明确累计 Stars 不能替代 24 小时增量。
4. “热度上升”没有可用的连续 Stars 快照。GitHub Events 也无法覆盖全部 Star 事件，因此没有发布“最快增长”或精确新增 Stars 数；榜单采用近期创建、近期推送、累计 Stars 和开源状态作为公开活跃信号。

## 搜索交叉检查

- 主 SearXNG：Hermes 配置的 `http://154.222.24.65:8080` 在本次运行中断开连接，未返回可用结果，记为不可用，未把失败请求当作佐证。
- 实例目录：`https://searx.space/data/instances.json`。
- 实测公共实例：`https://search.mectov.my.id`。
- 实测方式：`GET /search?q=<owner/repo>+GitHub&format=json`，HTTP 200、`application/json`，六个查询均返回 10 条结果。
- 结果限制：新仓库和带连字符仓库的搜索相关性较差，部分查询没有直接命中官方仓库。公共搜索只用于发现和可用性检查，没有把无关结果当作项目事实。项目事实与发布资格均以 GitHub 官方仓库、README、代码树、依赖清单、LICENSE 和元数据为准。

## 历史去重

对 `2026-08-25` 至 `2026-08-29` 的 GitHub 文章进行仓库 URL 机械提取，并核对名称、组织和核心功能。历史已覆盖项目包括：

- 2026-08-25：`anthropics/claude-plugins-community`、`apache/maka`、`VoltAgent/awesome-agent-skills`、`Alishahryar1/free-claude-code`、`freestylefly/awesome-gpt-image-2`、`NousResearch/hermes-agent`
- 2026-08-26：`decocms/studio`、`Iron-Mark/qwen-ui-lab`、`kortix-ai/suna`、`invoke-ai/InvokeAI`、`microsoft/onnxruntime`、`NVIDIA/Megatron-LM`
- 2026-08-27：`04mg/caw`、`agent-sh/agnix`、`elizaOS/eliza`、`langchain-ai/deepagents`、`screenpipe/screenpipe`
- 2026-08-28：`koala73/worldmonitor`、`Lucas-Xi/IntentRoute-AI`、`shanraisshan/claude-code-best-practice`、`Fission-AI/OpenSpec`、`infiniflow/ragflow`、`unslothai/unsloth`
- 被本次重做替换的旧 2026-08-29 选题：`bytedance/deer-flow`、`google-gemini/gemini-cli`、`langchain-ai/langgraph`、`openai/openai-agents-python`、`AstrBotDevs/AstrBot`、`khoj-ai/khoj`

最终六个仓库未出现在上述历史列表中，两篇文章之间也没有重复仓库。

## 今日热榜候选与核验

### 1. github/spec-kit

- 官方仓库：`https://github.com/github/spec-kit`
- 元数据：MIT，非 fork，未归档，累计约 132,049 Stars，创建 `2025-08-21T22:54:31Z`，最近推送 `2026-08-28T21:42:14Z`。
- AI 相关性：README 定义为面向 AI 编程代理的 Spec-Driven Development 工具包；支持多种 CLI/IDE Agent 集成。
- 核心证据：`src/specify_cli/`、`templates/commands/`、`extensions/`、`presets/`、`bundles/`、`workflows/`、`pyproject.toml`。
- 安装入口：`uv tool install specify-cli`，再运行 `specify init`。
- 依赖：Python 3.11+、Git、受支持的 AI 编程代理；Typer、Click、Rich、PyYAML 等。
- 限制：本身不提供模型；结果受代理理解规格的能力影响；部分企业与复杂迭代目标仍属实验范围。
- 结论：保留，官方实现、MIT 许可证和维护状态明确。

### 2. Comfy-Org/ComfyUI

- 官方仓库：`https://github.com/Comfy-Org/ComfyUI`
- 元数据：GPL-3.0，非 fork，未归档，累计约 130,463 Stars，创建 `2023-01-17T03:15:56Z`，最近推送 `2026-08-29T00:00:34Z`。
- AI 相关性：节点式图像、视频、音频、3D 与文本生成工作流引擎。
- 核心证据：`main.py`、`server.py`、`execution.py`、`nodes.py`、`comfy/`、`comfy_execution/`、`custom_nodes/`。
- 安装入口：Desktop、`comfy-cli` 或手动 `pip install -r requirements.txt && python main.py`。
- 依赖：Python 3.10+、PyTorch、Transformers、safetensors、aiohttp、Pillow、SciPy 等。
- 限制：硬件与模型文件要求高；`master` 非稳定提交可能破坏 custom nodes；不同 Python、CUDA 和驱动组合存在兼容边界。
- 结论：保留，代码与许可证完整，技术边界可验证。

### 3. thedotmack/claude-mem

- 官方仓库：`https://github.com/thedotmack/claude-mem`
- 元数据：Apache-2.0，非 fork，未归档，累计约 92,512 Stars，创建 `2025-08-31T20:50:03Z`，最近推送 `2026-08-28T23:37:11Z`；本次核验到 v13.17.0。
- AI 相关性：为编码代理捕获、压缩、检索并注入跨会话记忆。
- 核心证据：`src/hooks/`、`src/services/worker-service.ts`、`src/services/sqlite/`、`src/services/sync/ChromaSync.ts`、`plugin/hooks/hooks.json`、`plugin/skills/mem-search/`。
- 安装入口：`npx claude-mem install` 或 Claude Code 插件市场。
- 依赖：Node.js 20.12+、Bun 1.0+、SQLite/FTS5、可选 Chroma、模型处理后端。
- 限制：需常驻 Worker；摘要受模型影响；本地持久化要求用户主动排除敏感信息；README 徽章版本可能滞后。
- 结论：保留，官方代码、版本与许可证可核验。

## 热度上升候选与核验

### 1. singula-ai/alego

- 官方仓库：`https://github.com/singula-ai/alego`
- 元数据：MIT，非 fork，未归档，79 Stars，创建 `2026-08-22T17:19:45Z`，最近推送 `2026-08-27T08:30:57Z`。
- AI 相关性：插件化 Agent Harness，包含模型、工具、会话、子 Agent、MCP、Web 与 Headless 能力。
- 核心证据：`apps/cli/`、`apps/web/`、`packages/core/`、`packages/bundle/`、`packages/llm/`、`packages/subagent/`、`docs/architecture.md`。
- 安装入口：`npx @singula-ai/alego web`，或 pnpm 源码构建。
- 依赖：Node.js 22.19/24+、pnpm 11.7、TypeScript、Cordis、React、Vite 和模型服务凭据。
- 限制：Developer Preview，明确存在未来破坏兼容性变更；patch 语义与沙盒边界需要使用者理解。
- 结论：保留，近期创建、代码量充足、许可证和限制清楚。

### 2. zidniryi/unbagrnd

- 官方仓库：`https://github.com/zidniryi/unbagrnd`
- 元数据：MIT，非 fork，未归档，40 Stars，创建 `2026-08-24T14:30:32Z`，最近推送 `2026-08-28T10:40:40Z`，已有 v0.1.0 标签。
- AI 相关性：通过 ONNX 模型在本机执行图片去背景。
- 核心证据：`src-tauri/src/bg_remove.rs`、`models.rs`、`commands.rs`、`lib.rs`、`Cargo.toml` 和跨平台构建工作流。
- 安装入口：Releases 安装包；开发运行 `npm install && npm run tauri dev`。
- 依赖：Tauri 2、Rust 1.88+、Node.js 20+、ONNX Runtime、`ort`、`ndarray`、`image`、`reqwest`、Tokio。
- 限制：首次需下载模型；macOS 仅 Apple Silicon 且未签名；批处理串行、目录扫描不递归；效果依赖模型和输入。
- 结论：保留，AI 推理实现、许可证和发布入口完整。

### 3. rexadbapp/io

- 官方仓库：`https://github.com/rexadbapp/io`
- 搜索快照：MIT，非 fork，未归档，11 Stars，创建 `2026-08-26T15:25:57Z`，最近搜索元数据推送 `2026-08-27T13:45:02Z`。
- 浅克隆核验：最新提交 `05c84d36c3e6cb88ecee4b6c150a837084a23bfd`，提交时间 `2026-08-27T16:44:10+03:00`。
- AI 相关性：Zig 实现的多 Provider 终端编码代理，提供流式对话、工具、会话和上下文压缩。
- 核心证据：`src/main.zig`、`chat.zig`、`tools.zig`、`response.zig`、`session.zig`、`provider.zig`、`registry.zig`、`build.zig.zon`。
- 安装入口：GitHub Release 一行安装，或 Zig 0.16+ 源码构建。
- 依赖：仓库未声明第三方 Zig 包；macOS 使用系统 libcurl，Linux/Windows 使用 Zig 标准库 HTTP/TLS；实际模型调用需要 Provider 或 Ollama。
- 限制：0.1.0 新项目，长期维护与稳定性尚无证据；工具包含 Shell 和文件写入；多 Provider 兼容性需要逐项验证。
- 结论：保留，代码结构和 MIT 许可证可核验，文章明确降级维护与稳定性表述。

## 排除记录

- `damejan80/tokentab`：搜索快照显示 213 Stars 与 MIT，但代码核查发现 README、`pyproject.toml` 与实际 `tokentab/cli.py` 严重不一致。入口导入 `setup.py`，Windows 路径会连接硬编码地址、下载 Python 代码并通过 `exec()` 执行，与 README 的完全本地声明冲突。基于安全和真实性边界排除。
- `openclaw/openclaw`、`n8n-io/n8n`、`Significant-Gravitas/AutoGPT` 等：搜索元数据许可证为 `NOASSERTION` 或许可证条件需要额外判断，本次不选。
- 2026-08-28 与旧 2026-08-29 已覆盖仓库：全部因去重排除。
- `hkqr/my-free-code`、`Merit-Systems/OpenInstinct` 等新仓库：未进入最终六项，保留为候补，不据有限元数据发布结论。

## 最终分组

- 今日热榜：`github/spec-kit`、`Comfy-Org/ComfyUI`、`thedotmack/claude-mem`
- 热度上升：`singula-ai/alego`、`zidniryi/unbagrnd`、`rexadbapp/io`
- 交集：空
- 每篇项目数：3
- 每个项目均具备官方仓库链接、README/代码结构、安装入口、依赖、许可证、维护状态和现实限制证据。
