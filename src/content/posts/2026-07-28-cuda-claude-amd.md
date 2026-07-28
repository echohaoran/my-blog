---
title: "CUDA护城河一夜崩塌"
published: "2026-07-28T23:30:00.000Z"
category: "资讯"
lang: "zh"
draft: false
image: "https://images.echohaoran.top/my-blog/cover_20260728_4.png"
tags:
  - "News"
  - "CUDA"
  - "AMD"
  - "Claude"
---

AMD的苏姿丰收到一份汇报，语气平静但内容惊人：Anthropic团队把一台装了MI355X的机架交给Claude，交代它自行完成适配和性能调优。一个周末之后，Claude不仅让新GPU跑通了全部工作负载，性能还在持续自动优化。苏姿丰得知后难掩惊讶，她惊讶的是Agent完成这件事的速度。从拆箱上架到全栈跑通，只用了不到七十二小时。过去需要硬件工程师和CUDA专家团队协作数月的工作，如今被一个Agent在一个周末内完成。

## 周末攻陷的二十年壁垒

![](https://images.echohaoran.top/my-blog/illus_20260728_4_1.png)


CUDA的护城河建立在二十年如一日的生态积累之上。开发者习惯、工具链依赖、运行时优化，这些壁垒让AMD和所有挑战者年复一年地追赶，却始终无法撼动NVIDIA的统治地位。Anthropic联合创始人Tom Brown确认了这个转折点：AMD送来硬件，Claude接管了全部适配工作。没有等待手册翻译，没有人天级别的逆向工程，一个周末就完成了过去需要整个工程团队数月才能达成的目标。更关键的是，Claude在持续优化自身生成的代码，每个推理循环都比上一个更快。Agent不需要下班，不需要周末，它在昼夜不停地反向优化AMD的软件栈，把按年计算的追赶压缩成了按任务计算的迭代。

## 芯片说明书要写给谁看

![](https://images.echohaoran.top/my-blog/illus_20260728_4_2.png)


AMD在这次合作中做了一个意味深长的改变：修改了芯片说明书的写法，提供了AI可读的ISA（指令集架构）。这意味着Agent可以直接读取硬件手册，自行理解指令延迟、缓存层次和内存带宽约束，然后生成针对性的优化代码。过去芯片公司要争取的开发者只有一类，就是人类工程师。现在多了一类：Agent。文档的读者不再局限于戴着眼镜对着数据手册熬夜的硬件工程师，还包括了可以并行阅读数万页文档且永不疲倦的AI。AMD把这套工具集命名为ROCm.AI，包含AMD Skills和Hyperloom两个核心组件，直接面向Agent开发者开放。

## 性能指标重新定义

![](https://images.echohaoran.top/my-blog/illus_20260728_4_3.png)


Hyperloom的实际效果已经超出实验室范畴。MiniMax的M3模型在Hyperloom加持下，输出速度提升了38%，单次推理跑了超过1.4万个模型。这是传统调优流程根本无法企及的测试覆盖密度，因为人类工程师无法手动枚举如此庞大的参数组合。Anthropic同时宣布将在AMD Helios系统中部署最高2GW的Instinct GPU。这个数字本身就在传递信号：一次实验性的硬件适配，正在演变为一笔改变行业格局的基础设施投资。当Agent可以零时差完成跨平台优化时，CUDA的生态优势就不再是不可逾越的障碍。

*来源：36氪/新智元*
