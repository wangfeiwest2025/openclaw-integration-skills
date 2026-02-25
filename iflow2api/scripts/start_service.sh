#!/bin/bash
# iflow2api 服务管理脚本

# 配置
PYTHON_CMD="python3"
HOST="127.0.0.1"
PORT="28000"
LOG_DIR="$HOME/.iflow2api"
PID_FILE="$LOG_DIR/iflow2api.pid"
LOG_FILE="$LOG_DIR/iflow2api.log"

# 创建日志目录
mkdir -p "$LOG_DIR"

# 获取进程 ID
get_pid() {
    if [ -f "$PID_FILE" ]; then
        cat "$PID_FILE"
    fi
}

# 检查服务是否运行
is_running() {
    local pid=$(get_pid)
    if [ -z "$pid" ]; then
        return 1
    fi
    ps -p "$pid" > /dev/null 2>&1
    return $?
}

# 启动服务
start_service() {
    if is_running; then
        echo "❌ iflow2api 已经在运行 (PID: $(get_pid))"
        return 1
    fi

    echo "🚀 启动 iflow2api 服务..."
    nohup $PYTHON_CMD -m iflow2api --host $HOST --port $PORT > "$LOG_FILE" 2>&1 &
    local pid=$!

    echo $pid > "$PID_FILE"

    # 等待服务启动
    sleep 2

    if is_running; then
        echo "✅ iflow2api 启动成功 (PID: $pid)"
        echo "📍 服务地址: http://$HOST:$PORT"
        echo "📊 管理界面: http://$HOST:$PORT/admin"
        echo "📖 API 文档: http://$HOST:$PORT/docs"
        echo "📝 日志文件: $LOG_FILE"
    else
        echo "❌ iflow2api 启动失败，请查看日志: $LOG_FILE"
        rm -f "$PID_FILE"
        return 1
    fi
}

# 停止服务
stop_service() {
    if ! is_running; then
        echo "❌ iflow2api 未运行"
        rm -f "$PID_FILE"
        return 0
    fi

    local pid=$(get_pid)
    echo "🛑 停止 iflow2api 服务 (PID: $pid)..."

    kill $pid 2>/dev/null

    # 等待进程结束
    local count=0
    while is_running && [ $count -lt 10 ]; do
        sleep 1
        count=$((count + 1))
    done

    if is_running; then
        echo "⚠️  服务未正常停止，强制终止..."
        kill -9 $pid 2>/dev/null
    fi

    rm -f "$PID_FILE"
    echo "✅ iflow2api 服务已停止"
}

# 重启服务
restart_service() {
    echo "🔄 重启 iflow2api 服务..."
    stop_service
    sleep 2
    start_service
}

# 显示状态
show_status() {
    if is_running; then
        local pid=$(get_pid)
        local memory=$(ps -o rss= -p $pid 2>/dev/null | awk '{print $1/1024 " MB"}')
        local uptime=$(ps -o etime= -p $pid 2>/dev/null)

        echo "✅ iflow2api 运行中"
        echo "   PID: $pid"
        echo "   内存: $memory"
        echo "   运行时间: $uptime"
        echo "   服务地址: http://$HOST:$PORT"
    else
        echo "❌ iflow2api 未运行"
    fi

    # 检查端口
    if lsof -i :$PORT > /dev/null 2>&1; then
        echo "⚠️  端口 $PORT 被占用"
        lsof -i :$PORT | tail -n +2
    fi
}

# 查看日志
show_logs() {
    if [ -f "$LOG_FILE" ]; then
        tail -f "$LOG_FILE"
    else
        echo "❌ 日志文件不存在: $LOG_FILE"
        return 1
    fi
}

# 显示帮助
show_help() {
    echo "iflow2api 服务管理脚本"
    echo ""
    echo "用法: $0 {start|stop|restart|status|logs|help}"
    echo ""
    echo "命令:"
    echo "  start    - 启动服务"
    echo "  stop     - 停止服务"
    echo "  restart  - 重启服务"
    echo "  status   - 显示服务状态"
    echo "  logs     - 查看实时日志"
    echo "  help     - 显示帮助信息"
    echo ""
    echo "配置:"
    echo "  服务地址: $HOST:$PORT"
    echo "  日志目录: $LOG_DIR"
}

# 主程序
case "${1:-help}" in
    start)
        start_service
        ;;
    stop)
        stop_service
        ;;
    restart)
        restart_service
        ;;
    status)
        show_status
        ;;
    logs)
        show_logs
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        echo "❌ 未知命令: $1"
        echo ""
        show_help
        exit 1
        ;;
esac
