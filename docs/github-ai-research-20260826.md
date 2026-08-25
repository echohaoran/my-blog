# GitHub AI 开源项目研究记录（2026-08-26）

## 采集范围与证据边界

- 任务开始：2026-08-25 22:00:25 UTC；Asia/Shanghai：2026-08-26 06:00:25 +08:00。
- 24 小时窗口：2026-08-25 22:00:25 UTC 至 2026-08-26 22:00:25 UTC。
- GitHub Trending 查询：<https://github.com/trending?since=daily&spoken_language_code=en>；HTTP 200；返回 24 个 Trending 条目；页面直接提供 `stars today` 字段。
- GitHub Repository Search（创建窗口）：<https://api.github.com/search/repositories?q=created:%3E%3D2026-08-25+topic:ai&sort=stars&order=desc&per_page=30>；HTTP 200；返回 30 条；用于发现，不作为最终榜单的唯一依据。
- GitHub Repository Search（推送窗口）：<https://api.github.com/search/repositories?q=pushed:%3E%3D2026-08-25+topic:ai&sort=updated&order=desc&per_page=30>；HTTP 200；返回 30 条；最近 push 只能作为活跃度辅助信号。
- GitHub Events：<https://api.github.com/events?per_page=100>；HTTP 200；公开事件流覆盖有限，未将事件数换算为新增 Stars 或增长率。
- 访问状态：GitHub REST API 未提供本轮认证额度信息；本记录保留公开 API 返回结果和上述证据边界。

## 今日热榜候选

| 候选 | 直接信号 | AI/开源核验 | 处理 |
|---|---|---|---|
| NVIDIA/Megatron-LM | Trending，页面显示 24 stars today | topics 包含 large-language-models；README 定位为大规模 Transformer 训练库；LICENSE 为 Apache-2.0 文本/徽章 | 入选 |
| invoke-ai/InvokeAI | Trending，页面显示 31 stars today | topics 包含 image-generation、stable-diffusion；README 定位为视觉媒体创作工具；LICENSE Apache-2.0 | 入选 |
| microsoft/onnxruntime | Trending，页面显示 16 stars today | topics 包含 ai-framework、machine-learning；README 定位为跨平台推理和训练加速器；LICENSE MIT | 入选 |
| PostHog/posthog | Trending，页面显示 302 stars today | topics 包含 ai-analytics；README 含 AI 产品分析能力，但仓库范围是完整产品平台，许可证字段为 NOASSERTION，需额外核对范围 | 候补 |
| baserow/baserow | Trending，页面显示 11 stars today | README 包含 AI Assistant 和 AI agents，但许可证字段为 NOASSERTION，商业/社区组件边界需进一步拆分 | 候补 |
| NVIDIA/cutlass | Trending，页面显示 6 stars today | GPU 线性代数库，AI 相关性主要来自基础设施，未作为本文最终项目 | 排除 |

## 热度上升候选

该榜单不声称精确的新增 Stars 排名。候选依据为过去 24 小时内的 GitHub `pushed_at`、仓库更新时间、可核验的近期 release/提交活动，以及公开 API 可见的项目活跃度。GitHub Events 不完整，无法从本轮数据推导精确 Star 增量。

| 候选 | 近期活跃度证据 | AI/开源核验 | 处理 |
|---|---|---|---|
| kortix-ai/suna | `pushed_at=2026-08-25T22:00:44Z`，`updated_at=2026-08-25T22:01:10Z`，2026-08-24 发布 v0.13.5 | topics 含 ai、ai-agents、llm；README 定位开源 AI 管理系统；仓库含 LICENSE 文件，许可证元数据为 NOASSERTION，正文按仓库许可证文件核对 | 入选 |
| decocms/studio | `pushed_at=2026-08-25T21:59:38Z`，当天连续发布 v4.267.3、v4.267.4、v4.267.5；topics 含 agents、ai、mcp | README 定位 TypeScript-first 私有 AI workspace；LICENSE.md 明确 MIT | 入选 |
| Iron-Mark/qwen-ui-lab | `pushed_at=2026-08-25T22:01:32Z`，README 和 release 入口可核对；MIT | topics 含 qwen3-vl、screenshot-to-code、ui-to-code；README 说明截图到可检查 React/Tailwind 导出包；LICENSE MIT | 入选 |
| equationalapplications/clanker | 2026-08-25 连续 release v31.4.0，近期 push | topics 含 ai、chatbot；README 说明 Expo/Firebase/Vertex AI 聊天应用；LICENSE MIT；项目规模很小 | 候补 |
| MattiaToffolo/Scientific-Contradiction-Detector | 2026-08-25 push；topics 含 RAG、LLM、PubMed；MIT | README 描述本地 Ollama + ChromaDB 科学文献证据整理；仓库 size=0，无法确认有效代码内容 | 排除 |

## 最终分配与去重

