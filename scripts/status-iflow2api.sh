#!/bin/bash
# iflow2api 状态检查脚本

PID_FILE="${HOME}/.iflow2api/iflow2api.pid"
IFLOW2API_PORT=28000
IFLOW2API_HOST=127.0.0.1

# 检查 API 是否响应
API_CHECK=$(curl -s --connect-timeout 2 "http://$IFLOW2API_HOST:$IFLOW2API_PORT/v1/models" 2>/dev/null)

if [ $? -eq 0 ] && [ -n "$API_CHECK" ]; then
    echo "iflow2api 运行状态: ✓ 运行中"
    echo "  端点: http://$IFLOW2API_HOST:$IFLOW2API_PORT/v1"
    echo "  管理界面: http://$IFLOW2API_HOST:$IFLOW2API_PORT/admin"
    echo ""

    # 显示可用模型
    echo "API 测试:"
    echo "$API_CHECK" | python3 -c "import sys, json; data = json.load(sys.stdin); print(f'  可用模型数: {len(data[\"data\"])}')" 2>/dev/null

    exit 0
else
    echo "iflow2api 运行状态: ✗ 未运行"
    exit 1
fi
