# R2 图片切换审计（只读）

审计时间：2026-11-16（本机工作树）

## 当前阶段

**尚未切换文章引用，也未到可上线/清理阶段。**

- 工作树有多处他组未提交改动；`scripts/migrate-blog-images.py`、`r2-image-migration-state.json`、`r2-migration/` 等迁移文件本身也是未跟踪/未提交状态。Header 搜索相关的 `src/components/Header.astro`、`src/pages/blog/[...page].astro`、`public/search-index.json`、`src/data/taxonomies.ts`、`package-lock.json` 等必须原样保留。
- 老工具 state：version `1`，bucket `bucket`，inventory 3768 条；remote 1139 条均 `copied=true`，local assets 7 条均 `uploaded=true`，rewrites 为空、deleted 为空。manifest fingerprint `4b9de039f5e633c28796f90cee203d0d4b6a717b3638696976f7378b2f63bb3f`，并标记 `verification_invalidated_by=duplicate-target-remap`；不存在有效 verification 字段。因此它**不能**通过 verify/rewrite/cleanup 门槛。
- 这份 state 的目标 key 全在 `my-blog/` 下且不含子目录，但旧清单里仍有 44 个 `my-blog/` 下的嵌套对象；这不代表已平铺。更重要的是，state 清单与另一套新工具清单不同，不可混用。
- `r2-migration/manifest.json` 是另一套清单：2579 entries，48 unresolved refs；`copy-state.json` 的44个目标全部是 `my-blog/_unassigned/...` 子目录布局。`RUN-REPORT.md` 记录其 verify 尚未生成。新工具的 `delete`、`mark-deployed`、`check-deploy` 当前明确 fail-closed/未实现，不能用于清理。
- 文章中仍可找到旧嵌套路径（例如 `article-covers/`、`pedia-direct/`）；仓库范围检索到 `article-covers/` 命中49个文件、`pedia-direct/`命中2个文件、旧域名 my-blog URL 命中63个文件。引用没有切换完成。
- process 检查没有识别到旧迁移/verify 进程；也没有找到可辨认的 verify 日志文件。因此未发现可报告的 verify PID。没有对任何进程执行 kill。

## 可分页远端盘点与布局

仓库 handoff 记录的初始桶盘点为2579对象、3,779,484,354 bytes；初始前缀包括 `my-blog` 2535、`article-covers` 16、`assets` 2、`github-ai-20260828` 2、`pedia-direct` 7、`pedia-selftest` 5、`ChaosBuilder` 5、`tmp` 7。它是 handoff 的历史基线，不是本次实时盘点，不能据此断言现在远端仍相同。

脚本使用 boto3 `list_objects_v2` paginator，可只分页列 key/size/ETag，不必下载对象内容。**建议后续单独安排一次只读盘点，并把输出存到迁移目录供人工复核**；不要运行 `scripts/migrate-blog-images.py inventory` 作为“纯只读”，因为它会改写 state。凭据由本地 `.env`/环境读取，命令和输出均不应打印 `.env` 或密钥。

## rewrite 与 cleanup 风险评估

`scripts/migrate-blog-images.py rewrite` 不是可直接信任的“安全全量替换”：它依赖 state 的 `verified=true`；本 state 不满足。它先用扫描引用做本地路径映射，再扫源码中的旧域名 URL，并且只替换 `source -> target` 有映射的 URL，理论上保留 Markdown/HTML 包装；但写入时直接覆盖文件，缺少独立 diff/未解决引用闸门，且当前扫描 refs 和 state 已被 duplicate-target remap 标记使验证失效。只能在生成并审阅精确 diff、确认完整映射与重新验证后考虑，不能现在运行 `rewrite --apply`。

旧工具 cleanup 要求 verified、rewrites、verification fingerprint 一致、`--deployed`、短语确认；会重新分页 list 并拒绝未入清单新对象/缺失源。但 `--deployed` 只是操作者传入的布尔标志，脚本不自行验证线上发布；删除源集合取自所有 `copied` 且目标以 `my-blog/` 开头的记录，边界虽按精确 `source` key 列表删除，仍必须逐项比对清单、引用和两套生产消费者状态后才能执行。新工具删除路径当前不可用且拒绝执行。当前不具备任何清理条件。

