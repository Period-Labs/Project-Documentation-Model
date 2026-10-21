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
- 正本のauthorityを崩さず、人間向け翻訳を保守できるようにする
- 外部の知識交換形式とPDMの意味論を混同せず、相互運用できるようにする

## Non-goals

- 特定のディレクトリ構成を強制しない
- Markdownだけに限定しない
- Issue、PR、会話ログなど全ての知識媒体を直接管理しない
- プロジェクト管理ツールやタスク管理を置き換えない
- 独自の知識交換フォーマットを発明すること自体を目的にしない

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
- `TranslationCompanion`
- `Validation`
- `Audit`
- `Repair`
- `Profile`

## Executable specification

PDMの仕様は、人間向けMarkdownと機械向け定義、適合性fixtureの組み合わせです。

- `spec/why-and-principles.md` — Why、Vision、設計原則、Core仕様への導出規則
- `spec/core/document-model.md` — 文書の識別、型解決、状態、関係、正本とTranslation Companion、並行更新
- `spec/core/document-type-definition.md` — 新しい文書型を実装するための規則
- `spec/core/health-and-staleness.md` — lifecycleとstale healthの分離、更新漏れの意味論
- `spec/core/collection-item-model.md` — backlog等の生きたcollectionとitem単位lifecycle/relations
- `spec/naming.md` — ID、slug、文書名、ファイル名、Translation Companion配置の命名規則
- `spec/audit-and-repair.md` — 更新漏れ、不整合、未知文書の検出と修復
- `spec/conformance.md` — Reader / Validator / Auditor / Repairer の適合条件と安定finding code
- `spec/verification-and-evidence.md` — verification intent、Static / Unit / Integration / Playwright / Human E2E の標準レイヤ、Procedure、runtime Evidenceのauthority境界とBacklogへのフィードバック
- `spec/orchestrate-integration.md` — revision-aware context、health gating、並行executorの連携契約
- `spec/migration/` — 既存情報をProject Documentation / Asideへ再構成するMigration Profile
- `spec/interop/open-knowledge-format.md` — Open Knowledge Format (OKF) とのinterchange / import / export互換性境界
- `registry/document-types.yml` — 型、ライフサイクル、health、relationの機械判読可能なレジストリ
- `schemas/document.schema.json` — 正本Document metadataとitem-scoped relationのJSON Schema
- `schemas/translation-companion.schema.json` — 非正本Translation Companion metadataのJSON Schema
- `schemas/registry.schema.json` — registry構造のJSON Schema
- `fixtures/core-cases.yml` — Document graphのvalid / warning / invalid適合性fixture
- `fixtures/registry-cases.yml` — Registry cross-validationの適合性fixture
- `spec/document-types/catalog.md` — 初期DocumentType全型のRationale / Purpose / Non-purpose / examples
- `spec/document-types/design-dialogue.md` — 設計探索・矛盾・未解決事項・採否と正本化経路を非正本の履歴として保持するDesign Dialogue仕様
- `spec/document-types/work-breakdown.md` — 採用済みPlanを実装可能なWork Packageへ分解するWBS仕様（タスク管理の正本にはしない）
- `spec/document-types/verification-runbook.md` — Human E2E / manual acceptance を、機密値以外は単一文書だけで再現できる自己完結型Verification Runbook仕様
- `spec/document-types/` — 文書型群の人間向け解説

## Design principle

文書はファイルではなく、**不変IDを持つ型付きノード**として扱います。ファイルパスは保存場所、relationは意味上の接続、statusとlifecycle historyは時間上の状態です。

`status`は文書のライフサイクル、`health`は監査によって算出される信頼状態です。`stale`は文書statusとして使わず、`active + stale`のように独立して表現します。

Backlogなど独立itemを持つ文書は、文書自身のlifecycleとitemのlifecycleを分けます。promotionはitem単位の構造化relationとして追跡します。PR、Issue、TODO、会話、実行ログはBacklog item identityの代替ではなく、将来作業として保持する事項はmanaged itemまたは別のPlanning targetへreconcileします。

Verificationでは、検証意図を`quality.test-plan`等のProject Documentationとして保持し、実行スクリプト／CI workflow等のVerification Procedureと、その実行ログ／report等のVerification ArtifactはDocumentation authorityから分離します。実行結果から恒久的な意味が得られた場合だけ、適切なDocumentTypeへ再構成します。

正本Documentは一つのauthorityを持ちます。翻訳は別Documentを作らず、`translations/{locale}/...` のTranslation Companionとして `translation_of` で正本を参照します。Translation CompanionはPDM Document graph、cardinality、lifecycle、relation authorityには参加せず、正本との差分はtranslation driftとして扱います。

Period projectsでは、明示的な別指定がない限り英語をcanonical documentation languageとし、日本語Translation Companionは通常 `translations/ja-JP/...` に置きます。

未知の文書やrelationは削除・無視せず、`provisional.unknown` と候補relationとして保持し、監査対象にします。

Orchestrateやexecutorが作業するときは、入力したDocumentとregistryのrevisionをcontextへ固定し、完了時にrevision差分と更新すべきDocumentationを再評価します。正本変更時は関連Translation Companionのdriftも再評価します。

PDMはDocumentationの意味論を定義し、外部interchange formatを保存形式として固定しません。OKFのような交換形式とはInterop Profileを介して対応し、PDMのstable identity、typed relations、lifecycle、health、managed collection semanticsを暗黙に失わないことを要求します。

## Conformance direction

Core仕様の互換性は文面だけではなく、`fixtures/core-cases.yml` と `fixtures/registry-cases.yml` の期待結果、および `spec/conformance.md` のfinding codeで固定します。

JSON Schemaで表現できない次のような整合性もValidator / Auditorの契約に含まれます。

- registry lifecycle / type / relation参照整合性
- lifecycleの参照・遷移整合性
- relation inverse整合性
- supersession cycle
- managed item promotion
- singleton競合
- unknown document / relationの保全
- lifecycle statusとcomputed healthの分離
- obsolete revisionを前提とした並行writeの拒否
- Translation Companionの正本参照、path mirroring、translation drift

## Operational Work Order progress (experimental projection)

The deterministic, read-only `pdm progress` tool builds an HTML dashboard, a
Markdown status table, and JSON from a project-maintained execution Work Order ledger.
It optionally overlays live GitHub PR and CI facts without inferring audit approval,
completion, intended branch integration, or deployment.

```sh
pdm progress fixtures/progress-work-orders.md --out build/work-orders
GH_TOKEN=... pdm progress /path/to/work-orders.md --out build/work-orders --github
```

The editable Work Order ledger is an **operational input**, not the PDM Work Breakdown
status authority. See [Work Order Progress Projection](spec/projections/work-order-progress.md).

## Planned implementation surface

A conforming toolchain is expected to support:

```text
pdm validate
pdm validate <document.md> [<document.md> ...]
pdm inspect <document>
pdm list --type <type>
pdm audit
pdm repair --safe
pdm classify <document>
pdm relations suggest <document>
```

CLIの名称そのものはCore契約ではありません。実装は `spec/conformance.md` とfixtureの観測可能な挙動を満たす必要があります。

Orchestrateはこの共通モデルを読み、プロジェクト横断の文書探索、依存関係把握、並行開発時の競合検出、更新要求の生成に利用します。
