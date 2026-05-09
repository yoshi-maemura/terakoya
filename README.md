# ASCO提供議会 Zoom録画 自動議事録アプリ（プロトタイプ）

このリポジトリは、代理アカウントで閲覧できる Gmail メールから Zoom 録画リンクを検出し、録画ファイルを取得して議事録を自動生成するための最小プロトタイプです。

## 想定フロー

1. Gmail APIで対象メール（例: `ASCO提供議会`）を定期取得
2. メール本文から Zoom 録画URL を抽出
3. URL先の録画ファイルをダウンロード
4. 音声を文字起こし
5. 要約して議事録 Markdown を保存

## セットアップ

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

`.env` に以下を設定してください:

- `OPENAI_API_KEY`
- `GMAIL_CREDENTIALS_JSON`
- `GMAIL_TOKEN_JSON`
- `QUERY_KEYWORD` (デフォルト: `ASCO提供議会`)

## 実行

```bash
python -m app.main
```

## 注意

- Gmail の OAuth 同意画面と `gmail.readonly` 権限が必要です。
- Zoomの録画ダウンロードが認証付きの場合、追加実装が必要です。
- 本プロトタイプは最小実装のため、運用時は監査ログ、再実行制御、暗号化保管を追加してください。
