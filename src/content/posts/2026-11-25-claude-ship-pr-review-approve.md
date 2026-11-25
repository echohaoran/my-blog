---
title: Anthropic 发布 Claude Ship 测试版：AI 审查、修复并批准 PR，/ship 一条命令走完合并前全程
published: '2026-11-25'
updated: '2026-11-25'
category: 资讯
series: 资讯
draft: false
tags:
- Claude Ship
- Claude Code
- Anthropic
- 代码审查
- GitHub
- AI Agent
lang: zh-CN
description: Anthropic 11 月 23 日发布 Claude Ship 测试版，把 PR 提交后的审查、修复与批准交给三个 Agent：已正式可用的 Code Review，加上测试版的 PR Steward 与 Claude Approvals。开发者一条 /ship 命令即可开 PR 并跟进到底；团队则可以用仓库里的 .claude/approvals.yml 策略文件决定哪些改动 Claude 可以自己批准。
source_urls:
  - https://claude.com/blog/introducing-claude-ship
  - https://aihot.news/story/9474636b-5271-405b-91d7-b469bdf1aa8f
  - https://aihot.news/items/f9j5sn8oacg4jjy5ajb9vu6r5
  - https://aihot.news/items/mlop8hozs26imcfjayymd6vn9
image: https://images.echohaoran.top/my-blog/cover-wide-claude-ship-20261125.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-claude-ship-20261125.png
image_square: https://images.echohaoran.top/my-blog/cover-square-claude-ship-20261125.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-claude-ship-20261125.png
---

2026 年 11 月 23 日，Anthropic 发布 Claude Ship 测试版，把开发流程里最磨人的那一段——开完 PR 之后的事——交给了 AI。它能审查 PR、修掉问题，并按团队自己写的策略决定哪些改动可以直接批准。Anthropic 的说法很直白：既然 Agent 写代码的速度已经上来了，PR 之后的部分也该跟上。

这不是一个新聊天框，而是一套接在 GitHub PR 上的 Agent 组合。开发者在 Claude Code 里敲一条 `/ship` 就能用；团队管理员也可以按仓库逐个打开，让它自动跑在全队的 PR 上。

## 三件套：审查、修补、批准各管一段

Claude Ship 由三个组件组成，各自的权限边界划得很清楚：

| 组件 | 状态 | 做什么 | 能不能批准或合并 |
| --- | --- | --- | --- |
| Code Review | 已正式可用 | 多角度深度审查 PR，对照代码库核查发现、分类后发到 PR 上；分 Quick、Standard、Deep 三档 | 只评论，不批准 |
| PR Steward | 测试版 | 处理失败的 CI、合并冲突和审查反馈，让 PR 保持可合并状态 | 明确设计为不批准、不合并 |
| Claude Approvals | 测试版 | 按仓库里的策略文件判断 PR 是否符合批准条件 | 策略允许时可以代为批准，但不合并 |

```mermaid
flowchart LR
    A[开发者运行 /ship<br/>或 PR 自动触发] --> B[Code Review<br/>多角度审查并分类发现]
    B --> C[PR Steward<br/>修 CI 失败、解冲突、回应反馈]
    C --> D{Claude Approvals<br/>按 .claude/approvals.yml 判断}
    D -->|策略允许的常规改动| E[Claude 批准，等待合并]
    D -->|需要人工的场景| F[转交指定的人工审批]
    E --> G[按分支保护规则合并]
    F --> G
```

![三件套流水线示意图：审查、修补、批准三个环节依次衔接（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-claude-ship-20261125-01.png)

*示意图。Code Review 只评论，PR Steward 只修不批，批准的决定权在策略文件手里。*

这个分工值得注意：三个 Agent 里只有 Claude Approvals 能点批准，而且它的批准也不是自由裁量——必须符合团队写在仓库里的策略。PR Steward 每次推送后都会留言说明自己改了什么、怎么撤销，开发者随时可以用 `@claude` 追加指令，或用 `@claude stop` 让它停手。

## 开发者入口：一条 /ship 命令

对个人开发者来说，入口就是 Claude Code 里新增的 `/ship` 命令：

```bash
# 在 Claude Code 里，改动 ready 之后
/ship
```

Claude 会推送改动、开 PR、审查这次变更，并跟进反馈和失败的检查，直到 PR 达到可合并状态。最终能不能合并，仍取决于开发者的权限和仓库的分支规则。`/ship` 正在 Claude Code CLI 与桌面应用中逐步开放，按 Anthropic 文档的要求，需要 Claude Code 2.1.330 或更高版本，配合 GitHub CLI 2.63+ 与 Git 2.38+。

` /ship` 的计费按常规 Claude Code 用量算。仓库级自动运行则是另一套计费：按 token 计费，管理员可以给 Code Review 和 PR Steward 设支出上限；Claude Approvals 本身没有基础费用，但策略里用到的分类器按 token 计费，用 Claude 审查结果做判断条件的策略即使在 observe 模式下也会产生 Code Review 的费用。

## 团队入口：一个 YAML 文件就是审批策略

团队管理员按仓库开启 Code Review 与 PR Steward，Claude Approvals 则在默认分支上出现策略文件后启动。策略文件是仓库根目录下的 `.claude/approvals.yml`，Anthropic 建议先以 observe 模式跑起来，建立信心后再把它设为分支保护的必需检查。

