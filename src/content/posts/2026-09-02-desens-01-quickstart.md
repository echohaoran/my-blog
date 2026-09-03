---
title: "DESENS 快速开始"
published: 2026-09-02
description: "了解 DESENS 本地脱敏系统的定位、架构、源码仓库和下载地址。"
tags:
  - 脱敏
  - 教程
  - Rust
  - AI
category: "脱敏工具"
series: "desens"
---

# 多步骤脱敏系统 / Multi-Step Desensitization System

## 介绍

DESENS 是面向任意行业和组织的本机优先型敏感数据脱敏工具。无论是金融、医疗、政务、制造、教育、零售、互联网还是一般企业文档场景，都可以在本地定义并管理适用的敏感字段规则。

## 架构

当前桌面版采用 Vue 3 + Rust + Tauri 2，提供“脱敏”“还原”“敏感字段管理”和“设置”页面，支持自动识别、人工复核、本地自定义规则、训练数据集管理与本地模型扩展。还原结果可在本地直接导出 Word、Excel、CSV、TXT 或 Markdown，不依赖后端转换服务。

## 仓库地址

- [GitHub](https://github.com/echohaoran/File_desensitization)
- [CNB](https://cnb.cool/echohaoran/File_desensitization)
- [Gitee](https://gitee.com/echohaoran/file_desensitization)

## 下载地址

- [GitHub Releases v0.1.16](https://github.com/echohaoran/File_desensitization/releases/tag/v0.1.16)
