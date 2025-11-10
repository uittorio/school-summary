from abc import ABC, abstractmethod
from typing import List

from src.domain.email import Email


class EmailReader(ABC):
    @abstractmethod
    def fetch_new_emails(self, sender_email: str) -> List[Email]:
        pass
