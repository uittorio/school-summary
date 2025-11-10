from src.application.send_summary_use_case import SendSummaryUseCase
from src.domain.attachment import Attachment
from tests.in_memory.in_memory_attachment_processor import InMemoryAttachmentProcessor
from tests.in_memory.in_memory_communication_channel import InMemoryCommunicationChannel
from tests.in_memory.in_memory_email_reader import InMemoryEmailReader
from tests.in_memory.in_memory_email_summarizer import InMemoryEmailSummarizer
from tests.in_memory.in_memory_telegram_channel import InMemoryTelegramChannel


def add_email(email_reader: InMemoryEmailReader, school_email: str):
    email_reader.add_email(school_email, "subject", "email body content", [])


class TestSendSummaryUseCase:
    def test_summary_for_nursery_to_communication_channel(self):
        communication_channel = InMemoryCommunicationChannel()
        email_reader = InMemoryEmailReader()
        use_case = SendSummaryUseCase(
            email_reader,
            InMemoryEmailSummarizer(),
            InMemoryAttachmentProcessor(),
            communication_channel,
        )

        add_email(email_reader, "test@schoolemail.com")
        use_case.execute("test@schoolemail.com", "nursery")

        assert len(communication_channel.sent_messages) == 1

    def test_summarize_email_body(self):
        communication_channel = InMemoryCommunicationChannel()
        email_reader = InMemoryEmailReader()
        email_summarizer = InMemoryEmailSummarizer()
        use_case = SendSummaryUseCase(
            email_reader,
            email_summarizer,
            InMemoryAttachmentProcessor(),
            communication_channel,
        )

        email_body = (
            "Important school announcement about lunch menu changes and upcoming events"
        )
        email_reader.add_email("test@schoolemail.com", "subject", email_body, [])

        use_case.execute("test@schoolemail.com", "nursery")

        assert len(email_summarizer.summarized_content) == 1
        assert email_summarizer.summarized_content[0]["content"] == email_body
        assert email_summarizer.summarized_content[0]["school_level"] == "nursery"

        assert len(communication_channel.sent_messages) == 1
        assert "Summary for nursery" in communication_channel.sent_messages[0]
        assert (
            "Email content about school activities"
            in communication_channel.sent_messages[0]
        )
        assert "Summary for nursery" in communication_channel.sent_messages[0]

    def test_send_summary_to_telegram(self):
        telegram_channel = InMemoryTelegramChannel()
        email_reader = InMemoryEmailReader()
        email_summarizer = InMemoryEmailSummarizer()
        use_case = SendSummaryUseCase(
            email_reader,
            email_summarizer,
            InMemoryAttachmentProcessor(),
            telegram_channel,
        )

        email_body = "Important school announcement about lunch menu changes"
        email_reader.add_email("test@schoolemail.com", "School Update", email_body, [])

        use_case.execute("test@schoolemail.com", "nursery")

        assert telegram_channel.get_message_count() == 1
        sent_message = telegram_channel.get_last_message()
        assert "Summary for nursery" in sent_message
        assert "school activities" in sent_message

    def test_process_pdf_attachments(self):
        telegram_channel = InMemoryTelegramChannel()
        email_reader = InMemoryEmailReader()
        email_summarizer = InMemoryEmailSummarizer()
        attachment_processor = InMemoryAttachmentProcessor()
        use_case = SendSummaryUseCase(
            email_reader,
            email_summarizer,
            attachment_processor,
            telegram_channel,
        )

        pdf_attachment = Attachment(
            filename="lunch_menu.pdf",
            attachment_id="test_attachment_123",
            mime_type="application/pdf",
            size=1024,
        )

        email_body = "Please see attached lunch menu"
        email_reader.add_email(
            "test@schoolemail.com", "Lunch Menu", email_body, [pdf_attachment]
        )

        use_case.execute("test@schoolemail.com", "nursery")

        content = email_summarizer.summarized_content[0]["content"]

        assert "fake attachment lunch_menu.pdf" in content
