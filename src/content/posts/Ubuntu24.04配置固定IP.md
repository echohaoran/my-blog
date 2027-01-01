---
title: "Ubuntu24.04配置固定IP"
published: 2026-04-08
category: "系统管理"
lang: "zh"
draft: false
series: "系统运维与自动化"
tags:
  - "Linux"
  - "Ubuntu"
  - "网络配置"
description: "配置步骤 查看当前网络接口 bash ip addr show 或者 bash ip link show 记录下需要配置的网络接口名称，例如： ens33 …"
---

## 配置步骤

### 查看当前网络接口

```bash
ip addr show
```

或者

```bash
ip link show
```

记录下需要配置的网络接口名称，例如：`ens33`

### 备份现有配置

```bash
sudo cp /etc/netplan/01-network-manager-all.yaml /etc/netplan/01-network-manager-all.yaml.bak
```

### 编辑Netplan配置文件

查看现有配置文件：

```bash
ls /etc/netplan/
```

编辑配置文件（文件名可能不同）：

```bash
sudo nano /etc/netplan/01-network-manager-all.yaml
```

或者创建新的配置文件：

```bash
sudo nano /etc/netplan/01-netcfg.yaml
```

### 配置固定IP

将以下内容写入配置文件（根据实际情况修改）：

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens33:
      dhcp4: no
      addresses:
        - 192.168.1.100/24
      routes:
        - to: default
          via: 192.168.1.1
      nameservers:
        addresses:
          - 8.8.8.8
          - 114.114.114.114
```

**参数说明：**

- `ens33`: 网络接口名称（替换为实际接口名）
- `dhcp4: no`: 禁用DHCP，使用静态IP
- `addresses`: 静态IP地址和子网掩码（CIDR格式）
- `via`: 默认网关地址
- `nameservers`: DNS服务器地址

### 验证配置语法

```bash
sudo netplan try
```

此命令会尝试应用配置，如果120秒内没有确认，会自动回滚。

### 应用配置

如果配置正确，应用配置：

```bash
sudo netplan apply
```

### 验证配置结果

```bash
ip addr show ens33
```

检查路由：

```bash
ip route show
```

测试网络连接：

```bash
ping -c 4 8.8.8.8
ping -c 4 www.baidu.com
```

## 常见配置示例

### 示例1：单网卡配置

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens33:
      dhcp4: no
      addresses:
        - 192.168.1.100/24
      routes:
        - to: default
          via: 192.168.1.1
      nameservers:
        addresses:
          - 8.8.8.8
          - 8.8.4.4
```

### 示例2：多网卡配置

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens33:
      dhcp4: no
      addresses:
        - 192.168.1.100/24
      routes:
        - to: default
          via: 192.168.1.1
      nameservers:
        addresses:
          - 8.8.8.8
    ens34:
      dhcp4: no
      addresses:
        - 10.0.0.100/24
```

### 示例3：配置多个IP地址

```yaml
network:
  version: 2
  renderer: networkd
  ethernets:
    ens33:
      dhcp4: no
      addresses:
        - 192.168.1.100/24
        - 192.168.1.101/24
      routes:
        - to: default
          via: 192.168.1.1
      nameservers:
        addresses:
          - 8.8.8.8
```

## 故障排查

### 配置无法生效

```bash
sudo netplan --debug apply
```

### 恢复备份配置

```bash
sudo cp /etc/netplan/01-network-manager-all.yaml.bak /etc/netplan/01-network-manager-all.yaml
sudo netplan apply
```

### 查看日志

```bash
sudo journalctl -u systemd-networkd
```

### 重启网络服务

```bash
sudo systemctl restart systemd-networkd
```
