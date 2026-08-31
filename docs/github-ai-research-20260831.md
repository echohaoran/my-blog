# GitHub AI Research Record — 2026-08-31 (Redo)

## Snapshot Timestamp
- Research run: 2026-08-31T06:00:00Z
- Rate limit remaining: ~50 (unauthenticated)
- Source: GitHub Repository Search API

## Query URLs
1. `https://api.github.com/search/repositories?q=topic:ai+topic:agent+pushed:>=2026-08-29&sort=stars&order=desc&per_page=30`
2. `https://api.github.com/search/repositories?q=topic:ai+created:>=2026-08-25&sort=stars&order=desc&per_page=20`
3. `https://api.github.com/search/repositories?q=topic:ai+created:>=2026-08-28&sort=stars&order=desc&per_page=20`

## Selected Repositories — 今日热榜 (Hot Today)

| # | Repo | Stars | Lang | License | Created | Pushed | Description |
|---|------|-------|------|---------|---------|--------|-------------|
| 1 | bytedance/deer-flow | 81,150 | Python | MIT | 2025-05-07 | 2026-08-31 | Super Agent harness with sub-agents, memory, sandboxes |
| 2 | headroomlabs-ai/headroom | 68,132 | Python | Apache-2.0 | 2026-01-07 | 2026-08-31 | Context compression layer for AI agents (60-95% token reduction) |
| 3 | CopilotKit/CopilotKit | 37,126 | TypeScript | MIT | 2023-06-19 | 2026-08-31 | Frontend SDK for agent-native apps, AG-UI protocol creators |

## Selected Repositories — 热度上升 (Rising)

| # | Repo | Stars | Lang | License | Created | Pushed | Description |
|---|------|-------|------|---------|---------|--------|-------------|
| 1 | Vincent-Xi08/IntentRoute-AI | 101 | C# | MIT | 2026-08-26 | 2026-08-28 | AI-assisted per-application routing for Windows via sing-box TUN |
| 2 | dshplugin/dsh-plugin-hub | 75 | TypeScript | MIT | 2026-08-20 | 2026-08-31 | DeepSeek Harness community plugin marketplace (7600+ plugins) |
| 3 | OMD-123/agent-loop-guard | 11 | TypeScript | MIT | 2026-08-29 | 2026-08-30 | Provider-independent safety guard for AI agent execution loops |

## Evidence Sources
- Repository metadata via GitHub REST API
- README content via raw.githubusercontent.com
- License via `/repos/{owner}/{repo}/license` endpoint
- Star counts at time of collection (2026-08-31)

## Coverage Exclusions
- Repos already covered in today's prior run: openclaw/openclaw, firecrawl/firecrawl, useagenthq/useagent, damejan80/tokentab, hkqr/my-free-code, Merit-Systems/OpenInstinct
- nosql-workbench and other non-AI top repos excluded
- Continuedev/continue excluded (repository is read-only, no longer maintained)
