#!/bin/bash
# upload-to-r2.sh - 上传图片到 Cloudflare R2
# 使用方法: ./scripts/upload-to-r2.sh <图片路径> [远程路径]

set -e

# Load local credentials when present. .env is gitignored; never commit it.
if [ -f "$(dirname "$0")/../.env" ]; then
    set -a
    # shellcheck disable=SC1091
    . "$(dirname "$0")/../.env"
    set +a
fi

# 配置：从 shell 环境读取，禁止把密钥提交到仓库。
R2_BUCKET="${R2_BUCKET_NAME:-bucket}"
R2_ACCOUNT_ID="${R2_ACCOUNT_ID:-}"
R2_ENDPOINT="${R2_ENDPOINT:-https://${R2_ACCOUNT_ID}.r2.cloudflarestorage.com}"
CUSTOM_DOMAIN="${R2_CUSTOM_DOMAIN:-images.echohaoran.top}"

# 检查参数
if [ $# -lt 1 ]; then
    echo "使用方法: $0 <图片路径> [远程路径]"
    echo "示例: $0 ./assets/cover.png my-blog/cover_20260816_1.png"
    exit 1
fi

LOCAL_PATH="$1"
REMOTE_PATH="${2:-my-blog/$(basename "$LOCAL_PATH")}"

# 检查文件是否存在
if [ ! -f "$LOCAL_PATH" ]; then
    echo "错误: 文件不存在 - $LOCAL_PATH"
    exit 1
fi

if [ -z "$R2_ACCOUNT_ID" ]; then
    echo "错误: 未设置 R2_ACCOUNT_ID"
    exit 1
fi
# 优先使用 AWS CLI（S3 兼容接口）；未安装时回退到 Wrangler。
echo "上传: $LOCAL_PATH → $REMOTE_PATH"
CONTENT_TYPE="$(file --brief --mime-type "$LOCAL_PATH")"
if command -v aws >/dev/null 2>&1; then
    if [ -z "${AWS_ACCESS_KEY_ID:-}" ] || [ -z "${AWS_SECRET_ACCESS_KEY:-}" ]; then
        echo "错误: 检测到 aws，但未设置 AWS_ACCESS_KEY_ID 和 AWS_SECRET_ACCESS_KEY"
        exit 1
    fi
    aws s3 cp "$LOCAL_PATH" "s3://$R2_BUCKET/$REMOTE_PATH" \
        --endpoint-url "$R2_ENDPOINT" \
        --content-type "$CONTENT_TYPE"
elif command -v wrangler >/dev/null 2>&1 || command -v npx >/dev/null 2>&1; then
    if [ -z "${CLOUDFLARE_API_TOKEN:-}" ]; then
        echo "错误: 未安装 aws，且未设置 CLOUDFLARE_API_TOKEN"
        exit 1
    fi
    if command -v wrangler >/dev/null 2>&1; then
        wrangler r2 object put "$R2_BUCKET/$REMOTE_PATH" \
            --file "$LOCAL_PATH" --content-type "$CONTENT_TYPE" --remote
    else
        npx --yes wrangler r2 object put "$R2_BUCKET/$REMOTE_PATH" \
            --file "$LOCAL_PATH" --content-type "$CONTENT_TYPE" --remote
    fi
else
    echo "错误: 未找到 aws 或 npx/wrangler"
    exit 1
fi

# 输出 URL
echo "✅ 上传成功!"
PUBLIC_BASE_URL="${R2_PUBLIC_BASE_URL:-https://$CUSTOM_DOMAIN/$R2_BUCKET}"
echo "📎 URL: $PUBLIC_BASE_URL/$REMOTE_PATH"
