---
トークン使用量推定値: 11852
計測方法: "Anthropic Messages API count_tokens (claude-sonnet-5)"
---

# seo-improve

Claude Code 用の SEO 改善スキルです。
Search Console と GA4 の実データ、および対象サイトのリポジトリのソースコードをもとに調査し、優先度つきの改善案から選んだものを実装します。
`--audit-only` を付けると、調査と報告だけを行い、サイトは変更しません。

## Install

### すべてのプロジェクトで利用する場合

```bash
git clone git@github.com:uga-skills/seo-improve.git ~/.claude/skills/seo-improve
```

### 特定のプロジェクトでサブモジュールとして使う場合

```bash
git submodule add git@github.com:uga-skills/seo-improve.git .claude/skills/seo-improve
```

## 使い方

改善したいサイトのリポジトリで実行します（自動では発火しません）。

| コマンド | 動作 |
| --- | --- |
| `/seo-improve` | 調査と報告のあと、選んだ改善案を実装する |
| `/seo-improve --audit-only` | 調査と報告だけを行う |

1. **準備の確認** — 実行のたびに、最初に Python と `gcloud` などの環境を確認します。未対応の項目があれば、1 ステップずつ案内します。初回は調査データの保存先も確認します
2. **調査対象の確認** — 回答は保存先の `context.md` に保存します
3. **調査** — Search Console、GA4、ソースコード、公開ページ、検索結果
4. **報告** — 保存先の `reports/YYYY-MM-DD.md` に保存します。`--audit-only` ではここで終わります
5. **実装** — 選んだ項目だけを実装し、結果を報告書に追記します。コミットやデプロイは、頼まれない限り行いません

### 実行する頻度

**1〜3 か月に 1 回**が目安です。

| 状況 | 目安 |
| --- | --- |
| 改善を続けている間 | 前回の改善を公開してから 1 か月後 |
| 落ち着いている、または更新が少ない | 3 か月に 1 回 |
| 検索流入の急減、サイトのリニューアルや URL 変更の後 | 時期を待たずに `--audit-only` で確認 |

変更が検索結果に反映されるまでには時間がかかり、Google も[数週間待ってから効果を判断する](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)よう案内しています。
このスキルは直近 3 か月とその前の 3 か月を比べるため、毎週実行しても結果はほとんど変わりません。

### 依存パッケージ

インストールが必要なものは次の 2 つだけです。Homebrew があれば、`brew install --cask gcloud-cli` で両方入ります。

| 名前 | 開発元 | 用途 | 入手元 |
| --- | --- | --- | --- |
| Google Cloud CLI（`gcloud`） | Google | Google へのログイン | Homebrew、または[公式インストール手順](https://docs.cloud.google.com/sdk/docs/install-sdk) |
| Python 3.11〜3.15 | Python Software Foundation | `gcloud` の実行 | Homebrew、mise、または [python.org](https://www.python.org/downloads/) |

- macOS 標準の Python（Command Line Tools 付属の 3.9）は、同梱スクリプトの実行に使います。`gcloud` の動作要件は満たしません
- 同梱の `scripts/google_api.py` は Python の標準ライブラリだけで動きます
- 上記以外の Homebrew パッケージ、pip や npm のパッケージ、MCP サーバー、第三者製の SEO ツールは使いません。スキルにも、上記以外を要求しないよう指示しています

### 事前に用意するもの

- 対象サイトの Search Console（「フル」を推奨）と GA4（「閲覧者」以上）の権限。付与は他の人の返事待ちになることがあるため、最初に確認します。片方だけでも調査できます
- Google Cloud のプロジェクト
- 種類「デスクトップ アプリ」の OAuth クライアント。有効なログイン（ADC）がすでにあれば不要です

`.env.local` の設定（`SEO_GCP_PROJECT_ID`、`SEO_GSC_SITE_URL`、`SEO_GA4_PROPERTY_ID`、`SEO_OUTPUT_DIR`）は、スキルが確認しながら書き込みます。

## 注意

- 認証には ADC を使います。`gcloud auth application-default login` は既存の ADC を上書きします
- `gcloud` の仕様により、ログイン時に Google Cloud 全般の権限（`cloud-platform`）も必要です。同梱スクリプトは、呼び出し先を読み取り用の API 4 種類に限定しています。不要になったら `gcloud auth application-default revoke` で認証情報を削除できます
- Google 側の操作は読み取りだけです。サイトのソースコードは、報告後に項目を選ぶまで変更しません
- `.env.local` は gitignore してください。保存先には検索データが入るため、リポジトリ内で gitignore されていなければ、スキルが `.gitignore` に追加します
