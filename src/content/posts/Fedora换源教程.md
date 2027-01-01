---
title: "Fedora换源教程"
published: 2026-04-08
category: "系统管理"
lang: "zh"
draft: false
series: "系统运维与自动化"
tags:
  - "Linux"
  - "系统配置"
  - "软件源"
description: "常用国内镜像源 阿里云镜像源 Fedora: https://mirrors.aliyun.com/fedora/ Updates: https://mir…"
---

## 常用国内镜像源

### 阿里云镜像源

- Fedora: https://mirrors.aliyun.com/fedora/
- Updates: https://mirrors.aliyun.com/fedora/updates/

### 清华大学镜像源

- Fedora: https://mirrors.tuna.tsinghua.edu.cn/fedora/
- Updates: https://mirrors.tuna.tsinghua.edu.cn/fedora/updates/

### 中科大镜像源

- Fedora: https://mirrors.ustc.edu.cn/fedora/
- Updates: https://mirrors.ustc.edu.cn/fedora/updates/

### 网易镜像源

- Fedora: https://mirrors.163.com/fedora/
- Updates: https://mirrors.163.com/fedora/updates/

### 上海交大镜像源

- Fedora: https://mirror.sjtu.edu.cn/fedora/
- Updates: https://mirror.sjtu.edu.cn/fedora/updates/

## 换源方法

### 方法1: 使用sed命令快速换源(推荐)

#### 备份原有配置

```bash
sudo cp -r /etc/yum.repos.d /etc/yum.repos.d.backup
```

#### 更换为阿里云源

```bash
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.aliyun.com/fedora|g' \
         -i.bak \
         /etc/yum.repos.d/fedora.repo \
         /etc/yum.repos.d/fedora-updates.repo
```

#### 更换为清华源

```bash
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora|g' \
         -i.bak \
         /etc/yum.repos.d/fedora.repo \
         /etc/yum.repos.d/fedora-updates.repo
```

#### 更换为中科大源

```bash
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.ustc.edu.cn/fedora|g' \
         -i.bak \
         /etc/yum.repos.d/fedora.repo \
         /etc/yum.repos.d/fedora-updates.repo
```

#### 更新缓存

```bash
sudo dnf makecache
```

### 方法2: 手动编辑配置文件

#### 第一步: 备份原有配置

```bash
sudo cp /etc/yum.repos.d/fedora.repo /etc/yum.repos.d/fedora.repo.bak
sudo cp /etc/yum.repos.d/fedora-updates.repo /etc/yum.repos.d/fedora-updates.repo.bak
```

#### 第二步: 编辑fedora.repo

```bash
sudo nano /etc/yum.repos.d/fedora.repo
```

注释掉`metalink=`开头的行,取消注释`baseurl=`行并修改为镜像源地址。

**阿里云源配置示例:**

```ini
[fedora]
name=Fedora $releasever - $basearch
#metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-$releasever&arch=$basearch
baseurl=https://mirrors.aliyun.com/fedora/releases/$releasever/Everything/$basearch/os/
enabled=1
countme=1
metadata_expire=7d
repo_gpgcheck=0
type=rpm
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

**清华源配置示例:**

```ini
[fedora]
name=Fedora $releasever - $basearch
#metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-$releasever&arch=$basearch
baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora/releases/$releasever/Everything/$basearch/os/
enabled=1
countme=1
metadata_expire=7d
repo_gpgcheck=0
type=rpm
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

**中科大源配置示例:**

```ini
[fedora]
name=Fedora $releasever - $basearch
#metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-$releasever&arch=$basearch
baseurl=https://mirrors.ustc.edu.cn/fedora/releases/$releasever/Everything/$basearch/os/
enabled=1
countme=1
metadata_expire=7d
repo_gpgcheck=0
type=rpm
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

#### 第三步: 编辑fedora-updates.repo

```bash
sudo nano /etc/yum.repos.d/fedora-updates.repo
```

**阿里云源配置示例:**

```ini
[updates]
name=Fedora $releasever - $basearch - Updates
#metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-f$releasever&arch=$basearch
baseurl=https://mirrors.aliyun.com/fedora/updates/$releasever/Everything/$basearch/
enabled=1
countme=1
repo_gpgcheck=0
type=rpm
gpgcheck=1
metadata_expire=6h
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

**清华源配置示例:**

