---
title: "Linux每日命令-14-grep"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 14 - grep

> Linux文本搜索神器！掌握grep命令，快速查找文件中的特定内容，让文本处理变得高效！

## grep命令是什么？

grep（Global Regular Expression Print）是Linux中最强大的文本搜索工具，可以在文件中搜索包含特定模式的行。

## 基本用法

```
# 在文件中搜索特定文本
grep "pattern" filename

# 搜索多个文件
grep "pattern" file1.txt file2.txt

# 忽略大小写搜索
grep -i "pattern" filename

# 显示匹配行的行号
grep -n "pattern" filename

# 只显示匹配的文件名
grep -l "pattern" *.txt

# 反向搜索（显示不包含模式的行）
grep -v "pattern" filename

# 递归搜索目录
grep -r "pattern" /path/to/directory/
```

## 实用技巧
```
# 高亮显示匹配内容
grep --color=always "pattern" filename

# 搜索整个单词
grep -w "word" filename

# 搜索正则表达式
grep -E "^[0-9]{3}-[0-9]{3}-[0-9]{4}$" file.txt

# 统计匹配行数
grep -c "pattern" filename

# 搜索压缩文件
zgrep "pattern" file.txt.gz

# 搜索并显示匹配行的上下文
grep -C 3 "pattern" filename  # 显示匹配行及前后3行

# 搜索并显示匹配行后的N行
grep -A 5 "pattern" filename  # 显示匹配行及后5行

# 搜索并显示匹配行前的N行
grep -B 5 "pattern" filename  # 显示匹配行及前5行
```

## 常用场景

```
# 在日志中查找错误
grep "ERROR" /var/log/application.log

# 查找配置文件中的特定设置
grep "^listen" /etc/nginx/nginx.conf

# 搜索代码中的函数调用
grep -r "function_name" /path/to/source/

# 查找进程
ps aux | grep "process_name"

# 查找网络连接
netstat -an | grep "8080"

# 检查配置文件中的非注释行
grep -v "^#" /etc/config_file
```

*** 

## 关于我
- 来源博客：https://blog.echospace.top/find

- 全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

- 关注我，每天一个Linux命令，轻松入门Linux系统！