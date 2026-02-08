#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nanobot 本地模型示例
Local Model Example for nanobot

这个示例展示如何使用 nanobot 运行本地 LLM 模型
This example shows how to use nanobot with local LLM models
"""

import subprocess
import json
import os


def setup_local_model():
    """设置本地模型 / Setup local model"""
    print("=" * 50)
    print("🖥️ nanobot 本地模型 / Local Model")
    print("=" * 50)
    print()
    
    # 步骤 1: 安装 vLLM
    print("步骤 1: 安装 vLLM / Step 1: Install vLLM")
    print("命令: pip install vllm")
    print()
    
    # 步骤 2: 下载模型
    print("步骤 2: 下载模型 / Step 2: Download model")
    print("示例模型: meta-llama/Llama-3.1-8B-Instruct")
    print("Hugging Face: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct")
    print()
    
    # 步骤 3: 启动 vLLM 服务器
    print("步骤 3: 启动 vLLM 服务器 / Step 3: Start vLLM server")
    print("命令: vllm serve meta-llama/Llama-3.1-8B-Instruct --port 8000")
    print()
    
    # 步骤 4: 配置 nanobot
    print("步骤 4: 配置 nanobot / Step 4: Configure nanobot")
    print("配置文件: ~/.nanobot/config.json")
    print()
    
    # 创建配置 / Create config
    config = {
        "providers": {
            "vllm": {
                "apiKey": "dummy",
                "apiBase": "http://localhost:8000/v1"
            }
        },
        "agents": {
            "defaults": {
                "model": "meta-llama/Llama-3.1-8B-Instruct"
            }
        }
    }
    
    # 保存配置 / Save config
    config_dir = os.path.expanduser("~/.nanobot")
    config_file = os.path.join(config_dir, "config.json")
    
    os.makedirs(config_dir, exist_ok=True)
    
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 配置文件已创建 / Config file created: {config_file}")
    print()
    
    # 步骤 5: 测试
    print("步骤 5: 测试 / Step 5: Test")
    print("命令: nanobot agent -m \"Hello from my local LLM!\"")
    print()
    
    try:
        message = "你好，请介绍一下你自己"
        print(f"💬 你 / You: {message}")
        print()
        
        result = subprocess.run(["nanobot", "agent", "-m", message],
                            capture_output=True,
                            text=True,
                            timeout=60)
        
        print(f"🤖 nanobot: {result.stdout}")
    except Exception as e:
        print(f"❌ 错误 / Error: {e}")
    
    print()


def main():
    """主函数 / Main function"""
    setup_local_model()
    
    print("=" * 50)
    print("✅ 完成！/ Done!")
    print("=" * 50)
    print()
    print("📚 更多示例: / More examples: examples/")
    print("📖 文档: / Docs: README.md | README_zh.md")
    print()


if __name__ == "__main__":
    main()
