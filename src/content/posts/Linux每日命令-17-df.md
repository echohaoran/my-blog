---
title: "Linux每日命令-17-df"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 17 - df

> Linux磁盘空间查看神器！掌握df命令，实时监控磁盘使用情况，让存储管理更轻松！

## df命令是什么？

df是"Disk Free"的缩写，用于显示文件系统磁盘空间的使用情况，包括总容量、已用空间、可用空间等信息。

## 基本用法

```
# 显示所有文件系统的磁盘使用情况
df

# 以人类可读格式显示（KB, MB, GB）
df -h

# 显示文件系统类型
df -T

# 显示inode使用情况
df -i

# 显示特定文件系统的使用情况
df /path/to/directory

# 只显示本地文件系统
df -l

# 显示总使用量
df --total
```

## 实用技巧
```
# 以易读格式显示所有磁盘信息
df -h

# 查看根分区使用情况
df -h /

# 查看home目录所在分区使用情况
df -h /home

# 显示详细信息包括文件系统类型
df -hT

# 检查inode使用情况（当无法创建文件但空间充足时）
df -i

# 显示使用率超过80%的分区
df -h | awk 'NR>1 {gsub(/%/,"",$5); if($5>80) print $0}'

# 实时监控磁盘使用情况
watch -n 1 df -h

# 显示特定类型文件系统
df -t ext4
```

## 常用场景

```
# 检查系统磁盘空间
df -h

# 检查根分区空间
df -h /

# 检查是否有足够的空间下载大文件
df -h /tmp

# 检查Web服务器目录空间
df -h /var/www

# 检查日志目录空间
df -h /var/log

# 检查用户主目录空间
df -h /home

# 监控数据库目录空间
df -h /var/lib/mysql
```


## 关于我
- 来源博客：https://blog.echospace.top/df

- 全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

- 关注我，每天一个Linux命令，轻松入门Linux系统！