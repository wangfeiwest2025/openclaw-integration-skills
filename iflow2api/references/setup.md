# iflow2api 安装和配置指南

## 系统要求

- Python 3.7 或更高版本
- pip3 包管理器
- 网络连接（用于访问 iFlow OAuth 服务）
- 至少 100MB 可用磁盘空间

## 安装步骤

### 1. 安装 Python

检查 Python 版本：

```bash
python3 --version
# 应显示 Python 3.7.0 或更高版本
```

如果未安装或版本过低：

**macOS (Homebrew):**
```bash
brew install python3
```

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

**CentOS/RHEL:**
```bash
sudo yum install python3 python3-pip
```

### 2. 安装 iflow2api

使用 pip3 安装：

```bash
pip3 install iflow2api
```

验证安装：

```bash
python3 -c "import iflow2api; print(f'iflow2api version: {iflow2api.__version__}')"
```

推荐版本：v1.6.10 或更高

### 3. 创建配置目录

```bash
mkdir -p ~/.iflow2api
```

### 4. 创建配置文件

创建 `~/.iflow2api/config.json`：

```json
{
  "host": "127.0.0.1",
  "port": 28000,
  "log_level": "INFO",
  "oauth": {
    "auto_login": true
  }
}
```

## 首次登录 OAuth

iflow2api 使用 iFlow OAuth 进行身份验证。

### 方法 1: 启动时自动登录

直接启动服务，首次运行会触发登录流程：

```bash
python3 -m iflow2api --host 127.0.0.1 --port 28000
```

服务启动后会提示访问 URL 获取授权码，按照提示完成授权。

### 方法 2: 使用管理界面

访问管理界面完成登录：

```
http://127.0.0.1:28000/admin
```

点击"登录"按钮，按照 iFlow OAuth 流程完成验证。

### 方法 3: 重用 iFlow CLI 凭据

如果已经配置了 iFlow CLI，iflow2api 会自动读取 `~/.iflow/settings.json` 中的凭据。

iFlow CLI 配置：

```bash
# 安装 iflow CLI
npm install -g iflow-cli

# 登录
iflow login

# 验证
iflow whoami
```

配置文件位置：
```json
{
  "api_key": "sk-xxxxxxxxxxxxxxxx",
  "base_url": "https://apis.iflow.cn/v1"
}
```

## 启动服务

### 开发模式（前台运行）

```bash
python3 -m iflow2api --host 127.0.0.1 --port 28000
```

### 生产模式（后台运行）

使用 nohup：

```bash
nohup python3 -m iflow2api \
  --host 127.0.0.1 \
  --port 28000 \
  > ~/.iflow2api/iflow2api.log 2>&1 &

# 保存进程 ID
echo $! > ~/.iflow2api/iflow2api.pid
```

### 使用服务管理脚本

推荐使用技能提供的服务管理脚本：

```bash
# 启动服务
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh start

# 停止服务
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh stop

# 重启服务
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh restart

# 查看状态
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh status
```

## 命令行参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--host` | 监听地址 | `0.0.0.0` |
| `--port` | 监听端口 | `8000` |
| `--log-level` | 日志级别 (DEBUG/INFO/ERROR) | `INFO` |
| `--config` | 配置文件路径 | `~/.iflow2api/config.json` |
| `--relogin` | 强制重新登录 | `false` |

示例：

```bash
python3 -m iflow2api \
  --host 127.0.0.1 \
  --port 28000 \
  --log-level DEBUG
```

## 验证安装

### 1. 检查服务健康

```bash
curl http://127.0.0.1:28000/health
```

预期输出：
```json
{
  "status": "ok"
}
```

### 2. 列出可用模型

```bash
curl http://127.0.0.1:28000/v1/models
```

预期输出应包含模型列表。

### 3. 测试模型调用

```bash
curl -X POST http://127.0.0.1:28000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-5",
    "messages": [{"role": "user", "content": "你好"}]
  }'
```

### 4. 使用检查脚本

```bash
python3 ~/.openclaw/workspace/skills/iflow2api/scripts/check_status.py
```

## 日志管理

### 日志文件位置

默认日志文件：
```
~/.iflow2api/iflow2api.log
```

