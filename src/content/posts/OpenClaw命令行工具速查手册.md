---
title: "OpenClaw命令行工具速查手册"
published: 2026-04-08
tags:
  - "OpenClaw"
category: "OpenClaw"
series: "AI应用"
description: "OpenClaw 命令行工具速查手册 概述 OpenClaw 提供了丰富的命令行工具，方便用户快速配置、管理和使用 AI 助手。本文档整理了最常用的 CLI…"
---

# OpenClaw 命令行工具速查手册

## 概述

OpenClaw 提供了丰富的命令行工具，方便用户快速配置、管理和使用 AI 助手。本文档整理了最常用的 CLI 命令和斜杠命令，帮助你高效地操作 OpenClaw。

---

## CLI 命令

### 查看帮助

```bash
# 查看所有可用命令
openclaw --help

# 查看特定命令的帮助
openclaw <command> --help

# 查看版本信息
openclaw --version
```

### 初始化配置

```bash
# 启动配置向导
openclaw onboard

# 初始化配置文件
openclaw init

# 验证配置
openclaw config validate
```

### 服务管理

```bash
# 启动 OpenClaw 服务
openclaw start

# 停止 OpenClaw 服务
openclaw stop

# 重启 OpenClaw 服务
openclaw restart

# 查看服务状态
openclaw status

# 查看服务日志
openclaw logs

# 实时查看日志
openclaw logs -f
```

### Agent 管理

```bash
# 列出所有 Agent
openclaw agent list

# 查看特定 Agent 信息
openclaw agent info <agent-id>

# 创建新 Agent
openclaw agent create <name>

# 删除 Agent
openclaw agent delete <agent-id>

# 启用 Agent
openclaw agent enable <agent-id>

# 禁用 Agent
openclaw agent disable <agent-id>

# 重新加载 Agent 配置
openclaw agent reload
```

### 技能管理

```bash
# 列出已安装的技能
openclaw skill list

# 安装技能
openclaw skill install <skill-name>

# 卸载技能
openclaw skill uninstall <skill-name>

# 更新技能
openclaw skill update <skill-name>

# 搜索技能
openclaw skill search <keyword>
```

### 渠道管理

```bash
# 列出所有渠道
openclaw channel list

# 查看渠道状态
openclaw channel status <channel-name>

# 添加渠道
openclaw channel add <channel-name>

# 删除渠道
openclaw channel remove <channel-name>

# 测试渠道连接
openclaw channel test <channel-name>
```

### 工作流管理

```bash
# 列出所有工作流
openclaw workflow list

# 执行工作流
openclaw workflow run <workflow-id>

# 查看工作流状态
openclaw workflow status <execution-id>

# 暂停工作流
openclaw workflow pause <execution-id>

# 恢复工作流
openclaw workflow resume <execution-id>

# 取消工作流
openclaw workflow cancel <execution-id>

# 查看工作流日志
openclaw workflow logs <execution-id>
```

### 模型管理

```bash
# 列出可用模型
openclaw model list

# 设置默认模型
openclaw model default <model-id>

# 添加模型提供商
openclaw model provider add <provider-name>

# 移除模型提供商
openclaw model provider remove <provider-name>

# 测试模型连接
openclaw model test <model-id>
```

### 配置管理

```bash
# 查看当前配置
openclaw config show

# 编辑配置
openclaw config edit

# 导出配置
openclaw config export <output-file>

# 导入配置
openclaw config import <input-file>

# 重置配置
openclaw config reset
```

### 数据管理

```bash
# 查看数据目录
openclaw data dir

# 备份数据
openclaw data backup <backup-path>

# 恢复数据
openclaw data restore <backup-path>

# 清理缓存
openclaw data clear-cache

# 查看数据大小
openclaw data size
```

### 诊断工具

```bash
# 运行诊断
openclaw diagnose

# 健康检查
openclaw health

# 查看系统信息
openclaw info

# 生成诊断报告
openclaw report generate
```

---

## 斜杠命令（聊天中）

斜杠命令可以在 OpenClaw 的聊天界面中使用，用于快速执行特定操作。

### 帮助命令

```
/help                    # 显示帮助信息
/commands               # 列出所有可用命令
/about                  # 关于 OpenClaw
```

### 会话管理

```
/clear                  # 清除当前对话历史
/new                    # 开始新的对话
/history                # 查看对话历史
/export                 # 导出对话内容
/reset                  # 重置 Agent 状态
```

### Agent 操作

```
/agent list             # 列出可用 Agent
/agent switch <name>    # 切换到指定 Agent
/agent info             # 查看当前 Agent 信息
/agent reset            # 重置当前 Agent
```

### 技能操作

```
/skill list             # 列出可用技能
/skill use <name>       # 使用指定技能
/skill info <name>      # 查看技能信息
```

### 工作流操作

```
/workflow list          # 列出可用工作流
/workflow run <name>    # 运行工作流
/workflow status        # 查看工作流状态
```

### 配置操作

```
/config show            # 显示当前配置
/config model <model>   # 切换模型
/config temp <value>    # 设置温度参数
/config max <value>     # 设置最大 Token 数
```

### 文件操作

```
/file list              # 列出可访问的文件
/file read <path>       # 读取文件内容
/file write <path>      # 写入文件内容
/file delete <path>     # 删除文件
```

### 工具操作

