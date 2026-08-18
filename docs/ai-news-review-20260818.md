# AI News Review — 2026-08-18

## Scope

- Repository: /home/echowang/my-blog
- Branch: main
- Changed files:
  - src/content/posts/2026-08-18-qwen-downloads-3-billion-open-source-ai.md (new)
  - src/content/posts/2026-08-18-anthropic-risk-low-model-2-shelved.md (new)
  - docs/ai-news-research-20260818.md (updated)
  - public/search-index.json (build-generated, includes new articles)
  - src/data/taxonomies.ts (build-generated, updated tags)
- Selected stories:
  1. 阿里千问下载量突破30亿，开源模型全球扩张改变AI竞争格局
  2. Anthropic风险等级上调至低，披露内部Model 2超越前沿模型

## Evidence

- Research record: docs/ai-news-research-20260818.md
- Primary SearXNG checked: yes (http://154.222.24.65:8080)
- Public SearXNG checked: **no** (all 30+ tested instances returned HTTP 429, TLS errors, or connection timeouts; cross-verification performed via web_search as fallback)
- 5 domestic candidates recorded: yes
- 5 international candidates recorded: yes
- Original sources opened: yes (21经济网, 新浪财经, AI产品库, AIToolly via curl)

## Images and R2

- Local image count: 12 (4 covers + 8 illustrations)
- Cover dimensions: 2624x1472 (16:9) and 1472x2624 (9:16) — correct
- Illustration dimensions: 1152x864 (4:3) — correct
- Public URL checks: all 6 referenced images return HTTP 200 with image/png content type
- MIME checks: image/png confirmed for all checked URLs

## Commands

| Command | Exit code | Notes |
|---|---:|---|
| `git diff --check` | 0 | Clean |
| `npm run check` | 0 | 0 errors, 0 warnings, 18 hints (pre-existing) |
| `npm run build` | 0 | 805 pages built in 54s |
| secret audit | PASS | .env gitignored, no secrets in staged diff |

## Staged diff review

- `.env` ignored and absent: yes
- Secrets absent: yes
- Intended files only: yes (2 new articles, 1 research record, 2 build-generated files)
- Generated artifacts handled: yes (search-index.json and taxonomies.ts are build outputs that should be committed)

## Decision

```text
REVIEW_STATUS=PASS
```
