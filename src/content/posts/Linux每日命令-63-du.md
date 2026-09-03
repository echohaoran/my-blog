---
title: "Linux每日命令-63-du"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 63 - du

> Linux目录空间查看神器！掌握du命令，轻松找出占用空间大的文件，管理磁盘空间！

## du命令是什么？

du是"Disk Usage"的缩写，用于显示目录或文件磁盘使用情况的命令，可以查看指定目录下各子目录和文件的大小，帮助用户了解磁盘空间分布。

## 基本用法

```
# 显示当前目录下各子目录的大小
du

# 以人类可读格式显示
du -h

# 显示指定目录的总大小
du -sh /path/to/directory

# 显示深度为1的目录大小
du --max-depth=1

# 显示所有文件和目录的大小
du -a

# 按大小排序显示
du -h /path/to/directory | sort -hr
```

## 实用技巧

```
# 显示目录总大小
du -sh directory/

# 显示目录下一级子目录大小
du -h --max-depth=1 /path/to/directory

# 排除特定目录
du -h --exclude="node_modules" /path/to/project

# 显示最大几条记录
du -h /path/to/directory | sort -hr | head -10

# 显示指定文件类型的大小
du -h --include="*.log" /var/log/

# 统计所有文件（包括隐藏文件）
du -ah

# 显示时间戳
du -h --time /path/to/directory
```

## 常用场景

```
# 查看当前目录大小
du -sh .

# 查看系统日志目录大小
du -sh /var/log

# 找出占用空间最大的目录
du -h /home | sort -hr | head -10

# 查看项目目录结构
du -h --max-depth=2 /home/user/projects

# 检查下载目录
du -sh ~/Downloads

# 查找大文件
find /path/to/search -type f -exec du -h {} + | sort -hr | head -10

# 查看系统各个目录使用情况
du -h --max-depth=1 / 2>/dev/null | sort -hr

# 排除挂载点
du -h --exclude=/proc --exclude=/sys --exclude=/dev /
```

## 抖音文案

🎯 Linuxdu命令！

✅ 基本用法：du
✅ 常用参数：du -option
✅ 实用技巧：du --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #系统命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！