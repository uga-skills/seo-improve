---
トークン使用量推定値: 3563
計測方法: "Anthropic Messages API count_tokens (claude-sonnet-5)"
---

# seo-audit

Claude Code 用の SEO 調査スキルです。
Search Console と GA4 の実データ、および対象サイトのリポジトリのソースコードをもとに調査し、改善案を優先度つきで報告します。

## Install

### すべてのプロジェクトで利用する場合

```bash
git clone git@github.com:uga-skills/seo-audit.git ~/.claude/skills/seo-audit
```

### 特定のプロジェクトでサブモジュールとして使う場合

```bash
git submodule add git@github.com:uga-skills/seo-audit.git .claude/skills/seo-audit
```

## 使い方

調査したいサイトのリポジトリで `/seo-audit` を実行します（自動では発火しません）。

1. **準備の確認** — 未対応の項目があれば、1 ステップずつ案内します
2. **調査対象の確認** — 回答は `.tmp/seo/context.md` に保存します
3. **調査** — Search Console、GA4、ソースコード、公開ページ、検索結果
4. **報告** — `.tmp/seo/reports/YYYY-MM-DD.md` に保存し、実装する項目を確認します

### 必要なもの

- `gcloud`、Python 3.10 以上、`pipx`
- 対象サイトの Search Console プロパティと GA4 プロパティの閲覧権限
- Google Cloud のプロジェクトと、種類「デスクトップ アプリ」の OAuth クライアント
- `.env.local` の `SEO_GCP_PROJECT_ID`、`SEO_GSC_SITE_URL`、`SEO_GA4_PROPERTY_ID`

## 注意

- 認証には ADC を使います。`gcloud auth application-default login` は既存の ADC を上書きします
- Google 側の操作は読み取りだけです。サイトのソースコードは、報告後に項目を選ぶまで変更しません
- `.env.local` と `.tmp/seo/` は gitignore してください（`.tmp/seo/` には検索データが保存されます）
