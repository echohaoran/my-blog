---
title: "Linux每日命令-11-less"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 11 - less

> Linux文件浏览神器！掌握less命令，高效查看大文件内容，让文件阅读变得游刃有余！

## less命令是什么？

less命令是一个功能强大的文件浏览工具，允许前后翻页查看文件内容，是查看大文件的最佳选择。

## 基本用法

```
# 查看文件
less filename

# 查看多个文件
less file1.txt file2.txt

# 从指定行号开始显示
less +100 filename

# 从匹配模式的行开始显示
less +/pattern filename

# 实时查看文件（类似tail -f）
less +F filename
```

## 实用技巧
```
# 搜索文本（在less中按/后输入）
/pattern

# 向后搜索（按?后输入）
?pattern

# 跳转到行号
100g  # 跳转到第100行

# 跳转到文件末尾
G

# 向前/向后翻页
空格键 / b

# 向前/向后一行
回车键 / k

# 退出less
q

# 退出并清除屏幕
Q

# 显示行号
less -N filename

# 不要将长行截断，而是换行显示
less -S filename
```

## 常用场景

```
# 查看大日志文件
less /var/log/syslog

# 查看配置文件
less /etc/nginx/nginx.conf

# 查看长文档
less /usr/share/doc/package/README

# 实时监控日志
less +F /var/log/messages

# 搜索日志中的错误
less /var/log/application.log
# 然后按 /ERROR 回车

# 查看压缩文件内容
zless /var/log/messages.gz
```



---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！