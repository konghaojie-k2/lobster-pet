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
- Python 3.11+ (自动通过 uv 安装)
- uv 包管理器 (自动安装)

### 一键安装

```bash
git clone <repo-url> lobster-pet
cd lobster-pet
npm install
python setup.py
```

### 配置 API Key

编辑生成的配置文件:

```
vendor/.nanobot/config.json
```

添加你的 LLM API key。支持的 provider:

```json
{
  "providers": {
    "anthropic": {
      "api_key": "sk-ant-xxxx"
    },
    "openai": {
      "api_key": "sk-xxxx"
    },
    "deepseek": {
      "api_key": "sk-xxxx"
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
npm start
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
│   │   │   ├── channels/    # 消息渠道 (webhook 内置)
│   │   │   ├── agent/       # Agent 核心逻辑
│   │   │   ├── providers/    # LLM 提供商
│   │   │   ├── bus/         # 消息总线
│   │   │   └── ...
│   │   ├── pyproject.toml   # Python 项目配置
│   │   └── uv.lock          # 依赖锁定
│   └── .nanobot/            # 配置和 workspace (运行时生成)
├── main.js                  # Electron 主进程
├── index.html               # 宠物 UI 界面
├── config.js                # 前端配置
└── setup.py                 # 安装脚本
```

## 配置文件详解

完整配置示例 (`vendor/.nanobot/config.json`):

```json
{
  "agents": {
    "defaults": {
      "model": "anthropic/claude-sonnet-4-5",
      "maxTokens": 8192,
      "contextWindowTokens": 65536,
      "temperature": 0.1,
      "maxToolIterations": 40,
      "workspace": "vendor/.nanobot/workspace"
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
  },
  "tools": {
    "web": {
      "search": {
        "provider": "duckduckgo"
      }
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

## Nanobot 命令行

安装后可使用 nanobot 命令行工具:

```bash
# Windows
.\vendor\.venv\Scripts\activate
nanobot --help

# 或直接运行
vendor\.venv\Scripts\python.exe -m nanobot agent -m "Hello"

# 启动 gateway (桌面宠物已自动启动)
vendor\.venv\Scripts\python.exe -m nanobot gateway --port 9000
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

# 或在配置中更改端口
# 编辑 vendor/.nanobot/config.json
# "channels": { "webhook": { "port": 9001 } }
```

### 语音功能不工作

确保已配置阿里云百炼 API Key (TTS/ASR):

```javascript
// 在 index.html 或设置面板中配置
localStorage.setItem('oc_qwenApiKey', 'your-api-key');
```

### Python 环境问题

重新安装:

```bash
rm -rf vendor/.venv
python setup.py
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

## 相关项目

- [Nanobot](https://github.com/HKUDS/nanobot) - 轻量级个人 AI 助手框架
- [OpenClaw](https://github.com/your-repo) - 本项目

---

🦞 Built with ❤️ by MiniMax Assistant
