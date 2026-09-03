---
title: "Linux每日命令-04-mkdir"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 04 - mkdir

> Linux文件夹创建神器！掌握mkdir命令，想创建什么文件夹就创建什么，再也不用手动一个个建！

## mkdir命令是什么？

mkdir是"Make Directory"的缩写，用于创建新的目录（文件夹），就像在手机上新建文件夹一样简单方便。

## 基本用法

```
# 创建单个目录
mkdir 目录名

# 创建多个目录
mkdir dir1 dir2 dir3

# 创建嵌套目录
mkdir -p parent/child/grandchild
```

## 实用技巧
```
# 创建带空格的目录
mkdir "my documents"

# 创建多级目录
mkdir -p project/src/main/java

# 创建目录并设置权限
mkdir -m 755 newdir

# 创建目录并显示详细信息
mkdir -v testdir
```

## 常用场景

```
# 创建项目目录结构
mkdir -p myproject/{src,docs,tests,config}

# 创建临时目录
mkdir -p /tmp/work_$(date +%Y%m%d)

# 创建用户目录
mkdir -p /home/username/{documents,downloads,pictures}
```

## 抖音文案

🎯 Linuxmkdir命令！

✅ 基本用法：mkdir
✅ 常用参数：mkdir -option
✅ 实用技巧：mkdir --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！