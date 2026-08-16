# Cloudflare R2 图片存储配置指南

## 概述

本项目使用 Cloudflare R2 作为图片存储服务，通过自定义域名 `images.echohaoran.top` 提供图片访问。

## 目录结构

```
bucket/                            # R2 Bucket
├── my-blog/                       # 主目录
│   ├── illustrations-20260613/    # 按日期分组的插图
│   │   ├── spyware-02.png
│   │   ├── crispr-02.png
│   │   └── ...
│   ├── cover_20260714_1.png       # 封面图
│   ├── cover_20260714_2.png
│   ├── illus_20260715_1_1.png     # 段落插图
│   ├── xh_illust_20260714_*.png   # 新华社风格插图
│   └── ...
└── ...
```

## 配置步骤

### 1. 创建 R2 Bucket

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com/)
2. 进入 **R2 Object Storage**
3. 点击 **Create bucket**
4. 配置:
   - Bucket name: `bucket`
   - Location: **APAC** (亚太地区，中国大陆访问更快)
   - Storage class: **Standard**

### 2. 配置自定义域名

1. 在 R2 页面进入 **Settings** → **Custom Domains**
2. 点击 **Connect Domain**
3. 输入域名: `images.echohaoran.top`
4. 验证 DNS 记录:
   - 类型: CNAME
   - 名称: `images`
   - 目标: `your-bucket-name.r2.dev`

### 3. 生成 API Token

1. 在 R2 页面进入 **Manage R2 API Tokens**
2. 点击 **Create API Token**
3. 配置:
   - Token name: `blog-image-upload`
   - Permissions: **Object Read & Write**
   - Specify bucket: `bucket`
4. 保存生成的:
   - Access Key ID
   - Secret Access Key

### 4. 安装和配置 Wrangler

```bash
# 安装 Wrangler CLI
npm install -g wrangler

# 登录 Cloudflare
wrangler login

# 创建 Bucket（如果还没有）
wrangler r2 bucket create my-blog-images

# 启用公共访问
wrangler r2 bucket public-access enable my-blog-images
```

### 5. 配置环境变量

创建 `.env` 文件:

```bash
# Cloudflare R2 配置
R2_ACCOUNT_ID=your_account_id
R2_ACCESS_KEY_ID=your_access_key_id
R2_SECRET_ACCESS_KEY=your_secret_access_key
R2_BUCKET_NAME=bucket
R2_CUSTOM_DOMAIN=images.echohaoran.top
```

## 图片上传

### 使用 Wrangler CLI

```bash
# 上传单个文件
wrangler r2 object put my-blog/cover.png --file=./assets/cover.png

# 上传整个目录
wrangler r2 object put my-blog/illustrations-20260816/ --file=./assets/illustrations-20260816/ --recursive
```

### 使用 AWS CLI (S3 兼容)

```bash
# 配置 AWS CLI
aws configure set aws_access_key_id $R2_ACCESS_KEY_ID
aws configure set aws_secret_access_key $R2_SECRET_ACCESS_KEY

# 上传文件
aws s3 cp ./image.png s3://my-blog-images/my-blog/image.png \
    --endpoint-url https://$R2_ACCOUNT_ID.r2.cloudflarestorage.com \
    --acl public-read
```

### 使用上传脚本

```bash
# 上传单个图片
./scripts/upload-to-r2.sh ./assets/cover.png my-blog/cover_20260816_1.png

# 上传插图目录
for file in ./assets/illustrations-20260816/*.png; do
    ./scripts/upload-to-r2.sh "$file" "my-blog/illustrations-20260816/$(basename $file)"
done
```

## Markdown 中的引用

### 外部 R2 图片

```markdown
![图片描述](https://images.echohaoran.top/my-blog/path/to/image.png)
```

### 本地图片

```markdown
![图片描述](/images/posts/文章名/file.png)
```

## 图片优化

### 推荐设置

- **最大宽度**: 1200px
- **质量**: 85% (PNG) / 80% (JPEG)
- **格式**: PNG (无损) / WebP (更小体积)

### 使用 Sharp 优化

```javascript
const sharp = require('sharp');

// 优化图片
await sharp(inputPath)
    .resize(1200, null, { withoutEnlargement: true })
    .png({ quality: 85 })
    .toFile(outputPath);
```

## 缓存策略

### 浏览器缓存

在 Cloudflare Dashboard 中配置:
- **Cache Rules** → **Page Rules**
- URL: `images.echohaoran.top/*`
- Cache Level: **Cache Everything**
- Edge Cache TTL: **1 month**
- Browser Cache TTL: **1 year**

### CDN 缓存

R2 默认使用 Cloudflare CDN，缓存策略:
- **Edge Cache**: 24 小时
- **Browser Cache**: 1 年

## 监控和维护

### 检查存储使用

```bash
# 查看 Bucket 大小
wrangler r2 object list my-blog-images --recursive

# 统计文件数量
wrangler r2 object list my-blog-images --recursive | wc -l
```

### 清理旧图片

```bash
# 删除 30 天前的临时文件
find ./temp -name "*.png" -mtime +30 -delete
```

## 故障排除

### 图片无法访问

1. 检查 DNS 解析: `dig images.echohaoran.top`
2. 检查 CORS 配置
3. 检查 Bucket 公共访问权限

### 上传失败

1. 检查 API Token 权限
2. 检查网络连接
3. 检查文件大小限制 (最大 5GB)

## 相关链接

- [Cloudflare R2 文档](https://developers.cloudflare.com/r2/)
- [Wrangler CLI 文档](https://developers.cloudflare.com/workers/wrangler/)
- [S3 兼容 API](https://developers.cloudflare.com/r2/api/s3/)
