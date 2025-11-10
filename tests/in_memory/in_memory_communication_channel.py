from typing_extensions import override

from src.domain.ports.communication_channel import CommunicationChannel


class InMemoryCommunicationChannel(CommunicationChannel):
    sent_messages: list[str]

    def __init__(self):
        self.sent_messages = []

    @override
    def send(self, message: str):
        self.sent_messages.append(message)
