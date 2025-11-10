from abc import ABC, abstractmethod


class LunchMenuExtractor(ABC):
    @abstractmethod
    def extract(self, pdf_path: str) -> str:
        pass
