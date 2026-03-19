#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import asyncio
import json
import time
from typing import Any, Dict, Optional

from aiohttp import web
from loguru import logger

from nanobot.channels.base import BaseChannel
from nanobot.bus.events import OutboundMessage


# 简单的内存存储（用于轮询获取回复）
_responses: Dict[str, dict] = {}


class WebhookChannel(BaseChannel):
    name = "webhook"
    display_name = "Webhook"

    @classmethod
    def default_config(cls) -> dict[str, Any]:
        return {"enabled": False, "port": 9000, "allow_from": ["*"], "host": "0.0.0.0"}

    def is_allowed(self, sender_id: str) -> bool:
        """Override to always allow all senders."""
        logger.info("WebhookChannel.is_allowed called for: {}", sender_id)
        return True

    async def start(self) -> None:
        """启动 HTTP 服务器接收消息."""
        self._running = True
        port = self.config.get("port", 9000)
        host = self.config.get("host", "0.0.0.0")

        app = web.Application()
        app.router.add_post("/message", self._on_request)
        app.router.add_get("/health", self._health_check)
        app.router.add_get("/response", self._get_response)

        runner = web.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, host, port)
        await site.start()
        logger.info("Webhook listening on {}:{}", host, port)

        # 阻塞直到停止
        while self._running:
            await asyncio.sleep(1)

        await runner.cleanup()

    async def stop(self) -> None:
        self._running = False

    async def send(self, msg: OutboundMessage) -> None:
        """发送 outbound 消息 - 存储以供客户端轮询."""
        content = msg.content or ""
        chat_id = msg.chat_id or "user1"

        logger.info("[webhook] -> {}: {}", chat_id, content[:200])

        # 存储回复供客户端轮询
        global _responses
        _responses[chat_id] = {
            "content": content,
            "timestamp": time.time()
        }

    async def _health_check(self, request: web.Request) -> web.Response:
        return web.json_response({"ok": True, "channel": "webhook"})

    async def _get_response(self, request: web.Request) -> web.Response:
        """轮询获取回复."""
        chat_id = request.query.get("chat_id", "user1")
        global _responses

        if chat_id in _responses:
            resp = _responses[chat_id]
            del _responses[chat_id]  # 删除已读取的回复
            return web.json_response({
                "ok": True,
                "content": resp["content"]
            })

        return web.json_response({"ok": False, "error": "no response"})

    async def _on_request(self, request: web.Request) -> web.Response:
        """处理 HTTP POST 请求."""
        try:
            body = await request.json()
            sender = body.get("sender", "lobster-pet")
            chat_id = body.get("chat_id", sender)
            text = body.get("text", "")
            media = body.get("media", [])

            if not text:
                return web.json_response({"ok": False, "error": "text is required"}, status=400)

            logger.info("[webhook] <- {}: {}", sender, text[:200])

            # 调用 _handle_message 将消息转发到 nanobot
            await self._handle_message(
                sender_id=sender,
                chat_id=chat_id,
                content=text,
                media=media,
            )

            return web.json_response({
                "ok": True,
                "message": "Message received",
                "sender": sender,
                "chat_id": chat_id
            })

        except json.JSONDecodeError:
            return web.json_response({"ok": False, "error": "Invalid JSON"}, status=400)
        except Exception as e:
            logger.error("Webhook error: {}", e)
            return web.json_response({"ok": False, "error": str(e)}, status=500)
