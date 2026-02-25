#!/usr/bin/env python3
"""
检查 iflow2api 服务运行状态和可用模型
"""

import json
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

# 配置
Config = {
    "HOST": "127.0.0.1",
    "PORT": 28000,
    "BASE_URL": "http://127.0.0.1:28000",
    "TIMEOUT": 10
}

def get_base_url():
    return f"http://{Config['HOST']}:{Config['PORT']}"

def send_request(endpoint, method="GET", data=None):
    """发送 HTTP 请求"""
    url = f"{get_base_url()}{endpoint}"

    headers = {"Content-Type": "application/json"}

    req = Request(url, data=json.dumps(data).encode() if data else None, headers=headers)
    req.get_method = lambda: method

    try:
        with urlopen(req, timeout=Config["TIMEOUT"]) as response:
            return response.getcode(), json.loads(response.read().decode())
    except HTTPError as e:
        return e.code, json.loads(e.read().decode())
    except URLError as e:
        return None, {"error": str(e)}
    except Exception as e:
        return None, {"error": str(e)}

def check_service():
    """检查服务状态"""
    print("=" * 60)
    print("🔍 检查 iflow2api 服务状态")
    print("=" * 60)

    # 健康检查
    code, data = send_request("/health", "GET")
    if code == 200:
        print(f"✅ 服务运行正常")
        if "status" in data:
            print(f"   State: {data['status']}")
    else:
        print(f"❌ 服务异常: {data.get('error', 'Unknown error')}")
        return False

    # 获取服务信息
    code, data = send_request("/info", "GET")
    if code == 200:
        print(f"\n📊 服务信息:")
        for key, value in data.items():
            print(f"   {key}: {value}")

    return True

def list_models(verbose=False):
    """列出可用模型"""
    print("\n" + "=" * 60)
    print("🤖 可用模型列表")
    print("=" * 60)

    code, data = send_request("/v1/models", "GET")

    if code != 200:
        print(f"❌ 获取模型失败: {data.get('error', 'Unknown error')}")
        return

    models = data.get("data", [])
    if not models:
        print("❌ 没有可用模型")
        return

    print(f"📦 共有 {len(models)} 个模型:\n")

    # 按类型分组
    reasoning_models = []
    code_models = []
    general_models = []
    vision_models = []

    for model in models:
        model_id = model.get("id", "unknown")

        if "thinking" in model_id or "reasoning" in model_id:
            reasoning_models.append(model)
        elif "code" in model_id or "coder" in model_id:
            code_models.append(model)
        elif "vl" in model_id or "vision" in model_id:
            vision_models.append(model)
        else:
            general_models.append(model)

    def print_model_group(title, models):
        if not models:
            return
        print(f"📌 {title}:")
        for model in models:
            model_id = model.get("id", "unknown")
            print(f"   • {model_id}")

            if verbose:
                for key, value in model.items():
                    if key != "id":
                        print(f"     {key}: {value}")
        print()

    print_model_group("推理模型（支持思考链）", reasoning_models)
    print_model_group("代码模型", code_models)
    print_model_group("多模态模型", vision_models)
    print_model_group("通用对话模型", general_models if reasoning_models else models)

def test_endpoint():
    """测试 API 端点"""
    print("\n" + "=" * 60)
    print("🧪 测试 API 端点")
    print("=" * 60)

    endpoints = [
        ("GET", "/v1/models"),
        ("GET", "/health"),
        ("GET", "/info"),
    ]

    for method, endpoint in endpoints:
        code, data = send_request(endpoint, method)
        status_icon = "✅" if code == 200 else "❌"
        print(f"{status_icon} {method:4s} {endpoint:20s} - HTTP {code}")

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="检查 iflow2api 服务状态")
    parser.add_argument("-v", "--verbose", action="store_true", help="显示详细信息")
    parser.add_argument("--host", default=Config["HOST"], help="服务地址")
    parser.add_argument("--port", type=int, default=Config["PORT"], help="服务端口")
    parser.add_argument("--models-only", action="store_true", help="仅显示模型列表")
    parser.add_argument("--test", action="store_true", help="测试 API 端点")

    args = parser.parse_args()

    # 更新配置
    Config["HOST"] = args.host
    Config["PORT"] = args.port
    Config["BASE_URL"] = f"http://{args.host}:{args.port}"

    try:
        if args.models_only:
            list_models(verbose=args.verbose)
        elif args.test:
            test_endpoint()
        else:
            check_service()
            list_models(verbose=args.verbose)
            test_endpoint()

        print("\n" + "=" * 60)
        print("✅ 检查完成")
        print(f"📍 服务地址: {get_base_url()}")
        print(f"📊 管理界面: {get_base_url()}/admin")
        print(f"📖 API 文档: {get_base_url()}/docs")
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\n⚠️  检查被中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ 错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
