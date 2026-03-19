# AGENTS.md

## Project Facts

- Electron desktop pet app: pixel art lobster (16x16 SVG grid), transparent frameless always-on-top window
- Single-page frontend: all UI, animation, TTS, ASR, and API logic lives in `index.html`
- `config.js` is the pre-runtime configuration file; user prefers setting API keys here rather than the in-app settings panel
- TTS engine: 阿里云百炼 千问 TTS (`qwen3-tts-flash`), HTTP API at `dashscope.aliyuncs.com`
- ASR engine: 阿里云百炼 千问 ASR (`qwen3-asr-flash`), OpenAI-compatible endpoint with base64 audio input
- TTS and ASR share the same 百炼 API Key (single `oc_qwenApiKey` in localStorage)
- Audio capture uses MediaRecorder API outputting `audio/webm;codecs=opus`, converted to base64 Data URL via FileReader
- Primary chat backend is 飞书机器人 (Feishu bot), not OpenClaw; the pet is a voice frontend for the user's Feishu bot
- Feishu integration uses tenant_access_token auth (App ID + App Secret), sends to chat, polls for bot reply
- Window close minimizes to system tray; only tray menu "退出" actually quits
- Tray icon is generated programmatically (16x16 pixel buffer), no external image file
- `.npmrc` uses China mirror for Electron downloads

## User Preferences

- Prefers simplicity: remove unused integrations rather than keeping both (e.g., removed Volcengine TTS entirely when switching to Qwen)
- Prefers pre-configuration in `config.js` over runtime settings panel for sensitive values like API keys
- Wants code to be concise ("代码简单一点") — avoid bloated implementations
- Uses 阿里云百炼 (DashScope) as the unified AI service provider (TTS + ASR under one API Key)
- Responds in Chinese; all user-facing UI text should be in Chinese
- When user provides API documentation, expects direct integration implementation without excessive questions
