from abc import ABC, abstractmethod


class EmailSummarizer(ABC):
    @abstractmethod
    def summarize(self, content: str, school_level: str) -> str:
        pass
