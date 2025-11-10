import base64
import os
from typing import List

import pytesseract
from pdf2image import convert_from_bytes
from PIL import Image
from typing_extensions import override

from src.cache.files import attachments_cache_dir
from src.domain.attachment import Attachment
from src.domain.ports.attachment_processor import AttachmentProcessor


class GmailAttachmentProcessor(AttachmentProcessor):
    def __init__(self, gmail_service, save_attachment_text: bool):
        self.gmail_service = gmail_service
        self.save_attachment_text = save_attachment_text
        self.cache_dir = attachments_cache_dir()

        os.makedirs(self.cache_dir, exist_ok=True)

    @override
    def extract_text_from_pdf_attachments(self, attachments: List[Attachment]) -> str:
        if not attachments:
            return ""

        all_text = []

        for attachment in attachments:
            is_pdf = attachment.mime_type == "application/pdf" or (
                attachment.mime_type == "application/octet-stream"
                and attachment.filename.lower().endswith(".pdf")
            )

            if not is_pdf:
                print(
                    f"Skipping non-PDF attachment: {attachment.filename} (MIME: {attachment.mime_type})"
                )
                continue

            try:
                print(f"Processing PDF attachment: {attachment.filename}")

                pdf_data = self._download_attachment(attachment.attachment_id)

                images = self._convert_pdf_to_images(pdf_data)

                attachment_text = self._extract_text_from_images(
                    images, attachment.filename
                )

                if attachment_text.strip():
                    all_text.append(f"--- Content from {attachment.filename} ---")
                    all_text.append(attachment_text)
                    all_text.append("")
                else:
                    print(f"No text extracted from {attachment.filename}")

            except Exception as e:
                print(f"Error processing attachment {attachment.filename}: {e}")
                continue

        return "\n".join(all_text)

    def _download_attachment(self, attachment_id: str) -> bytes:
        try:
            attachment = (
                self.gmail_service.service.users()
                .messages()
                .attachments()
                .get(userId="me", messageId="", id=attachment_id)
                .execute()
            )

            data = attachment["data"]
            file_data = base64.urlsafe_b64decode(data)
            return file_data

        except Exception as e:
            print(f"Error downloading attachment {attachment_id}: {e}")
            raise e

    def _convert_pdf_to_images(self, pdf_data: bytes) -> List[Image.Image]:
        """Convert PDF bytes to list of PIL Images"""
        try:
            images = convert_from_bytes(pdf_data, dpi=200, fmt="PNG")
            print(f"Converted PDF to {len(images)} images")
            return images

        except Exception as e:
            print(f"Error converting PDF to images: {e}")
            raise e

    def _extract_text_from_images(
        self, images: List[Image.Image], filename: str
    ) -> str:
        """Extract text from list of images using OCR"""
        all_text = []

        for i, image in enumerate(images):
            try:
                # Extract text using pytesseract
                text = pytesseract.image_to_string(image, lang="eng")

                if text.strip():
                    page_text = f"Page {i + 1}:\n{text.strip()}"
                    all_text.append(page_text)
                    all_text.append("")  # Blank line between pages

                    if self.save_attachment_text:
                        text_cache_path = os.path.join(
                            self.cache_dir, f"{filename}_page_{i + 1}.txt"
                        )
                        with open(text_cache_path, "w", encoding="utf-8") as f:
                            f.write(page_text)

            except Exception as e:
                print(f"Error extracting text from page {i + 1} of {filename}: {e}")
                continue

        if all_text and self.save_attachment_text:
            complete_text_path = os.path.join(
                self.cache_dir, f"{filename}_complete.txt"
            )
            try:
                with open(complete_text_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(all_text))
                print(f"Saved complete OCR text to: {complete_text_path}")
            except Exception as e:
                print(f"Error saving complete text file: {e}")

        return "\n".join(all_text)

    def _cleanup_cached_text(self, filename: str):
        """Clean up cached text files for a specific attachment"""
        try:
            for file in os.listdir(self.cache_dir):
                if file.startswith(filename) and file.endswith(".txt"):
                    os.remove(os.path.join(self.cache_dir, file))
        except Exception as e:
            print(f"Error cleaning up cached text files: {e}")
