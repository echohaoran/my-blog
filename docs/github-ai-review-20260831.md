# GitHub AI Review Record — 2026-08-31 (Redo)

## Snapshot Timestamp
- Research run: 2026-08-31T06:00:00Z
- Source: GitHub Repository Search API (unauthenticated)

## Coverage Scope
- This is a redo task. Existing 2026-08-31 articles (openclaw/openclaw, firecrawl/firecrawl, useagenthq/useagent, damejan80/tokentab, hkqr/my-free-code, Merit-Systems/OpenInstinct) are replaced with new content.
- New hot repos: bytedance/deer-flow, headroomlabs-ai/headroom, CopilotKit/CopilotKit
- New rising repos: Vincent-Xi08/IntentRoute-AI, dshplugin/dsh-plugin-hub, OMD-123/agent-loop-guard

## Deduplication
- No overlap with prior articles (2026-08-27, 2026-08-29, or existing 2026-08-31).
- All 6 repos are fresh selections.

## Image Generation
All covers generated via MiniMax (Codex timed out):

### github-today-hot.png
```json
{
  "request": {"prompt": "A clean 16:9 editorial cover for GitHub AI today hot list featuring: DeerFlow 2.0 by ByteDance (super agent orchestration), Headroom (context compression layer), CopilotKit (frontend agent framework). Left side GitHub logo, top right date 2026-08-31, center label 今日热榜, three project names below.", "aspect_ratio": "16:9", "hint": "cover", "label_text": ["2026-08-31", "今日热榜", "DeerFlow", "Headroom", "CopilotKit"]},
  "result": {
    "path": "/home/echowang/my-blog/assets/github-ai-20260831/github-today-hot.png",
    "provider": "minimax",
    "model": "image-01",
    "native_dimensions": [1280, 720],
    "file_size_bytes": 65284,
    "sha256": "a600f74a8d6a947cb9b49efc24bd1aa36f0509b80f347a3c2cfef52288fcb1c2",
    "label_overlay_applied": true
  },
  "chain": [
    {"step":1,"provider":"codex","status":"failed","reason":"codex_timeout","duration_ms":90120},
    {"step":2,"provider":"minimax","status":"ok","reason":null,"duration_ms":29677}
  ],
  "blocked": false
}
```

### github-rising.png
```json
{
  "request": {"prompt": "A clean 16:9 editorial cover for GitHub AI rising list featuring: IntentRoute AI (Windows routing), DSH Plugin Hub (plugin marketplace), Agent Loop Guard (safety monitoring). Left side GitHub logo, top right date 2026-08-31, center label 热度趋势榜, three project names below.", "aspect_ratio": "16:9", "hint": "cover", "label_text": ["2026-08-31", "热度趋势榜", "IntentRoute", "DSH Hub", "LoopGuard"]},
  "result": {
    "path": "/home/echowang/my-blog/assets/github-ai-20260831/github-rising.png",
    "provider": "minimax",
    "model": "image-01",
    "native_dimensions": [1280, 720],
    "file_size_bytes": 30944,
    "sha256": "b325881fd7c84fa75566f6ad1e12db23930599c988bae33d73537ce476d20faf",
    "label_overlay_applied": true
  },
  "chain": [
    {"step":1,"provider":"codex","status":"failed","reason":"codex_timeout","duration_ms":90120},
    {"step":2,"provider":"minimax","status":"ok","reason":null,"duration_ms":22500}
  ],
  "blocked": false
}
```

## Image Verification
- github-today-hot.png: 1280×720, 65KB, JPEG (via PIL overlay applied)
- github-rising.png: 1280×720, 31KB, JPEG (via PIL overlay applied)
- JPEG conversions: github-today-hot.jpg (45KB), github-rising.jpg (31KB)

## Article Summary
- 今日热榜: bytedance/deer-flow (MIT, 81150★), headroomlabs-ai/headroom (Apache-2.0, 68132★), CopilotKit/CopilotKit (MIT, 37126★)
- 热度上升: Vincent-Xi08/IntentRoute-AI (MIT, 101★, created 2026-08-26), dshplugin/dsh-plugin-hub (MIT, 75★, created 2026-08-20), OMD-123/agent-loop-guard (MIT, 11★, created 2026-08-29)

## Inline Images
INLINE_IMAGES=0_USER_AUTHORIZED — cover-only mode per GitHub roundup rules.
