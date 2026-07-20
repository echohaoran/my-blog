---
title: "Anthropic快速消耗用户好感的一百种方式"
published: "2026-07-08T23:56:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/cover_20260708_2.png"
tags:
  - "News"
---

## 你打开Claude准备写代码，然后……没了

![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260708_anthropic-goodwill_0.png)

凌晨两点，线上炸了。你打开 Claude Code 准备 debug，屏幕一黑，API 挂了。

这不是段子。Claude 的 API 以不稳定著称，但你的 Claude 订阅只能连 Anthropic 自己的服务器。AWS Bedrock？Vertex AI？Azure？对不起，那是给用 API 付费的人准备的。你一个订阅用户，只能老老实实等 Anthropic 把服务器修好。

靠 Claude 吃饭的开发者，大概都经历过这种绝望时刻：你在帮公司修事故，结果 Claude 先事故了。

## 9100个未修Issue，以及一个完美的生态牢笼

![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260708_anthropic-goodwill_1.png)

Claude Code 被公认为最好用的 agent 框架之一。但你一旦入了这个门，就别想出去了。

你的订阅额度只能在 Claude Code CLI、Claude Desktop、Claude CoWork 和 @Claude 在 Slack 里用。想用 OpenCode 的漂亮界面？想试试其他第三方工具？可以，但你得另掏腰包走 API。

不是技术层面的封锁，是账单层面的封锁。

更有意思的是，Claude Code CLI 的 GitHub 仓库里躺着约 9100 个未解决 issue。包括一个彻底卡死的 bug，挂了六个多月没人修。还有一个屏幕闪烁的问题，open 超过一年。去翻 changelog，几乎每个版本都夹带若干 bug fix。

讽刺的是，Anthropic 正在用 Claude Code 写 Claude Code 自己。这质量，说好听点叫 dogfooding，说不好听就是：自己用自己写的 bug 生成器给自己写代码，然后让它变得更容易写 bug。

## "额外用量"这个天才发明

![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260708_anthropic-goodwill_2.png)

Anthropic 发明了一种叫做 "extra usage" 的东西。初衷很体面：你的月度额度用完了？没关系，按 token 计费继续用，不用担心断档。

然后他们干了一件更聪明的事。

你在 Pi Coding Agent 这类第三方工具里通过 Claude OAuth 认证登录？对不起，这不是从你的订阅额度里扣钱。它走 extra usage，按 API 全价计费。你的订阅费在这一刻约等于零。

Anthropic 甚至通过检查 session 目录里的文件名来检测你是否在用第三方工具，然后"贴心"地帮你切换到 extra usage 计费模式。

2026 年 5 月，他们更进一步：把 Claude 订阅分成了两个池子。第一方工具一个池，第三方 Agent 和 SDK 用另一个池。连 `claude -p` 这个命令行接口，明明是第一方工具，也被塞进了第二池。超出额度后按 API 全价计费。

用户不是通过弹窗发现这件事的。是翻账单的时候，看到莫名其妙的扣款才发现的。

用户抗议之后，Anthropic 撤回了一部分改动。但信任这种东西，撤回不了。

## 所有的问题，最后都指向同一个答案

![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/xh_illust_20260708_anthropic-goodwill_3.png)

Dario（Anthropic CEO）需要钱。不是推理贵，是训练贵。

下一代模型烧钱的速度远超你我的想象。于是最简单的办法来了：从现有用户身上榨。

把你的订阅额度做切割、把第三方工具踢出额度池、把"额外用量"做成隐形的第二套计费体系——每步操作单独看都像是"商业策略"，串起来看就是一套精心设计的锁客提价流水线。

与此同时，开源模型越来越能打。GLM 5.2 之类的模型已经可以直接替代 Claude 做很多编码任务，而且不用你盯着一个 9100 个 issue 没修的工具。

Anthropic 当然有权利赚钱。但把付费用户当韭菜阶梯，这吃相未免太难看了。

你可以锁住用户的账号，但你锁不住他们的耐心。

*来源：Hacker News*
