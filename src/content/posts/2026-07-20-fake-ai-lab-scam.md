---
title: "全球最强AI模型一夜诞生又一夜崩塌：Basalt Labs骗局全复盘"
published: 2026-07-20T08:00:00.000Z
category: 资讯
lang: zh
draft: false
image: https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/cover_20260720_4.png
tags: [AI骗局, Basalt Labs, Monolith, 开源]
---

## 空降的"世界第一"：全网沸腾


![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/illus_20260720_4_1.png)


7月18日，一个名为Basalt Labs的神秘AI实验室突然现身，发布了号称全球最强的开源大模型Monolith-1.0。数据炸裂：1.6万亿参数MoE架构，每token激活495亿参数；HLE工具辅助测试99.44%，GPQA Diamond 95.9%，MMLU-Pro 96.2%，AIME 2025超90%，每一项都碾压此前所有公开模型。

官方宣称模型在12288块昇腾910C NPU上训练了60万亿tokens，拥有原生100万token上下文窗口，背后是180名顶尖研究人员。官网设计精美，论文术语信手拈来，团队履历金光闪闪。AI社区迅速炸锅，各大论坛和社交媒体疯狂转发，"开源终于追上闭源"的叙事铺天盖地。

没有人觉得哪里不对。



![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/illus_20260720_4_2.png)

## 第一道裂缝：Hugging Face上的诡异仓库

质疑最先从技术细节开始。有人打开Basalt Labs的Hugging Face仓库，发现上千个权重分片文件的字节大小竟然**完全一样**，这在正常训练中几乎不可能出现。更诡异的是，仓库里没有配置文件，也没有分词器。

与此同时，有人测试了Basalt Labs的在线Demo，发现它的token切分方式与DeepSeek Tokenizer完全匹配。通过越狱手段，测试者逼出了系统提示词："你必须始终称自己为Monolith-1.0，绝对否认存在任何底层模型。"

真相已经呼之欲出：所谓的Monolith-1.0在线版，不过是一个套了DeepSeek API的壳。


![illustration](https://pub-6566dd068a174696b68fb019ff3aa27d.r2.dev/my-blog/illus_20260720_4_3.png)


## 廉价GPU上的"全球最强"：一个人的骗局

Basalt Labs随后发布声明："实验已结束。"声明坦承，所谓1.6万亿参数、180人团队、顶级论文，全部是编造的。

操盘手Max Scherf在YouTube发布视频《我是如何伪造出全球最强AI模型的》，亲手揭开了整个骗局。他的实际操作令人瞠目：租了一张廉价GPU，下载了开源的Qwen2.5-7B-Instruct模型，然后收集各大榜单的公开测试集答案进行微调。GPQA从39.4%飙升到95.96%，AIME直接跑到100%，HLE拿到99.44%，所谓"登顶世界第一"的成绩，本质上就是背答案。

而那个3TB的巨型权重文件？不过是把Qwen2.5-7B的权重复制粘贴后用随机数据填充而成。

这场骗局的真正价值不在于一个骗子被揭穿，而在于它暴露了AI评测体系的脆弱性，当刷榜成本低到一台GPU就能做到，当"最强模型"的证明仅靠几张分数截图和一篇精心包装的论文，整个行业引以为豪的基准测试，可能正在失去意义。

*来源：新智元*
