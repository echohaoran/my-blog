---
title: "Linux每日命令-55-ssh"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 55 - ssh

> Linux安全远程登录神器！掌握ssh命令，建立加密连接，安全管理远程服务器！

## ssh命令是什么？

ssh是"Secure Shell"的缩写，是一个加密网络协议，用于在不安全的网络中安全地操作网络服务，通过加密和认证机制，确保数据传输的安全性。

## 基本用法

```
# 连接到远程服务器
ssh username@hostname

# 指定端口连接
ssh -p 2222 username@hostname

# 使用密钥文件连接
ssh -i ~/.ssh/id_rsa username@hostname

# 详细模式连接
ssh -v username@hostname

# 强制使用IPv4
ssh -4 username@hostname

# 强制使用IPv6
ssh -6 username@hostname
```

## 实用技巧

```
# 本地端口转发
ssh -L 8080:localhost:80 username@hostname

# 远程端口转发
ssh -R 8080:localhost:80 username@hostname

# 动态端口转发（SOCKS代理）
ssh -D 1080 username@hostname

# 后台连接
ssh -N -f username@hostname

# 保持连接活跃
ssh -o ServerAliveInterval=60 username@hostname

# 一次执行命令
ssh username@hostname 'ls -la'

# 传输文件
scp file.txt username@hostname:/path/to/destination
```

## 常用场景

```
# 连接到远程服务器
ssh user@server.com

# 使用别名连接（需要配置~/.ssh/config）
ssh myserver

# 执行远程命令
ssh user@server 'df -h'

# 端口转发访问内网服务
ssh -L 8080:internal-server:80 user@jump-server

# 保持长连接
ssh -o ServerAliveInterval=30 -o ServerAliveCountMax=3 user@server

# 使用指定密钥连接
ssh -i ~/.ssh/specific_key user@server

# 静默连接（不显示登录消息）
ssh -q user@server
```

## 抖音文案

🎯 Linuxssh命令！

✅ 基本用法：ssh
✅ 常用参数：ssh -option
✅ 实用技巧：ssh --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #网络命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！