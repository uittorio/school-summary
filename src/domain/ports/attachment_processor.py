from abc import ABC, abstractmethod
from typing import List

from src.domain.attachment import Attachment


class AttachmentProcessor(ABC):
    @abstractmethod
    def extract_text_from_pdf_attachments(self, attachments: List[Attachment]) -> str:
        pass
