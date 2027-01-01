---
title: "PVE如何显卡直通到虚拟机"
published: 2026-04-08
category: "系统管理"
lang: "zh"
draft: false
series: "系统运维与自动化"
tags:
  - "PVE"
  - "虚拟化"
  - "硬件直通"
description: "配置步骤 第一步：启用BIOS/UEFI中的虚拟化功能 1. 进入BIOS/UEFI设置 2. 启用以下选项： Intel: Intel VT x , In…"
---

## 配置步骤

### 第一步：启用BIOS/UEFI中的虚拟化功能

1. 进入BIOS/UEFI设置
2. 启用以下选项：
   - Intel: `Intel VT-x`, `Intel VT-d`
   - AMD: `SVM Mode`, `IOMMU`
3. 保存并重启

### 第二步：修改GRUB启用IOMMU

编辑GRUB配置文件：

```bash
nano /etc/default/grub
```

**Intel CPU**修改为：
```
GRUB_CMDLINE_LINUX_DEFAULT="quiet intel_iommu=on iommu=pt pcie_acs_override=downstream,multifunction video=efifb:off"
```

**AMD CPU**修改为：
```
GRUB_CMDLINE_LINUX_DEFAULT="quiet amd_iommu=on iommu=pt pcie_acs_override=downstream,multifunction video=efifb:off"
```

**参数说明：**
- `intel_iommu=on` / `amd_iommu=on`: 启用IOMMU
- `iommu=pt`: 性能优化
- `pcie_acs_override=downstream,multifunction`: 绕过ACS限制
- `video=efifb:off`: 禁用EFI framebuffer（可选）

更新GRUB：
```bash
update-grub
```

### 第三步：加载VFIO模块

编辑模块配置：

```bash
nano /etc/modules
```

添加以下内容：
```
vfio
vfio_iommu_type1
vfio_pci
vfio_virqfd
```

### 第四步：查找显卡信息

查看所有PCI设备：

```bash
lspci -nn | grep -i vga
```

或查看显卡和音频设备：

```bash
lspci -nn | grep -E "VGA|Audio"
```

输出示例：
```
01:00.0 VGA compatible controller [0300]: NVIDIA Corporation GA106 [GeForce RTX 3060] [10de:2504] (rev a1)
01:00.1 Audio device [0403]: NVIDIA Corporation GA106 High Definition Audio Controller [10de:228e] (rev a1)
```

记录：
- **设备ID**: `01:00.0` 和 `01:00.1`
- **硬件ID**: `10de:2504` 和 `10de:228e`

### 第五步：屏蔽显卡驱动

创建黑名单配置：

```bash
nano /etc/modprobe.d/blacklist.conf
```

**NVIDIA显卡**添加：
```
blacklist nouveau
blacklist nvidia
blacklist nvidiafb
blacklist nvidia_drm
blacklist nvidia_modeset
```

**AMD显卡**添加：
```
blacklist radeon
blacklist amdgpu
```

### 第六步：配置VFIO绑定显卡

创建VFIO配置：

```bash
nano /etc/modprobe.d/vfio.conf
```

添加显卡和音频设备的硬件ID：
```
options vfio-pci ids=10de:2504,10de:228e disable_vga=1
```

**参数说明：**
- `ids=`: 显卡和音频设备的硬件ID（用逗号分隔）
- `disable_vga=1`: 禁用VGA仲裁（可选）

### 第七步：更新initramfs

```bash
update-initramfs -u -k all
```

### 第八步：重启系统

```bash
reboot
```

### 第九步：验证IOMMU和VFIO

检查IOMMU是否启用：

```bash
dmesg | grep -e DMAR -e IOMMU
```

应该看到类似输出：
```
DMAR: IOMMU enabled
```

检查VFIO是否绑定显卡：

```bash
lspci -nnk -d 10de:2504
```

应该看到：
```
Kernel driver in use: vfio-pci
```

查看IOMMU分组：

```bash
find /sys/kernel/iommu_groups/ -type l
```

或使用脚本查看：

```bash
#!/bin/bash
shopt -s nullglob
for g in /sys/kernel/iommu_groups/*; do
    echo "IOMMU Group ${g##*/}:"
    for d in $g/devices/*; do
        echo -e "\t$(lspci -nns ${d##*/})"
    done;
done;
```

### 第十步：创建虚拟机

1. 在PVE Web界面创建虚拟机
2. **重要配置**：
   - 系统：选择 `OVMF (UEFI)`
   - 机器：选择 `q35`
   - BIOS：选择 `OVMF (UEFI)`
   - 添加EFI磁盘
   - CPU类型：选择 `host`

通过命令行创建示例：

```bash
qm create 100 --name "Gaming-VM" --memory 16384 --cores 8 --cpu host --machine q35 --bios ovmf
```

