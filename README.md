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

## 快速开始

### 前置要求

- Node.js 18+
- npm 或 yarn
- Python 3.11+ (自动通过 uv 安装)
- uv 包管理器 (自动安装)

### 安装

```bash
cd lobster-pet
npm install

# 安装 nanobot 及初始化配置 (自动完成)
python setup.py
```

### 配置

安装后请编辑配置文件添加你的 API key:

```
vendor/.nanobot/config.json
```

编辑 `providers` 部分添加你的 LLM API key:

```json
{
  "providers": {
    "anthropic": {
      "api_key": "sk-ant-xxxx"
    }
  }
}
```

### 运行

```bash
npm start
```

## 项目结构

```
lobster-pet/
├── vendor/
│   ├── nanobot/          # Nanobot AI 助手源码
│   │   ├── nanobot/      # 主包
│   │   │   ├── channels/ # 渠道 (包含 webhook)
│   │   │   ├── agent/    # Agent 逻辑
│   │   │   └── ...
│   │   ├── pyproject.toml
│   │   └── uv.lock
│   └── .venv/           # Python 虚拟环境 (安装后生成)
├── main.js              # Electron 主进程
├── index.html           # 宠物 UI
└── setup.py            # 安装脚本
```

## 技术栈

- **前端**: HTML/CSS/JavaScript, Electron
- **后端**: Nanobot (Python), Webhook Channel
- **AI**: 支持多种 LLM (Anthropic, OpenAI, DeepSeek 等)

## 使用说明

1. **显示/隐藏**: 鼠标悬停在小龙虾上显示信息卡片，点击托盘图标切换显示
2. **移动**: 拖拽小龙虾到任意位置
3. **交互**: 双击小龙虾会打招呼
4. **语音**: 点击麦克风按钮进行语音对话
5. **退出**: 右键托盘图标选择"退出"

## Nanobot 命令行

安装后可以直接在 `vendor/.venv` 中使用 nanobot:

```bash
# 进入虚拟环境
# Windows
.\vendor\.venv\Scripts\activate

# 或直接使用 python 模块
vendor\.venv\Scripts\python.exe -m nanobot --help
```

## 构建桌面应用

```bash
# Windows
npm run build

# macOS
npm run build:mac

# Linux
npm run build:linux
```

---

🦞 Built with ❤️ by MiniMax Assistant
