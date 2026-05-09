import hashlib
import os
from datetime import datetime
from pathlib import Path

import requests
from openai import OpenAI


def download_file(url: str, output_dir: Path) -> Path:
    digest = hashlib.sha256(url.encode()).hexdigest()[:12]
    target = output_dir / f"recording_{digest}.mp4"

    response = requests.get(url, timeout=120)
    response.raise_for_status()
    target.write_bytes(response.content)
    return target


def transcribe_and_summarize(media_path: Path) -> str:
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    with media_path.open("rb") as f:
        transcript = client.audio.transcriptions.create(model="gpt-4o-mini-transcribe", file=f)

    prompt = (
        "以下は会議音声の文字起こしです。日本語で議事録を作成してください。"
        "\n- 決定事項\n- 未決事項\n- ToDo（担当/期限）\n- 要点サマリ\n\n"
        f"文字起こし:\n{transcript.text}"
    )

    summary = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
    )
    return summary.output_text


def save_minutes(minutes: str, output_dir: Path, source_url: str) -> Path:
    ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    target = output_dir / f"minutes_{ts}.md"
    target.write_text(f"# 議事録\n\nSource: {source_url}\n\n{minutes}\n", encoding="utf-8")
    return target
