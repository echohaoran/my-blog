---
title: "Vite团队加入Cloudflare"
published: "2026-06-04T23:57:00.000Z"
category: "资讯"
lang: "zh"
draft: false
tags:
  - "News"
---

## 前端世界的基石换东家

VoidZero，这家你可能没听过名字但每天都在用他们产品的公司，正式宣布加入 Cloudflare。

VoidZero 是谁？他们是 Vite 背后的团队。Vite 是什么？如果你是一个前端开发者，Vite 大概率是你每天打开编辑器后第一个接触的东西。它是 Vue、SvelteKit、Nuxt、Astro、Solid、Qwik、Angular、React Router、TanStack Start——甚至现在 Next.js 也有了一个基于 Vite 的实现——这些框架的底层构建工具。Vite 目前的周下载量大约是 1.29 亿次。

这个数字意味着什么？如果 Vite 今晚停服，明天全世界有一半以上的前端开发者都会发现自己没法正常干活。

## 收购背后的逻辑

Cloudflare 的理由很清晰。他们的 CTO 在公告里写道："构建更好的互联网"需要"开放"。而前端构建工具链是整个 Web 生态的基础设施——如果这个基础设施被单一商业公司控制，没有人会放心。

所以他们选择了一个看似矛盾的方案：把 Vite 的维护团队请进自家公司，但同时承诺 Vite 保持 MIT 开源许可、保持厂商中立、保持社区驱动。"Vite 的路线图仍然由更广泛的 Vite 团队和社区决定，代码在开放中开发。"

这不是 Cloudflare 第一次做这种事。今年早些时候他们用同样的方式招揽了 Astro 团队。Astro 至今仍然开源，仍然可以部署到任何平台，Cloudflare 只是给它投了更多工程资源。

## 一个时代的信号

这次收购背后有一个更深的趋势：AI 的崛起正在改变开发者工具的生态。

公告里提到一个数据——Cloudflare 开发的 Vite 插件 (@cloudflare/vite-plugin) 的周下载量已经接近 1400 万次，相当于 Vite 本身的十分之一以上。"一年前如果有人告诉我们这个数字，我们不会相信。"插件能涨这么快，一大推手是 AI。AI 生成代码时，最常作为脚手架的框架就是 Vite——因为 Vite 快、标准、训练数据里出现频率高。

当 AI Agent 一天内反复拉起几十次开发服务器、运行上百次测试、跑成百上千次 lint 时，工具的速度就从一个"加分项"变成了"硬性要求"。Vite 生态里的 Vitest、Rolldown、Oxc——每一个都是同类工具里跑得最快的——恰好站在了这个需求的正中央。

Cloudflare 甚至为此设立了一个 100 万美元的 Vite 生态基金，由 Vite 核心团队管理，专门支持维护者和贡献者。一个 CDN 公司，开始为前端构建工具链掏钱了。这个时代的变化比大多数人意识到的要快得多。

*来源：Cloudflare Blog | Hacker News*