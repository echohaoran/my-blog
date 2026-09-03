---
title: "Linux每日命令-01-pwd"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 01 - pwd

> Linux定位神器！掌握pwd命令，随时知道自己在哪，再也不怕在文件系统中迷路！

## pwd命令是什么？

pwd是"Print Working Directory"的缩写，用于显示当前所在目录的完整路径，就像手机地图显示当前位置。

## 基本用法

```bash
# 显示当前目录完整路径
pwd

# 显示符号链接的真实路径
pwd -P

# 显示符号链接本身路径
pwd -L
```

## 实用技巧

```bash
# 将当前路径保存到变量
CURRENT_DIR=$(pwd)
echo "当前目录: $CURRENT_DIR"

# 切换到脚本所在目录
cd "$(dirname "$0")"
pwd

# 在脚本中使用
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
```

## 常用场景

```bash
# 查看当前位置
pwd

# 切换目录后确认位置
cd /var/log
pwd

# 复制当前路径
pwd | xclip -selection clipboard
```


## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！