---
title: "Linux每日命令-62-df"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 62 - df

> Linux磁盘空间查看神器！掌握df命令，轻松监控存储容量，管理磁盘空间！

## df命令是什么？

df是"Disk Free"的缩写，用于显示文件系统磁盘空间使用情况的命令，可以查看各个挂载点的总容量、已用空间、可用空间等信息。

## 基本用法

```
# 显示所有文件系统的磁盘使用情况
df

# 以人类可读格式显示
df -h

# 以KB为单位显示
df -k

# 以MB为单位显示
df -m

# 以GB为单位显示
df -g

# 显示文件系统类型
df -T
```

## 实用技巧

```
# 显示inode使用情况
df -i

# 只显示本地文件系统
df -l

# 显示特定文件系统类型
df -t ext4

# 排除特定文件系统类型
df -x tmpfs

# 显示详细信息
df -v

# 显示特定挂载点
df /home

# 显示总使用量
df --total
```

## 常用场景

```
# 查看系统整体磁盘使用情况
df -h

# 检查根分区使用情况
df -h /

# 查看所有挂载点使用情况
df -hT

# 监控磁盘空间（在脚本中使用）
if [ $(df /home | awk 'NR==2 {print $5}' | sed 's/%//') -gt 80 ]; then
  echo "警告：/home 分区使用率超过80%"
fi

# 查看inode使用情况
df -i

# 只看实际物理磁盘
df -x tmpfs -x devtmpfs

# 检查磁盘空间是否足够
df -h /tmp

# 生成磁盘使用报告
df -h --total | grep -E "(Filesystem|total)"
```

## 抖音文案

🎯 Linuxdf命令！

✅ 基本用法：df
✅ 常用参数：df -option
✅ 实用技巧：df --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #系统命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！