下面是一份可直接起步的 observe 模式策略，思路来自 Anthropic 官方的入门示例：常规改动在 Code Review 通过后由 Claude 批准、只需一名人工；改动策略文件本身则始终要两个人。

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "常规改动：Code Review 通过后，Claude 批准，只需一名人工"
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - if: "claude/code_review = pass"
        verdict: { claude: approves, seats: 1 }
  - purpose: "改动审批策略本身：始终需要两名人工"
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

Anthropic 把它形容为「更聪明的 CODEOWNERS 文件」：规则按路径匹配改动文件，还能结合 PR 事实（如改动行数、发起人）和分类器做判断。内置分类器有 `claude/code_review` 和 `claude/diff`，自定义分类器放在 `.claude/classifiers/` 下，用自然语言提问得到标签，再由规则引用。策略文件的改动本身也被保护：改动它通常需要一个真人签字，而且只有拥有仓库写权限的账号才计入审批席位。

![审批策略像一道关卡：observe 模式先观察，enforce 模式才真正放行（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-claude-ship-20261125-03.png)

*示意图。Anthropic 建议先 observe 模式跑一段时间，确认判断符合预期后再切到 enforce。*

## 先在自己团队跑出的数据

Anthropic 没有只讲概念，而是先报了 Claude Code 团队自己的使用结果：在 Claude 的审查作为多层流程其中一环的前提下，团队合并的 PR 数量从 6 月到 9 月翻了一倍多，而被回滚的 PR 占比下降了 40% 以上。

官方博客还讲了一个具体例子：一位产品经理读到用户反馈，说 Analytics API 文档让人误以为 Admin 密钥能拉取 Pro 与 Team 的用量数据。他和 Claude Tag 讨论了方案与取舍，由它开了修复 PR；Code Review 没有发现阻塞问题，一位文档审阅者签字后，Claude Approvals 通过，修复当晚就合并了。反馈、讨论、开 PR、审查、批准，同一天走完——这正是 Claude Ship 想卖的场景：非工程师也能发起改动，剩下的流程由 Agent 接力。

## 费用、可用范围与限制

- **面向谁**：Claude Team 与 Enterprise 计划，GitHub 仓库。符合条件的 Enterprise 组织可在 2027 年 1 月 15 日前申领至少 1 万美元的 Claude Ship 额度，需在申领后 30 天内使用。
- **不适用**：启用 Zero Data Retention、HIPAA 配置或客户自管加密密钥的组织。
- **计费**：按 token 计费，费用取决于覆盖的 PR 数量与规模、审查档位、审查频率和 PR Steward 的工作量。
- **控制手段**：管理员按仓库选择审查档位与触发时机、设每月支出上限、从 observe 模式起步；与现有分支保护和必需检查共存。

需要提醒的一点来自 The Decoder 的报道：PR Steward 默认没有支出上限，团队需要自己设置预算。官方博客只说管理员「可以」设上限，没有说默认就有。对于要给全队 PR 打开自动修复的团队，先把预算这件事落到纸面上再开开关，是更稳妥的顺序。

![/ship 命令示意图：从本地改动到 PR 获批，一条命令串起全程（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-claude-ship-20261125-02.png)

*示意图。/ship 把推送、开 PR、审查、跟进反馈串成一条命令。*

## 接下来看什么

Claude Ship 真正的考验不在发布当天，而在团队敢不敢把批准权交给它。Anthropic 自己也留了口子：官方博客明确写着，Claude Ship 用的是 AI，「可能遗漏 bug、安全漏洞或其他问题」。批准从来不等于背书，分支保护、必需检查和人工抽查仍然是最后一道防线。

有三件事值得继续跟踪。

第一，observe 模式的实际误判率。策略写得再漂亮，也要看它在真实 PR 上会不会把该拦的放过去、把不该拦的卡住。Anthropic 建议先观察再强制，这个观察期的长短，取决于每个团队自己的容忍度。

第二，成本账本。按 token 计费的审查加自动修复，对 PR 量大的团队是一笔持续支出。1 万美元额度的申领窗口到 2027 年 1 月 15 日，额度用完之后的续费价格，会决定它到底是效率工具还是奢侈品。

第三，同行的跟进。PR 审查与自动修复是各家 Agent 厂商都在做的方向，Claude Ship 把「批准」这一步也产品化了——谁先把策略驱动的批准做稳，谁就先拿到了团队工作流里最关键的一环。

## 参考来源

- Anthropic，《[Introducing Claude Ship](https://claude.com/blog/introducing-claude-ship)》，2026 年 11 月 23 日，一手发布：三组件分工、/ship 命令、费用与可用范围、团队自用数据。
- AIHOT 事件页，《[Anthropic 发布 Claude Ship 测试版，自动审查并批准 PR](https://aihot.news/story/9474636b-5271-405b-91d7-b469bdf1aa8f)》，18 篇报道、13 个信源的时间线汇总。
- The Decoder，《[Anthropic 推出 Claude Ship beta，AI 智能体可自主审查、修复并审批 PR](https://aihot.news/items/f9j5sn8oacg4jjy5ajb9vu6r5)》，2026 年 11 月 24 日，含 PR Steward 默认无支出上限的提醒。
- TechCrunch，《[Anthropic 发布 Claude Ship，让 AI Agent 审查、修复并审批代码变更](https://aihot.news/items/mlop8hozs26imcfjayymd6vn9)》，2026 年 11 月 24 日。
