#!/usr/bin/env python3
"""
列出 iflow2api 支持的所有模型及其详细信息
"""

import json
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

# 配置
HOST = "127.0.0.1"
PORT = 28000
BASE_URL = f"http://{HOST}:{PORT}"
TIMEOUT = 10

def send_request(endpoint, data=None):
    """发送 HTTP 请求"""
    url = f"{BASE_URL}{endpoint}"
    headers = {"Content-Type": "application/json"}
    req = Request(url, data=json.dumps(data).encode() if data else None, headers=headers)

    try:
        with urlopen(req, timeout=TIMEOUT) as response:
            return json.loads(response.read().decode())
    except (HTTPError, URLError) as e:
        print(f"❌ 请求失败: {e}")
        sys.exit(1)

def get_model_info():
    """获取模型列表"""
    return send_request("/v1/models")

def print_model_table(models, show_details=False):
    """打印模型表格"""
    if not models:
        print("❌ 没有可用的模型")
        return

    # 按类别分组
    categories = {
        "推理模型（思考链）": ["thinking", "reasoning"],
        "代码模型": ["code", "coder"],
        "多模态模型": ["vl", "vision"],
        "通用对话模型": []
    }

    grouped = {cat: [] for cat in categories.keys()}

    for model in models:
        model_id = model.get("id", "unknown").lower()
        assigned = False

        for category, keywords in categories.items():
            if category == "通用对话模型":
                continue
            if any(kw in model_id for kw in keywords):
                grouped[category].append(model_id)
                assigned = True
                break

        if not assigned:
            grouped["通用对话模型"].append(model_id)

    # 打印各组模型
    print("\n" + "=" * 70)
    print("🤖 iflow2api 支持的模型")
    print("=" * 70)

    for category, model_list in grouped.items():
        if model_list:
            print(f"\n📌 {category}:")
            for model_id in sorted(model_list):
                print(f"   • {model_id}")

                if show_details:
                    print(f"     类型: {'' if category else '通用'}")
            print()

    print(f"📦 共 {len(models)} 个模型")

def print_model_specs():
    """打印模型规格说明"""
    print("\n" + "=" * 70)
    print("📊 模型规格说明")
    print("=" * 70)

    specs = [
        {
            "model": "glm-5",
            "context": "128K",
            "type": "推理",
            "features": "强大的推理能力，支持思考链，推荐用于复杂任务",
            "use_case": "代码分析、问题求解、策略规划"
        },
        {
            "model": "minimax-m2.5",
            "context": "200K",
            "type": "推理",
            "features": "强大的推理和长文本理解能力",
            "use_case": "长文档分析、复杂推理、多轮对话"
        },
        {
            "model": "kimi-k2.5",
            "context": "256K",
            "type": "推理",
            "features": "超长上下文支持，适合长文档和长对话",
            "use_case": "长文档总结、合同分析、长对话"
        },
        {
            "model": "kimi-k2-thinking",
            "context": "-",
            "type": "推理",
            "features": "专门设计用于深度推理",
            "use_case": "复杂问题求解、逻辑推理、数学证明"
        },
        {
            "model": "qwen3-coder-plus",
            "context": "-",
            "type": "代码",
            "features": "强大的代码生成和理解能力",
            "use_case": "代码编写、代码审查、Bug 修复"
        },
        {
            "model": "glm-5-code",
            "context": "-",
            "type": "代码",
            "features": "代码专用模型，性能优秀",
            "use_case": "代码生成、代码优化、文档生成"
        },
        {
            "model": "glm-4.7",
            "context": "-",
            "type": "对话",
            "features": "平衡性能和成本",
            "use_case": "日常对话、问答、文本生成"
        },
        {
            "model": "glm-4.6",
            "context": "-",
            "type": "对话",
            "features": "轻量级通用模型",
            "use_case": "简单任务、快速响应、成本优化"
        },
        {
            "model": "deepseek-v3.2-chat",
            "context": "-",
            "type": "对话",
            "features": "DeepSeek 最新对话模型",
            "use_case": "日常对话、问答、创作"
        },
        {
            "model": "qwen-vl-max",
            "context": "-",
            "type": "多模态",
            "features": "强大的视觉理解能力",
            "use_case": "图像描述、视觉问答、文档 OCR"
        }
    ]

    for spec in specs:
        print(f"\n🔹 {spec['model']}")
        print(f"   上下文: {spec['context']}")
        print(f"   类型: {spec['type']}")
        print(f"   特点: {spec['features']}")
        print(f"   适用: {spec['use_case']}")

def print_usage_guide():
    """打印使用指南"""
    print("\n" + "=" * 70)
    print("📖 使用指南")
    print("=" * 70)

    print("""
在 OpenClaw 中使用模型：

1. 设置默认模型：
   openclaw models set iflow2api/glm-5

2. 在对话中指定模型：
   "请使用 iflow2api/glm-5 模型分析这个代码"

3. 启用推理输出：
   /reasoning on

4. 查看可用模型：
   openclaw models list | grep iflow2api

推荐配置：

- 复杂推理任务: iflow2api/glm-5
- 长文档分析: iflow2api/kimi-k2.5
- 代码编写: iflow2api/qwen3-coder-plus
- 日常对话: iflow2api/glm-4.7
- 视觉理解: iflow2api/qwen-vl-max
""")

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="列出 iflow2api 支持的模型")
    parser.add_argument("-v", "--verbose", action="store_true", help="显示详细信息")
    parser.add_argument("--specs", action="store_true", help="显示模型规格说明")
    parser.add_argument("--guide", action="store_true", help="显示使用指南")
    parser.add_argument("--host", default=HOST, help="服务地址")
    parser.add_argument("--port", type=int, default=PORT, help="服务端口")

    args = parser.parse_args()

    global HOST, PORT, BASE_URL
    HOST = args.host
    PORT = args.port
    BASE_URL = f"http://{HOST}:{PORT}"

    try:
        models = get_model_info()

        if args.specs:
            print_model_specs()

        if args.guide:
            print_usage_guide()

        print_model_table(models.get("data", []), show_details=args.verbose)

        print("\n" + "=" * 70)
        print(f"📍 服务地址: {BASE_URL}")
        print(f"📊 管理界面: {BASE_URL}/admin")
        print("=" * 70)

    except KeyboardInterrupt:
        print("\n\n⚠️  操作被中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ 错误: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
