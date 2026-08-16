# AI News Review — 2026-08-16

## Scope

- Repository: `/home/echowang/文档/git/my-blog`
- Branch: `main` (tracking `origin/main`)
- Selected stories:
  - 国内：深圳大学脑读 AI 模型与抑郁风险预测
  - 国际：英伟达缩减 OpenAI 俄亥俄数据中心融资担保
- Changed content and assets:
  - 2 Markdown posts
  - 1 research record
  - 12 PNG images
  - `src/content.config.ts` portrait-cover field
  - existing R2 configuration/upload documentation files

## Research evidence

- Primary SearXNG: `http://154.222.24.65:8080` — verified JSON response.
- Public SearXNG: `https://search.mectov.my.id` — verified JSON response.
- Public instance discovery: `https://searx.space/data/instances.json`.
- Runtime discovery tested 80 instances; one public instance returned valid non-empty JSON.
- 5 domestic candidates recorded.
- 5 international candidates recorded.
- Every candidate has primary and public SearXNG query URLs and a verification conclusion.
- Selected stories have independent multi-source results and original/reputable source URLs.
- Research record: `docs/ai-news-research-20260816.md`.

## Articles and images

- 2 new Markdown posts have valid frontmatter and source links.
- 2 landscape covers: `1312×736`.
- 2 portrait covers: `736×1312`.
- 8 paragraph illustrations: `1152×864`.
- 12/12 public R2 image URLs returned HTTP 200 with `image/png`.
- R2 prefix: `bucket/my-blog/`.
- Public domain: `https://images.echohaoran.top/`.
- Local image directory: `assets/20260816-ai-news/`.

## Link audit

- Article source URLs requested individually.
- Yahoo Finance Reuters repost, CNBC, CNA, SCMP, and The Hear links returned HTTP 200.
- The previously used U.S. News URL timed out repeatedly and was replaced by an accessible Yahoo Finance Reuters repost.
- All image URLs returned HTTP 200 with image MIME type.

## Commands

| Command | Exit code | Result |
|---|---:|---|
| `git diff --check` | 0 | pass |
| `bash -n scripts/upload-to-r2.sh` | 0 | pass |
| `npm run build` | 0 | 784 pages built |
| `npm run check` | 1 | 35 pre-existing project errors; no new article/schema error identified |
| local image dimension audit | 0 | 12/12 pass |
| public R2 HEAD audit | 0 | 12/12 pass |
| secret audit | 0 | no credentials in this change |

## Existing type-check errors

`npm run check` still reports the known project-wide issues, including missing `site.yml`/`links.yml` declarations, React `class` vs `className`, missing `SiteConfig.url`, nullable `giscusConfig`, missing i18n keys, and series type inference errors. The count remains 35 and the errors are outside the new articles and image assets. Build success and type-check failure are reported separately.

## Git safety

- `.env` is ignored by `.gitignore`.
- No files are staged.
- Generated `public/search-index.json` and `src/data/taxonomies.ts` were restored after build verification.
- No automatic commit or push was performed because the user did not explicitly request a push in this task.

## Decision

```text
REVIEW_STATUS=PASS
```

This PASS means the content/build/link/image/secret review passed with the known type-check exception documented above. Commit and push remain a separate user-authorized action.
