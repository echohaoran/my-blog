---
title: 谷歌Kotlin版ADK支持端侧AI，Android应用如何接入智能体
published: 2026-09-28
updated: 2026-09-28
category: 企业AI
series: AI应用观察
lang: zh-CN
draft: false
description: 谷歌发布Kotlin版ADK 1.0，支持Android与JVM应用构建可恢复的AI智能体，并可组合端侧和云端模型。了解它适合哪些团队、需要多少开发投入，以及敏感操作的确认边界。
image: https://images.echohaoran.top/my-blog/article-covers/2026-09-28/Kotlin-ADK/cover-wide-79a22757e6c5.png
image_portrait: https://images.echohaoran.top/my-blog/article-covers/2026-09-28/Kotlin-ADK/cover-portrait-2c66eef12055.png
image_square: https://images.echohaoran.top/my-blog/article-covers/2026-09-28/Kotlin-ADK/cover-square-696521b6ac10.png
wechat_cover: https://images.echohaoran.top/my-blog/article-covers/2026-09-28/Kotlin-ADK/cover-wechat-1410x600-9e3493f281a3.png
tags: [Google ADK, Kotlin, Android, 端侧AI, 智能体]
source_url: https://www.infoq.cn/article/sQV4EomjPP0J3hM3lyF9
---

手机应用里的 AI 功能不一定每次都要把请求送到云端。谷歌发布 Kotlin 版 Agent Development Kit（ADK）1.0，帮助 Android、Kotlin 和 JVM 服务端开发者构建 AI 智能体，并组合设备端与云端模型。<strong>这是一套给开发团队用的开发框架，不是用户安装后就能直接使用的新手机助手。</strong>

Kotlin ADK 提供原生 Kotlin 接口，可用来安排智能体步骤、调用工具、保存会话和管理记忆。它基于 Kotlin Multiplatform，能够运行在 Android 设备和 JVM 服务端；开发者也可以选择不同模型、会话服务和记忆存储，不必锁定单一后端。

新版可以让一个智能体把子任务交给其他智能体，也支持压缩上下文、总结多轮对话，并暂停、保存和恢复会话。开发者可用注解声明工具，KSP 在编译阶段生成函数说明，减少运行时反射。工具若可能造成实际影响，例如转账，可配置为执行前必须由用户确认。

Android 应用还可使用 Room 保存会话、用 AppSearch 建立可查找的记忆，并访问设备文件。端侧推理目前支持 LiteRT-LM 和 ML Kit；其中 ML Kit 仍在测试阶段。需要云端能力时，ADK 可连接 Firebase AI Logic。谷歌称 Kotlin ADK 已开源，支持 Java 互操作。

## 手机上的AI能做什么

![移动工程师在Android设备上测试AI智能体工作流](https://images.echohaoran.top/my-blog/article-illustrations/2026-09-28/Kotlin-ADK/illustration-01-61b517274fec.png)
*端侧与云端模型可按任务需求协同，但设备和权限边界仍需评估。*

对做 Android 应用的企业来说，Kotlin 版框架减少了在现有应用里引入智能体逻辑时的语言切换。比如服务人员在外巡检时，应用可以在设备上整理用户已授权的现场记录，网络恢复后再把需要复杂模型处理的内容交给云端。<u>这是基于框架能力的应用设计示例，不代表谷歌已经提供了现成巡检产品。</u>

端侧处理可以减少部分数据离开设备的需要，也能在网络不稳定时保留有限功能；具体能否离线运行，取决于所选模型大小、设备性能和应用设计。若遇到复杂问题，云端模型仍可能更合适。团队需要明确哪些数据在本地保存、何时上传、用户如何撤回授权，以及端侧模型不足时应用如何提示。

会话暂停和恢复适合需要跨页面或跨时间继续的任务。工具调用前确认，则可让应用在提交订单、发送消息或修改资料前停下来请用户核实。<strong>涉及支付、对外承诺或重要资料修改时，确认界面应清楚展示将执行的动作，不能只弹出一个含糊的“允许”按钮。</strong>

## 采用前先看团队与设备条件

![移动开发团队在多种设备上检查智能体运行条件](https://images.echohaoran.top/my-blog/article-illustrations/2026-09-28/Kotlin-ADK/illustration-02-1d8cd1e8345e.png)
*先用目标设备验证速度、内存和网络适配，再决定是否扩大试点。*

这项发布主要面向已有 Android 或 Kotlin 工程团队。团队需要接入模型服务、整理应用数据权限，并测试不同设备上的速度、内存与网络表现。对于没有应用开发能力的小企业，暂时不能仅凭该框架直接获得端侧 AI 功能；它更可能由软件供应商集成到既有产品中。

ML Kit 接入仍处测试阶段，端侧能力也受具体手机和模型限制。项目应先选一个低风险、用户能够核对结果的任务试做，例如搜索本地资料或生成服务记录草稿；涉及付款、医疗建议、法律承诺和正式发送的信息，必须由用户确认。<u>若现成应用已经能稳定满足需求，为了“加上智能体”重做客户端，可能增加维护成本而没有明确收益。</u>

公开报道说明了框架提供的功能，没有给出各类手机的实际性能、端侧模型成本或企业项目的部署周期。这些信息要由开发团队按目标设备和业务场景测试，不能把框架支持写成所有机型都能流畅运行。

**消息参考来源**
- InfoQ 中文｜[谷歌 Kotlin 版 ADK 实现与 Python 版功能对齐，支持端侧 AI](https://www.infoq.cn/article/sQV4EomjPP0J3hM3lyF9)
- Google Developers Blog｜[Announcing ADK for Kotlin 1.0: Building production-ready AI agents in Kotlin, Android, and beyond](https://developers.googleblog.com/announcing-adk-for-kotlin-10-building-production-ready-ai-agents-in-kotlin-android-and-beyond/)
