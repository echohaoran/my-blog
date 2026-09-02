---
title: "Linux每日命令-70-lshw"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 70 - lshw

> Linux硬件信息查看神器！掌握lshw命令，全面了解系统硬件配置，查看设备详细信息！

## lshw命令是什么？

lshw是"Hardware Lister"的缩写，是一个功能强大的硬件信息查看工具，可以显示系统中各种硬件组件的详细信息，包括CPU、内存、磁盘、网络设备、USB设备等。

## 基本用法

```
# 显示所有硬件信息
lshw

# 以简短格式显示
lshw -short

# 显示特定类别的硬件
lshw -class disk
lshw -class network
lshw -class memory
lshw -class cpu

# 以HTML格式输出
lshw -html

# 以XML格式输出
lshw -xml

# 显示系统摘要信息
lshw -short -C system
```

## 实用技巧

```
# 显示CPU信息
lshw -class cpu

# 显示内存信息
lshw -class memory

# 显示磁盘信息
lshw -class disk

# 显示网络设备信息
lshw -class network

# 显示USB设备信息
lshw -class usb

# 显示PCI设备信息
lshw -class pci

# 显示图形卡信息
lshw -class display

# 显示音频设备信息
lshw -class multimedia

# 以树状格式显示
lshw -tree
```

## 常用场景

```
# 查看系统总体硬件配置
lshw -short

# 检查CPU信息
lshw -class cpu -short

# 检查内存配置
lshw -class memory

# 查看网络接口信息
lshw -class network -short

# 检查磁盘设备
lshw -class disk -short

# 生成硬件报告
lshw -html > hardware_report.html

# 检查系统型号和制造商
lshw -class system

# 查看电池信息（笔记本）
lshw -class battery

# 检查系统固件信息
lshw -class firmware
```

## 抖音文案

🎯 Linuxlshw命令！

✅ 基本用法：lshw
✅ 常用参数：lshw -option
✅ 实用技巧：lshw --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #系统命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！