```ini
[updates]
name=Fedora $releasever - $basearch - Updates
#metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-f$releasever&arch=$basearch
baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora/updates/$releasever/Everything/$basearch/
enabled=1
countme=1
repo_gpgcheck=0
type=rpm
gpgcheck=1
metadata_expire=6h
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

**中科大源配置示例:**

```ini
[updates]
name=Fedora $releasever - $basearch - Updates
#metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-f$releasever&arch=$basearch
baseurl=https://mirrors.ustc.edu.cn/fedora/updates/$releasever/Everything/$basearch/
enabled=1
countme=1
repo_gpgcheck=0
type=rpm
gpgcheck=1
metadata_expire=6h
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

#### 第四步: 编辑fedora-modular.repo(如果存在)

```bash
sudo nano /etc/yum.repos.d/fedora-modular.repo
```

修改方式与上述相同,将baseurl改为对应镜像源。

**阿里云源:**

```ini
[fedora-modular]
name=Fedora Modular $releasever - $basearch
#metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-modular-$releasever&arch=$basearch
baseurl=https://mirrors.aliyun.com/fedora/releases/$releasever/Modular/$basearch/os/
enabled=1
metadata_expire=7d
repo_gpgcheck=0
type=rpm
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

#### 第五步: 编辑fedora-updates-modular.repo(如果存在)

```bash
sudo nano /etc/yum.repos.d/fedora-updates-modular.repo
```

**阿里云源:**

```ini
[updates-modular]
name=Fedora Modular $releasever - $basearch - Updates
#metalink=https://mirrors.fedoraproject.org/metalink?repo=updates-released-modular-f$releasever&arch=$basearch
baseurl=https://mirrors.aliyun.com/fedora/updates/$releasever/Modular/$basearch/
enabled=1
repo_gpgcheck=0
type=rpm
gpgcheck=1
metadata_expire=6h
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=False
```

#### 第六步: 更新缓存

```bash
sudo dnf clean all
sudo dnf makecache
```

### 方法3: 使用dnf config-manager

#### 禁用metalink,启用baseurl

```bash
sudo dnf config-manager --set-disabled fedora
sudo dnf config-manager --set-disabled updates
```

#### 添加新源

```bash
sudo dnf config-manager --add-repo https://mirrors.aliyun.com/fedora/
```

#### 更新缓存

```bash
sudo dnf makecache
```

## 验证换源成功

### 查看当前源配置

```bash
cat /etc/yum.repos.d/fedora.repo
cat /etc/yum.repos.d/fedora-updates.repo
```

### 测试下载速度

```bash
sudo dnf makecache
```

观察下载速度,应该明显提升。

### 查看源列表

```bash
dnf repolist
```

### 安装测试软件

```bash
sudo dnf install neofetch -y
```

如果安装速度很快,说明换源成功。

## 恢复默认源

### 恢复备份

```bash
sudo cp /etc/yum.repos.d.backup/* /etc/yum.repos.d/
sudo dnf clean all
sudo dnf makecache
```

### 或手动恢复

编辑配置文件,取消注释`metalink=`行,注释掉`baseurl=`行:

```bash
sudo nano /etc/yum.repos.d/fedora.repo
sudo nano /etc/yum.repos.d/fedora-updates.repo
```

恢复为:

```ini
[fedora]
name=Fedora $releasever - $basearch
metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-$releasever&arch=$basearch
#baseurl=https://mirrors.aliyun.com/fedora/releases/$releasever/Everything/$basearch/os/
enabled=1
...
```

更新缓存:

```bash
sudo dnf clean all
sudo dnf makecache
```

## 一键换源脚本

### 阿里云源脚本

创建脚本文件:

```bash
nano change-to-aliyun.sh
```

添加以下内容:

```bash
#!/bin/bash

# 备份原有配置
sudo cp -r /etc/yum.repos.d /etc/yum.repos.d.backup.$(date +%Y%m%d)

# 更换为阿里云源
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.aliyun.com/fedora|g' \
         -i.bak \
         /etc/yum.repos.d/fedora.repo \
         /etc/yum.repos.d/fedora-updates.repo

# 如果存在modular源也一并更换
if [ -f /etc/yum.repos.d/fedora-modular.repo ]; then
    sudo sed -e 's|^metalink=|#metalink=|g' \
             -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.aliyun.com/fedora|g' \
             -i.bak \
             /etc/yum.repos.d/fedora-modular.repo \
             /etc/yum.repos.d/fedora-updates-modular.repo
fi

# 清理并重建缓存
sudo dnf clean all
sudo dnf makecache

echo "已成功更换为阿里云镜像源!"
```

赋予执行权限并运行:

```bash
chmod +x change-to-aliyun.sh
./change-to-aliyun.sh
```

### 清华源脚本

```bash
#!/bin/bash

sudo cp -r /etc/yum.repos.d /etc/yum.repos.d.backup.$(date +%Y%m%d)

sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora|g' \
         -i.bak \
         /etc/yum.repos.d/fedora.repo \
         /etc/yum.repos.d/fedora-updates.repo

if [ -f /etc/yum.repos.d/fedora-modular.repo ]; then
    sudo sed -e 's|^metalink=|#metalink=|g' \
             -e 's|^#baseurl=http://download.example/pub/fedora/linux|baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora|g' \
             -i.bak \
             /etc/yum.repos.d/fedora-modular.repo \
             /etc/yum.repos.d/fedora-updates-modular.repo
fi

sudo dnf clean all
sudo dnf makecache

echo "已成功更换为清华大学镜像源!"
```

## 更换第三方源

### RPM Fusion源换源

RPM Fusion提供Fedora官方不包含的软件包。

#### 启用RPM Fusion

```bash
sudo dnf install https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm
sudo dnf install https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm
```

#### 更换为清华源

```bash
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=https://download1.rpmfusion.org|baseurl=https://mirrors.tuna.tsinghua.edu.cn/rpmfusion|g' \
         -i.bak \
         /etc/yum.repos.d/rpmfusion-*.repo
```

#### 更换为中科大源

```bash
sudo sed -e 's|^metalink=|#metalink=|g' \
         -e 's|^#baseurl=https://download1.rpmfusion.org|baseurl=https://mirrors.ustc.edu.cn/rpmfusion|g' \
         -i.bak \
         /etc/yum.repos.d/rpmfusion-*.repo
```

#### 更新缓存

```bash
sudo dnf makecache
```

### Cisco OpenH264源换源

编辑配置文件:

```bash
sudo nano /etc/yum.repos.d/fedora-cisco-openh264.repo
```

修改为:

```ini
[fedora-cisco-openh264]
name=Fedora $releasever openh264 (From Cisco) - $basearch
#metalink=https://mirrors.fedoraproject.org/metalink?repo=fedora-cisco-openh264-$releasever&arch=$basearch
baseurl=https://mirrors.tuna.tsinghua.edu.cn/fedora/openh264/$releasever/$basearch/
enabled=1
metadata_expire=14d
type=rpm
repo_gpgcheck=0
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$releasever-$basearch
skip_if_unavailable=True
```

## 其他软件源配置

### Docker源换源

#### 添加Docker仓库

```bash
sudo dnf config-manager --add-repo https://mirrors.aliyun.com/docker-ce/linux/fedora/docker-ce.repo
```

#### 或手动编辑

```bash
sudo nano /etc/yum.repos.d/docker-ce.repo
```

```ini
[docker-ce-stable]
name=Docker CE Stable - $basearch
baseurl=https://mirrors.aliyun.com/docker-ce/linux/fedora/$releasever/$basearch/stable
enabled=1
gpgcheck=1
gpgkey=https://mirrors.aliyun.com/docker-ce/linux/fedora/gpg
```

#### 安装Docker

```bash
sudo dnf install docker-ce docker-ce-cli containerd.io -y
```

#### 配置Docker镜像加速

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

#### 临时使用

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple <package>
```

#### 永久配置

```bash
mkdir -p ~/.pip
cat > ~/.pip/pip.conf <<EOF
[global]
index-url = https://pypi.tuna.tsinghua.edu.cn/simple
[install]
trusted-host = pypi.tuna.tsinghua.edu.cn
EOF
```

#### 或使用pip命令配置

```bash
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

### Node.js npm换源

#### 临时使用

```bash
npm install --registry=https://registry.npmmirror.com <package>
```

#### 永久配置

```bash
npm config set registry https://registry.npmmirror.com
```

#### 验证

```bash
npm config get registry
```

#### 或使用cnpm

```bash
npm install -g cnpm --registry=https://registry.npmmirror.com
cnpm install <package>
```

### Rust Cargo换源

编辑配置文件:

```bash
mkdir -p ~/.cargo
nano ~/.cargo/config
```

添加:

```toml
[source.crates-io]
replace-with = 'tuna'

[source.tuna]
registry = "https://mirrors.tuna.tsinghua.edu.cn/git/crates.io-index.git"
```

或使用中科大源:

```toml
[source.crates-io]
replace-with = 'ustc'

[source.ustc]
registry = "https://mirrors.ustc.edu.cn/crates.io-index"
```

## DNF配置优化

### 加速DNF下载

编辑DNF配置:

```bash
sudo nano /etc/dnf/dnf.conf
```

添加以下配置:

```ini
# 最大并行下载数
max_parallel_downloads=10

# 启用最快镜像选择
fastestmirror=True

# 增加超时时间
timeout=60

# 启用增量下载
deltarpm=True

# 保留缓存
keepcache=True
```

### 清理缓存

```bash
sudo dnf clean all
```

### 重建缓存

```bash
sudo dnf makecache --refresh
```

## 常见问题

### 更新时出现GPG签名错误

```bash
sudo rpm --import /etc/pki/rpm-gpg/RPM-GPG-KEY-fedora-$(rpm -E %fedora)-$(uname -m)
```

或临时跳过GPG检查:

```bash
sudo dnf install --nogpgcheck <package>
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
- 优化DNF配置(参考上文)
- 使用`axel`或`aria2`加速下载

安装axel:

```bash
sudo dnf install axel -y
```

配置DNF使用axel:

```bash
sudo nano /etc/dnf/dnf.conf
```

添加:

```ini
pluginpath=/usr/lib/python3.*/site-packages/dnf-plugins
```

### 提示"仓库元数据已过期"

强制刷新元数据:

```bash
sudo dnf clean metadata
sudo dnf makecache --refresh
```

### 某些软件包找不到

检查是否启用了必要的仓库:

```bash
dnf repolist --all
```

启用禁用的仓库:

```bash
sudo dnf config-manager --set-enabled <repo-name>
```

### 更换源后无法更新

检查配置文件语法:

```bash
sudo dnf repolist
```

如果报错,检查repo文件格式是否正确。

恢复备份:

```bash
sudo cp /etc/yum.repos.d.backup/* /etc/yum.repos.d/
```

## 推荐镜像源选择

### 教育网用户

推荐使用教育网镜像:
- 清华大学镜像源(速度快,稳定)
- 中科大镜像源(速度快)
- 上海交大镜像源

### 电信用户

推荐使用:
- 阿里云镜像源(速度快,稳定)
- 网易镜像源

### 联通/移动用户

推荐使用:
- 阿里云镜像源
- 腾讯云镜像源

### 海外用户

使用官方源或就近的区域镜像。

## 镜像源速度测试

### 使用dnf-plugins-core测试

```bash
sudo dnf install dnf-plugins-core -y
sudo dnf config-manager --set-enabled fastestmirror
```

### 手动测试下载速度

```bash
time wget -O /dev/null https://mirrors.aliyun.com/fedora/releases/39/Everything/x86_64/os/repodata/repomd.xml
time wget -O /dev/null https://mirrors.tuna.tsinghua.edu.cn/fedora/releases/39/Everything/x86_64/os/repodata/repomd.xml
time wget -O /dev/null https://mirrors.ustc.edu.cn/fedora/releases/39/Everything/x86_64/os/repodata/repomd.xml
```

比较下载时间,选择最快的源。

## 系统升级注意事项

### 升级Fedora版本

在升级Fedora版本前,建议恢复为官方源:

```bash
sudo cp /etc/yum.repos.d.backup/* /etc/yum.repos.d/
sudo dnf clean all
sudo dnf upgrade --refresh
```

升级完成后再次更换为镜像源。

### 或直接使用镜像源升级

```bash
sudo dnf upgrade --refresh
sudo dnf install dnf-plugin-system-upgrade -y
sudo dnf system-upgrade download --releasever=40
sudo dnf system-upgrade reboot
```

## 参考资料

- [Fedora官方镜像列表](https://admin.fedoraproject.org/mirrormanager/)
- [阿里云镜像站](https://developer.aliyun.com/mirror/)
- [清华大学开源软件镜像站](https://mirrors.tuna.tsinghua.edu.cn/)
- [中科大开源软件镜像](https://mirrors.ustc.edu.cn/)
- [网易开源镜像站](https://mirrors.163.com/)
- [上海交大软件源镜像服务](https://mirror.sjtu.edu.cn/)
- [Fedora DNF文档](https://docs.fedoraproject.org/en-US/quick-docs/dnf/)