### 第十一步：添加显卡到虚拟机

#### 方法1：通过Web界面

1. 选择虚拟机
2. 硬件 → 添加 → PCI设备
3. 选择显卡设备 `01:00.0`
4. 勾选：
   - ✓ 所有功能（All Functions）
   - ✓ 主GPU（Primary GPU）
   - ✓ PCIe
   - ✓ ROM-Bar

5. 重复添加音频设备 `01:00.1`（如果需要）

#### 方法2：通过命令行

```bash
qm set 100 -hostpci0 01:00,pcie=1,rombar=1,x-vga=1
```

**参数说明：**
- `01:00`: 显卡设备ID（会自动包含所有功能）
- `pcie=1`: 作为PCIe设备
- `rombar=1`: 启用ROM bar
- `x-vga=1`: 设置为主显卡

### 第十二步：配置虚拟机其他设置

编辑虚拟机配置文件：

```bash
nano /etc/pve/qemu-server/100.conf
```

添加或修改以下内容：

```
args: -cpu host,kvm=off,hv_vendor_id=proxmox
cpu: host,hidden=1,flags=+pcid
machine: q35
bios: ovmf
```

**参数说明：**
- `kvm=off`: 隐藏KVM特征（防止NVIDIA驱动检测虚拟机）
- `hv_vendor_id=proxmox`: 设置Hyper-V vendor ID
- `hidden=1`: 隐藏虚拟化特征
- `+pcid`: 启用PCID支持

### 第十三步：启动虚拟机并安装驱动

1. 启动虚拟机
2. 安装操作系统
3. 安装显卡驱动
   - NVIDIA: 从官网下载驱动
   - AMD: 从官网下载驱动

### 第十四步：验证直通成功

#### Windows虚拟机

1. 打开设备管理器
2. 查看显示适配器
3. 确认显卡正常工作

运行GPU-Z或其他工具检查显卡信息。

#### Linux虚拟机

```bash
lspci | grep -i vga
nvidia-smi  # NVIDIA显卡
```
echo efi-framebuffer.0 > /sys/bus/platform/drivers/efi-framebuffer/unbind
modprobe -r nvidia_drm
modprobe -r nvidia_modeset
modprobe -r nvidia
modprobe vfio-pci
```

创建关闭脚本：

```bash
nano /usr/local/bin/vfio-teardown.sh
```

```bash
#!/bin/bash
modprobe -r vfio-pci
modprobe nvidia
modprobe nvidia_modeset
modprobe nvidia_drm
echo 1 > /sys/class/vtconsole/vtcon0/bind
echo 1 > /sys/class/vtconsole/vtcon1/bind
echo efi-framebuffer.0 > /sys/bus/platform/drivers/efi-framebuffer/bind
```

设置权限：

```bash
chmod +x /usr/local/bin/vfio-startup.sh
chmod +x /usr/local/bin/vfio-teardown.sh
```

配置虚拟机钩子：

```bash
nano /etc/pve/qemu-server/100.conf
```

添加：
```
hookscript: local:snippets/vfio-hook.pl
```

**解决方案**：

- 确保虚拟机使用UEFI启动
- 添加 `x-vga=1` 参数
- 提取并使用显卡VBIOS

提取VBIOS：

```bash
cd /sys/bus/pci/devices/0000:01:00.0/
echo 1 > rom
cat rom > /usr/share/kvm/vbios.bin
echo 0 > rom
```

使用VBIOS：

```bash
qm set 100 -hostpci0 01:00,pcie=1,rombar=1,romfile=vbios.bin
```

### NVIDIA驱动报错Code 43

**解决方案**：

编辑虚拟机配置：

```bash
nano /etc/pve/qemu-server/100.conf
```

添加：
```
args: -cpu host,kvm=off,hv_vendor_id=whatever
cpu: host,hidden=1
```

### 音频不工作

**解决方案**：

确保显卡的音频设备也已直通：

```bash
qm set 100 -hostpci1 01:00.1
```

### 性能不佳

**解决方案**：

1. 启用CPU host模式
2. 启用大页内存（Hugepages）

```bash
nano /etc/sysctl.conf
```

添加：
```
vm.nr_hugepages = 5120
```

应用：
```bash
sysctl -p
```

虚拟机配置添加：
```
hugepages: 1024
```

3. 绑定CPU核心

```bash
qm set 100 -vcpus 8 -affinity 0-7
```

### 无法启动虚拟机

**检查日志**：

```bash
tail -f /var/log/pve/qemu-server/100.log
```
apt install git dkms build-essential
git clone https://github.com/gnif/vendor-reset.git
cd vendor-reset
dkms install .
echo "vendor-reset" >> /etc/modules
```

