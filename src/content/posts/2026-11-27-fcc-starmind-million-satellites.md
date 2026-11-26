---
title: FCC 批准 SpaceX 部署至多 100 万颗 AI 卫星：批的是备用测控频谱，但 2040 年前要发完
published: '2026-11-27T07:00:00+08:00'
updated: '2026-11-27'
category: 资讯
series: 资讯
draft: false
tags:
- SpaceX
- Starmind
- 轨道数据中心
- FCC
- 出口管制
- AI 基础设施
lang: zh-CN
description: 11 月 25 日，FCC 空间局发布 DA 26-1273，批准 SpaceX 的 Starmind 轨道数据中心星座至多 100 万颗卫星。批文本身只授权备份与应急测控的两段 Ka 频段，主通信走光星间链路；卫星 500–1,002 公里、分六组壳层，里程碑压在 2033 到 2040 年之间，过期作废。SpaceX 想用"坟墓轨道"处置 600 公里以上卫星的豁免被推迟，Amazon、Viasat、美国天文学会的否决申请全部被驳回。
source_urls:
  - https://docs.fcc.gov/public/attachments/DA-26-1273A1.pdf
  - https://www.fcc.gov/document/fcc-authorizes-1-million-satellites-data-centers-space-0
  - https://nvidianews.nvidia.com/news/spacexai-adopts-nvidia-vera-cpu-to-accelerate-agentic-ai-at-massive-scale
  - https://www.theregister.com/off-prem/2026/08/25/spacex-claims-it-will-put-a-vera-rubin-nvl72-rack-scale-system-into-orbit-next-year/5292067
  - https://sdup.esoc.esa.int/discosweb/statistics/
  - https://www.spacex.com/spacexai/starmind
image: https://images.echohaoran.top/my-blog/cover-wide-starmind-million-20261127.png
image_portrait: https://images.echohaoran.top/my-blog/cover-portrait-starmind-million-20261127.png
image_square: https://images.echohaoran.top/my-blog/cover-square-starmind-million-20261127.png
image_wechat: https://images.echohaoran.top/my-blog/cover-wechat-starmind-million-20261127.png
---

2026 年 11 月 25 日，美国联邦通信委员会（FCC）空间局发布一份 29 页的备忘录意见与授权书（文号 DA 26-1273），批准 SpaceX 的 Starmind 星座：**至多 100 万颗低轨卫星，作为在轨数据中心运行**。

这是 FCC 第一次为一整套"AI 卫星星座"发牌，数量级也确实惊人——SpaceX 目前在天上的星链约 1.1 万颗。但把批文读完会发现，它批准的东西比标题克制得多：**只授权了备份与应急测控用的两段 Ka 频段**，主通信走光星间链路；100 万颗是上限，不是计划；而且到期发不完，整份授权直接作废。

| 项目 | 批文写的 |
| --- | --- |
| 授权对象 | Space Exploration Holdings LLC（SpaceX），呼号 S00798，案卷 SAT-LOA-20260108-00016 |
| 卫星数量 | 至多 1,000,000 颗 NGSO（非静止轨道） |
| 轨道 | 500–1,002 公里，每层 50 公里厚，30° 与太阳同步倾角 |
| 频率 | 仅备份/应急测控：18.8–19.3 GHz（星→地）、28.6–29.1 GHz（地→星） |
| 结论 | GRANTED-IN-PART / DEFERRED-IN-PART，附 11 项条件 |
| 签署 | FCC 空间局首席 Courtney Reinhard，2026 年 11 月 25 日生效 |

## 批的是频谱，而且是"最后手段"的频谱

这一点最容易被标题盖住。批文写得很明确：SpaceX 申请的只是**备份和应急遥测、跟踪与指令（TT&C）**的无线电许可。Starmind 卫星平时不与地面用 Ka 频段说话，而是靠光星间链路，和既有的一代、二代星链星座连起来，再落到已经获批的网关地球站。

FCC 甚至专门写了一句常识判断：光链路同时大面积故障、逼得 100 万颗卫星一起开 Ka 频段的概率很低，所以"一百万颗同时干扰其他系统"的担心不成立。

代价是这份频段授权没有任何保护：非保护、不干扰，不能向其他运营者主张免受干扰，一旦收到有记录的有害干扰报告就得立刻停用该操作；星→地那段 18.8–19.3 GHz 还属于美国联邦业务的主要划分，SpaceX 必须先和可能受影响的联邦机构完成协调，才能在那一频段工作。为此 FCC 顺手豁免了频率划分表——等于承认"按现行划分，这个用法本来不合规"，只是在这个案子里放行。

## 六组壳层，一层 50 公里

批文给出的标称轨道不是一句"低轨"就完了，而是六组具体的高度与倾角：

