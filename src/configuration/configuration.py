import os

from dotenv.main import load_dotenv

load_dotenv()


class Configuration:
    def __init__(self):
        self.hours_back = int(os.getenv("EMAIL_HOURS_BACK", "1"))
        self.cache_emails = os.getenv("CACHE_EMAILS", "true").lower() == "true"
        self.save_attachment_text = (
            os.getenv("SAVE_ATTACHMENT_TEXT", "false").lower() == "true"
        )

        school_email = os.getenv("SCHOOL_EMAIL")
        school_level = os.getenv("SCHOOL_LEVEL")
        bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")

        if school_email is None:
            raise ValueError("SCHOOL_EMAIL is not set")

        if school_level is None:
            raise ValueError("SCHOOL_LEVEL is not set")

        if bot_token is None:
            raise ValueError("TELEGRAM_BOT_TOKEN is not set")

        if chat_id is None:
            raise ValueError("TELEGRAM_CHAT_ID is not set")

        self.school_email = school_email
        self.school_level = school_level
        self.bot_token = bot_token
        self.chat_id = chat_id