### 查看日志

```bash
# 查看最近 50 行
tail -n 50 ~/.iflow2api/iflow2api.log

# 实时查看
tail -f ~/.iflow2api/iflow2api.log

# 搜索错误
grep -i error ~/.iflow2api/iflow2api.log
```

### 日志轮转

使用 logrotate 管理日志文件：

创建 `/etc/logrotate.d/iflow2api`：

```
~/.iflow2api/iflow2api.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
    create 0644 wangfei staff
}
```

## 系统服务配置

### macOS (launchd)

创建 `~/Library/LaunchAgents/com.iflow2api.plist`：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.iflow2api</string>

    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>-m</string>
        <string>iflow2api</string>
        <string>--host</string>
        <string>127.0.0.1</string>
        <string>--port</string>
        <string>28000</string>
    </array>

    <key>RunAtLoad</key>
    <true/>

    <key>KeepAlive</key>
    <true/>

    <key>StandardOutPath</key>
    <string>/Users/wangfei/.iflow2api/iflow2api.log</string>

    <key>StandardErrorPath</key>
    <string>/Users/wangfei/.iflow2api/iflow2api.log</string>
</dict>
</plist>
```

加载服务：

```bash
launchctl load ~/Library/LaunchAgents/com.iflow2api.plist
```

### Linux (systemd)

创建 `/etc/systemd/system/iflow2api.service`：

```ini
[Unit]
Description=iflow2api - iFlow CLI OpenAI API
After=network.target

[Service]
Type=simple
User=wangfei
ExecStart=/usr/bin/python3 -m iflow2api --host 127.0.0.1 --port 28000
Restart=always
RestartSec=10
StandardOutput=file:/home/wangfei/.iflow2api/iflow2api.log
StandardError=file:/home/wangfei/.iflow2api/iflow2api.log

[Install]
WantedBy=multi-user.target
```

启用和启动服务：

```bash
sudo systemctl daemon-reload
sudo systemctl enable iflow2api
sudo systemctl start iflow2api
sudo systemctl status iflow2api
```

## 网络配置

### 防火墙配置

**macOS:**
```bash
# 允许本地端口
sudo /usr/libexec/ApplicationFirewall/socketfilterfw --add /usr/bin/python3
```

**Ubuntu (ufw):**
```bash
# 仅允许本地访问
sudo ufw allow from 127.0.0.1 to any port 28000
```

**CentOS (firewalld):**
```bash
sudo firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="127.0.0.1" port protocol="tcp" port="28000" accept'
sudo firewall-cmd --reload
```

### 反向代理（可选）

使用 nginx 添加 HTTPS 和基本认证：

```nginx
server {
    listen 443 ssl;
    server_name iflow2api.example.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    auth_basic "Restricted Access";
    auth_basic_user_file /etc/nginx/.htpasswd;

    location / {
        proxy_pass http://127.0.0.1:28000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 升级

```bash
# 升级 iflow2api
pip3 install --upgrade iflow2api

# 重启服务
bash ~/.openclaw/workspace/skills/iflow2api/scripts/start_service.sh restart
```

## 卸载

```bash
# 卸载包
pip3 uninstall iflow2api

# 删除配置文件
rm -rf ~/.iflow2api

# 停止系统服务
sudo systemctl stop iflow2api
sudo systemctl disable iflow2api
```

## 常见问题

### Q: 端口被占用

```bash
# 查看端口占用
lsof -i :28000

# 更改端口
python3 -m iflow2api --port 28001
```

### Q: OAuth 登录失败

1. 检查网络连接
2. 清除缓存：`rm -rf ~/.iflow2api/oauth_cache`
3. 强制重新登录：`python3 -m iflow2api --relogin`

### Q: 模型列表为空

1. 检查 OAuth 登录状态
2. 访问管理界面：http://127.0.0.1:28000/admin
3. 重新登录 iFlow 账户

## 参考资料

- [iflow2api GitHub](https://github.com/cacaview/iflow2api)
- [iFlow 官方文档](https://iflow.cn/docs)
- [OpenClaw 集成指南](openclaw_integration.md)
- [模型详情](models.md)
