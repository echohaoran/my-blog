---
title: "Claude-Code泄露"
published: 2026-04-08
category: "资讯"
lang: "zh"
draft: false
tags:
  - "News"
  - "选题"
---

# Anthropic Claude Code源码泄露：一次紧急维权，误伤了8100个无辜仓库

**作者：多多来报**
**日期：2026-04-02**

---

## 一个Bug，让Claude Code的源码"裸奔"了

2026年3月的某一天，AI开发者社区发现了一件大事：**Anthropic旗下最受欢迎的产品之一Claude Code的源代码，被意外泄露在了最新版本发布包中**。

消息一出，开发者社区沸腾了。Claude Code是Anthropic推出的AI编程辅助工具，因其强大的代码生成与调试能力，在开发者圈层中拥有极高口碑。如今源码意外流出，GitHub上迅速涌现出大量包含泄露代码的仓库，开发者们如获至宝，疯狂研究Anthropic究竟是如何训练和调优驱动Claude Code的底层大模型（LLM）。

Anthropic很快意识到了问题的严重性，迅速采取行动。

## 紧急维权：一次DMCA takedown，误伤了8100个仓库

Anthropic依据美国**《数字千年版权法》（DMCA）**，向GitHub发出了正式的下架通知（takedown notice），要求GitHub移除所有包含泄露源码的仓库。

然而，这一次紧急维权行动，成了一场"误伤"事件。

据GitHub的公开记录，Anthropic的这份DMCA通知最终执行到了**约8100个代码仓库**——包括大量**与泄露源码无关的合法项目**。许多开发者愤怒地发现自己辛苦维护的开源项目，仅仅因为某种关联性（可能是fork关系或关键词匹配），被一并移除。

受影响的开发者纷纷在X（原Twitter）上发声，表达不满。

## Anthropic道歉：这是个"意外"

Anthropic Claude Code负责人**Boris Cherny**随后在X上公开承认：**这次大规模下架并非有意为之，已撤回除原始泄露仓库之外的所有通知。**

Anthropic发言人也对TechCrunch表示："被下架的仓库是原始泄露仓库的fork网络的一部分，因此下架通知的影响范围超出了预期。我们已撤回除原始仓库之外的所有通知，GitHub也已恢复了受影响fork的访问权限。"

简言之：Anthropic的本意是精准打击一个泄露源头，但由于GitHub的fork网络高度关联，DMCA通知沿着"fork链"自动扩散，最终伤及了大量无辜项目。

## 开源社区的"次生灾害"：信任裂痕

这起事件引发了开源社区的广泛讨论。核心争议点在于：

**DMCA作为版权保护工具，是否适用于AI时代的新型代码分发模式？**

Claude Code作为Anthropic的商业产品，其底层模型的训练方法、Prompt设计、工具调用框架等，对竞争对手和研究者具有极高的商业价值。当源码意外泄露，Anthropic有权通过法律手段维权——这一点没有争议。

但问题在于：**AI产品的源码与开源社区的fork生态高度交织，一次"精准打击"的技术失误，就可能让大量合法开发者受到牵连。**

更微妙的是，Anthropic目前正在筹备IPO。这类"源码泄露+维权失误"的组合拳，对公司声誉和合规形象而言，无疑是一记重击。正如TechCrunch在报道中所言：**"Leaking your source code as a public company? You better believe there's a shareholder lawsuit coming."**（在准备上市期间源码泄露？等着吃股东诉讼吧。）

## 事件时间线

| 时间 | 事件 |
|---|---|
| 2026年3月某日 | Claude Code发布包中意外包含源码 |
| 2026年3月31日 | 开发者社区发现并大量传播，GitHub出现大量相关仓库 |
| 2026年3月31日 | Anthropic发出DMCA takedown通知 |
| 2026年3月31日 | 约8100个仓库被下架，含大量非目标仓库 |
| 2026年4月1日 | Boris Cherny公开承认失误，撤回非目标通知 |
| 2026年4月1日后 | GitHub逐步恢复受影响仓库的访问 |

## 结语：AI时代的版权困局

Claude Code源码泄露事件，折射出AI时代一个尚未被充分讨论的命题：**当AI产品的边界越来越模糊（代码=产品=工具=开源生态），传统的版权保护机制能否适应新的现实？**

Anthropic的这次"误伤"，或许将成为AI行业完善DMCA执行流程的一个重要节点——毕竟，在AI代码生态日益繁荣的今天，谁也不希望下一次"精准打击"，变成另一场8100个仓库的"无差别伤害"。

---

**原文链接**：https://techcrunch.com/2026/04/01/anthropic-took-down-thousands-of-github-repos-trying-to-yank-its-leaked-source-code-a-move-the-company-says-was-an-accident/
