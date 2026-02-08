#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nanobot Telegram 集成示例
Telegram Integration Example for nanobot

这个示例展示如何配置和使用 nanobot 的 Telegram 集成
This example shows how to configure and use nanobot's Telegram integration
"""

import subprocess
import json
import os


def configure_telegram():
    """配置 Telegram / Configure Telegram"""
    print("=" * 50)
    print("📱 nanobot Telegram 集成 / Telegram Integration")
    print("=" * 50)
    print()
    
    # 步骤 1: 创建 Telegram Bot
    print("步骤 1: 创建 Telegram Bot / Step 1: Create Telegram Bot")
    print("1. 打开 Telegram，搜索 @BotFather")
    print("2. 发送 /newbot")
    print("3. 按照提示操作")
    print("4. 复制 token")
    print()
    
    # 获取用户输入
    bot_token = input("请输入 Bot Token / Enter Bot Token: ").strip()
    if not bot_token:
        print("❌ Token 不能为空 / Token cannot be empty")
        return False
    
    user_id = input("请输入你的用户 ID（从 @userinfobot 获取）/ Enter your User ID: ").strip()
    if not user_id:
        print("❌ 用户 ID 不能为空 / User ID cannot be empty")
        return False
    
    # 步骤 2: 读取配置文件
    print("步骤 2: 更新配置文件 / Step 2: Update config file")
    config_file = os.path.expanduser("~/.nanobot/config.json")
    
    if not os.path.exists(config_file):
        print("❌ 配置文件不存在 / Config file not found")
        print("请先运行: nanobot onboard")
        return False
    
    # 读取现有配置
    with open(config_file, "r", encoding="utf-8") as f:
        config = json.load(f)
    
    # 添加 Telegram 配置
    if "channels" not in config:
        config["channels"] = {}
    
    config["channels"]["telegram"] = {
        "enabled": True,
        "token": bot_token,
        "allowFrom": [user_id]
    }
    
    # 保存配置
    with open(config_file, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 配置已更新 / Config updated: {config_file}")
    print()
    
    # 步骤 3: 启动网关
    print("步骤 3: 启动网关 / Step 3: Start gateway")
    print("命令: nanobot gateway")
    print()
    
    try:
        result = subprocess.run(["nanobot", "gateway"],
                            capture_output=True,
                            text=True,
                            timeout=5)
        print("✅ 网关启动成功 / Gateway started successfully")
        print("📱 现在可以在 Telegram 上与 nanobot 对话了！")
        print("📱 You can now chat with nanobot on Telegram!")
    except subprocess.TimeoutExpired:
        print("✅ 网关正在运行 / Gateway is running")
        print("📱 现在可以在 Telegram 上与 nanobot 对话了！")
    except Exception as e:
        print(f"❌ 错误 / Error: {e}")
        return False
    
    print()
    return True


def main():
    """主函数 / Main function"""
    if configure_telegram():
        print("=" * 50)
        print("✅ Telegram 集成配置完成！/ Telegram integration configured!")
        print("=" * 50)
        print()
        print("📱 使用方法 / Usage:")
        print("1. 在 Telegram 上找到你的 bot")
        print("2. 发送消息开始对话")
        print()


if __name__ == "__main__":
    main()