```
/tool list              # 列出可用工具
/tool use <name>        # 使用指定工具
/tool search <keyword>  # 搜索工具
```

### 任务管理

```
/task list              # 列出运行中的任务
/task stop <id>         # 停止指定任务
/task status <id>       # 查看任务状态
```

### 记忆操作

```
/memory save            # 保存当前对话到记忆
/memory recall          # 检索相关记忆
/memory clear           # 清除记忆
/memory search <query>  # 搜索记忆
```

---

## 常用组合命令

### 快速重启服务

```bash
# 停止并重新启动
openclaw stop && openclaw start

# 重启并查看日志
openclaw restart && openclaw logs -f
```

### 批量更新技能

```bash
# 更新所有已安装的技能
openclaw skill list | awk '{print $1}' | xargs -I {} openclaw skill update {}
```

### 配置备份

```bash
# 创建配置备份
openclaw config export backup-$(date +%Y%m%d).yaml

# 备份完整数据
openclaw data backup backup-$(date +%Y%m%d).tar.gz
```

### 健康检查

```bash
# 全面健康检查
openclaw health && openclaw diagnose
```

### 清理和优化

```bash
# 清理缓存和日志
openclaw data clear-cache

# 清理旧备份
find ~/.openclaw/backups -name "*.tar.gz" -mtime +30 -delete
```

---

## 环境变量

OpenClaw 支持通过环境变量进行配置。

### 通用配置

```bash
# API Key
export OPENCLAW_API_KEY="your-api-key"

# API 端点
export OPENCLAW_API_ENDPOINT="https://api.openclaw.ai"

# 配置目录
export OPENCLAW_CONFIG_DIR="~/.openclaw"

# 数据目录
export OPENCLAW_DATA_DIR="~/.openclaw/data"
```

### 模型配置

```bash
# 默认模型
export OPENCLAW_DEFAULT_MODEL="gpt-4o-mini"

# 温度参数
export OPENCLAW_TEMPERATURE=0.7

# 最大 Token 数
export OPENCLAW_MAX_TOKENS=2000
```

### 日志配置

```bash
# 日志级别
export OPENCLAW_LOG_LEVEL="info"

# 日志文件
export OPENCLAW_LOG_FILE="~/.openclaw/logs/openclaw.log"
```

### 网络配置

```bash
# 代理设置
export HTTP_PROXY="http://proxy.example.com:8080"
export HTTPS_PROXY="http://proxy.example.com:8080"

# 超时设置
export OPENCLAW_TIMEOUT=30
```

---

## 快捷键

### 终端快捷键

```
Ctrl + C          # 停止当前命令
Ctrl + Z          # 暂停当前命令
Ctrl + D          # 退出会话
Ctrl + L          # 清屏
Ctrl + A          # 移动到行首
Ctrl + E          # 移动到行尾
Ctrl + U          # 删除到行首
Ctrl + K          # 删除到行尾
```

### 聊天界面快捷键

```
Ctrl + Enter      # 发送消息
Ctrl + C          # 取消输入
Ctrl + L          # 清屏
↑ / ↓            # 浏览历史命令
Tab               # 自动补全
```

---

## 故障排查命令

### 连接问题

```bash
# 测试 API 连接
openclaw model test

# 检查网络连接
curl -I https://api.openclaw.ai

# 查看端口占用
netstat -ano | findstr :3000  # Windows
lsof -i :3000                 # Linux/macOS
```

### 性能问题

```bash
# 查看资源使用
openclaw info

# 查看性能指标
openclaw diagnose

# 查看详细日志
openclaw logs -f --level=debug
```

### 配置问题

```bash
# 验证配置
openclaw config validate

# 查看当前配置
openclaw config show

# 重置配置
openclaw config reset
```

---

## 最佳实践

### 日常使用

1. **定期备份**：每周备份一次配置和数据
2. **监控日志**：定期检查日志文件，及时发现异常
3. **更新维护**：及时更新 OpenClaw 和技能到最新版本

### 性能优化

1. **清理缓存**：定期清理缓存释放空间
2. **调整参数**：根据实际需求调整温度和 Token 限制
3. **选择模型**：根据任务复杂度选择合适的模型

### 安全建议

1. **保护密钥**：不要将 API Key 提交到版本控制
2. **使用环境变量**：敏感信息使用环境变量存储
3. **限制访问**：配置适当的权限和访问控制

---

## 常见问题

### Q: 如何查看所有可用命令？

```bash
# CLI 命令
openclaw --help

# 聊天斜杠命令
/help 或 /commands
```

### Q: 命令执行失败怎么办？

```bash
# 查看详细错误信息
openclaw logs -f

# 运行诊断
openclaw diagnose

# 验证配置
openclaw config validate
```

### Q: 如何更新 OpenClaw？

```bash
# 使用包管理器更新
npm update -g openclaw

# 或重新安装最新版本
npm install -g openclaw@latest
```

### Q: 如何卸载 OpenClaw？

```bash
# 卸载程序
npm uninstall -g openclaw

# 删除配置和数据
rm -rf ~/.openclaw
```

---

## 资源链接

- **官方文档**: https://docs.openclaw.ai/cli
- **GitHub 仓库**: https://github.com/openclaw/openclaw
- **社区支持**: https://community.openclaw.ai

---

*最后更新: 2026-03-12*
*作者: EchoHaoRan*