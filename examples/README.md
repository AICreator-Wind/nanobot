# nanobot 示例代码
nanobot Example Code

这个目录包含了 nanobot 的示例代码，帮助你快速上手。
This directory contains example code for nanobot to help you get started quickly.

## 📚 示例列表 / Example List

### 1. 快速入门 / Quick Start
**文件: `quick_start.py`**

展示如何快速初始化、配置和使用 nanobot。
Shows how to quickly initialize, configure, and use nanobot.

**功能:**
- 初始化 nanobot
- 创建配置文件
- 开始第一次对话

**使用方法:**
```bash
python examples/quick_start.py
```

---

### 2. Telegram 集成 / Telegram Integration
**文件: `telegram_integration.py`**

展示如何配置 nanobot 的 Telegram 集成。
Shows how to configure nanobot's Telegram integration.

**功能:**
- 创建 Telegram Bot
- 配置 Telegram 集成
- 启动网关

**使用方法:**
```bash
python examples/telegram_integration.py
```

**前置条件:**
- Telegram 账号
- 从 @BotFather 创建的 Bot Token
- 从 @userinfobot 获取的用户 ID

---

### 3. 本地模型 / Local Model
**文件: `local_model.py`**

展示如何使用 nanobot 运行本地 LLM 模型（通过 vLLM）。
Shows how to use nanobot with local LLM models (via vLLM).

**功能:**
- 安装 vLLM
- 下载本地模型
- 配置 vLLM 服务器
- 使用本地模型对话

**使用方法:**
```bash
# 先启动 vLLM 服务器（新终端）
vllm serve meta-llama/Llama-3.1-8B-Instruct --port 8000

# 然后运行示例
python examples/local_model.py
```

**前置条件:**
- Python ≥ 3.11
- 已安装 vLLM
- 已下载模型文件

---

## 🔧 运行示例 / Running Examples

### 前置条件 / Prerequisites

1. **安装 nanobot / Install nanobot**
   ```bash
   # 从发布页下载 / Download from releases
   # https://github.com/lightweight-openclaw/nanobot/releases
   ```

2. **安装 Python 依赖 / Install Python dependencies**
   ```bash
   pip install vllm  # 仅用于本地模型示例 / Only for local model example
   ```

### 运行 / Run

```bash
# 进入项目目录 / Enter project directory
cd nanobot

# 运行示例 / Run example
python examples/quick_start.py
```

---

## 📖 更多资源 / More Resources

- **主文档 / Main Docs:** [README.md](../README.md) | [README_zh.md](../README_zh.md)
- **项目主页 / Project:** https://github.com/lightweight-openclaw/nanobot
- **问题反馈 / Issues:** https://github.com/lightweight-openclaw/nanobot/issues

---

## 🤝 贡献示例 / Contributing Examples

欢迎贡献更多示例！
Welcome to contribute more examples!

1. **Fork** 项目
2. **创建** 新示例文件
3. **更新** 这个 README
4. **提交** PR

---

## 📝 许可证 / License

MIT License - 与 nanobot 主项目相同
MIT License - Same as the nanobot main project
