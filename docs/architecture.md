# Architecture Notes

## Source Policy

- 優先ソースは Houdini ローカル help
- 不足分を sidefx.com docs HTML で補完
- forum, downloads, marketing, index-only pages は除外
- raw HTML は保存して再抽出可能にする

## Metadata Schema

- chunk_id
- source_type
- url / local_path
- houdini_version / build
- doc_type
- title
- section_path
- node_name / node_context / parameter_name
- code_langs
- content
- content_hash

## Cleaning Rules

- nav, footer, breadcrumb, related links は除去
- main content を優先抽出
- h1-h4 の階層は保持
- code blocks は独立 block として保持
- parameter table は key-value 的に保持
- 重複セクションは hash で除外

## Chunking Rules

- 見出し単位を基本に chunk 化
- parameter 説明は可能なら parameter ごとに分離
- code block は前後説明と一緒に保持
- 1 chunk は 800〜1400 文字程度を目安
- overlap は 100〜200 文字程度