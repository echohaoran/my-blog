# GitHub AI 开源项目研究记录（2026-08-28）

## 采集范围与证据边界

- 任务开始：2026-08-28 06:00:00 CST（2026-08-27 22:00:00 UTC）
- 24 小时窗口：2026-08-27 22:00:00 UTC 至 2026-08-28 22:00:00 UTC
- GitHub Repository Search（主题 AI + 推送窗口）：<https://api.github.com/search/repositories?q=topic:ai+pushed:%3E%3D2026-08-27&sort=stars&order=desc&per_page=30>；HTTP 200；返回 7034 条
- GitHub Repository Search（创建窗口，5天）：<https://api.github.com/search/repositories?q=created:%3E%3D2026-08-23+topic:ai&sort=stars&order=desc&per_page=20>；HTTP 200；返回 1306 条
- GitHub API 速率限制：公开 API，limit=60，remaining=50

## 今日热榜候选

| 候选 | stars | 推送时间 | 许可证 | AI/开源核验 | 处理 |
|---|---|---|---|---|---|
| openclaw/openclaw | 387836 | 2026-08-27 | NOASSERTION | 已有2026-08-25报道 | 排除 |
| NousResearch/hermes-agent | 237306 | 2026-08-27 | MIT | 本项目自身，已有报道 | 排除 |
| n8n-io/n8n | 202622 | 2026-08-27 | NOASSERTION | 成熟工作流平台，非新报道角度 | 排除 |
| Significant-Gravitas/AutoGPT | 186935 | 2026-08-27 | NOASSERTION | 已有相关报道 | 排除 |
| firecrawl/firecrawl | 173204 | 2026-08-27 | AGPL-3.0 | 爬虫工具，与既有报道区分度不足 | 排除 |
| langgenius/dify | 153684 | 2026-08-27 | NOASSERTION | 成熟Agent平台，角度较常规 | 排除 |
| santifer/career-ops | 68866 | 2026-08-27 18:15 UTC | MIT | 全新领域：AI求职工具；扫描职位门户、生成A-H评级报告、定制简历、追踪申请；通过Claude Code/Codex等本地运行 | 入选 |
| google-gemini/gemini-cli | 106717 | 2026-08-27 19:50 UTC | Apache-2.0 | Google官方开源终端AI Agent；免费60 req/min额度、1M token上下文；内置搜索/文件/shell/web fetch；MCP扩展；npm/brew安装 | 入选 |
| headroomlabs-ai/headroom | 67817 | 2026-08-27 21:32 UTC | Apache-2.0 | Context压缩层：压缩工具输出/日志/RAG结果，60-95%减少JSON token、15-20%减少coding token；Library/Proxy/MCP三种形态；支持跨Agent共享记忆 | 入选 |
| bytedance/deer-flow | 81016 | 2026-08-27 | MIT | 字节跳动SuperAgent，但2026-08-26已报道同类项目 | 候补 |
| lobehub/lobehub | 82043 | 2026-08-27 | NOASSERTION | 已有多期覆盖 | 排除 |
| Fission-AI/OpenSpec | 66451 | 2026-08-27 | MIT | 规格驱动开发工具，角度较窄 | 候补 |

## 热度上升候选

| 候选 | stars | 创建时间 | 推送时间 | 许可证 | 活跃度证据 | 处理 |
|---|---|---|---|---|---|---|
| damejan80/tokentab | 211 | 2026-08-27 | 2026-08-27 14:20 UTC | MIT | 今天创建；211 stars在2天内；Python CLI读Claude Code/Codex/Gemini会话日志统计成本；纯本地无API key | 入选 |
| Merit-Systems/OpenInstinct | 95 | 2026-08-25 | 2026-08-27 22:02 UTC | MIT | 8月25日创建；95 stars；TypeScript；iMessage个人助手+密码保险箱；自托管Vercel；加密敏感数据；支持Gmail/Calendar/Contacts | 入选 |
| LuxorLabs/jardinero | 15 | 2026-08-25 | 2026-08-27 21:42 UTC | MIT | 8月25日创建；15 stars；TypeScript；always-on AI工程师；自动读Grafana日志、实现Linear工单、推进PR；每任务在Tenki沙盒中运行 | 入选 |
| Autobricks-AI/Arlo-AI-Desktop | 20 | 2026-08-27 | 2026-08-27 | NOASSERTION | license无法确认；规模过小 | 排除 |
| rexadbapp/io | 11 | 2026-08-26 | 2026-08-27 | MIT | 规模过小；Zig语言编写，读者群体有限 | 排除 |

## 最终分配与去重

