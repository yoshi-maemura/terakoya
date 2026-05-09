import os
from pathlib import Path

from dotenv import load_dotenv

from .gmail_client import fetch_zoom_recording_links
from .processor import download_file, transcribe_and_summarize, save_minutes


def run() -> None:
    load_dotenv()

    output_dir = Path(os.getenv("OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    query_keyword = os.getenv("QUERY_KEYWORD", "ASCO提供議会")
    links = fetch_zoom_recording_links(query_keyword=query_keyword)
    if not links:
        print("対象メール内にZoom録画リンクが見つかりませんでした。")
        return

    for i, link in enumerate(links, 1):
        print(f"[{i}/{len(links)}] processing: {link}")
        media_path = download_file(link, output_dir=output_dir)
        minutes = transcribe_and_summarize(media_path)
        save_minutes(minutes, output_dir=output_dir, source_url=link)


if __name__ == "__main__":
    run()
