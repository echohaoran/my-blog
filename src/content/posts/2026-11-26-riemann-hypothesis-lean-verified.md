---
title: 黎曼猜想的 Lean 证明被社区认证：1700 万行代码、5 个定理、122 小时交叉验证，但没有数学家通读
published: '2026-11-26T16:00:00+08:00'
updated: '2026-11-26'
category: 资讯
series: 资讯
draft: false
tags:
- 黎曼猜想
- Lean
- 形式化验证
- Mathlib
- AI4Math
- Anthropic
lang: zh-CN
description: 11 月 20 日，Anthropic 数学家 Levent Alpöge 以约 1700 万行 Lean 代码发布黎曼猜想与 Dirichlet L 函数广义黎曼猜想的证明，没有配套论文。次日 Lean FRO 与 Mathlib 社区发表联合声明，按四项标准认证陈述与证明都正确；MIT 的独立检查跑完了 175,187 个模块、61.5 GB 证明导出，单线程内核复核耗时 48 小时。11 月 25 日又出现 7.6 万行的紧凑版。但检查者明确写道：只有机器检查，没有数学家通读。
source_urls:
  - https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
  - https://math.mit.edu/~drew/grh/
  - https://math.mit.edu/~drew/shortgrh/
  - https://github.com/lsernau/grh-lean
  - https://alpo.ge/remark.pdf
  - https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
image: https://images.echohaoran.top/my-blog/cover-wide-riemann-lean-20261126.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-riemann-lean-20261126.png
image_square: https://images.echohaoran.top/my-blog/cover-square-riemann-lean-20261126.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-riemann-lean-20261126.png
---

2026 年 11 月 20 日，在 Anthropic 工作的数学家 Levent Alpöge 公布了一份黎曼猜想的证明——不是论文，而是一个约 1700 万行代码的 Lean 4 库。第二天，Lean FRO 与 Mathlib Initiative 发表联合声明，**认证陈述与证明都正确**。11 月 25 日，Anthropic 研究员 Luke Sernau 与同事及 Claude 又发布了同一组定理的精简版：可读版约 30 万行，紧凑版约 7.6 万行。

这件事的看点不是"AI 证明了黎曼猜想"这句话本身，而是围绕它长出来的一整套验收流程：几十人独立编译、多个用不同语言写的独立内核复核、专门的比较工具确认"证明的确实是那个定理"。这套流程现在有了可查的记录，而它恰好暴露了一个不太舒服的问题——**机器检查通过，不等于数学界理解了证明**。

## 三天里发生了什么

| 时间（UTC） | 事件 |
| --- | --- |
| 11 月 20 日 | Alpöge 在 alpo.ge/remark.pdf 发布声明，并把 Lean 源码分 14 个分卷放在同一站点；社区仓库 leanprover-community/riemann-hypothesis 当天建立，用于清理和归档 |
| 11 月 20–23 日 | MIT 的 Andrew Sutherland 用 Claude Code 组织独立检查：沙箱重建、导出比对、多内核复核 |
| 11 月 21 日 | Lean FRO 与 Mathlib Initiative 联合声明认证，援引四项标准 |
| 11 月 25 日 | Luke Sernau 的 grh-lean 发布精简版；同一天精简版的检查记录上线 |

Alpöge 自己的说法很直白：他相信自己和 Claude 找到了证明，并已在不加假设的情况下完成形式化；他预期"再多一些时间"还能推到扩展黎曼猜想（ERH）。他同时承认论证目前"非常长"，打算之后把它写清楚、讲清楚。

## 机器检查到底在查什么

"Lean 验证过"这句话本身并不构成证明，至少需要过四道关。这是 Lean 社区长期科普的框架，这次联合声明直接引用了它：

```mermaid
flowchart TD
    A[陈述是否正确<br/>与 Mathlib 里的定义一致] --> B[代码能否编译<br/>沙箱内重建]
    B --> C[证明的是不是这个陈述<br/>comparator 比对 Challenge 与 Solution]
    C --> D[是否利用内核漏洞<br/>多个独立内核同时复核]
    D --> E[认证]
    F[AI 生成的代码<br/>可能重定义符号、偷加公理] -.-> C
    G[Lean 内核历史上有过<br/>可靠性 bug] -.-> D
```

第一关是陈述。黎曼猜想的陈述在 Mathlib 里已有定义 `RiemannHypothesis`，社区另加了一个只导入 Mathlib 的文件把它隔离出来，再用 comparator 与 con-leche 的 `--compare` 模式双向比对，确认 Alpöge 库里证明的定理与 Mathlib 的陈述**逐字一致**。这一步专门防"证明了一个看起来像、实际更弱的命题"。

第二关是编译。这一步在沙箱里做：无网络、只可写项目目录，因为没人愿意在本机直接跑几千万行 AI 生成的代码。

第三关是"证明的是对的陈述"。几百万行证明文件里完全可能藏着把 `x^n` 重新定义成别的东西的花招，comparator 就是为此设计的。

第四关是内核。Lean 官方内核历史上出过可靠性 bug，所以这次动用了多个独立实现：Lean 官方内核、Rust 写的 nanoda、形式化验证过的 con-leche 及其 Rust 移植 con-ron、以及 lean4lean。任何一个内核被单独骗过都不算数，要同时骗过全部。

## 这些检查的账单

Sutherland 把每一步的日志都公开了，下面是原始证明的关键数字（时间为 2026 年 11 月）：