## 发布机制及隔离

仓库记录的主站是 Cloudflare Pages（production `https://blog.echohaoran.top`，源仓库 `echohaoran/my-blog`、`main`）；handoff 记载较新 Cloudflare Pages check 曾成功，但不能视为包含本次尚未发生的文章改写。GitHub Actions `.github/workflows/notify-terminal-blog.yml` 在 `main` 上 `src/content/posts/**` 变化时向 `echohaoran/Terminal-Blog` 发 `repository_dispatch`，通知其重建。清理前须同时检查 Cloudflare 主站和 Terminal-Blog 线上页面/构建版本。

为隔离 Header 搜索等无关未提交改动：只暂存明确审阅过的图片引用文件，不用 `git add -A`；不要 stash、checkout、reset 或覆盖共享工作树。若需要提交/构建发布，先与其他并行组协调文件边界；发布分支只包含迁移所需内容和明确授权文件。尤其不要把 `src/components/Header.astro`、`src/pages/blog/[...page].astro`、`public/search-index.json`、`src/data/taxonomies.ts`、`package-lock.json` 的现有改动意外带入。

## 图片目标与非图片判别

审核迁移/校验清单时，只考虑由文章、frontmatter、组件或站点配置中实际引用的图片 URL/本地图片，并核对扩展名及 `Content-Type`（image/*）。`tmp/` 前缀、`ChaosBuilder/`、`pedia-selftest/` 等名字本身不能证明是图片，也不能仅因在 R2 就纳入“图片迁移”或清理；先用分页 listing 的 key、size、ETag，再用对象元数据 `Content-Type`，必要时对候选单对象做小范围 Range/头部检查。不要对这些对象做全量 GET。handoff 给出的前缀清单是分类线索，不是内容类型证明。

## 后续可执行流程（当前仅记录，不代表已执行）

1. 等其他四组分片 GET 完成并汇总；不要另启 `verify` 或全量 GET。
2. 只读分页列举当前对象，并形成明确目标清单：最终只能是 `my-blog/<filename>`，不允许根对象或 `my-blog/` 子目录。当前两套 state/manifest 指纹不一致，先选定并统一唯一权威清单，重建目标映射；不可混用。
3. 用 dry-run 生成文章精确 diff，核查所有引用都有已验证目标、48 条 unresolved refs（新清单记载）已逐项判定；只对图片引用替换。逐文件暂存迁移文件，保留搜索相关改动。
4. 构建命令：`npm run build`。在切换前后检查生成产物中的图片 URL；发布迁移所需提交到 `main` 后等待 Cloudflare Pages 构建成功，再等 GitHub Actions dispatch 与 Terminal-Blog 构建完成。
5. 在两套生产站点抽查文章、封面和正文图片，并确认相关页面不再请求旧 key。完成四组分片校验后，形成绑定当前唯一 manifest fingerprint 的全量验证报告。
6. 只有全部目标布局、校验、引用和双生产部署门槛通过后，才人工审阅逐 key cleanup dry-run。删除命令应使用精确源 key allowlist，并要求清单 fingerprint 与报告一致；删除后再次分页检查全桶。

现有记录中的旧工具候选命令（**在当前状态不得运行**）：

```sh
python3 scripts/migrate-blog-images.py scan
python3 scripts/migrate-blog-images.py inventory
python3 scripts/migrate-blog-images.py copy --apply
python3 scripts/migrate-blog-images.py verify
python3 scripts/migrate-blog-images.py rewrite --apply
python3 scripts/migrate-blog-images.py cleanup --confirm delete-listed-sources --deployed --apply
```

特别危险：`verify` 会对 1139 个远端映射源/目标做 SHA-256 GET，并对全部新 URL 发 GET；本任务明确禁止且四组正在分片 GET。以上命令仅作为流程文档，不能照抄执行；当前 state 已失效，新工具也尚未实现可用的部署门控/删除。
