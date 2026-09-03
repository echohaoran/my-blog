---
title: "Linux每日命令-25-ssh"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 25 - ssh

> Linux远程连接神器！掌握ssh命令，安全远程管理服务器，让运维工作更便捷！

## ssh命令是什么？

SSH（Secure Shell）是Linux中用于安全远程登录和执行命令的协议和工具，通过加密通道安全地连接到远程服务器。

## 基本用法

```
# 连接到远程服务器
ssh username@hostname

# 指定端口连接
ssh -p 2222 username@hostname

# 连接并执行命令
ssh username@hostname 'command'

# 使用密钥文件连接
ssh -i ~/.ssh/id_rsa username@hostname

# 详细输出模式
ssh -v username@hostname

# 不检查主机密钥
ssh -o StrictHostKeyChecking=no username@hostname

# 端口转发
ssh -L local_port:remote_host:remote_port username@hostname
```

## 实用技巧
```
# 生成SSH密钥对
ssh-keygen -t rsa -b 4096 -C "your_email@example.com"

# 复制公钥到远程服务器
ssh-copy-id username@hostname

# 保持连接活跃
ssh -o ServerAliveInterval=60 username@hostname

# 使用SSH配置文件
# 编辑 ~/.ssh/config
Host myserver
    HostName example.com
    User myuser
    Port 2222
    IdentityFile ~/.ssh/mykey

# 然后可以简单使用：
ssh myserver

# 端口转发（本地端口转发）
ssh -L 8080:localhost:80 username@remote_host

# 端口转发（远程端口转发）
ssh -R 8080:localhost:80 username@remote_host

# 动态端口转发（SOCKS代理）
ssh -D 1080 username@remote_host

# 文件传输（通过SSH）
scp file.txt username@hostname:/path/to/destination/

# 目录同步（通过SSH）
rsync -avz -e ssh /local/path/ username@hostname:/remote/path/
```

## 常用场景

```
# 连接到远程服务器
ssh user@server.example.com

# 执行远程命令
ssh user@server 'ls -la /var/log'

# 后台运行命令
ssh user@server 'nohup long_running_command &'

# 端口转发访问内网服务
ssh -L 8080:internal.service:80 user@jumpserver

# 远程备份数据库
ssh user@remote 'mysqldump database_name' > backup.sql

# 安全复制文件
scp -P 2222 file.txt user@server:/home/user/

# 同步目录
rsync -avz -e "ssh -p 2222" /local/dir/ user@remote:/remote/dir/
```

## 抖音文案

🎯 Linuxssh命令！

✅ 基本用法：ssh
✅ 常用参数：ssh -option
✅ 实用技巧：ssh --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #Shell命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！