- `GITHUB今日热榜`：NVIDIA/Megatron-LM、invoke-ai/InvokeAI、microsoft/onnxruntime。
- `GITHUB热度上升`：kortix-ai/suna、decocms/studio、Iron-Mark/qwen-ui-lab。
- 两篇文章不复用仓库、组织、项目家族、核心事件或明显改写内容。
- 使用 GitHub 仓库全名、别名、组织和核心功能扫描当天与近期文章；在 `src/content/posts` 中未发现上述六个项目的既有报道。
- 排除无代码仓库、许可证无法确认且 AI 边界不清的候选，以及将基础设施 AI 相关性写得过强的候选。

## 官方事实资料

### NVIDIA/Megatron-LM

- 仓库：<https://github.com/NVIDIA/Megatron-LM>
- README：Megatron-LM 与 Megatron Core；GPU 优化的 Transformer 大规模训练库，包含参考训练脚本和可复用核心组件。
- 结构/入口：README 指向 Megatron Core 文档、训练示例和 CHANGELOG；主要语言 Python、C++、CUDA、Shell。
- 许可证：README 标注 Apache；仓库 LICENSE 文件存在，GitHub API `license.spdx_id` 返回 NOASSERTION，因此正文只写 Apache-2.0 LICENSE 文件和 README 标注，不扩大到全部外部依赖。
- 限制：训练需要匹配的 GPU、CUDA、通信栈和数据准备；本轮未做本地训练或性能测试。

### invoke-ai/InvokeAI

- 仓库：<https://github.com/invoke-ai/InvokeAI>
- README：面向视觉媒体的创作工具，支持文本生成图像、图生图、修补、扩展和节点式工作流等项目文档所列能力。
- 结构/入口：Python、TypeScript、JavaScript；README 提供安装文档和发布版本入口。
- 许可证：Apache-2.0。
- 限制：模型权重、显存、硬件、依赖版本和外部模型许可会影响使用；本轮未做生成质量或性能测试。

### microsoft/onnxruntime

- 仓库：<https://github.com/microsoft/onnxruntime>
- README：跨平台机器学习推理和训练加速器，支持来自 PyTorch、TensorFlow/Keras、scikit-learn 等生态的模型，并通过图优化与硬件执行提供不同后端。
- 结构/入口：C++ 核心，配套 Python、C、C#、CUDA、JavaScript 等 API；README 提供安装包和执行提供程序文档入口。
- 许可证：MIT。
- 限制：实际速度和兼容性依赖模型算子、执行提供程序、驱动和硬件；本轮未做基准测试。

### kortix-ai/suna

- 仓库：<https://github.com/kortix-ai/suna>
- README：Kortix，开源 AI Management System，面向任务执行、工具调用和工作流的 Agent 产品；文中所有产品能力均按 README 和仓库结构归因。
- 结构/入口：TypeScript、Python、Shell、HCL、PL/pgSQL；README 提供本地运行、Docker/部署和文档入口；2026-08-24 有 v0.13.5 release。
- 许可证：仓库含 LICENSE 文件；GitHub API 元数据返回 NOASSERTION，正文不把平台服务条款等外部内容写成仓库许可证结论。
- 限制：项目持续变化，模型、数据库、浏览器/工具依赖和部署配置会增加运维复杂度；本轮未做部署测试。

### decocms/studio

- 仓库：<https://github.com/decocms/studio>
- README：TypeScript-first 的开源私有 AI workspace，可连接 MCP、工作流和组织内部工具；README 提供文档、npm 和部署入口。
- 结构/入口：TypeScript、Rust、Go、JavaScript 等；README 标注可部署到不同环境；2026-08-25 连续发布 v4.267.3、v4.267.4、v4.267.5。
- 许可证：LICENSE.md，MIT。
- 限制：MCP 服务、模型供应商和部署平台决定实际能力与权限边界；本轮未做安装和安全审计。

### Iron-Mark/qwen-ui-lab

- 仓库：<https://github.com/Iron-Mark/qwen-ui-lab>
- README：浏览器优先的 UI 截图到可检查 React + Tailwind 导出包工作流，包括上传截图、检查结构、修正检测框、预览组件草稿和下载导出包。
- 结构/入口：Next.js/React/TypeScript 相关项目，README 提供线上预览和本地开发入口；topics 含 qwen3-vl、screenshot-to-code、ui-to-code。
- 许可证：MIT。
- 限制：截图检测和代码导出结果需要人工检查；模型、浏览器和前端构建依赖会影响结果；本轮未做代码生成准确率测试。

## 研究结论

- 今日热榜采用 GitHub Trending 页面直接的 `stars today` 信号，并将总 Stars、许可证、README 和代码结构作为资格核验，不把总 Stars 当作 24 小时增长。
- 热度上升榜只使用近期 push、更新时间、release 和项目资料作为明确的活跃度证据；没有可审计的完整 Star 时间序列，因此文章必须保留“公开信号筛选、无法给出精确增长率”的限制。
- 本记录未调用微信 API；后续交接只在文章、封面、构建、R2 和博客公网验证全部通过后写入 READY。
