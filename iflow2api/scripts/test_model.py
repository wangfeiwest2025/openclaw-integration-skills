#!/usr/bin/env python3
"""
测试指定模型的调用功能
"""

import json
import sys
import time
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

# 配置
Config = {
    "HOST": "127.0.0.1",
    "PORT": 28000,
    "BASE_URL": "http://127.0.0.1:28000",
    "TIMEOUT": 120
}

def get_base_url():
    return f"http://{Config['HOST']}:{Config['PORT']}"

def send_chat_completion(request_data):
    """发送聊天完成请求"""
    url = f"{get_base_url()}/v1/chat/completions"
    headers = {"Content-Type": "application/json"}

    req = Request(url, data=json.dumps(request_data).encode(), headers=headers)

    try:
        with urlopen(req, timeout=Config["TIMEOUT"]) as response:
            return json.loads(response.read().decode())
    except HTTPError as e:
        error_data = json.loads(e.read().decode())
        raise Exception(f"HTTP {e.code}: {error_data.get('error', 'Unknown error')}")
    except URLError as e:
        raise Exception(f"连接失败: {e}")
    except json.JSONDecodeError as e:
        raise Exception(f"JSON 解析失败: {e}")
    except Exception as e:
        raise Exception(f"请求失败: {e}")

def format_response(response):
    """格式化响应输出"""
    print("\n📤 响应:")
    print("-" * 60)

    if "choices" in response:
        for i, choice in enumerate(response["choices"], 1):
            role = choice.get("message", {}).get("role", "unknown")
            content = choice.get("message", {}).get("content", "")

            print(f"\n[{i}] Role: {role}")
            print(f"Content: {content}")

            # 如果有推理内容
            if "reasoning_content" in choice.get("message", {}):
                reasoning = choice["message"]["reasoning_content"]
                print(f"\n🧠 推理过程:")
                print(f"{reasoning}")

    # 显示使用信息
    if "usage" in response:
        usage = response["usage"]
        print("\n📊 使用统计:")
        print(f"   输入 Token: {usage.get('prompt_tokens', 'N/A')}")
        print(f"   输出 Token: {usage.get('completion_tokens', 'N/A')}")
        print(f"   总 Token: {usage.get('total_tokens', 'N/A')}")

    print("-" * 60)

def test_model(model, message, enable_reasoning=False, temperature=0.7, max_tokens=2000):
    """测试指定模型"""
    print("=" * 60)
    print(f"🧪 测试模型: {model}")
    print("=" * 60)

    request_data = {
        "model": model,
        "messages": [
            {"role": "user", "content": message}
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "reasoning": enable_reasoning
    }

    print(f"\n📥 请求:")
    print(f"   模型: {model}")
    print(f"   消息: {message}")
    print(f"   温度: {temperature}")
    print(f"   最大 Token: {max_tokens}")

    if enable_reasoning:
        print(f"   推理: 启用")

    print("\n⏳ 发送请求...")

    start_time = time.time()
    response = send_chat_completion(request_data)
    elapsed_time = time.time() - start_time

    print(f"\n✅ 请求成功 (耗时: {elapsed_time:.2f}秒)")

    format_response(response)

    return response

def interactive_test():
    """交互式测试"""
    print("=" * 60)
    print("🎮 交互式测试模式")
    print("=" * 60)

    model = input("\n请输入模型名称（默认: glm-5）: ").strip() or "glm-5"
    message = input("请输入测试消息: ").strip()

    if not message:
        print("❌ 消息不能为空")
        return

    enable_reasoning = input("启用推理输出？(y/n, 默认: n) ").strip().lower() == 'y'

    temperature_input = input("温度参数 (0-1, 默认: 0.7) ").strip()
    temperature = float(temperature_input) if temperature_input else 0.7

    try:
        test_model(model, message, enable_reasoning, temperature)
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")

def batch_test(models, message):
    """批量测试多个模型"""
    print("=" * 60)
    print(f"📦 批量测试 {len(models)} 个模型")
    print("=" * 60)

    results = {}

    for model in models:
        print(f"\n{'='*60}")
        print(f"🧪 测试模型: {model}")
        print(f"{'='*60}")

        try:
            response = test_model(model, message)
            results[model] = {"status": "success", "response": response}
        except Exception as e:
            results[model] = {"status": "failed", "error": str(e)}
            print(f"\n❌ 测试失败: {e}")

    # 汇总结果
    print("\n" + "=" * 60)
    print("📊 测试结果汇总")
    print("=" * 60)

    for model, result in results.items():
        status_icon = "✅" if result["status"] == "success" else "❌"
        print(f"{status_icon} {model}: {result['status']}")

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="测试 iflow2api 模型调用")
    parser.add_argument("model", nargs="?", help="模型名称（如 glm-5）")
    parser.add_argument("-m", "--message", default="你好，请介绍一下你自己", help="测试消息")
    parser.add_argument("-r", "--reasoning", action="store_true", help="启用推理输出")
    parser.add_argument("-t", "--temperature", type=float, default=0.7, help="温度参数 (0-1)")
    parser.add_argument("--max-tokens", type=int, default=2000, help="最大输出 Token")
    parser.add_argument("-i", "--interactive", action="store_true", help="交互式测试")
    parser.add_argument("-b", "--batch", nargs="+", help="批量测试多个模型")
    parser.add_argument("--host", default=Config["HOST"], help="服务地址")
    parser.add_argument("--port", type=int, default=Config["PORT"], help="服务端口")

    args = parser.parse_args()

    # 更新配置
    Config["HOST"] = args.host
    Config["PORT"] = args.port
    Config["BASE_URL"] = f"http://{args.host}:{args.port}"

    try:
        if args.interactive:
            interactive_test()
        elif args.batch:
            batch_test(args.batch, args.message)
        elif args.model:
            test_model(
                args.model,
                args.message,
                args.reasoning,
                args.temperature,
                args.max_tokens
            )
        else:
            print("❌ 请指定模型名称或使用 --interactive 交互模式")
            parser.print_help()
            sys.exit(1)

        print("\n" + "=" * 60)
        print("✅ 测试完成")
        print(f"📍 服务地址: {get_base_url()}")
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\n⚠️  测试被中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ 测试失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
