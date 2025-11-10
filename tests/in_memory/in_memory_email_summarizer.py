from typing_extensions import override

from src.domain.ports.email_summarizer import EmailSummarizer


class InMemoryEmailSummarizer(EmailSummarizer):
    def __init__(self):
        self.summarized_content = []

    @override
    def summarize(self, content: str, school_level: str) -> str:
        self.summarized_content.append(
            {"content": content, "school_level": school_level}
        )

        return f"Summary for {school_level}: Email content about school activities and updates."
