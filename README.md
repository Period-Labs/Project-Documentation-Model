# Project Documentation Model

Project Documentation Model（PDM）は、プロジェクト文書を**型付きのDocumentation**として表現・解釈・更新・監査するためのモデルです。

PDMはフォルダ構成を規定しません。文書の配置ではなく、各文書が持つ型・意味・更新方針・関係・ライフサイクルを定義します。

PDMの存在理由と設計原則は `spec/why-and-principles.md` を最上位の判断基準とします。Core仕様は、このWhyとPrinciplesから導出される必要があります。

## Goals

- 文書の目的と責務を明示する
- 文書ごとの解釈方法を共通化する
- 更新条件と保存すべき履歴を定義する
- 文書間の依存・参照・置換関係を追跡する
- 人間とAIが同じ規則で文書を扱えるようにする
- 並行するエージェントが同一の文書グラフを安全に更新できるようにする
- 不整合、更新漏れ、分類不能な文書を検出し、修復可能にする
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
- `Health`
- `Relation`
- `CollectionItem`
- `Validation`
- `Audit`
- `Repair`
- `Profile`

## Executable specification

PDMの仕様は、人間向けMarkdownと機械向け定義の組み合わせです。

- `spec/why-and-principles.md` — Why、Vision、設計原則、Core仕様への導出規則
- `spec/core/document-model.md` — 文書の識別、型解決、状態、関係、並行更新
- `spec/core/document-type-definition.md` — 新しい文書型を実装するための規則
- `spec/core/health-and-staleness.md` — lifecycleとstale healthの分離、更新漏れの意味論
- `spec/core/collection-item-model.md` — backlog等の生きたcollectionとitem単位lifecycle/relations
- `spec/naming.md` — ID、slug、文書名、ファイル名の命名規則
- `spec/audit-and-repair.md` — 更新漏れ、不整合、未知文書の検出と修復
- `registry/document-types.yml` — 型、ライフサイクル、health、relationの機械判読可能なレジストリ
- `schemas/document.schema.json` — 文書metadataとitem-scoped relationのJSON Schema
- `spec/document-types/` — 文書型群の人間向け解説

## Design principle

文書はファイルではなく、**不変IDを持つ型付きノード**として扱います。ファイルパスは保存場所、relationは意味上の接続、statusとlifecycle historyは時間上の状態です。

`status`は文書のライフサイクル、`health`は監査によって算出される信頼状態です。`stale`は文書statusとして使わず、`active + stale`のように独立して表現します。

Backlogなど独立itemを持つ文書は、文書自身のlifecycleとitemのlifecycleを分けます。promotionはitem単位の構造化relationとして追跡します。

未知の文書やrelationは削除・無視せず、`provisional.unknown` と候補relationとして保持し、監査対象にします。

## Planned implementation surface

A conforming toolchain is expected to support:

```text
pdm validate
pdm inspect <document>
pdm list --type <type>
pdm audit
pdm repair --safe
pdm classify <document>
pdm relations suggest <document>
```

Orchestrateはこの共通モデルを読み、プロジェクト横断の文書探索、依存関係把握、並行開発時の競合検出、更新要求の生成に利用します。
