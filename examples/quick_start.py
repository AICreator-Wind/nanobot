#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nanobot 快速入门示例
Quick Start Example for nanobot

这个示例展示了如何快速开始使用 nanobot
This example shows how to quickly get started with nanobot
"""

import subprocess
import json
import os


def init_nanobot():
    """初始化 nanobot / Initialize nanobot"""
    print("=" * 50)
    print("🐈 nanobot 快速入门 / Quick Start")
    print("=" * 50)
    print()
    
    # 1. 初始化 nanobot
    print("步骤 1: 初始化 nanobot / Step 1: Initialize nanobot")
    print("命令: nanobot onboard")
    print()
    
    try:
        result = subprocess.run(["nanobot", "onboard"], 
                            capture_output=True, 
                            text=True, 
                            timeout=30)
        print("输出 / Output:", result.stdout)
    except FileNotFoundError:
        print("❌ nanobot 未安装 / nanobot not installed")
        print("请从 https://github.com/lightweight-openclaw/nanobot/releases 下载 / Please download from releases")
        return False
    except Exception as e:
        print(f"❌ 错误 / Error: {e}")
        return False
    
    print()
    return True


def create_config():
    """创建配置文件 / Create config file"""
    print("步骤 2: 创建配置文件 / Step 2: Create config file")
    print("配置文件位置 / Config file location: ~/.nanobot/config.json")
    print()
    
    # 示例配置 / Example config
    config = {
        "providers": {
            "openrouter": {
                "apiKey": "sk-or-v1-xxx"
            }
        },
        "agents": {
            "defaults": {
                "model": "anthropic/claude-opus-4-5"
            }
        },
        "tools": {
            "web": {
                "search": {
                    "apiKey": "BSA-xxx"
                }
            }
        }
    }
    
    # 创建目录 / Create directory
    config_dir = os.path.expanduser("~/.nanobot")
    config_file = os.path.join(config_dir, "config.json")
    
    os.makedirs(config_dir, exist_ok=True)
    
    # 保存配置 / Save config
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 配置文件已创建 / Config file created: {config_file}")
    print(f"📝 请编辑此文件，填入你的 API 密钥 / Please edit this file and add your API keys")
    print()
    
    return True


def start_chat():
    """开始对话 / Start chat"""
    print("步骤 3: 开始对话 / Step 3: Start chat")
    print("命令: nanobot agent -m \"你好\"")
    print()
    
    try:
        # 示例对话 / Example chat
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
    if not init_nanobot():
        return
    
    create_config()
    start_chat()
    
    print("=" * 50)
    print("✅ 完成！/ Done!")
    print("=" * 50)
    print()
    print("📚 更多示例: / More examples: examples/")
    print("📖 文档: / Docs: README.md | README_zh.md")
    print()


if __name__ == "__main__":
    main()
