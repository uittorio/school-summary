import base64
import json
import os

from typing_extensions import override

from src.adapters.gmail_service import GmailWrapper
from src.cache.files import seen_ids_file
from src.domain.attachment import Attachment
from src.domain.email import Email
from src.domain.ports.email_reader import EmailReader

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


class GmailEmailReader(EmailReader):
    def __init__(
        self,
        gmail_wrapper: GmailWrapper,
        cache_emails: bool,
        hours_back: int,
    ):
        self.hours_back = hours_back
        self.service = gmail_wrapper.service
        self.seen_ids_file = seen_ids_file()
        self.cache_emails = cache_emails

        if os.path.exists(self.seen_ids_file):
            with open(self.seen_ids_file, "r") as f:
                self.seen_ids = set(json.load(f))
        else:
            self.seen_ids = set()

    def _save_seen(self):
        if self.cache_emails:
            with open(self.seen_ids_file, "w") as f:
                json.dump(list(self.seen_ids), f)

    def _extract_body_from_payload(self, payload) -> str:
        body = ""

        if "parts" in payload:
            body = self._extract_body_from_parts(payload["parts"])
        else:
            if payload.get("mimeType") == "text/plain" and "body" in payload:
                body_data = payload["body"].get("data", "")
                if body_data:
                    try:
                        # Decode base64url encoded content
                        body = base64.urlsafe_b64decode(body_data).decode("utf-8")
                    except Exception as e:
                        print(f"Error decoding email body: {e}")
                        body = ""

        return body

    def _extract_body_from_parts(self, parts) -> str:
        for part in parts:
            if "parts" in part:
                nested_body = self._extract_body_from_parts(part["parts"])
                if nested_body:
                    return nested_body

            if part.get("mimeType") == "text/plain" and "body" in part:
                body_data = part["body"].get("data", "")
                if body_data:
                    try:
                        return base64.urlsafe_b64decode(body_data).decode("utf-8")
                    except Exception as e:
                        print(f"Error decoding email part: {e}")
                        continue

        for part in parts:
            if "parts" in part:
                continue

            if part.get("mimeType") == "text/html" and "body" in part:
                body_data = part["body"].get("data", "")
                if body_data:
                    try:
                        html_body = base64.urlsafe_b64decode(body_data).decode("utf-8")
                        return f"[HTML Content]\n{html_body}"
                    except Exception as e:
                        print(f"Error decoding HTML email part: {e}")
                        continue

        return ""

    @override
    def fetch_new_emails(self, sender_email: str) -> list[Email]:
        print(
            f"Fetching emails from {sender_email} received in the last {self.hours_back} hour(s)"
        )

        query = f"from:{sender_email} newer_than:{self.hours_back}h"

        results = self.service.users().messages().list(userId="me", q=query).execute()

        messages = results.get("messages", [])

        emails = []
        for message in messages:
            msg = (
                self.service.users()
                .messages()
                .get(userId="me", id=message["id"], format="full")
                .execute()
            )

            for id in self.seen_ids:
                print(f"existing id {id}")

            if msg["id"] in self.seen_ids:
                print(f"Skipping already processed email with ID {msg['id']}")
                continue

            headers = msg["payload"]["headers"]
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "")
            sender = next((h["value"] for h in headers if h["name"] == "From"), "")

            attachments = self._extract_attachments(msg["payload"])

            body = self._extract_body_from_payload(msg["payload"])

            emails.append(Email(sender, subject, body, attachments))
            self.seen_ids.add(message["id"])
            self._save_seen()

        return emails

    def _extract_attachments(self, payload) -> list[Attachment]:
        """Extract attachment metadata from Gmail API payload"""
        attachments = []

        if "parts" in payload:
            for part in payload["parts"]:
                if "parts" in part:
                    nested_attachments = self._extract_attachments(part)
                    attachments.extend(nested_attachments)

                if part.get("filename") and part.get("body", {}).get("attachmentId"):
                    attachment = Attachment(
                        filename=part["filename"],
                        attachment_id=part["body"]["attachmentId"],
                        mime_type=part.get("mimeType", ""),
                        size=part.get("body", {}).get("size", 0),
                    )
                    attachments.append(attachment)

        return attachments
