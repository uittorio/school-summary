from typing_extensions import override

from src.domain.ports.communication_channel import CommunicationChannel


class InMemoryTelegramChannel(CommunicationChannel):
    def __init__(self):
        self.sent_messages = []
        self.chat_id = "test_chat_123"
        self.bot_token = "test_token"

    @override
    def send(self, message: str) -> None:
        """Store message for testing purposes"""
        self.sent_messages.append(
            {
                "message": message,
                "chat_id": self.chat_id,
                "timestamp": "2024-01-01T00:00:00Z",  # Mock timestamp
            }
        )
        print(f"[MOCK TELEGRAM] Sent to {self.chat_id}: {message}")

    def clear_messages(self) -> None:
        """Helper method to clear sent messages for testing"""
        self.sent_messages.clear()

    def get_last_message(self) -> str:
        """Helper method to get the last sent message"""
        if self.sent_messages:
            return self.sent_messages[-1]["message"]
        return ""

    def get_message_count(self) -> int:
        """Helper method to get the count of sent messages"""
        return len(self.sent_messages)
