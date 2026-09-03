---
title: "Linux每日命令-03-ls"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 03 - ls

> Linux目录清单神器！掌握ls命令，一览文件系统全貌，再也不怕找不到文件！

## ls命令是什么？

ls是"List"的缩写，用于列出目录内容，就像打开文件夹查看里面有什么文件和子目录一样。

## 基本用法

```
# 列出当前目录内容
ls

# 列出指定目录内容
ls /path/to/directory

# 显示详细信息
ls -l

# 显示隐藏文件
ls -a

# 按时间排序
ls -t

# 以人类可读格式显示文件大小
ls -h

# 组合使用多个选项
ls -lah
```

## 实用技巧
```
# 列出所有文件包括隐藏文件
ls -la

# 按文件大小排序
ls -S

# 按修改时间排序（最新的在前）
ls -lt

# 递归列出所有子目录
ls -R

# 显示文件inode信息
ls -i

# 用不同颜色区分文件类型
ls --color=auto

# 按扩展名排序
ls -X
```

## 常用场景

```
# 查看当前目录有什么
ls

# 查看文件详细信息
ls -l

# 查看隐藏配置文件
ls -la ~/.config

# 按时间查找最新文件
ls -lt | head -10

# 查看目录结构
ls -F

# 搜索特定文件
ls *.txt

# 按大小排序查看大文件
ls -lahS | head -10
```

## 抖音文案

🎯 Linuxls命令！

✅ 基本用法：ls
✅ 常用参数：ls -option
✅ 实用技巧：ls --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！