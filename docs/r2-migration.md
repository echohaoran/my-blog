# R2 图片迁移运行记录

本仓库的迁移工具是 [`scripts/migrate-blog-images.py`](../scripts/migrate-blog-images.py)，目标布局为 `my-blog/<filename>`，桶内不保留根对象或 `my-blog/` 下的子目录。工具从仓库根目录 `.env` 读取 S3 兼容配置；不要打印或提交该文件。

## 阶段

```sh
python3 scripts/migrate-blog-images.py scan
python3 scripts/migrate-blog-images.py inventory
python3 scripts/migrate-blog-images.py copy --apply
python3 scripts/migrate-blog-images.py verify
python3 scripts/migrate-blog-images.py rewrite --apply
```

- `scan` 收集当前源码、站点配置与本地图片引用；缺失的本地文件会列在日志中。
- `inventory` 用分页完整列举桶内对象，作为本轮源清单。
- `copy --apply` 将所有非平铺对象复制到 `my-blog/<filename>`，同名冲突使用内容 SHA-256 后缀；也上传被源码引用的本地图片。已有目标内容不匹配时拒绝覆盖。
- `verify` 将源清单、映射与验证记录绑定到 manifest 指纹，核验源/目标长度、类型、ETag 和 SHA-256，并用带重试的 `curl` GET 检查每个新 URL 返回图像内容。
- `rewrite --apply` 更新所有当前源码文件中的 R2 URL 和本地图片 URL。检查点写入 `r2-image-migration-state.json`，可用于审计和续跑。

先构建、提交并发布引用改动。检查 `https://blog.echohaoran.top` 及 Terminal-Blog 两个线上消费者的相关页面，确认都已不再引用源 key，再运行清理 dry-run：

```sh
python3 scripts/migrate-blog-images.py cleanup --confirm delete-listed-sources --deployed
```

核对 dry-run 的精确删除清单、数量和前后对象数后，追加 `--apply` 执行。清理会重新分页盘点并拒绝清理期间出现的未纳入清单对象；删除后再次检查全桶，必须满足根对象为零且 `my-blog/` 内没有子目录对象。

任何线上引用未切换、对象校验失败、或出现未盘点对象时都应停止清理并保留源对象。
