from src.adapters.gmail_attachment_processor import GmailAttachmentProcessor
from src.adapters.gmail_email_reader import GmailEmailReader
from src.adapters.gmail_service import GmailWrapper
from src.adapters.ollama_email_summarizer import OllamaEmailSummarizer
from src.adapters.telegram_communication_channel import TelegramCommunicationChannel
from src.application.send_summary_use_case import SendSummaryUseCase
from src.cache.files import credentials_file, token_file
from src.configuration.configuration import Configuration


def main():
    print("Starting lunch menu application...")
    configuration = Configuration()
    print(f"School email: {configuration.school_email}")
    print(f"School level: {configuration.school_level}")

    gmail_wrapper = GmailWrapper(
        credentials_path=credentials_file(),
        token_path=token_file(),
    )

    email_reader = GmailEmailReader(
        gmail_wrapper=gmail_wrapper,
        cache_emails=configuration.cache_emails,
        hours_back=configuration.hours_back,
    )

    communication_channel = TelegramCommunicationChannel(
        configuration.bot_token, configuration.chat_id
    )
    email_summarizer = OllamaEmailSummarizer()

    use_case = SendSummaryUseCase(
        email_reader=email_reader,
        email_summarizer=email_summarizer,
        attachment_processor=GmailAttachmentProcessor(
            gmail_wrapper, save_attachment_text=configuration.save_attachment_text
        ),
        communication_channel=communication_channel,
    )

    use_case.execute(configuration.school_email, configuration.school_level)
    print("Done!")


if __name__ == "__main__":
    main()
