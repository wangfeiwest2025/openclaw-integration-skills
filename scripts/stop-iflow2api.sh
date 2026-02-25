#!/bin/bash
# iflow2api 停止脚本

PID_FILE="${HOME}/.iflow2api/iflow2api.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "iflow2api 未在运行（PID 文件不存在）"
    exit 0
fi

PID=$(cat "$PID_FILE")

if ps -p "$PID" > /dev/null 2>&1; then
    echo "停止 iflow2api 服务 (PID: $PID)..."
    kill -TERM "$PID"

    # 等待进程结束
    for i in {1..10}; do
        if ! ps -p "$PID" > /dev/null 2>&1; then
            echo "✓ iflow2api 已成功停止"
            rm -f "$PID_FILE"
            exit 0
        fi
        sleep 1
    done

    # 如果还没结束，强制 kill
    echo "强制停止 iflow2api..."
    kill -KILL "$PID"
    rm -f "$PID_FILE"
    echo "✓ iflow2api 已强制停止"
else
    echo "iflow2api 进程不存在 (PID: $PID)，清理 PID 文件"
    rm -f "$PID_FILE"
fi
