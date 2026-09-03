---
title: "DESENS 使用方式"
published: 2026-09-02
description: "通过界面完成文件上传、检测、复核、还原、敏感字段管理和模型设置。"
tags:
  - 脱敏
  - 教程
  - Rust
  - AI
category: "脱敏工具"
series: "desens"
---

# 界面功能介绍

## 首页

首页卡片可以快速跳转到各个功能页。

![DESENS 首页](https://images.echohaoran.top/my-blog/desens/file-20260902131926045.png)

## 脱敏页

### 上传

点击上传图标进行文档上传。为获得更稳定的处理效果，建议将文本文档转换为 `Markdown`，将表格转换为 `CSV`。

### 检测结果

在检测结果窗口中查看完整脱敏列表。

### 原始文件与脱敏文件

- 可以在此窗口可视化对比脱敏效果；取消脱敏时，在左侧检测结果中点击 `x` 删除对应结果。
- `AI 智能脱敏` 需要先在“设置”页面下载模型并打开 AI 功能。
- 鼠标悬浮在脱敏内容上可以进行对比。
- 框选未脱敏内容可以手动脱敏，并添加到敏感字段表。

![AI 智能脱敏](https://images.echohaoran.top/my-blog/desens/file-20260902133303231.png)

![脱敏内容对比](https://images.echohaoran.top/my-blog/desens/file-20260902133430523.png)

![手动脱敏](https://images.echohaoran.top/my-blog/desens/file-20260902133444218.png)

## 还原页

- 左侧可以查看历史脱敏列表，点击后可单独下载对应历史的脱敏对照文件和已脱敏文件。
- 右侧上传脱敏后的文件即可进行还原。
- 还原后提供实时预览和多格式下载。
- 全程不保留敏感文件原文，但仍需自行管理本机产生的映射表、缓存和导出副本。

![还原历史](https://images.echohaoran.top/my-blog/desens/file-20260902133707493.png)

![还原预览](https://images.echohaoran.top/my-blog/desens/file-20260902133837957.png)

![还原下载](https://images.echohaoran.top/my-blog/desens/file-20260902133909084.png)

## 敏感字段

### 新增

可通过“姓名”“关键词”“正则表达式”“算法校验”或“NLP/上下文”手动添加脱敏内容。

![新增敏感字段](https://images.echohaoran.top/my-blog/desens/file-20260902132123137.png)

### 管理

点击脱敏列表后的编辑按钮可以二次修改，点击尾部的 `x` 按钮可以删除。

![管理敏感字段](https://images.echohaoran.top/my-blog/desens/file-20260902134150282.png)

### 正则转换

点击“正则转换”按钮打开转换面板，选择自行添加过的敏感信息源进行正则转换。此功能适合快速添加经常遇到的敏感信息。

![正则转换](https://images.echohaoran.top/my-blog/desens/file-20260902134236934.png)

## 设置

- 在此处下载模型，系统预设 `Qwen 2.5 0.5B Instruct`。
- 也可以下载其他模型并存放到对应的 `/models` 目录，校验登记后使用自定义模型。
- 模型添加完成后，需要打开顶部开关才能使用 AI 脱敏和正则转换功能。
- 超大文件的处理过程可以在任务状态区域监看。

![模型与任务设置](https://images.echohaoran.top/my-blog/desens/file-20260902132157653.png)
