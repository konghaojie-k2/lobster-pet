# 🦞 OpenClaw 小龙虾桌面宠物

一个可爱的桌面宠物应用，小龙虾形态，集成了 Nanobot AI 助手，开箱即用。

## 功能特性

- 🦞 可爱的小龙虾造型
- 🤖 内置 Nanobot AI 助手 (基于 webhook channel)
- 💡 鼠标悬停显示 Identity 信息
- 🖱️ 可拖拽移动位置
- 👆 双击打招呼
- 📌 桌面置顶显示
- 🔔 系统托盘运行
- 🎤 语音对话支持 (阿里云百炼 TTS/ASR)

## 工作原理

```
┌─────────────────────────────────────────────────────────────┐
│                    Electron 桌面应用                          │
│  ┌──────────────┐    ┌──────────────────────────────────┐  │
│  │  小龙虾 UI   │───▶│   Webhook HTTP 客户端             │  │
│  │  (index.html)│    │   POST /message                   │  │
│  └──────────────┘    └───────────────┬──────────────────┘  │
│                                      │                      │
└──────────────────────────────────────┼──────────────────────┘
                                       │
                              ┌────────▼────────┐
                              │  Nanobot Gateway │
                              │   (端口 9000)    │
                              │                  │
                              │  ┌────────────┐  │
                              │  │ Webhook    │  │
                              │  │ Channel    │  │
                              │  └─────┬──────┘  │
                              │        │         │
                              │  ┌─────▼──────┐  │
                              │  │  Agent     │  │
                              │  │  Loop      │  │
                              │  └─────┬──────┘  │
                              │        │         │
                              │  ┌─────▼──────┐  │
                              │  │ LLM Provider│  │
                              │  │ (可配置)   │  │
                              │  └────────────┘  │
                              └─────────────────┘
```

## 快速开始

### 前置要求

- Node.js 18+
- npm 或 yarn
- uv 包管理器

### 安装

```bash
git clone <repo-url> lobster-pet
cd lobster-pet
npm install

# 创建虚拟环境并安装依赖
cd vendor/nanobot
uv sync

# 初始化 nanobot 配置 (配置文件在项目根目录 .nanobot/config.json)
uv run nanobot onboard --config ../../.nanobot/config.json
cd ../..
```

### 配置 API Key

编辑生成的配置文件:

```
.nanobot/config.json
```

添加你的 LLM API key:

```json
{
  "providers": {
    "anthropic": {
      "api_key": "sk-ant-xxxx"
    }
  },
  "agents": {
    "defaults": {
      "model": "anthropic/claude-sonnet-4-5"
    }
  }
}
```

### 运行

```bash
# 方式一: 一键启动 (推荐)
npm start
# Nanobot gateway 会自动启动

# 方式二: 手动启动 (调试用)
cd vendor/nanobot
uv run nanobot gateway --config ../../.nanobot/config.json
# 新终端: npm start
```

## 交互说明

| 操作 | 说明 |
|------|------|
| 鼠标悬停 | 显示宠物信息卡片 |
| 双击 | 小龙虾打招呼 |
| 拖拽 | 移动到任意位置 |
| 点击麦克风 | 开始语音对话 |
| 点击托盘图标 | 显示/隐藏宠物 |
| 右键托盘 | 菜单选项 |

## 项目结构

```
lobster-pet/
├── vendor/
│   ├── nanobot/              # Nanobot AI 助手完整源码
│   │   ├── nanobot/         # 主包
│   │   │   ├── channels/     # 消息渠道 (webhook 内置)
│   │   │   ├── agent/        # Agent 核心逻辑
│   │   │   ├── providers/    # LLM 提供商
│   │   │   └── ...
│   │   ├── pyproject.toml    # Python 项目配置
│   │   └── uv.lock           # 依赖锁定
│   └── .venv/               # Python 虚拟环境 (uv sync 生成)
├── .nanobot/                # Nanobot 配置和 workspace
│   └── config.json          # 主配置文件
├── main.js                   # Electron 主进程
├── index.html                # 宠物 UI 界面
└── config.js                # 前端配置
```

## 配置文件详解

完整配置示例 (`.nanobot/config.json`):

```json
{
  "agents": {
    "defaults": {
      "model": "anthropic/claude-sonnet-4-5",
      "maxTokens": 8192,
      "contextWindowTokens": 65536,
      "temperature": 0.1,
      "maxToolIterations": 40,
      "workspace": ".nanobot/workspace"
    }
  },
  "channels": {
    "webhook": {
      "enabled": true,
      "port": 9000,
      "host": "0.0.0.0",
      "allow_from": ["*"]
    }
  },
  "providers": {
    "anthropic": {
      "api_key": "sk-ant-xxxx"
    }
  }
}
```

## 高级配置

### 更换 AI 模型

```json
{
  "agents": {
    "defaults": {
      "model": "openai/gpt-4o"
    }
  }
}
```

支持的模型前缀: `anthropic/`, `openai/`, `deepseek/`, `groq/`, `ollama/` 等。

### 启用 Web Search

```json
{
  "tools": {
    "web": {
      "search": {
        "provider": "brave",
        "api_key": "your-brave-api-key"
      }
    }
  }
}
```

### 工具执行限制

```json
{
  "tools": {
    "exec": {
      "timeout": 120,
      "restrict_to_workspace": true
    }
  }
}
```

### 只启用特定 Channel

默认启用所有 channel。如需只启用 webhook:

```json
{
  "channels": {
    "webhook": {
      "enabled": true
    },
    "feishu": {
      "enabled": false
    }
  }
}
```

## Nanobot 命令行

```bash
# 进入虚拟环境
.\vendor\.venv\Scripts\activate

# 查看帮助
nanobot --help

# 交互模式
nanobot agent

# 启动 gateway
nanobot gateway

# 初始化配置
nanobot onboard
```

## 构建桌面应用

```bash
# Windows 便携版
npm run build

# macOS
npm run build:mac

# Linux
npm run build:linux
```

构建输出在 `dist/` 目录。

## 故障排除

### 端口被占用

如果端口 9000 被占用:

```bash
# 查找占用进程
netstat -ano | findstr :9000
```

### Python 环境问题

重新安装:

```bash
rm -rf vendor/.venv
uv sync
```

## 技术栈

| 层级 | 技术 |
|------|------|
| 桌面框架 | Electron |
| 前端 | HTML/CSS/JavaScript |
| 后端 AI | Nanobot (Python) |
| 通信协议 | Webhook HTTP |
| LLM | LiteLLM (多提供商统一接口) |
| Python 环境 | uv |

---

🦞 Built with ❤️ by MiniMax Assistant
