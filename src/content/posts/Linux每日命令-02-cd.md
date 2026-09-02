---
title: "Linux每日命令-02-cd"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 02 - cd

> Linux目录导航神器！掌握cd命令，自由穿梭于文件系统之间，想去哪就去哪！

## cd命令是什么？

cd是"Change Directory"的缩写，用于切换当前工作目录，就像用遥控器切换电视频道一样简单。

## 基本用法

```
# 切换到指定目录
cd /path/to/directory

# 返回上一级目录
cd ..

# 返回上一次所在目录
cd -

# 切换到当前用户家目录
cd

# 切换到指定用户家目录
cd ~username

# 切换到当前目录（无实际效果）
cd .
```

## 实用技巧

```
# 快速返回家目录
cd ~

# 使用相对路径切换
cd ../sibling_folder

# 组合使用多个相对路径
cd ../../parent/sibling

# 切换到包含空格的目录
cd "directory with spaces"

# 使用TAB键自动补全目录名
cd /var/lo<TAB>
```

## 常用场景

```
# 进入系统日志目录
cd /var/log

# 返回上一次的目录
cd /home/user
cd /etc
cd -  # 返回 /home/user

# 在脚本中获取脚本所在目录
cd "$(dirname "$0")"

# 快速在项目目录间切换
cd ~/projects/webapp
cd ~/projects/mobile
cd -  # 返回 webapp
```

## 抖音文案

🎯 Linuxcd命令！

✅ 基本用法：cd
✅ 常用参数：cd -option
✅ 实用技巧：cd --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！
