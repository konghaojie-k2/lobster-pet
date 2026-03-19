/**
 * 龙虾宠物 - 配置文件
 * 修改此文件中的值，刷新页面即可生效，无需在页面内手动配置。
 */
const APP_CONFIG = {
  userName: 'User',

  // ── 对话后端：'feishu' | 'openclaw' | 'gateway' | 'nanobot' ───────────────
  chatBackend: 'nanobot',

  // ── Gateway（chatBackend = 'gateway' 时生效）───────────────────────────
  // 直接连接本地 Gateway，作为用户发送消息
  gateway: {
    url:    'http://localhost:10089',
    token:  'b469ba6c1657aa35c1ad1b4f1600a41e7a80b452519f0d1c'
  },

  // ── 飞书机器人（chatBackend = 'feishu' 时生效）──────────────
  // 在 https://open.feishu.cn 创建应用，获取凭证
  // 应用需要 im:message / im:message:readonly 权限
  feishu: {
    appId:     '',   // 飞书应用 App ID
    appSecret: '',   // 飞书应用 App Secret
    chatId:    ''    // 群聊或单聊的 Chat ID
  },

  // ── OpenClaw API（chatBackend = 'openclaw' 时生效）──────────
  apiUrl:   'http://localhost:18789',
  apiToken: '',

  // ── Nanobot Webhook（chatBackend = 'nanobot' 时生效）────────
  nanobot: {
    url:  'http://localhost:9000',  // webhook 地址
    sender: 'lobster-pet',          // 发送者标识
    chatId: 'user1'                 // 会话 ID
  },

  // ── 语音引擎：'browser' | 'qwen-tts' ─────────────────────
  ttsEngine: 'qwen-tts',

  // ── 千问 TTS / ASR（百炼 API Key 同时用于 TTS 和 ASR）──────
  // API Key 来源：https://bailian.console.aliyun.com/ -> API Key 管理
  qwen: {
    apiKey:   '',                // 百炼 API Key（sk-xxx）
    model:    'qwen3-tts-flash', // qwen3-tts-flash / qwen3-tts-instruct-flash
    voice:    'Cherry',          // 音色：Cherry / Serena / Ethan / Chelsie
    langType: 'Chinese'          // Auto / Chinese / English / Japanese / Korean 等
  }
};