- `GITHUB今日热榜`：santifer/career-ops、google-gemini/gemini-cli、headroomlabs-ai/headroom
- `GITHUB热度上升`：damejan80/tokentab、Merit-Systems/OpenInstinct、LuxorLabs/jardinero
- 两篇文章不复用仓库、组织、项目家族、核心事件或明显改写内容
- 使用仓库全名、别名和组织扫描2026-08-25至2026-08-27文章，未发现上述六个项目的既有报道
- 排除无明确AI主题、许可证无法确认且规模过小的候选

## 官方事实资料

### santifer/career-ops
- 仓库：<https://github.com/santifer/career-ops>
- README：AI求职工具；扫描职位门户、生成A-H评级报告和全球1-5分评分、定制简历、追踪申请；运行于本地AI编码CLI（Claude Code、Codex、OpenCode、Antigravity）
- topics：ai, ai-agent, anthropic, ats, automation, beginner-friendly, career, careerops, claude, claude-code, cli, golang, good-first-issue, interview-prep, job-application, job-hunting, job-search, open-source, resume
- 许可证：MIT
- 推送时间：2026-08-27T18:15:17Z
- 限制：依赖外部AI模型API；Job门户扫描受各平台反爬政策限制；A-H评级算法需用户自行评估合理性

### google-gemini/gemini-cli
- 仓库：<https://github.com/google-gemini/gemini-cli>
- README：Google官方开源终端AI Agent；免费60 requests/min和1,000 requests/day（个人Google账号）；Gemini 3模型支持1M token上下文；内置Google Search grounding、文件操作、shell命令、web fetching；MCP扩展；npm/npx/brew安装
- topics：ai, ai-agents, cli, gemini, gemini-api, mcp-client, mcp-server
- 许可证：Apache-2.0
- 推送时间：2026-08-27T19:50:09Z
- 限制：免费额度有限制；生产使用需付费API；依赖Google账户登录

### headroomlabs-ai/headroom
- 仓库：<https://github.com/headroomlabs-ai/headroom>
- README：Context压缩层；压缩工具输出、日志、RAG chunks、文件，在到达LLM前减少token消耗；JSON数据减少60-95%，coding agent减少15-20%，相同答案；Library/Proxy/MCP Server三种形态；支持跨Agent共享记忆（Claude/Codex/Gemini/Grok）
- topics：agent, ai, anthropic, claude-code, compression, context-engineering, context-window, cursor, fastapi, langchain, llm, mcp, openai, prompt-engineering, proxy, python, rag, token-optimization, tokens, typescript
- 许可证：Apache-2.0
- 推送时间：2026-08-27T21:32:16Z
- 限制：压缩可能丢失细节；需要配置压缩策略；跨Agent记忆共享需额外配置

### damejan80/tokentab
- 仓库：<https://github.com/damejan80/tokentab>
- README：CLI读取Claude Code/Codex/Gemini CLI会话日志，按模型/项目/日期统计token用量和成本；纯本地运行，无需API key；内置Web Dashboard（Python标准库HTTP服务器）
- topics：ai, claude, claude-code, cursor, python, token-optimization, token-usage
- 许可证：MIT
- 创建时间：2026-08-27T14:16:09Z
- 推送时间：2026-08-27T14:20:23Z
- 限制：仅支持已安装的三个工具；价格表手动维护；活动分类为启发式估算

### Merit-Systems/OpenInstinct
- 仓库：<https://github.com/Merit-Systems/OpenInstinct>
- README：iMessage个人助手+密码保险箱；自托管Vercel部署；加密敏感数据（密码、账户）；支持Google Workspace（Gmail/Calendar/Contacts）；使用Kernel云浏览器执行浏览器自动化
- topics：agent, ai, ai-agents, imessage
- 许可证：MIT
- 创建时间：2026-08-25T14:42:47Z
- 推送时间：2026-08-27T22:02:19Z
- 限制：依赖Vercel部署；需要Google OAuth配置；iMessage功能受苹果限制；密钥轮换需重新加密现有数据

### LuxorLabs/jardinero
- 仓库：<https://github.com/LuxorLabs/jardinero>
- README：Always-on AI工程师；自动读Grafana日志、实现Linear工单、推进PR；每任务在Tenki沙盒中运行；通过Discord/Linear/GitHub/Dashboard访问
- topics：ai-agent, autonomous-agents, code-review, devtools, github-app, linear, observability, openai-codex, self-hosted, typescript
- 许可证：MIT
- 创建时间：2026-08-25T19:43:31Z
- 推送时间：2026-08-27T21:42:56Z
- 限制：需要Node 24；依赖Tenki账户（按沙盒时间和Codex token计费）；Grafana/Loki适配器仅支持Kubernetes；无免费额度
