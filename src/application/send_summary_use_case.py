from src.domain.email import Email
from src.domain.ports.attachment_processor import AttachmentProcessor
from src.domain.ports.communication_channel import CommunicationChannel
from src.domain.ports.email_reader import EmailReader
from src.domain.ports.email_summarizer import EmailSummarizer


class SendSummaryUseCase:
    def __init__(
        self,
        email_reader: EmailReader,
        email_summarizer: EmailSummarizer,
        attachment_processor: AttachmentProcessor,
        communication_channel: CommunicationChannel,
    ):
        self.email_reader = email_reader
        self.email_summarizer = email_summarizer
        self.attachment_processor = attachment_processor
        self.communication_channel = communication_channel

    def execute(self, school_email, school_level):
        emails = self.email_reader.fetch_new_emails(school_email)

        print(f"Found {len(emails)} new emails...")

        for email in emails:
            attachment_text = self.extract_attachment_text(email)
            full_message = email.body

            if attachment_text.strip():
                full_message += "\n\n--- Attachment Content ---\n" + attachment_text

            body_summary = self.email_summarizer.summarize(full_message, school_level)

            with open("full_message.txt", "w") as file:
                file.write(full_message)
            self.communication_channel.send(body_summary)

    def extract_attachment_text(self, email: Email):
        attachment_text = ""
        if email.attachments:
            print(f"Processing {len(email.attachments)} attachments...")
            attachment_text = (
                self.attachment_processor.extract_text_from_pdf_attachments(
                    email.attachments
                )
            )

        return attachment_text
