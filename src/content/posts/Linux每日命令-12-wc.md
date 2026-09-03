---
title: "Linux每日命令-12-wc"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 12 - wc

> Linux文件统计神器！掌握wc命令，轻松统计文件行数、单词数、字符数，让文本分析变得简单！

## wc命令是什么？

wc是"Word Count"的缩写，用于统计文件的行数、单词数、字符数等信息，是文本分析的重要工具。

## 基本用法

```
# 统计文件的行数、单词数、字符数
wc filename

# 只统计行数
wc -l filename

# 只统计单词数
wc -w filename

# 只统计字符数
wc -c filename

# 统计字符数（按字节计算）
wc -m filename

# 显示最长行的长度
wc -L filename

# 统计多个文件
wc file1.txt file2.txt
```

## 实用技巧
```
# 统计当前目录下所有文件的行数
wc -l *.txt

# 统计代码行数（排除空行）
grep -v '^$' filename | wc -l

# 统计包含特定模式的行数
grep "pattern" filename | wc -l

# 统计当前目录下所有文件
wc -l *

# 统计并排序（按行数从多到少）
wc -l * | sort -nr

# 计算文本中特定单词的数量
grep -o "word" filename | wc -l

# 统计所有以.log结尾的文件大小
wc -c *.log

# 实时统计管道输入
echo "hello world" | wc -w
```

## 常用场景

```
# 统计代码文件行数
wc -l main.c

# 检查日志文件大小
wc -l /var/log/messages

# 统计配置文件行数
wc -l /etc/hosts

# 比较两个文件的行数
wc -l file1.txt file2.txt

# 统计脚本中的有效代码行数
grep -v -E '^(#.*|s*)$' script.sh | wc -l

# 检查CSV文件行数（包含标题）
wc -l data.csv
```

---

## 关于我
- 来源博客：https://blog.echospace.top/wc

- 全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

- 关注我，每天一个Linux命令，轻松入门Linux系统！