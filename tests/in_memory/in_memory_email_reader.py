from typing_extensions import override

from src.domain.attachment import Attachment
from src.domain.email import Email
from src.domain.ports.email_reader import EmailReader


class InMemoryEmailReader(EmailReader):
    emails: list[Email]

    def __init__(self):
        self.emails = []

    def add_email(
        self, sender: str, subject: str, body: str, attachments: list[Attachment]
    ):
        self.emails.append(Email(sender, subject, body, attachments))

    @override
    def fetch_new_emails(self, sender_email: str) -> list[Email]:
        matching_emails = filter(
            lambda email: email.sender == sender_email, self.emails
        )
        return list(matching_emails)
