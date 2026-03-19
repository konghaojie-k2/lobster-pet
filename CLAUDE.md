# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

OpenClaw (小龙虾) is an Electron desktop pet application displaying a pixel art lobster mascot that stays on top of the desktop. It supports drag-to-move, hover-to-show-identity, and voice interaction via TTS/ASR.

## Commands

```bash
# Install dependencies
npm install

# Run in development mode
npm start

# Build Windows executable
npm run build

# Build macOS app
npm run build:mac

# Build Linux AppImage
npm run build:linux
```

## Architecture

- **Electron** main process (`main.js`) handles window management, system tray, and IPC for window dragging
- **Frontend** (`index.html`) is a single-page app containing all UI, CSS animations, TTS/ASR logic, and chat API integration
- **Configuration** (`config.js`) manages API settings, TTS engine options, and user preferences
- Transparent, frameless, always-on-top window with no taskbar presence
- System tray integration for show/hide/quit operations
- `.npmrc` contains Electron mirror config for China (`electron_mirror=https://npmmirror.com/mirrors/electron/`)

## Key Implementation Details

- **TTS**: 阿里云百炼千问 TTS (`qwen3-tts-flash`), HTTP API at `dashscope.aliyuncs.com`
- **ASR**: 阿里云百炼千问 ASR (`qwen3-asr-flash`), OpenAI-compatible endpoint with base64 audio input
- **Audio**: MediaRecorder API outputs `audio/webm;codecs=opus`, converted to base64 Data URL via FileReader
- **Chat Backend**: 飞书机器人 (Feishu bot) - uses tenant_access_token auth (App ID + App Secret)
- **Tray Icon**: Generated programmatically (16x16 pixel buffer), no external image file
- Window close minimizes to tray; only tray menu "退出" actually quits

## Key Files

- `main.js` - Electron main process (window, tray, IPC for dragging)
- `index.html` - Pet UI with CSS animations and all frontend logic
- `config.js` - User configuration (API keys, chat backend, TTS settings)
- `package.json` - Dependencies and build configuration
