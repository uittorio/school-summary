from typing import List

from typing_extensions import override

from src.domain.attachment import Attachment
from src.domain.ports.attachment_processor import AttachmentProcessor


class InMemoryAttachmentProcessor(AttachmentProcessor):
    def __init__(self):
        self.processed_attachments = []
        self.extracted_texts = {}

    @override
    def extract_text_from_pdf_attachments(
        self, attachments: List[Attachment], gmail_service=None
    ) -> str:
        """Mock PDF text extraction for testing purposes"""
        if not attachments:
            return ""

        self.processed_attachments.extend(attachments)

        output = ""
        for a in attachments:
            output += f"fake attachment {a.filename}\n"
        return output

    def get_processed_count(self) -> int:
        """Helper method for testing - get count of processed attachments"""
        return len(self.processed_attachments)

    def get_last_processed_filename(self) -> str:
        """Helper method for testing - get last processed filename"""
        if self.processed_attachments:
            return self.processed_attachments[-1].filename
        return ""

    def clear_history(self) -> None:
        """Helper method for testing - clear processing history"""
        self.processed_attachments.clear()
        self.extracted_texts.clear()
