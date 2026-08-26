# GitHub AI 开源项目研究记录（2026-08-27）

## 采集范围与证据边界

- 任务开始：2026-08-27 06:00:00 CST（2026-08-26 22:00:00 UTC）
- 24 小时窗口：2026-08-26 22:00:00 UTC 至 2026-08-27 22:00:00 UTC
- GitHub Repository Search（推送窗口）：<https://api.github.com/search/repositories?q=pushed:%3E%3D2026-08-26+stars:%3E100&sort=stars&order=desc&per_page=30>；HTTP 200；返回 30 条
- GitHub Repository Search（主题 AI + 推送窗口）：<https://api.github.com/search/repositories?q=topic:ai+pushed:%3E%3D2026-08-26&sort=stars&order=desc&per_page=30>；HTTP 200；返回 7094 条
- GitHub Repository Search（创建窗口）：<https://api.github.com/search/repositories?q=created:%3E%3D2026-08-26+topic:ai&sort=stars&order=desc&per_page=30>；HTTP 200；返回 197 条
- GitHub API 速率限制：limit=60，remaining=50（公开 API）
- 访问状态：GitHub REST API 未提供本轮认证额度信息；本记录保留公开 API 返回结果和上述证据边界。

## 今日热榜候选

| 候选 | 直接信号 | AI/开源核验 | 处理 |
|---|---|---|---|
| screenpipe/screenpipe | pushed_at=2026-08-26T22:00:00Z；stars=21241；topics含agents, ai, ai-memory, computer-vision；README定位屏幕录制+Agent上下文；LICENSE文件存在但API返回NOASSERTION | README清晰描述本地屏幕录制能力，YC S26支持；MIT兼容的source-available许可证；近期发布app-v2.6.91（2026-08-26） | 入选 |
| elizaOS/eliza | pushed_at=2026-08-26T21:59:45Z；stars=19174；topics含agent, agentic, ai, autonomous；MIT许可证；README描述多平台Agent OS | README明确定位为开源Agent操作系统，monorepo结构清晰，有完整开发文档；最近release pr-evidence-11（2026-08-23） | 入选 |
| langchain-ai/deepagents | pushed_at=2026-08-26T21:54:51Z；stars=28556；topics含ai, deepagents, langchain, langgraph；MIT许可证；README定位batteries-included agent harness | LangChain官方项目；完整文档入口；近期发布deepagents-code==0.1.63（2026-08-26）；适合编码Agent场景 | 入选 |
| openclaw/openclaw | pushed_at=2026-08-26T22:01:50Z；stars=387713；topics含ai, assistant；license NOASSERTION | 已有多篇报道（2026-08-25等），本次排除避免重复 | 排除 |
| NousResearch/hermes-agent | pushed_at=2026-08-26T21:50:16Z；stars=236870；MIT | 本项目自身，已有多篇报道，本次排除 | 排除 |
| Significant-Gravitas/AutoGPT | pushed_at=2026-08-26T21:44:51Z；stars=186899；license NOASSERTION | 已有相关报道，本次排除 | 排除 |
| firecrawl/firecrawl | pushed_at=2026-08-26T21:52:27Z；stars=172780；AGPL-3.0 | AI爬虫工具，与今日主题区分度不够，候补 | 候补 |

## 热度上升候选

| 候选 | 近期活跃度证据 | AI/开源核验 | 处理 |
|---|---|---|---|
| decocms/studio | pushed_at=2026-08-26T21:59:38Z；连续发布v4.278.1/v4.278.2/v4.278.3（2026-08-26）；topics含mcp, agents, ai | MIT许可证；TypeScript-first私有AI workspace；README描述MCP连接能力 | 入选 |
| agent-sh/agnix | pushed_at=2026-08-26T21:55:43Z；stars=397；v0.50.0 release（2026-08-25）；topics含linter, lsp, ai | Apache-2.0；定位AI编码助手的linter和LSP；README清晰 | 入选 |
| 04mg/caw | pushed_at=2026-08-26T21:54:32Z；stars=101；v0.3.4 release（2026-08-25）；MIT | Web界面AI Agent工具；topics含agent, ai | 入选 |
| Iron-Mark/qwen-ui-lab | pushed_at=2026-08-25T22:01:32Z；stars=1；MIT | 截图到代码工作流；已在上期报道（2026-08-26），本次排除 | 排除 |
| kortix-ai/suna | pushed_at=2026-08-25T22:00:44Z；stars=20140；v0.13.5（2026-08-24） | 已在上期报道（2026-08-26），本次排除 | 排除 |

