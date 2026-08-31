# GitHub AI Research Record — 2026-08-31

## Snapshot Timestamp
- Research run: 2026-08-31T04:00:00Z
- Rate limit remaining: 52 (before requests)
- Source: GitHub Repository Search API (unauthenticated)

## Query URLs
1. `https://api.github.com/search/repositories?q=topic:ai+stars:>5000&sort=stars&order=desc&per_page=50` — Top AI repos by stars
2. `https://api.github.com/search/repositories?q=topic:ai+created:>=2026-08-25&sort=stars&order=desc&per_page=30` — New AI repos since Aug 25
3. `https://api.github.com/search/repositories?q=topic:ai+topic:agent&sort=stars&order=desc&per_page=30` — Agent-category AI repos
4. `https://api.github.com/search/repositories?q=topic:ai+topic:llm&sort=stars&order=desc&per_page=30` — LLM-category AI repos

## Selected Repositories

### 今日热榜 (Hot Today) — Highest Stars
| # | Repo | Stars | Language | License | Created | Pushed | Description |
|---|------|-------|----------|---------|---------|--------|-------------|
| 1 | openclaw/openclaw | 388,105 | TypeScript | MIT (per README) | 2025-11-24 | 2026-08-31 | Personal AI assistant across devices and chat channels |
| 2 | firecrawl/firecrawl | 174,511 | TypeScript | AGPL-3.0 | 2024-04-15 | 2026-08-30 | Context API to search, scrape, and interact with the web |
| 3 | useagenthq/useagent | 129 | TypeScript | AGPL-3.0 | 2026-08-29 | 2026-08-30 | Open-source AI coworker for teams; cloud computer + agent orchestration |

### 热度上升 (Rising) — Fastest New Repos (created >= 2026-08-25)
| # | Repo | Stars | Language | License | Created | Pushed | Description |
|---|------|-------|----------|---------|---------|--------|-------------|
| 1 | damejan80/tokentab | 399 | Python | MIT | 2026-08-27 | 2026-08-27 | CLI token/cost tracker for Claude Code, Codex, Gemini CLI |
| 2 | hkqr/my-free-code | 392 | Python | MIT | 2026-08-27 | 2026-08-28 | Multi-provider AI gateway for coding agents; 40+ providers |
| 3 | Merit-Systems/OpenInstinct | 219 | TypeScript | MIT | 2026-08-25 | 2026-08-28 | iMessage personal assistant + password vault; self-hostable |

## Deduplication Check
- Prior articles (2026-08-27, 2026-08-29) covered: github/spec-kit, Comfy-Org/ComfyUI, thedotmack/claude-mem, singula-ai/alego, zidniryi/unbagrnd, rexadbapp/io
- No overlap with current selections. All 6 repos are new.

## Evidence Sources
- Repository metadata: GitHub REST API (`/repos/{owner}/{repo}`)
- README content: `raw.githubusercontent.com/{owner}/{repo}/main/README.md`
- License: GitHub API `license.spdx_id` field; confirmed against README badge

## Selection Rationale
- 今日热榜: openclaw/openclaw (largest AI assistant repo, actively maintained), firecrawl/firecrawl (critical infrastructure for AI agents needing web context), useagenthq/useagent (new but rapidly growing team-oriented agent platform)
- 热度上升: tokentab (practical cost-tracking tool for AI coding agents, no existing equivalent), my-free-code (multi-provider gateway solving Claude Code access costs), OpenInstinct (unique iMessage-focused personal agent with strong security model)

## Coverage Exclusions
- NousResearch/hermes-agent (too meta; this is the tool generating the report)
- Signficant-Gravitas/AutoGPT (already covered or too generic)
- langgenius/dify (covered in prior runs)
