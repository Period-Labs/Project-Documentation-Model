# Project Documentation Model

Project Documentation Model（PDM）は、プロジェクト文書を**型付きのDocumentation**として表現・解釈・更新・監査するためのモデルです。

PDMはフォルダ構成を規定しません。文書の配置ではなく、各文書が持つ型・意味・更新方針・関係・ライフサイクルを定義します。

## Goals

- 文書の目的と責務を明示する
- 文書ごとの解釈方法を共通化する
- 更新条件と保存すべき履歴を定義する
- 文書間の依存・参照・置換関係を追跡する
- 人間とAIが同じ規則で文書を扱えるようにする
- 既存プロジェクトへ段階的に導入できるようにする

## Non-goals

- 特定のディレクトリ構成を強制しない
- Markdownだけに限定しない
- Issue、PR、会話ログなど全ての知識媒体を直接管理しない
- プロジェクト管理ツールやタスク管理を置き換えない

## Core concepts

- `Document`
- `DocumentType`
- `Metadata`
- `InterpretationPolicy`
- `UpdatePolicy`
- `Lifecycle`
- `Relation`
- `Validation`
- `Profile`

## Repository structure

```text
spec/
  document