| 壳层 | 高度（公里） | 倾角 |
| --- | --- | --- |
| 1 | 550–568 | 26–32° |
| 2 | 565–585 | 97.7°（太阳同步） |
| 3 | 686–718 | 30° |
| 4 | 707–744 | 97.2°（太阳同步） |
| 5 | 946–978 | 30° |
| 6 | 967–1,002 | 99.4°（太阳同步） |

太阳同步倾角是为了让卫星几乎一直晒得到太阳——这是"太空数据中心"整套逻辑的起点：绕开地面的电网、土地和散热限制，用连续的太阳能给机架供电，再把废热辐射进真空。

## 里程碑：发不完就作废

真正有约束力的是第 10 项条件。FCC 豁免了旧的第 25.164 条部署里程碑和第二十五条的保证债券要求，改用今年 7 月"太空现代化"新规里的时间表；SpaceX 原本申请的是彻底豁免里程碑，后来自己撤回，换成这套新表。新表是这样：

| 截止日 | 必须完成 |
| --- | --- |
| 2033 年 11 月 25 日 | 部署并运行 1 颗 |
| 2035 年 11 月 25 日 | 部署 10%（10 万颗） |
| 2038 年 11 月 25 日 | 部署 50%（50 万颗） |
| 2040 年 11 月 25 日 | 部署完剩余全部 |

没做到，授权自动失效（null and void）。执照期 15 年，从 SpaceX 向 FCC 证明首颗卫星入轨、运行符合条件的那天凌晨 3 点（美东时间）开始算，并且要在 5 个工作日内报备。

```mermaid
flowchart LR
    A[2026-11-25<br/>FCC 发牌] --> B[首颗入轨并认证<br/>15 年执照期起算]
    B --> C[2033<br/>1 颗]
    C --> D[2035<br/>10 万颗]
    D --> E[2038<br/>50 万颗]
    E --> F[2040<br/>100 万颗]
    F --> G[期满]
    C -.未达标.-> H[授权作废]
    D -.未达标.-> H
    E -.未达标.-> H
    F -.未达标.-> H
```

同时被豁免的还有"处理轮次"规则（第 25.156、25.157 条）。换句话说，SpaceX 在这个频段上**没有优先权**，必须保护此前各轮已获批的运营者，也得和未来进入者协调——FCC 用这个来回应"这是不是频谱囤积"的质疑。

## 没批的那一半：卫星怎么死，还没定

批文标题里的 "DEFERRED-IN-PART" 指的就是这件事。按现行规则，2,000 公里以下结束任务的卫星必须在大气层中再入烧毁，且在任务结束 5 年内完成。SpaceX 想放宽：600 公里以上的卫星允许送进"坟墓轨道"或日心轨道。

FCC 的回答是：**信息不足，暂不批**。在部署任何"不经大气再入处置"的卫星之前，SpaceX 必须另交一份修改申请，附完整的碎片减缓方案。600 公里以下的方案则被认为符合规则。

另外还有一条常被忽略的持续义务：每半年交一次报告（每年 1 月 1 日、7 月 1 日），内容包括这段时间的交会事件数、因此做过规避或协调的次数、被停止运行或从部署清单里剔除的卫星数、再入数、在轨总数与轨道参数、以及实际用过 Ka 频段的卫星数。这是一份持续可查的账。

## 三家反对，全部被驳回

申请公示后收到了大量意见，其中三份正式的否决申请来自 Amazon 的 Kuiper Systems（Amazon Leo）、Viasat 和美国天文学会（AAS）。批文最后一句是：三份否决申请**全部 DENIED**。

FCC 的处理方式是划边界：

- **无线电干扰**：靠"非保护、不干扰"加联邦协调解决，认为没有具体技术证据支持"一百万颗同时干扰"。
- **轨道碎片与拥堵**：认为 600 公里以下方案合规，600 公里以上的问题留到修改申请再谈；并明确说现行规则**没有对空间电台数量设上限**，拒绝在个案里造一条"事实上的规则"。
- **光学天文与热红外**：AAS 担心大规模废热抬高红外背景。FCC 说这属于非无线电影响，不在其审查范围；SpaceX 承诺与国家科学基金会协调，FCC 认为这就够了，不再加条件。
- **环境审查**：依据今年 10 月的 NEPA 令，FCC 认为许可空间活动不构成"重大联邦行动"，不要求进一步环境审查；发射的环境影响归 FAA 管。
- **可行性本身**：有人在意见里质疑轨道数据中心散热难、比地面数据中心效率低、经济上不成立。FCC 的回应很直接——这些不属于国会给它的无线电监管职责，"在很多情况下，这些意见是想用政府的判断替代申请人和私营企业的判断"。

换句话说，**这份批文没有对"100 万颗是否现实"做任何技术或经济评估**。它评的是频谱会不会打架。

## 算一笔账：100 万颗有多重，要发多少次

