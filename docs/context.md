# 项目视觉与测试环境

- 前端采用 Astro。公共页面与首页使用 OpenDesign 中的「Binance Reference / 视觉参考设计体系」：产品界面使用白色或炭黑背景，中性色承载内容，黄色用于主要操作；保留现有博客品牌和内容。
- 全局配色位于 `src/styles/binance-reference.css`，公共导航位于 `src/components/Header.astro`。首页直接展示内容，不加载原 Three.js 入场组件。
- 测试部署与构建在 `ssh homelab` 的隔离测试目录进行，不在本机启动项目进行部署测试。验证时使用独立端口，避免影响已有服务。
