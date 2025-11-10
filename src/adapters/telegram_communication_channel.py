import asyncio

import telegram
from typing_extensions import override

from src.domain.ports.communication_channel import CommunicationChannel


class TelegramCommunicationChannel(CommunicationChannel):
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.bot = telegram.Bot(token=bot_token)

    @override
    def send(self, message: str) -> None:
        """Send message to Telegram chat"""
        try:
            # Run the async operation in a synchronous context
            asyncio.run(self._send_async(message))
        except Exception as e:
            print(f"Failed to send message to Telegram: {e}")

    async def _send_async(self, message: str) -> None:
        """Async method to send message to Telegram"""
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode="Markdown",  # Allow basic formatting
            )
            print(f"Successfully sent message to Telegram chat {self.chat_id}")
        except telegram.error.TelegramError as e:
            print(f"Telegram API error: {e}")
            raise e
