---
title: "GitHub正在变成AI代码垃圾场：一半新代码是AI写的，但质量在崩塌"
published: "2026-06-25T23:51:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260625_5.png"
tags:
  - "News"
---

## curl关掉了漏洞赏金

![curl关掉了漏洞赏金](https://images.echohaoran.top/my-blog/xh_illust_20260625_github_1.png)

2026年初，curl项目宣布关闭漏洞赏金计划。原因不是缺钱，而是AI生成的报告太多，真正有效的不到5%。维护者Daniel Stenberg在邮件列表里说，每天收到几十份AI写的安全报告，每份都看起来像模像样，但绝大部分是幻觉。他花在筛选垃圾报告上的时间，已经远超处理真实漏洞的时间。

这不是孤立事件。Ghost平台直接禁止AI提交的PR，Tailscale关闭了所有外部PR通道，理由一致：AI生成的代码噪音淹没了真正有价值的贡献。GitHub官方甚至开始开发一个"PR Kill Switch"功能，让仓库主人一键关闭所有PR提交。

## 一半新代码，一种新常态

![一半新代码 一种新常态](https://images.echohaoran.top/my-blog/xh_illust_20260625_github_2.png)

GitHub的统计数字很惊人：平台上已经有6.3亿个仓库，几乎一半的新提交代码是AI生成的。开发者对AI代码的信任度从77%暴跌到60%。

但最让人不安的数据来自卡内基梅隆大学的研究。他们发现GitHub上有600万个假星星，Socket团队又追踪到37万颗"修复星星"——那些看起来在修bug的commit，实际是诈骗活动的一部分。AI不仅写代码，还在刷假数据、制造虚假活跃度、伪造项目热度。

这个系统正在自我毒化。AI模型训练时从GitHub抓取代码，抓到的代码里越来越多是之前的AI写的。质量螺旋式下降，模型越新，输出越差。GitHub慢慢变成一个AI互喷代码的闭环池。

## AI代码的安全黑洞

![AI代码的安全黑洞](https://images.echohaoran.top/my-blog/xh_illust_20260625_github_3.png)

GitLab的安全团队做过对比测试。AI生成的代码比人类写的多出1.7倍的关键安全漏洞。45%的AI代码直接带有OWASP Top 10中列出的漏洞类型。这意味着每两行AI代码里，几乎就有一行存在已知的安全风险。

更讽刺的是开发者的自我认知。一项对照研究发现，使用AI辅助的开发者完成任务的速度比不用AI的人慢19%，但他们自己觉得快了20%。代码写得越多，修复越慢，自我感觉越良好。这种元认知失调正在让生产线上的问题被系统性忽视。

63%的开发者说，修复AI写的有问题代码，比从头自己写一遍还要费时间。AI没在替你干活，它只是在替你制造额外的工作量。

## 当工具变成了废墟

![当工具变成了废墟](https://images.echohaoran.top/my-blog/xh_illust_20260625_github_4.png)

GitHub有6.3亿个仓库。一半的新代码是AI写的。信任在崩塌，漏洞在堆积，假数据在膨胀。

这件事真正的麻烦在于，我们没法退回去了。开发者已经习惯了让AI帮忙生成代码、写测试、补注释。没有AI，生产效率反而下降。但全盘接受AI输出的代码，质量又在肉眼可见地滑坡。

curl的Daniel Stenberg在关掉漏洞赏金后写了一句很简单的话："I don't have time to review AI hallucinations anymore。"

他没有解决方案。没有人有。

*来源：Hacker News*
