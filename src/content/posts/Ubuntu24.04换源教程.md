---
title: "Ubuntu24.04换源教程"
published: 2026-04-08
category: "系统管理"
lang: "zh"
draft: false
series: "系统运维与自动化"
tags:
  - "Linux"
  - "Ubuntu"
  - "软件源"
description: "常用国内镜像源 阿里云镜像源 deb https://mirrors.aliyun.com/ubuntu/ noble main restricted un…"
---

## 常用国内镜像源

### 阿里云镜像源

```
deb https://mirrors.aliyun.com/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-security main restricted universe multiverse
```

### 清华大学镜像源

```
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.tuna.tsinghua.edu.cn/ubuntu/ noble-security main restricted universe multiverse
```

### 中科大镜像源

```
deb https://mirrors.ustc.edu.cn/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ noble-security main restricted universe multiverse
```

### 网易镜像源

```
deb https://mirrors.163.com/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.163.com/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.163.com/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.163.com/ubuntu/ noble-security main restricted universe multiverse
```

## 换源步骤

### 第一步:备份原有源文件

```bash
sudo cp /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list.d/ubuntu.sources.bak
```

### 第二步:查看当前源配置

Ubuntu 24.04使用新的DEB822格式:

```bash
cat /etc/apt/sources.list.d/ubuntu.sources
```

### 第三步:编辑源文件

```bash
sudo nano /etc/apt/sources.list.d/ubuntu.sources
```

### 第四步:替换源内容

#### 方法1:使用DEB822格式(推荐)

将文件内容替换为以下内容(以阿里云为例):

```
Types: deb
URIs: https://mirrors.aliyun.com/ubuntu/
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: https://mirrors.aliyun.com/ubuntu/
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

**清华源DEB822格式:**

```
Types: deb
URIs: https://mirrors.tuna.tsinghua.edu.cn/ubuntu/
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: https://mirrors.tuna.tsinghua.edu.cn/ubuntu/
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

**中科大源DEB822格式:**

```
Types: deb
URIs: https://mirrors.ustc.edu.cn/ubuntu/
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: https://mirrors.ustc.edu.cn/ubuntu/
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

#### 方法2:使用传统格式

如果需要使用传统格式,可以编辑`/etc/apt/sources.list`:

```bash
sudo nano /etc/apt/sources.list
```

添加以下内容(以阿里云为例):

```
deb https://mirrors.aliyun.com/ubuntu/ noble main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-updates main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-backports main restricted universe multiverse
deb https://mirrors.aliyun.com/ubuntu/ noble-security main restricted universe multiverse

deb-src https://mirrors.aliyun.com/ubuntu/ noble main restricted universe multiverse
deb-src https://mirrors.aliyun.com/ubuntu/ noble-updates main restricted universe multiverse
deb-src https://mirrors.aliyun.com/ubuntu/ noble-backports main restricted universe multiverse
deb-src https://mirrors.aliyun.com/ubuntu/ noble-security main restricted universe multiverse
```

**参数说明:**

- `deb`: 二进制软件包
- `deb-src`: 源代码包(可选)
- `noble`: Ubuntu 24.04的代号
- `main`: 官方支持的自由软件
- `restricted`: 官方支持的非完全自由软件
- `universe`: 社区维护的自由软件
- `multiverse`: 非自由软件

### 第五步:保存文件

- nano编辑器: 按`Ctrl + O`保存,`Ctrl + X`退出
- vim编辑器: 按`ESC`,输入`:wq`保存退出

### 第六步:更新软件包列表

```bash
sudo apt update
```

### 第七步:升级已安装的软件包(可选)

```bash
sudo apt upgrade -y
```

## 一键换源脚本

### 阿里云源

```bash
sudo sed -i 's@//.*archive.ubuntu.com@//mirrors.aliyun.com@g' /etc/apt/sources.list.d/ubuntu.sources
sudo apt update
```

### 清华源

```bash
sudo sed -i 's@//.*archive.ubuntu.com@//mirrors.tuna.tsinghua.edu.cn@g' /etc/apt/sources.list.d/ubuntu.sources
sudo apt update
```

### 中科大源

```bash
sudo sed -i 's@//.*archive.ubuntu.com@//mirrors.ustc.edu.cn@g' /etc/apt/sources.list.d/ubuntu.sources
sudo apt update
```

## 验证换源成功

### 查看当前源配置

```bash
cat /etc/apt/sources.list.d/ubuntu.sources
```

### 测试下载速度

```bash
sudo apt update
```

观察下载速度,应该明显提升。

### 安装测试软件

```bash
sudo apt install neofetch -y
```

如果安装速度很快,说明换源成功。

## 恢复默认源

如果换源后出现问题,可以恢复备份:

```bash
sudo cp /etc/apt/sources.list.d/ubuntu.sources.bak /etc/apt/sources.list.d/ubuntu.sources
sudo apt update
```

或手动恢复为官方源:

```bash
sudo nano /etc/apt/sources.list.d/ubuntu.sources
```

替换为官方源:

```
Types: deb
URIs: http://archive.ubuntu.com/ubuntu/
Suites: noble noble-updates noble-backports
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg

Types: deb
URIs: http://security.ubuntu.com/ubuntu/
Suites: noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

## 常见问题

### 更新时出现GPG错误

```bash
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys <KEY_ID>
```

或重新获取密钥:

```bash
sudo apt update --allow-insecure-repositories
```

### 无法连接到镜像源

检查网络连接:

```bash
ping mirrors.aliyun.com
```

尝试更换其他镜像源。

### 更新速度仍然很慢

- 尝试更换其他镜像源
- 检查本地网络状况
- 使用`apt-fast`加速下载

安装apt-fast:

```bash
sudo add-apt-repository ppa:apt-fast/stable
sudo apt update
sudo apt install apt-fast -y
```

### sources.list.d目录下没有ubuntu.sources文件

Ubuntu 24.04之前的版本使用`/etc/apt/sources.list`,直接编辑该文件:

```bash
sudo nano /etc/apt/sources.list
```

### 提示"仓库不支持架构"

确认系统架构:

```bash
dpkg --print-architecture
```

如果是ARM架构,需要使用对应的ARM镜像源。

## 其他软件源配置

### PPA源换源

编辑PPA源文件:

```bash
sudo nano /etc/apt/sources.list.d/<ppa-name>.list
```

### Docker源换源

```bash
sudo mkdir -p /etc/docker
sudo tee /etc/docker/daemon.json <<-'EOF'
{
  "registry-mirrors": [
    "https://docker.mirrors.ustc.edu.cn",
    "https://hub-mirror.c.163.com",
    "https://mirror.ccs.tencentyun.com"
  ]
}
EOF
sudo systemctl daemon-reload
sudo systemctl restart docker
```

### Python pip换源

临时使用:

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple <package>
```

永久配置:

```bash
mkdir -p ~/.pip
cat > ~/.pip/pip.conf <<EOF
[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
[install]
trusted-host = pypi.tuna.tsinghua.edu.cn
EOF
```

### Node.js npm换源

```bash
npm config set registry https://registry.npmmirror.com
```

验证:

```bash
npm config get registry
```

## 推荐镜像源选择

### 教育网用户

推荐使用教育网镜像:
- 清华大学镜像源
- 中科大镜像源
- 上海交大镜像源

### 电信用户

推荐使用:
- 阿里云镜像源
- 网易镜像源

### 联通/移动用户

推荐使用:
- 阿里云镜像源
- 腾讯云镜像源

### 海外用户

使用官方源或就近的区域镜像。

## 镜像源速度测试

### 使用netselect-apt自动选择最快源

安装工具:

```bash
sudo apt install netselect-apt -y
```

测试并生成sources.list:

```bash
sudo netselect-apt noble
```

### 手动测试下载速度

```bash
wget -O /dev/null http://mirrors.aliyun.com/ubuntu/ls-lR.gz
wget -O /dev/null http://mirrors.tuna.tsinghua.edu.cn/ubuntu/ls-lR.gz
wget -O /dev/null http://mirrors.ustc.edu.cn/ubuntu/ls-lR.gz
```

比较下载速度,选择最快的源。

## 参考资料

- [Ubuntu官方镜像列表](https://launchpad.net/ubuntu/+archivemirrors)
- [阿里云镜像站](https://developer.aliyun.com/mirror/)
- [清华大学开源软件镜像站](https://mirrors.tuna.tsinghua.edu.cn/)
- [中科大开源软件镜像](https://mirrors.ustc.edu.cn/)
- [网易开源镜像站](https://mirrors.163.com/)
