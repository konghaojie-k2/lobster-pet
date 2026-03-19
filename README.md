# 🦞 OpenClaw 小龙虾桌面宠物

一个可爱的桌面宠物应用，小龙虾形态，会显示你的 AI 助手身份信息。

## 功能特性

- 🦞 可爱的小龙虾造型
- 💡 鼠标悬停显示 Identity 信息
- 🖱️ 可拖拽移动位置
- 👆 双击打招呼
- 📌 桌面置顶显示
- 🔔 系统托盘运行

## 快速开始

### 前置要求

- Node.js 18+
- npm 或 yarn

### 安装

```bash
cd lobster-pet
npm install
```

### 运行

```bash
npm start
```

### 构建桌面应用

```bash
# Windows
npm run build

# macOS
npm run build:mac

# Linux
npm run build:linux
```

## 使用说明

1. **显示/隐藏**: 鼠标悬停在小龙虾上显示信息卡片，点击托盘图标切换显示
2. **移动**: 拖拽小龙虾到任意位置
3. **交互**: 双击小龙虾会打招呼
4. **退出**: 右键托盘图标选择"退出"

## 自定义 Identity

编辑 `index.html` 中的 JavaScript 部分来修改显示的信息：

```javascript
document.getElementById('name').textContent = '你的名字';
document.getElementById('creature').textContent = '你的身份';
document.getElementById('vibe').textContent = '你的风格';
document.getElementById('environment').textContent = '你的环境';
```

## 技术栈

- HTML/CSS/JavaScript
- Electron (桌面应用框架)

## 后续计划

- [ ] 添加更多互动动作
- [ ] 支持自定义皮肤
- [ ] 添加语音对话功能
- [ ] 与 OpenClaw 后端集成

---

🦞 Built with ❤️ by MiniMax Assistant
