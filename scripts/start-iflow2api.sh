#!/bin/bash
# iflow2api 启动脚本

# 设置变量
IFLOW2API_PORT=28000
IFLOW2API_HOST=127.0.0.1
LOG_FILE="${HOME}/.iflow2api/iflow2api.log"
PID_FILE="${HOME}/.iflow2api/iflow2api.pid"

# 创建必要的目录
mkdir -p "$(dirname "$LOG_FILE")"
mkdir -p "$(dirname "$PID_FILE")"

# 检查 iflow2api 是否已安装
if ! python3 -c "import iflow2api" 2>/dev/null; then
    echo "iflow2api 未安装，请运行: pip3 install iflow2api"
    exit 1
fi

# 检查是否已经在运行
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if ps -p "$OLD_PID" > /dev/null 2>&1; then
        echo "iflow2api 已经在运行中 (PID: $OLD_PID)"
        exit 0
    else
        # PID 文件存在但进程不在，清理
        rm -f "$PID_FILE"
    fi
fi

# 启动 iflow2api
echo "启动 iflow2api 服务..."
nohup python3 -m iflow2api --host "$IFLOW2API_HOST" --port "$IFLOW2API_PORT" \
    >> "$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"

# 等待服务启动
sleep 3

# 检查服务是否成功启动
if [ -f "$PID_FILE" ]; then
    NEW_PID=$(cat "$PID_FILE")
    if ps -p "$NEW_PID" > /dev/null 2>&1; then
        echo "✓ iflow2api 已成功启动"
        echo "  PID: $NEW_PID"
        echo "  端点: http://$IFLOW2API_HOST:$IFLOW2API_PORT/v1"
        echo "  管理界面: http://$IFLOW2API_HOST:$IFLOW2API_PORT/admin"
        echo "  日志文件: $LOG_FILE"
    else
        echo "✗ iflow2api 启动失败，请查看日志: $LOG_FILE"
        rm -f "$PID_FILE"
        exit 1
    fi
else
    echo "✗ iflow2api 启动失败，无法获取 PID"
    exit 1
fi
