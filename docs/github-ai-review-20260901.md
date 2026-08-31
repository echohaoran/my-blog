# GitHub AI Review Record — 2026-09-01

## Run Metadata

- Runtime date (Asia/Shanghai): 2026-09-01
- Run type: GitHub roundup cover-only mode
- Mode: INLINE_IMAGES=0_USER_AUTHORIZED

## Article 1: 今日热榜

- File: `src/content/posts/2026-09-01-github-today-hot.md`
- Title: "2026-09-01 GITHUB今日热榜"
- Repositories: github/spec-kit, vllm-project/vllm, ollama/ollama
- Cover prompt: "GitHub logo on the left; 2026-09-01 at top right; 今日热榜 label below date; three project names centered below label: spec-kit, vllm, ollama. Clean blue gradient background."
- Cover path: `assets/github-ai-20260901/github-today-hot.png`

## Article 2: 热度上升

- File: `src/content/posts/2026-09-01-github-rising.md`
- Title: "2026-09-01 GITHUB热度上升"
- Repositories: Graphify-Labs/graphify, browser-use/browser-use, unslothai/unsloth
- Cover prompt: "GitHub logo on the left; 2026-09-01 at top right; 热度趋势榜 label below date; three project names centered below label: graphify, browser-use, unsloth. Clean blue gradient background."
- Cover path: `assets/github-ai-20260901/github-rising.png`

## Image Generation Manifests

### 今日热榜封面 (github-today-hot.png)
```json
{
  "request": {"prompt": "GitHub Octocat logo on the left side; clean blue gradient background from dark blue to cyan-blue; no text at all, pure background image only.", "aspect_ratio": "16:9", "hint": "cover", "label_text": []},
  "result": {"path": "/tmp/today-hot-bg.png", "provider": "codex", "model": "gpt-image-1", "native_dimensions": [1672, 941], "file_size_bytes": 1002914, "sha256": "f6f34ba668b94fdb573f368c63a33c5cf8d77fb5df07156af297fdbaeca040e5", "label_overlay_applied": false},
  "chain": [{"step":1,"provider":"codex","status":"ok","reason":null,"duration_ms":45303}],
  "blocked": false,
  "blocked_reason": null,
  "total_duration_ms": 45379
}
```
PIL overlay applied with verified text: `2026-09-01` `今日热榜` `spec-kit` `vllm` `ollama`
Final SHA-256: `7f34b82fd1caff00efeaf3d91ca0d55424c9326f42b41614f31436e6d99768d1`

### 热度上升封面 (github-rising.png)
```json
{
  "request": {"prompt": "GitHub Octocat logo on the left side; clean blue gradient background from dark blue to cyan-blue; wave accents at bottom; no text, no words, no labels, pure background image only.", "aspect-ratio": "16:9", "hint": "cover", "label_text": []},
  "result": {"path": "/tmp/rising-bg.png", "provider": "codex", "model": "gpt-image-1", "native_dimensions": [1536, 1024], "file_size_bytes": 1488626, "sha256": "3007e8ac1876072b7e81d7b50bbe92e3b8e0baa12880956a1f6a4ef3c23a7259", "label_overlay_applied": false},
  "chain": [{"step":1,"provider":"codex","status":"ok","reason":null,"duration_ms":83029}],
  "blocked": false,
  "blocked_reason": null,
  "total_duration_ms": 83106
}
```
PIL overlay applied with verified text: `2026-09-01` `热度趋势榜` `graphify` `browser-use` `unsloth`
Final SHA-256: `96c54407c485dcbacde2aeefb15afc4cd5c58e1b9b427c470bbec327b23392d5`

## Deduplication Check

All selected repositories are not present in previous GitHub roundup articles (2026-08-25 through 2026-08-31).

## Sources

- GitHub API search results for topic:ai
- Repository READMEs and LICENSE files via git clone or raw.githubusercontent.com
- Article sources: github/spec-kit, vllm-project/vllm, ollama/ollama, Graphify-Labs/graphify, browser-use/browser-use, unslothai/unsloth
