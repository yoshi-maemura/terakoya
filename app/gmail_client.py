import base64
import os
import re
from typing import List

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

ZOOM_URL_PATTERN = re.compile(r"https?://[^\s\"'<>]*zoom\.us/rec/[^\s\"'<>]+")


def _extract_text(payload: dict) -> str:
    parts = payload.get("parts", [])
    if parts:
        return "\n".join(_extract_text(p) for p in parts)

    data = payload.get("body", {}).get("data")
    if not data:
        return ""
    decoded = base64.urlsafe_b64decode(data + "===")
    return decoded.decode("utf-8", errors="ignore")


def fetch_zoom_recording_links(query_keyword: str) -> List[str]:
    creds = Credentials.from_authorized_user_file(
        os.getenv("GMAIL_TOKEN_JSON", "token.json"),
        scopes=["https://www.googleapis.com/auth/gmail.readonly"],
    )

    service = build("gmail", "v1", credentials=creds)
    query = f"{query_keyword} zoom.us/rec newer_than:30d"
    messages = (
        service.users()
        .messages()
        .list(userId="me", q=query, maxResults=20)
        .execute()
        .get("messages", [])
    )

    links = []
    for msg in messages:
        full = service.users().messages().get(userId="me", id=msg["id"], format="full").execute()
        body = _extract_text(full.get("payload", {}))
        links.extend(ZOOM_URL_PATTERN.findall(body))

    return sorted(set(links))
