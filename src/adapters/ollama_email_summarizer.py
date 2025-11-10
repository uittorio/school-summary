import ollama
from typing_extensions import override

from src.domain.ports.email_summarizer import EmailSummarizer


class OllamaEmailSummarizer(EmailSummarizer):
    def __init__(self, model: str = "qwen2.5:0.5b"):
        self.model = model

    @override
    def summarize(self, content: str, school_level: str) -> str:
        prompt = self._build_prompt(content, school_level)

        try:
            response = ollama.generate(
                model=self.model,
                prompt=prompt,
                options={
                    "temperature": 0.3,
                    "max_tokens": 10000,
                },
            )

            summary = response.get("response", "").strip()
            return summary if summary else self._fallback_summary(school_level)

        except Exception as e:
            print(f"Failed to connect to Ollama: {e}")
            return self._fallback_summary(school_level)

    def _build_prompt(self, content: str, school_level: str) -> str:
        return f"""
        You are an assistant that reads the extracted text of an email from a school.
        The email may include multiple attachments merged into one text document.

        Your task:
        - Focus **only** on content that is relevant to the **{school_level} class**.
        - Extract any sections, sentences, or bullet points that refer to **{school_level}**.
        - Give special attention to **food**, **meals**, **menus**, **lunch**, or **snack** information.
        - Summarize the **{school_level}** for the current or upcoming week, if mentioned.
        - If there are general lunch menus or menus for the whole school, extract only the parts that apply to {school_level} (if not specified, assume {school_level} follows the same menu).
        - From the lunch menu, include **only the meals for Tuesday and Wednesday**.
        - Ignore all information about other year groups (Reception, Year 1, Year 2, etc.) unless it also includes Nursery.
        - Include any information where it's not clear for which class group is.
        - Output the final result in clear, parent-friendly text, under these sections:

        ### Nursery Highlights
        [Summarize events or notices specifically for Nursery]

        ### Nursery Lunch Menu
        [Summarize the week’s lunch menu with days and meals, focusing on child-friendly dishes and noting any special meals or events, like Christmas lunch]

        ### For all the classes
        [Summary any information where it's not clear for which class group is]

        If there is no relevant lunch menu or Nursery mention, respond with:
        > “No Nursery-specific lunch or menu information found in this week’s email.”

        Input:
        {content}
"""

    def _fallback_summary(self, school_level: str) -> str:
        return f"Summary for {school_level}: Unable to generate detailed summary at this time. Please check the original email for important information."
