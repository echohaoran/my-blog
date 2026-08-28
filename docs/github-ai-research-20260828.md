# GitHub AI 开源项目研究记录（2026-08-28 重做）

## 采集范围与证据边界

- 任务开始：2026-08-28 15:45:00 CST
- 24 小时窗口：2026-08-27 22:00:00 UTC 至 2026-08-28 22:00:00 UTC
- GitHub Repository Search（AI+LLM，推送窗口）：`https://api.github.com/search/repositories?q=topic:ai+topic:llm+pushed:%3E%3D2026-08-27&sort=stars&order=desc&per_page=30`；HTTP 200；返回 1630 条
- GitHub Repository Search（AI+Agent，推送窗口）：`https://api.github.com/search/repositories?q=topic:ai+topic:agent+pushed:%3E%3D2026-08-27&sort=stars&order=desc&per_page=30`；HTTP 200；返回 507 条
- GitHub Repository Search（AI+RAG，推送窗口）：`https://api.github.com/search/repositories?q=topic:ai+topic:rag+pushed:%3E%3D2026-08-27&sort=stars&order=desc&per_page=20`；HTTP 200；返回 374 条
- GitHub Repository Search（新建仓库，创建窗口）：`https://api.github.com/search/repositories?q=topic:ai+created:%3E%3D2026-06-01&sort=stars&order=desc&per_page=30`；HTTP 200；返回 34582 条
- GitHub API 速率限制：公开 API，limit=60，remaining=49

## 去重说明

- 2026-08-28 已有文章包含（旧轮次）：unslothai/unsloth、infiniflow/ragflow、Fission-AI/OpenSpec、koala73/worldmonitor、shanraisshan/claude-code-best-practice、Lucas-Xi/IntentRoute-AI
- 本次任务完全排除上述 6 个仓库，选取全新组合

## 今日热榜候选

| 候选 | stars | 推送时间 | 许可证 | AI/开源核验 | 处理 |
|---|---|---|---|---|---|
| firecrawl/firecrawl | 173,622 | 2026-08-28 | AGPL-3.0 | 网页搜索/抓取/交互 API；TypeScript；npm/py CLI；README 完整 | 入选 |
| langgenius/dify | 153,773 | 2026-08-28 | NOASSERTION（Apache-2.0-like） | LLM 应用开发平台；Workflow/RAG/Agent；Docker 部署；README 完整 | 入选 |
| mem0ai/mem0 | 64,270 | 2026-08-28 | Apache-2.0 | AI 记忆层；用户偏好持久化；SDK pip/npm；README 完整 | 入选 |

## 热度上升候选

| 候选 | stars | 创建时间 | 推送时间 | 许可证 | 活跃度证据 | 处理 |
|---|---|---|---|---|---|---|
| guillaumemeyer/watermarks-remover | 19,030 | 2026-08-11 | 2026-08-28 | MIT | 新建仓库仅 17 天；多版本迭代；CI/测试完整；README 极详细 | 入选 |
| yc-software/qm | 14,308 | 2026-07-29 | 2026-08-28 | MIT | 新建仓库 30 天；Slack+Web 多人协作；Postgres 持久化；README 完整 | 入选 |
| omnigent-ai/omnigent | 9,440 | 2026-06-11 | 2026-08-28 | Apache-2.0 | 新建仓库约 3 个月；多 harness 聚合；Modal/Daytona 沙盒；README 完整 | 入选 |

## 最终分配

- `GITHUB今日热榜`：firecrawl/firecrawl、langgenius/dify、mem0ai/mem0
- `GITHUB热度上升`：guillaumemeyer/watermarks-remover、yc-software/qm、omnigent-ai/omnigent
- 两篇文章不复用任何仓库，与旧轮次完全独立

## 官方事实资料

### firecrawl/firecrawl
- 仓库：<https://github.com/firecrawl/firecrawl>
- README：网页搜索/抓取/交互 API；支持 JS 重渲染页面；P95 延迟 3.4s；覆盖 96% 网页
- 许可证：AGPL-3.0
- 安装：pip install firecrawl-py；npm install firecrawl；CLI firecrawl search/scrape
- 依赖：Node.js / Python；API key（免费版有配额）
- 维护：2024-04-15 创建，2026-08-28 最近推送；173K stars
- 限制：AGPL 许可证限制商业 SaaS 用途；高级功能需付费订阅

### langgenius/dify
- 仓库：<https://github.com/langgenius/dify>
- README：LLM 应用开发平台；Visual workflow/RAG pipeline/Agent 能力；50+ 内置工具
- 许可证：Dify 社区版（非传统开源许可证，README 中未声明）
- 安装：Docker Compose；cloud.dify.ai 云服务
- 依赖：Docker >= 24.0.0；CPU >= 2核；RAM >= 4GB
- 维护：2023-04-12 创建，2026-08-28 最近推送；153K stars
- 限制：部分模型需付费 API；企业功能需订阅；ARM 支持有限

### mem0ai/mem0
- 仓库：<https://github.com/mem0ai/mem0>
- README：AI Agent 通用记忆层；用户/会话/代理三层记忆；BM25+语义+实体多信号检索
- 许可证：Apache-2.0
- 安装：pip install mem0ai；npm install mem0ai
- 依赖：Python 3.10+；OpenAI/兼容 LLM；可选 Spacy NLP
- 维护：2023-06-20 创建，2026-08-28 最近推送；64K stars；Y Combinator S24
- 限制：需 LLM API 调用；免费层有限制；开源 SDK 功能少于托管平台

### guillaumemeyer/watermarks-remover
- 仓库：<https://github.com/guillaumemeyer/watermarks-remover>
- README：多厂商 AI 水印检测与去除工具；Layer A（不可见 Unicode）+ Layer B（统计水印改写）+ 文件元数据清理
- 许可证：MIT
- 安装：pip install python；skill 安装脚本；Docker compose
- 依赖：Python 3.10+；可选 exiftool/c2patool/torch
- 维护：2026-08-11 创建，2026-08-28 最近推送；19K stars
- 限制：预览版；部分 harness 需额外安装；文本改写质量因模型而异

### yc-software/qm
- 仓库：<https://github.com/yc-software/qm>
- README：多人协作 Agent 平台；Slack+Web 界面；Postgres 持久化；支持 Claude Code/Codex/Pi/OpenCode
- 许可证：MIT
- 安装：npm init qm-deployment；docker compose
- 依赖：Node.js；Postgres；Docker
- 维护：2026-07-29 创建，2026-08-28 最近推送；14K stars
- 限制：新项目；文档有限；Slack 集成需配置

### omnigent-ai/omnigent
- 仓库：<https://github.com/omnigent-ai/omnigent>
- README：多 harness 聚合框架；Claude Code/Codex/Cursor/Hermes/Pi 统一调度；云端沙盒（Modal/Daytona/E2B）
- 许可证：Apache-2.0
- 安装：curl 一键安装脚本；uv tool install omnigent
- 依赖：Python 3.12+；Node.js 22+；tmux；可选 bubblewrap
- 维护：2026-06-11 创建，2026-08-28 最近推送；9.4K stars；alpha 状态
- 限制：alpha 阶段；部分沙盒需额外配置；文档仍在完善
