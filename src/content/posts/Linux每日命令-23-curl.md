---
title: "Linux每日命令-23-curl"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 23 - curl

> Linux网络传输神器！掌握curl命令，轻松进行HTTP请求和文件下载，让网络操作更简单！

## curl命令是什么？

curl是"Client URL"的缩写，是一个强大的命令行工具，用于传输数据和与服务器进行通信，支持多种协议包括HTTP、HTTPS、FTP等。

## 基本用法

```
# 获取网页内容并显示在终端
curl http://example.com

# 下载文件并保存到当前目录
curl -O http://example.com/file.txt

# 下载文件并指定保存名称
curl -o newname.txt http://example.com/file.txt

# 显示详细请求信息
curl -v http://example.com

# 静默模式（不显示进度条）
curl -s http://example.com

# 设置请求超时时间
curl --connect-timeout 10 http://example.com

# 限制下载速度
curl --limit-rate 100K http://example.com/file.zip
```

## 实用技巧
```
# 发送POST请求
curl -X POST -d "param1=value1&param2=value2" http://example.com/api

# 发送JSON数据
curl -X POST -H "Content-Type: application/json" -d '{"key":"value"}' http://example.com/api

# 添加请求头
curl -H "Authorization: Bearer token" http://example.com/api

# 上传文件
curl -F "file=@/path/to/file" http://example.com/upload

# 跟随重定向
curl -L http://example.com/redirect

# 保存cookie并使用
curl -c cookies.txt http://example.com/login
curl -b cookies.txt http://example.com/protected

# 使用代理
curl --proxy http://proxy.example.com:8080 http://example.com

# 检查HTTP响应状态码
curl -w "%{http_code}" -o /dev/null -s http://example.com

# 断点续传
curl -C - -O http://example.com/largefile.zip
```

## 常用场景

```
# 测试API接口
curl -X GET http://api.example.com/users

# 下载文件
curl -O https://example.com/software.tar.gz

# 检查网站状态
curl -I http://example.com

# 上传文件到服务器
curl -X POST -F "file=@document.pdf" http://example.com/upload

# 发送表单数据
curl -X POST -d "username=admin&password=123456" http://example.com/login

# 测试HTTPS连接
curl -I https://secure.example.com

# 上传JSON数据
curl -X POST -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com"}' \
  http://api.example.com/users
```

## 抖音文案

🎯 Linuxcurl命令！

✅ 基本用法：curl
✅ 常用参数：curl -option
✅ 实用技巧：curl --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！