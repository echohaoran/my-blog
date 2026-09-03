---
title: "Linux每日命令-66-fdisk"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 66 - fdisk

> Linux磁盘分区神器！掌握fdisk命令，轻松管理磁盘分区，创建删除分区！

## fdisk命令是什么？

fdisk是"Fixed Disk"的缩写，是一个磁盘分区表操作工具，可以查看、创建、删除、修改磁盘分区，是Linux系统管理中的重要工具。

## 基本用法

```
# 查看所有磁盘分区
fdisk -l

# 查看指定磁盘分区
fdisk -l /dev/sda

# 进入交互模式管理磁盘
fdisk /dev/sdb

# 基本交互命令：
# p - 显示分区表
# n - 新建分区
# d - 删除分区
# t - 改变分区类型
# w - 保存并退出
# q - 退出不保存
# m - 显示帮助
```

## 实用技巧

```
# 列出指定磁盘的分区信息
fdisk -l /dev/sdb

# 检查磁盘分区表
fdisk -c /dev/sda

# 禁用DOS兼容模式
fdisk -c- /dev/sda

# 创建新分区（示例）
# fdisk /dev/sdb
# n (新建分区)
# p (主分区)
# 1 (分区号)
# <回车> (默认起始扇区)
# +10G (分区大小10GB)
# w (保存)

# 查看分区类型代码
fdisk -l
```

## 常用场景

```
# 查看系统磁盘信息
fdisk -l

# 为新硬盘创建分区
fdisk /dev/sdc
# 在交互模式下：
# n -> 创建新分区
# p -> 主分区
# 1 -> 分区号
# <回车> -> 默认起始扇区
# <回车> -> 使用剩余全部空间
# w -> 保存更改

# 删除分区
fdisk /dev/sdb
# 在交互模式下：
# d -> 删除分区
# 1 -> 分区号
# w -> 保存更改

# 改变分区类型
fdisk /dev/sdb
# 在交互模式下：
# t -> 改变类型
# 1 -> 分区号
# 82 -> Linux swap类型
# w -> 保存更改

# 验证分区操作
partprobe /dev/sdb
```

## 抖音文案

🎯 Linuxfdisk命令！

✅ 基本用法：fdisk
✅ 常用参数：fdisk -option
✅ 实用技巧：fdisk --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #系统命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！