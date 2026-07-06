# Troubleshooting Guide

## 反复出现的问题记录

### 1. View Transitions 后交互失效

**现象**：页面跳转后，主题切换、鼠标光晕、分类筛选按钮、copy button 等交互功能失效。

**原因**：Astro 的 `<ClientRouter />`（View Transitions）在页面切换时只替换 `<body>` 内容，不会重新执行 `<script>` 标签。旧的事件监听器绑定在已被替换的 DOM 元素上，导致失效。

**解决方案**：
- 使用 **事件委托**（Event Delegation），将监听器绑定在 `document` 上，通过 `e.target.closest('.selector')` 判断点击目标
- 需要每次导航后重新初始化的功能，监听 `astro:after-swap` 或 `astro:page-load` 事件

```javascript
// 推荐：事件委托
document.addEventListener('click', function(e) {
    var btn = e.target.closest('.theme-toggle');
    if (!btn) return;
    // ... handler logic
});

// 推荐：导航后重新初始化
document.addEventListener('astro:after-swap', function() {
    initMyFeature();
});
```

### 2. Tailwind 响应式类未生成（md:hidden / md:block）

**现象**：部署后，移动端 header 在桌面端可见，或桌面端 header 不显示。`md:hidden`、`md:block` 等响应式类在 HTML 中存在，但在编译后的 CSS 中缺失。

**原因**：
- Tailwind JIT 编译器未检测到某些响应式类
- `astro-compress` 插件的 CSS minifier 会移除它认为"未使用"的 CSS 规则
- 使用 `.md\:hidden` 转义写法时，CSS minifier 无法正确匹配，导致规则被移除

**解决方案**（多种方式，按推荐程度排序）：

**方案 A：使用 JavaScript 直接控制（最可靠）**

```javascript
function initHeaders() {
    var w = window.innerWidth;
    var mobileHeader = document.querySelector('header.fixed.top-0');
    var desktopHeaders = document.querySelectorAll('header.fixed.hidden');
    if (mobileHeader) mobileHeader.style.display = w < 768 ? 'block' : 'none';
    desktopHeaders.forEach(function(el) {
        el.style.display = w >= 768 ? 'flex' : 'none';
    });
}
```

**方案 B：使用属性选择器**（CSS minifier 可能仍会移除）

```css
@media (min-width: 768px) {
    [class*="md:block"] { display: block; }
    [class*="md:hidden"] { display: none; }
}
```

**方案 C：在 tailwind.config.cjs 中使用 safelist**

```javascript
safelist: [
    { pattern: /^md:/ },
    "md:hidden", "md:block", "md:flex",
]
```

### 3. CSS Minifier 移除内联 `<style>` 规则

**现象**：在 `<head>` 中通过 `<style is:inline>` 添加的 CSS 规则，在构建后被 `astro-compress` 移除或只保留了部分规则。

**原因**：Vite/Astro 的 CSS 处理流程对 `<style>` 标签内容进行优化，CSS minifier 会移除无法确认被使用的规则。即使使用了 `is:inline`，CSS 仍会被 postcss 处理。

**解决方案**：
- 避免在 `<style is:inline>` 中放置需要保留的关键 CSS
- 改用 JavaScript 直接操作 style 属性
- 或将 CSS 放在 `src/styles/` 下的独立文件中（虽然在 Tailwind 中也可能被 tree-shaking）

### 4. `<style>` 标签放在 `<body>` 中导致 JS 解析错误

**现象**：浏览器控制台报 JavaScript 语法错误，页面交互功能全部失效。

**原因**：CSS 规则被意外放置在 `<body>` 标签内（非 `<head>`），浏览器在解析 `<body>` 时将后续 HTML 内容当作 CSS 解析，破坏了下方的 `<script>` 标签。

**解决方案**：
- 所有 `<style>` 标签应放在 `<head>` 中
- 如需在组件中使用 `<style>`，确保使用 `is:global` 并且位于组件模板的 `<head>` 区域

### 5. is:inline 脚本在 View Transitions 中不执行

**现象**：通过 `<script is:inline>` 添加的脚本在页面初始加载时执行正常，但通过 View Transitions 跳转后不执行。

**原因**：Astro 的 View Transitions 使用客户端路由，`is:inline` 脚本在首次 HTML 解析时执行，但页面切换时不会重新执行。

**解决方案**：
- 所有需要每次页面加载都运行的逻辑，放在 `astro:page-load` 或 `astro:after-swap` 事件中

```javascript
document.addEventListener('astro:after-swap', function() {
    // 每次页面跳转后执行
    initMyFeature();
});
```

### 6. Cloudflare Pages 部署后仍是旧版本

**现象**：代码已推送到 GitHub，但 Cloudflare 部署的网站仍然是旧版本（CSS 文件 hash 未更新）。

**原因**：
- Cloudflare Pages 自动部署可能失败（如 pnpm lockfile 不匹配）
- 构建缓存导致未使用最新代码
- CDN 缓存返回旧文件

**解决方案**：
- 在 Cloudflare Pages Dashboard 手动触发重建（"Retry deployment"）
- 清除构建缓存
- 检查构建日志是否有错误
- 使用 `pnpm install --no-frozen-lockfile` 或删除 `pnpm-lock.yaml` 改用 `npm`

### 7. 部署版与本地开发版 CSS 不同

**现象**：本地 `npm run dev` 样式正确，部署后样式不同或缺失。

**原因**：
- 开发模式使用 Vite 的按需 CSS 注入（`data-vite-dev-id` 内联样式）
- 生产模式将 CSS 编译为静态文件，Tailwind JIT 可能未扫描到某些类
- `astro-compress` 在 CI 环境中默认启用 CSS 压缩

**解决方案**：
- 用 `npm run build && npx astro preview` 本地预览生产构建效果
- 在 `tailwind.config.cjs` 的 `content` 中确认所有文件路径被包含
- 必要时使用 JavaScript 替代 CSS 关键功能

### 8. pnpm lockfile 不匹配导致 Cloudflare 构建失败

**现象**：Cloudflare 构建日志显示：
```
ERR_PNPM_OUTDATED_LOCKFILE
Cannot install with "frozen-lockfile" because pnpm-lock.yaml is not up to date
```

**原因**：`package.json` 更新后未同步更新 `pnpm-lock.yaml`，Cloudflare 默认使用 `pnpm install --frozen-lockfile`

**解决方案**：
- 删除 `pnpm-lock.yaml`，改用 `npm` 的 `package-lock.json`
- 或在构建命令中传 `--no-frozen-lockfile`
- 或在项目根目录运行 `pnpm install` 更新 lockfile