首代 Starmind 卫星（AI1）的算力来自 NVIDIA 的 Vera Rubin NVL72 机架级系统，这是英伟达 8 月 24 日新闻稿确认的。The Register 转述英伟达的数据：一个 NVL72 机架连机柜约 1,800 公斤，功耗约 120 千瓦；SpaceX 公布的 AI1 设计是 210 千瓦太阳能阵列加液冷散热器，把热辐射进真空。

拿这些公开数字做个下限算术（卫星总质量 SpaceX 尚未公布，所以只能算下限）：

- **重量**：100 万颗 × 1.8 吨 = 至少 180 万吨。ESA 空间环境统计（11 月 17 日更新）说，目前地球轨道上全部人造物体总质量"超过 1.76 万吨"。差两个数量级，约 100 倍。
- **数量**：ESA 记录自 1957 年以来总共把约 28,840 颗卫星送入轨道，仍在轨约 19,770 颗，仍在工作约 15,800 颗；空间监视网络长期编目跟踪的物体约 47,380 个。100 万颗是这个编目数字的约 21 倍。
- **发射**：按猎鹰 9 号低轨 22.8 吨运力算，至少 7.9 万次；按星舰用户指南写的"低轨逾 100 吨"算，至少 1.8 万次。而星舰截至 11 月 13 日总共飞了 15 次（10 次成功、5 次失败），第 14 次才第一次部署业务载荷。

这些数字不是用来否定计划，而是说明约束在哪：**频谱这一关过了，瓶颈整体搬到了运力、在轨散热、避碰和再入**。100 万颗如果真按批文时间表推进，等于把过去七十年人类送入轨道的卫星总数再翻三十多倍，而这些卫星的寿命、失效方式和再入时的金属蒸发，FCC 目前只对 600 公里以下那部分给了结论。

## 接下来盯什么

- **FAA 的发射许可**：FCC 这一份是空间电台与频谱授权，不等于发射许可，也不等于星舰的复用许可。
- **首颗 AI1 的发射与认证**：15 年执照期从认证那天起算，这是整张时间表的起点。
- **600 公里以上的处置修改申请**：不交这份，高壳层基本动不了。
- **半年度报告**：第一个报告期结束后，会第一次出现可核对的交会与再入数字。
- **Amazon、Viasat、AAS 是否上诉**：批文 30 天内 SpaceX 可以拒接受条件，反方向则要看这三家是否走司法途径。

一句话总结：这是一次**监管上的提前放行**——把天花板抬到 100 万颗，同时把最难的处置问题留成待办。批文能证明的只有一件事：在美国，给在轨 AI 数据中心发牌照这一关，已经通了。

![示意图：FCC 授权文件与频谱许可的关系](https://images.echohaoran.top/my-blog/illus-starmind-million-20261127-01.png)

*示意图。批文授权的是卫星与地面站之间的备份测控链路，主数据走的是卫星之间的光链路。*

![示意图：六组轨道壳层从 500 公里铺到 1,002 公里](https://images.echohaoran.top/my-blog/illus-starmind-million-20261127-02.png)

*示意图。壳层每层 50 公里厚，倾角混合了 30° 与太阳同步两类，目的是让卫星尽量长时间处于日照中。*

![示意图：在轨机架的重量与地球轨道现有物体总量的对比](https://images.echohaoran.top/my-blog/illus-starmind-million-20261127-03.png)

*示意图。即便只按机架本身 1.8 吨计，100 万颗的总质量也约为当前在轨全部物体总质量的 100 倍。*

## 参考来源

1. [FCC DA 26-1273：SpaceX 轨道数据中心系统备忘录意见与授权书（PDF）](https://docs.fcc.gov/public/attachments/DA-26-1273A1.pdf)
2. [FCC：FCC Authorizes 1 Million Satellites for Data Centers in Space（新闻稿页）](https://www.fcc.gov/document/fcc-authorizes-1-million-satellites-data-centers-space-0)
3. [NVIDIA 新闻稿：SpaceXAI Adopts NVIDIA Vera CPU（2026-08-24）](https://nvidianews.nvidia.com/news/spacexai-adopts-nvidia-vera-cpu-to-accelerate-agentic-ai-at-massive-scale)
4. [The Register：SpaceX claims it will put a Vera Rubin NVL72 rack-scale system into orbit next year](https://www.theregister.com/off-prem/2026/08/25/spacex-claims-it-will-put-a-vera-rubin-nvl72-rack-scale-system-into-orbit-next-year/5292067)
5. [ESA Space Environment Statistics（2026-11-17 更新）](https://sdup.esoc.esa.int/discosweb/statistics/)
6. [SpaceX：Starmind 项目页](https://www.spacex.com/spacexai/starmind)
7. [AIHOT 选题条目（仅作线索，关键数字已回一手来源核对）](https://aihot.news/items/oysonctc1s0cizth9lunf32y5)

*本文数字以 FCC 批文原文为准；ESA 与运力数字用于量级对比，属公开数据推算，卫星实际质量未公布。文中配图为示意图。*
