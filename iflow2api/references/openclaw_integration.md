# OpenClaw 集成详细指南

## 概述

本文档详细介绍如何将 iflow2api 集成到 OpenClaw，使 OpenClaw 能够使用 iFlow CLI 的高级 AI 模型。

## 前提条件

1. OpenClaw 已正确安装
2. iflow2api 服务正常运行（参见 [setup.md](setup.md)）
3. OpenClaw 有足够的 API 密钥管理权限

## 配置步骤

### 1. 定位配置文件

OpenClaw 的模型配置文件位置：

```bash
~/.openclaw/agents/main/agent/models.json
```

### 2. 编辑 models.json

使用文本编辑器打开 `models.json`，在 `providers` 数组中添加 iflow2api 配置：

```json
{
  "providers": [
    {
      "id": "iflow2api",
      "apiType": "openai-completions",
      "baseURL": "http://127.0.0.1:28000/v1",
      "models": [
        {"id": "glm-5"},
        {"id": "glm-4.7"},
        {"id": "glm-4.6"},
        {"id": "deepseek-v3.2-chat"},
        {"id": "qwen3-coder-plus"},
        {"id": "glm-5-code"},
        {"id": "kimi-k2.5"},
        {"id": "kimi-k2-thinking"},
        {"id": "minimax-m2.5"},
        {"id": "qwen-vl-max"}
      ]
    }
  ]
}
```

### 3. 配置参数说明

| 参数 | 说明 | 必需 | 示例 |
|------|------|------|------|
| `id` | Provider 唯一标识符 | 是 | `"iflow2api"` |
| `apiType` | API 类型（OpenAI 兼容） | 是 | `"openai-completions"` |
| `baseURL` | iflow2api 服务地址 | 是 | `"http://127.0.0.1:28000/v1"` |
| `models` | 支持的模型列表 | 是 | `[{"id": "glm-5"}, ...]` |

### 4. 验证配置

重启 OpenClaw gateway 使配置生效：

```bash
openclaw gateway restart
```

验证模型是否正确加载：

```bash
# 列出所有可用模型
openclaw models list

# 查找 iflow2api 模型
openclaw models list | grep iflow2api
```

预期输出应包含 `iflow2api/glm-5` 等模型。

## 使用方法

### 设置默认模型

```bash
# 设置 iflow2api/glm-5 为默认模型
openclaw models set iflow2api/glm-5

# 验证默认模型
openclaw models status
```

### 在对话中使用

在对话中可直接使用 iflow2api 模型：

```
请使用 iflow2api/glm-5 模型帮我分析这段代码

使用 iflow2api/qwen3-coder-plus 编写一个 Python 客户端

请用 iflow2api/kimi-k2.5 总结这个长文档
```

### 模型别名

OpenClaw 支持为模型设置别名，方便使用：

在 `~/.openclaw/agents/main/agent/auth-profiles.json` 中添加别名：

```json
{
  "modelAliases": {
    "glm5": "custom-iflow2api/glm-5",
    "coder": "custom-iflow2api/qwen3-coder-plus",
    "kimi": "custom-iflow2api/kimi-k2.5"
  }
}
```

使用别名：

```
请用 glm5 模型分析这个问题
使用 coder 模型生成代码
```

## 推理输出

iflow2api 支持思考链（reasoning chain）输出，适用于需要多步推理的任务。

### 启用推理输出

在对话中启用：

```
/reasoning on
```

或者在调用时指定：

```
请启用推理输出，分析这个算法的时间复杂度
```

### 推理输出格式

模型会返回两部分内容：

1. **reasoning_content**: 详细的推理过程
2. **content**: 最终答案

示例输出：

```
🧠 推理过程：
首先，我需要分析算法的输入规模和嵌套循环结构...
然后，计算每层的复杂度...
最后，汇总所有层次的复杂度...

答案：
这个算法的时间复杂度是 O(n²)。
```

## 故障排查

### 问题 1: 模型未出现在列表中

**症状**：`openclaw models list` 中看不到 iflow2api 模型

**排查步骤**：

1. 检查 iflow2api 服务是否运行：
```bash
curl http://127.0.0.1:28000/v1/models
```

2. 检查 models.json 语法是否正确：
```bash
python3 -m json.tool ~/.openclaw/agents/main/agent/models.json
```

3. 检查 OpenClaw gateway 日志：
```bash
tail -f ~/.openclaw/logs/gateway.log
```

4. 重启 OpenClaw gateway：
```bash
openclaw gateway restart
```

### 问题 2: 模型调用失败

**症状**：使用模型时报错，如 "connection refused"

**排查步骤**：

1. 验证服务地址是否正确：
```bash
curl http://127.0.0.1:28000/v1/models
```

2. 检查端口是否被占用：
```bash
lsof -i :28000
```

3. 查看 iflow2api 服务日志：
```bash
tail -f ~/.iflow2api/iflow2api.log
```

4. 重启 iflow2api 服务：
```bash
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh restart
```

### 问题 3: 认证失败

**症状**：返回 "401 Unauthorized" 或 "认证失败"

**排查步骤**：

1. 访问管理界面检查登录状态：
```
http://127.0.0.1:28000/admin
```

2. 重新登录 iFlow 账户：
```bash
# 管理界面向导或命令行
python3 -m iflow2api --relogin
```

3. 检查 OAuth 配置：
```bash
cat ~/.iflow2api/config.json
```

## 性能优化

### 批量请求

对于需要多次调用同一模型的任务，OpenClaw 会自动复用连接，提高效率。

### 超时设置

根据模型复杂度调整超时时间：

- 简单对话：30-60 秒
- 代码生成：60-120 秒
- 长文档分析：120-300 秒

在对话中指定：
```
使用 iflow2api/glm-5，设置超时为 240 秒
```

### 缓存策略

OpenClaw 会缓存模型配置，修改后需要重启 gateway：
```bash
openclaw gateway restart
```

## 安全建议

### 端口保护

1. 使用防火墙限制访问：
```bash
# 仅允许本地访问
iptables -A INPUT -p tcp -s 127.0.0.1 --dport 28000 -j ACCEPT
iptables -A INPUT -p tcp --dport 28000 -j DROP
```

2. 使用反向代理（如 nginx）添加认证

### API 密钥管理

iflow2api 使用内置 OAuth，无需额外配置密钥。如需更改 iFlow API Key，编辑：
```bash
~/.iflow/settings.json
```

## 高级配置

### 自定义服务端口

修改 iflow2api 启动参数：
```bash
python3 -m iflow2api --host 127.0.0.1 --port 30000
```

同时更新 models.json：
```json
{
  "providers": [{
    "id": "iflow2api",
    "apiType": "openai-completions",
    "baseURL": "http://127.0.0.1:30000/v1",
    "models": [...]
  }]
}
```

### 多环境配置

为不同环境使用不同的 iflow2api 实例：

**生产环境** (端口 28000):
```json
{"id": "iflow2api-prod", "baseURL": "http://127.0.0.1:28000/v1"}
```

**测试环境** (端口 28001):
```json
{"id": "iflow2api-test", "baseURL": "http://127.0.0.1:28001/v1"}
```

## 参考资料

- [iflow2api GitHub](https://github.com/cacaview/iflow2api)
- [iflow2api API 文档](http://127.0.0.1:28000/docs)
- [设置指南](setup.md)
- [模型详情](models.md)
