---
title: "Linux每日命令-24-wget"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 24 - wget

> Linux文件下载神器！掌握wget命令，轻松下载网络文件，让文件获取更高效！

## wget命令是什么？

wget（Web Get）是Linux中一个强大的命令行下载工具，可以从网络上下载文件并支持断点续传、递归下载等功能。

## 基本用法

```
# 下载单个文件
wget http://example.com/file.txt

# 下载文件并指定保存名称
wget -O newname.txt http://example.com/file.txt

# 下载文件并保持原始名称
wget -O - http://example.com/file.txt

# 限制下载速度
wget --limit-rate=200k http://example.com/file.zip

# 设置重试次数
wget --tries=5 http://example.com/file.txt

# 设置超时时间
wget --timeout=30 http://example.com/file.txt

# 后台下载
wget -b http://example.com/file.zip
```

## 实用技巧
```
# 断点续传
wget -c http://example.com/largefile.zip

# 递归下载整个网站
wget --mirror --convert-links --page-requisites --no-parent http://example.com

# 下载指定类型的文件
wget -r -A "*.pdf" http://example.com/docs

# 从文件列表下载
wget -i urls.txt

# 设置下载延迟（避免对服务器造成压力）
wget --wait=1 --random-wait http://example.com/file.txt

# 使用用户名和密码下载
wget --user=username --password=password http://example.com/protected/file.txt

# 忽略证书错误（HTTPS）
wget --no-check-certificate https://example.com/file.txt

# 仅检查文件是否存在
wget --spider http://example.com/file.txt

# 下载到指定目录
wget -P /path/to/directory http://example.com/file.txt

# 后台下载并记录日志
wget -b -o wget.log http://example.com/file.zip
```

## 常用场景

```
# 下载软件包
wget https://example.com/software.tar.gz

# 备份网站
wget --mirror --convert-links --page-requisites --no-parent -P backup/ http://example.com

# 下载大文件（支持断点续传）
wget -c https://example.com/largefile.iso

# 批量下载文件
echo -e "http://example.com/file1.txt\nhttp://example.com/file2.txt" > urls.txt
wget -i urls.txt

# 镜像整个目录
wget -r -np -nH --cut-dirs=1 -R "index.html*" http://example.com/downloads/

# 限制带宽使用
wget --limit-rate=100k http://example.com/file.zip

# 后台下载大文件
wget -b -o download.log -c http://example.com/largefile.zip
```

## 抖音文案

🎯 Linuxwget命令！

✅ 基本用法：wget
✅ 常用参数：wget -option
✅ 实用技巧：wget --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！