| 检查 | 结果 | 代价 |
| --- | --- | --- |
| 全库编译（Lean v4.33.1） | 175,187 个模块零错误 | 20 日 16:43 UTC 完成 |
| 五条主定理的公理依赖 | 只用 `propext`、`Classical.choice`、`Quot.sound` | 环境内无自定义公理 |
| 沙箱重建并导出证明 | 与原发布导出逐字节相同，61,570,595,788 字节 | 21 日 19:32 UTC |
| nanoda（Rust 独立内核） | 接受 | 80 线程 27 分 42 秒 |
| Lean 官方内核 | 接受 | 单线程 48 小时 3 分，峰值 82.6 GiB |
| Lean 偏执模式内核 | 接受 | 单线程 72 小时 20 分，峰值 98.8 GiB |
| lake comparator 全流程 | "Your solution is okay!" | 累计 122 小时 45 分 |
| con-leche / con-ron | 分别接受 146 万条声明 | 64 线程 3 分 15 秒 / 7 分 6 秒 |

这解释了为什么"验证一个证明"也要花一周：不是算力不够，而是每条复核路径都要从头跑一遍，而且单线程内核检查本身就接近三天。

## 精简版：同一组定理，7.6 万行

1700 万行代码能通过检查，但没人能读。Luke Sernau 的 grh-lean 想解决的是可读性：可读版 803 个文件、约 30 万行，紧凑版 794 个文件、约 7.6 万行，用的是 Lean v4.35.0 和指定提交的 Mathlib。两版都在沙箱里编译通过（约 33 分钟），五条定理的公理依赖与原始证明相同，两台机器独立导出逐字节一致，`lake comparator --paranoid` 对两版都给出 "Your solution is okay!"。

有个细节挺能说明规模：可读版的 lean4lean 检查需要 332 GB 内存，超过了检查机上较小的那台，那次运行只能中止、没有结论。也就是说，即使"精简"到 30 万行，某些验证路径仍然要按百 GB 内存来算。

但这份 README 里还有一句更重要的话：**"证明只通过了机器检查……没有任何数学家通读，也没有配套论文。"**

![检查流程示意图：从陈述比对到多内核复核（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-riemann-lean-20261126-01.png)

*示意图。四道关各自独立，任何一道没过，都不能说"这个定理被证明了"。*

## 哪些地方还不能当成定论

把几个容易被混在一起的说法分开：

- **"正确性已认证"有明确范围。** 联合声明认证的是"Mathlib 的黎曼猜想陈述"与"这份 Lean 证明"，依据是上述机器检查，不是数学家逐行阅读。它没有说数学界已经理解了这个论证。
- **没有论文。** 原始发布只有声明页和源码；精简版 README 也写明不带论文。论证的思路、关键引理为什么成立，目前只能从代码和作者自述里拼。
- **功劳归属仍有分歧。** Alpöge 自己写"Claude 在终点线附近远超我"；也有数学家强调这是人机数月深度协作的成果，不能简化成"AI 独立证明"。两边都不否认 AI 参与，分歧在比例与叙事。
- **发布过程有失误，作者本人承认。** 据 The Decoder 等媒体报道，Alpöge 在一篇《Stupid things I did》的说明里承认"关于论证长度的说法只是玩笑"、未清理就公开的代码虽通过验证却充满冗余，并提醒编译成功本身不能证明代码陈述的是正确定理、也没有隐藏假设。这一段本文未找到一手原文，按二手报道处理。
- **"AI 独立完成"是最弱的说法。** 从 remark.pdf 到 grh-lean，参与形式化、清理、检查的人有几十位；把这件事写成"模型自己搞定了"既不准确，也抹掉了这周真正发生的事情。

![多内核交叉验证示意图：三套独立实现同时复核同一份证明（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-riemann-lean-20261126-02.png)

*示意图。不同语言、不同实现的检查器同时接受，才算把"内核可能有 bug"这条风险压下去。*

## 对做 AI 与做工程的人意味着什么

- **形式化验证正在变成一条可复用的流水线。** 沙箱编译、语句隔离、comparator 比对、多内核复核，这套组合已经在费马大定理、纳维–斯托克斯等案例上重复使用。它不依赖具体是哪个模型写的代码，换模型也能用。
- **"通过测试"和"可维护"是两件事。** 1700 万行通过检查、7.6 万行也通过检查，但只有后者可能被人读懂。当 AI 产出规模远超人类阅读能力时，压缩与重构本身就成了关键工作。
- **成本要提前算。** 单线程 48 小时、峰值近百 GB 内存、全流程一百多小时，这不是"跑个 CI"的量级。团队若想把形式化验证放进流程，得先准备好这种机器和时间预算。
- **对数学界，问题变了。** 以前是"这个证明对不对"，现在是"这个证明讲了什么"。联合声明结尾说要期待社区去"解释这些新想法"，这句话其实是承认：认证完成，理解才刚开始。

![规模对比示意图：左侧为海量代码，右侧为等高的精简版本（非软件界面截图）](https://images.echohaoran.top/my-blog/illus-riemann-lean-20261126-03.png)

*示意图。同样的定理、同样的检查结果，代码量差了两个数量级。*

## 参考来源

1. [Lean 社区博客：Lean verification of the Riemann Hypothesis（Lean FRO 与 Mathlib Initiative 联合声明）](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
2. [Andrew Sutherland：原始证明的检查记录](https://math.mit.edu/~drew/grh/)
3. [Andrew Sutherland：精简版证明的检查记录](https://math.mit.edu/~drew/shortgrh/)
4. [lsernau/grh-lean 仓库与 README](https://github.com/lsernau/grh-lean)
5. [Levent Alpöge：remark.pdf](https://alpo.ge/remark.pdf)
6. [Xena：…and the proof is checked in Lean（四项检查的科普说明）](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/)
7. [AIHOT 选题条目（仅作线索，关键数字已回一手来源核对）](https://aihot.news/items/vu6fw8wmrs3xcln4u9gwzf1f4)

*本文数字来自上述一手检查记录；文中配图为示意图，非软件界面截图或论文插图。*
