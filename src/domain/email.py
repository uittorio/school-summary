from typing import List

from src.domain.attachment import Attachment


class Email:
    def __init__(
        self,
        sender: str,
        subject: str,
        body: str,
        attachments: List[Attachment],  # noqa: F821
    ):
        self.sender = sender
        self.subject = subject
        self.body = body
        self.attachments = attachments
