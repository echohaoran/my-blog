---
title: "2026-08-26 Waymo 自研芯片进入自动驾驶数据链"
published: 2026-08-26
category: "资讯"
lang: "zh"
draft: false
description: "Waymo 公布了面向 Robotaxi 的定制计算系统细节，其中包括采用台积电 5 纳米工艺的自研 ASIC。芯片位于传感器数据进入核心机器学习系统之前的处理环节，性能和安全价值仍需结合功耗、精度与实际运营数据评估。"
image: "https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-cover-20260826.png"
image_portrait: "https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-cover-portrait-20260826.png"
tags:
  - "自动驾驶"
  - "Waymo"
  - "AI芯片"
---

Waymo 8 月 20 日在官方博客公布了车载计算系统的更多细节。TechCrunch 随后报道，Waymo 的新一代 Robotaxi 使用了一款采用台积电 5 纳米工艺的定制 ASIC，官方称其机器学习计算性能超过 1000 TOPS。芯片已经进入 Waymo 新一代车辆的计算系统。

这个数字只代表官方给出的算力指标，不能直接等同于整车性能或安全结果。Waymo 没有在这次公开中完整列出精度、功耗、内存带宽和不同模型下的实测数据，因此外部读者无法仅凭 TOPS 对它与其他自动驾驶平台做出严格比较。

## 芯片位于传感器前端

Waymo 描述的自研芯片主要处理摄像头、激光雷达和雷达产生的原始数据，在数据进入核心机器学习系统之前完成前端计算。新一代车辆搭载多组高保真摄像头，车载计算单元需要在很短时间内处理连续输入，并把可用特征交给后续感知、预测和规划模块。

这种分工可以把专用硬件放在最需要低延迟的环节。芯片可以针对时域降噪、传感器融合和特定神经网络算子进行设计，减少通用处理器承担重复数据搬运的压力。它不能独立完成自动驾驶，车辆仍然需要完整的传感器、模型、冗余计算和安全控制系统。

![Waymo Robotaxi 的多摄像头、激光雷达和雷达数据汇入车载计算单元](https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-section-1-20260826.png)

## 软硬件协同影响芯片设计

Waymo 表示，定制计算系统服务于自动驾驶中的多样化工作负载。自动驾驶模型既包含传统机器学习任务，也包含 Transformer 等新架构，芯片需要在固定功耗和有限车载空间内适配不同类型的算子。

这类设计与数据中心 GPU 的目标不同。车载芯片更关注实时性、稳定供电、散热、长期可靠性和故障处理。Waymo 可以根据自身收集的数据、传感器配置和模型路线确定硬件接口，但这种定制也会提高开发成本，并把后续模型迭代与芯片生命周期绑定得更紧。

![车载 ASIC 在实时降噪、传感器融合和神经网络推理之间分配计算任务](https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-section-2-20260826.png)

## 两套计算引擎承担冗余任务

Waymo 的公开信息还涉及车载计算系统的冗余设计。自动驾驶系统不能依赖单个计算单元持续工作，硬件故障、传感器异常或软件输出异常都需要触发检测和接管机制。双计算路径可以让另一套系统在异常时继续提供判断或进入安全状态。

冗余设计会增加芯片数量、布线、散热和验证工作，也会提高整车系统的成本。它的价值需要通过故障注入、长期运行和真实道路数据验证。厂商公布冗余架构可以说明设计目标，但不能代替监管测试或独立安全评估。

![两套相互监测的车载计算引擎在异常情况下执行快速接管](https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-section-3-20260826.png)

## 自研芯片改变供应链边界

如果自动驾驶公司把部分计算芯片掌握在自己手中，它可以减少对通用加速器供货节奏的依赖，也可以让芯片接口更贴合自家模型和传感器。Waymo 仍然需要晶圆代工、封装、车规验证和供应链管理，自研设计没有消除外部制造依赖。

芯片是否带来更低成本或更高可靠性，还要看量产规模、良率、功耗和维护周期。Waymo 公布了 5 纳米工艺与超过 1000 TOPS 的指标，但尚未提供足够的完整测试数据。行业比较应同时观察每瓦性能、延迟、故障率、模型兼容性和运营结果，不能只比较一个峰值数字。

![自动驾驶芯片从设计、晶圆制造、车规验证到 Robotaxi 量产的供应链](https://images.echohaoran.top/my-blog/ai-news-20260826/waymo-chip-section-4-20260826.png)

## 来源

- [Waymo：A look under our trunk: what's in our compute](https://waymo.com/blog/2026/08/look-under-our-trunk/)
- [TechCrunch：The custom chip driving Waymo's robotaxi ambitions](https://techcrunch.com/2026/08/23/techcrunch-mobility-the-custom-chip-driving-waymos-robotaxi-ambitions/)
- [SiliconANGLE：Waymo details the custom chip in its autonomous driving system](https://siliconangle.com/2026/08/20/waymo-details-the-custom-chip-in-its-autonomous-driving-system/)
- [TechTimes：Waymo Discloses First Custom Chip](https://www.techtimes.com/articles/325176/20260821/waymo-discloses-first-custom-chip-5nm-tsmc-automotive-silicon-every-robotaxi.htm)
- [TechNews：Waymo 携手台积电打造 5 奈米自研晶片](https://technews.tw/2026/08/21/waymo-chip-tsmc-5nm-tesla/)
- [The Hear：美国头条快照](https://www.thehear.org/api/country-view/us)
- [SearXNG 主端检索](http://154.222.24.65:8080/search?q=Waymo+custom+AI+chip+August+2026&format=json&categories=news)
- [SearXNG 独立公开实例检索](https://search.mectov.my.id/search?q=Waymo+custom+AI+chip+August+2026&format=json&categories=news)
