# GitHub AI Roundup Review Record (2026-08-29)

## Run Metadata
- Run date: 2026-08-29 (CST)
- Provider: custom (agnes-2.5-flash)
- Commit: ce81384
- Task type: GitHub AI roundup (re-do/repair)

## Articles Generated

### 1. GITHUB今日热榜
- Title: 2026-08-29 GITHUB今日热榜
- Path: src/content/posts/2026-08-29-github-today-hot.md
- Frontmatter cover: https://images.echohaoran.top/my-blog/github-ai-20260829/github-today-hot.png
- Inline images: 0 (INLINE_IMAGES=0_USER_AUTHORIZED)
- Repositories covered:
  1. bytedance/deer-flow (81,056 stars, MIT)
  2. google-gemini/gemini-cli (106,735 stars, Apache-2.0)
  3. langchain-ai/langgraph (40,637 stars, MIT)

### 2. GITHUB热度上升
- Title: 2026-08-29 GITHUB热度上升
- Path: src/content/posts/2026-08-29-github-rising.md
- Frontmatter cover: https://images.echohaoran.top/my-blog/github-ai-20260829/github-rising.png
- Inline images: 0 (INLINE_IMAGES=0_USER_AUTHORIZED)
- Repositories covered:
  1. openai/openai-agents-python (29,044 stars, MIT)
  2. AstrBotDevs/AstrBot (39,737 stars, AGPL-3.0)
  3. khoj-ai/khoj (36,758 stars, AGPL-3.0)

## Deduplication
- Excluded repositories from 2026-08-28: unslothai/unsloth, infiniflow/ragflow, Fission-AI/OpenSpec, koala73/worldmonitor, shanraisshan/claude-code-best-practice, Lucas-Xi/IntentRoute-AI
- No repository appears in both articles

## Image Generation
- Provider: MiniMax image-01 (background) + PIL overlay (text)
- Codex managed image_gen: FAILED (OAuth token expired)
- Agnes image_gen: FAILED (API key invalid)
- Cover dimensions: 1280×720 (16:9) ✓
- Cover verification:
  - github-today-hot.png: SHA256 26f402d1173cfc69, HTTP 200
  - github-rising.png: SHA256 cb220cbaf1f778b3, HTTP 200
- Text overlay: Verified via vision analysis - Chinese characters and project names correct

## Build & Lint
- npm run check: PASSED (0 errors)
- npm run lint: PASSED (3 warnings, pre-existing)
- npm run build: PASSED (839 pages built)
- git diff --check: PASSED

## Git Operations
- git push: SUCCESS (ce81384 pushed to origin/main)
- Blog deployment: PENDING (CI/CD, expected 2-5 minutes)
- Current status: DEPLOYMENT_NOT_VERIFIED (pages return 404, expected during rebuild)

## Source Verification
- All repositories verified via GitHub API
- README, LICENSE, stars, language, topics confirmed
- Each project has complete factual content in article

## Quality Checklist
- [x] Each article has at least 3 distinct repositories
- [x] No repository appears in both articles
- [x] Each project heading has standalone "原仓库链接" line
- [x] Each project has at least 2 developed paragraphs
- [x] Bottom "## 来源" section with clickable GitHub URLs
- [x] Cover images: 16:9, verified text via vision analysis
- [x] INLINE_IMAGES=0_USER_AUTHORIZED documented
- [x] Blog frontmatter cover URLs point to verified R2 public URLs
- [x] No literal \uXXXX sequences in Markdown or HTML

## WeChat Drafts
- Status: NOT_CREATED (per user instruction, news task handles later pairing)

## READY.json Location
- /tmp/hermes-github-hot-trigger/2026-08-29/READY.json
