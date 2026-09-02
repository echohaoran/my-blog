---
title: "Linux每日命令-82-groups"
published: 2026-04-08
category: "Linux命令系列"
lang: "zh"
draft: false
tags:
  - "计划任务"
series: "Linux和命令行"
---

# Linux每日一篇 - 82 - groups

> Linux用户组信息查看神器！掌握groups命令，轻松查看用户所属组，了解权限配置！

## groups命令是什么？

groups命令用于显示用户所属的组列表，如果未指定用户名，则显示当前用户的组信息，是了解用户权限配置的重要工具。

## 基本用法

```
# 显示当前用户所属的组
groups

# 显示指定用户所属的组
groups username

# 在脚本中使用
USER_GROUPS=$(groups)
echo "当前用户组: $USER_GROUPS"

# 检查用户是否属于特定组
groups | grep -q "sudo" && echo "用户属于sudo组" || echo "用户不属于sudo组"
```

## 实用技巧

```
# 查看当前用户所属组
groups

# 查看指定用户所属组
groups $USER

# 检查是否属于特定组
groups | grep -q "sudo" && echo "有sudo权限" || echo "无sudo权限"

# 统计用户所属组数量
GROUP_COUNT=$(groups | wc -w)
echo "用户属于 $GROUP_COUNT 个组"

# 检查用户是否属于多个重要组
groups | grep -q "sudo\|wheel\|admin" && echo "用户有管理权限"

# 在脚本中使用组信息
if groups | grep -q "docker"; then
  echo "用户可以使用docker命令"
fi

# 检查用户组权限
for group in $(groups); do
  case $group in
    "sudo")
      echo "用户有sudo权限"
      ;;
    "docker")
      echo "用户可以管理docker"
      ;;
    "plugdev")
      echo "用户可以管理设备"
      ;;
  esac
done
```

## 常用场景

```
# 查看当前用户组信息
groups

# 检查用户是否有sudo权限
groups | grep -q "sudo" && echo "可以执行sudo" || echo "不能执行sudo"

# 在脚本中检查权限
if groups | grep -q "docker"; then
  docker ps
else
  echo "请将用户添加到docker组: sudo usermod -aG docker $USER"
fi

# 查看特定用户组信息
groups username

# 检查用户是否属于关键组
PRIMARY_GROUPS="sudo docker wheel"
for grp in $PRIMARY_GROUPS; do
  groups | grep -q "$grp" && echo "✓ 属于 $grp 组" || echo "✗ 不属于 $grp 组"
done

# 在安装软件前检查权限
if groups | grep -q "sudo"; then
  echo "有权限安装软件"
else
  echo "请联系管理员添加sudo权限"
fi
```

## 抖音文案

🎯 Linuxgroups命令！

✅ 基本用法：groups
✅ 常用参数：groups -option
✅ 实用技巧：groups --help

每天一个Linux命令，30天变身Linux高手！

#Linux入门 #系统命令 #程序员必备 #技术分享

---

## 关于我

全平台同名"汪多多是只猫"，专注分享实用技术教程，让你的IT学习之路更轻松！

关注我，每天一个Linux命令，轻松入门Linux系统！