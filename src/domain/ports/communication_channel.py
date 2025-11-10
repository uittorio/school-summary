from abc import ABC, abstractmethod


class CommunicationChannel(ABC):
    @abstractmethod
    def send(self, message: str):
        pass