## 最终分配与去重

- `GITHUB今日热榜`：screenpipe/screenpipe、elizaOS/eliza、langchain-ai/deepagents
- `GITHUB热度上升`：decocms/studio、agent-sh/agnix、04mg/caw
- 两篇文章不复用仓库、组织、项目家族、核心事件或明显改写内容
- 使用 GitHub 仓库全名、别名、组织和核心功能扫描当天与近期文章；在 `src/content/posts` 中未发现上述六个项目的既有报道
- 排除无代码仓库、许可证无法确认且 AI 边界不清的候选

## 官方事实资料

### screenpipe/screenpipe

- 仓库：<https://github.com/screenpipe/screenpipe>
- README：YC S26支持；定位为"Open Computer History"——连续本地录制屏幕和音频，为Agent（Claude, Codex, Openclaw, Hermes等）提供上下文
- 结构/入口：README提供下载链接、Discord、Twitter、YouTube入口；核心能力：记录、搜索、Agent上下文
- 许可证：README标注source-available（LICENSE.md存在）；GitHub API返回NOASSERTION
- 版本：app-v2.6.91（2026-08-26最新）
- 限制：本地存储依赖磁盘空间；视频编码质量与搜索精度需实测；本轮未做本地部署测试

### elizaOS/eliza

- 仓库：<https://github.com/elizaOS/eliza>
- README：开源TypeScript框架和产品栈，面向自主AI Agent；包含核心运行时、Eliza应用、CLI、云服务、原生桥接和插件
- 结构/入口：README提供web app、downloads、docs、GitHub release入口；支持npm/bun安装
- 许可证：MIT
- 版本：pr-evidence系列（2026-08-23）
- 限制：monorepo结构复杂；需要Node/Bun环境；插件生态需单独评估；本轮未做本地运行测试

### langchain-ai/deepagents

- 仓库：<https://github.com/langchain-ai/deepagents>
- README：LangChain官方项目；定位为"batteries-included agent harness"；基于LangGraph（流式传输、持久化、检查点）
- 结构/入口：README提供Python quickstart（uv add deepagents）；支持子Agent、文件系统、持久记忆、人在回路等能力
- 许可证：MIT
- 版本：deepagents-code==0.1.63（2026-08-26）、deepagents==0.7.9（2026-08-25）
- 限制：需要LangChain生态依赖；模型调用依赖外部API；性能需结合具体模型评估；本轮未做benchmark测试

### decocms/studio

- 仓库：<https://github.com/decocms/studio>
- README：TypeScript-first开源私有AI workspace；连接MCP、工作流和组织内部工具
- 结构/入口：README提供文档、npm、部署入口；支持多种部署环境
- 许可证：MIT（LICENSE.md明确）
- 版本：v4.278.3/v4.278.2/v4.278.1（2026-08-26连续发布）
- 限制：MCP服务、模型供应商和部署平台决定实际能力；网络访问权限需单独审查；本轮未做安全审计

### agent-sh/agnix

- 仓库：<https://github.com/agent-sh/agnix>
- README：AI编码助手的linter和LSP；验证代码质量、风格和安全
- 结构/入口：README提供安装和配置入口
- 许可证：Apache-2.0
- 版本：v0.50.0（2026-08-25）
- 限制：依赖AI编码助手生态；规则集需根据项目调整；本轮未做本地规则测试

### 04mg/caw

- 仓库：<https://github.com/04mg/caw>
- README：Web界面AI Agent工具
- 结构/入口：README提供线上预览和本地开发入口
- 许可证：MIT
- 版本：v0.3.4（2026-08-25）
- 限制：项目规模较小；功能边界需进一步文档确认；本轮未做功能测试

## 研究结论

- 今日热榜采用 GitHub Trending 页面直接的 stars today 信号，并将总 Stars、许可证、README 和代码结构作为资格核验
- 热度上升榜只使用近期 push、更新时间、release 和项目资料作为明确的活跃度证据
- 本记录未调用微信 API；后续交接只在文章、封面、构建、R2 和博客公网验证全部通过后写入 READY
- 本任务不调用微信 draft/add/update，不修改微信草稿箱；仅写入交接清单
