class Attachment:
    def __init__(self, filename: str, attachment_id: str, mime_type: str, size: int):
        self.filename = filename
        self.attachment_id = attachment_id
        self.mime_type = mime_type
        self.size = size
