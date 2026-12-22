# 実装例：Backlog項目から遂行を要求する

[Collection Item Model](../core/collection-item-model.md) の安定アドレスと項目単位のライフサイクルを利用する。以下は利用側の拡張例で、PDM Coreに属性や文書型を追加するものではない。

```yaml
id: catalog-backlog
type: planning.backlog
status: active
items:
  - item_id: export
    title: 商品一覧をCSV出力できるようにする
    status: scheduled
    work_order: true
  - item_id: import
    title: CSVから商品一覧を取り込む
    status: candidate
```

- 文書は active のまま、項目ごとに状態が変わる。例では catalog-backlog#export だけが遂行対象。専用の指令文書は不要。
- 項目の状態、遂行を求める意思、外部システムでの実行状態を分ける。export が completed になれば、要求属性が残っていても再開しない。文書や他の項目の状態は変えない。
- 外部の実行記録から、文書ID・項目IDと取得時点の正本の版を参照する。内容の改訂と同内容の再試行を区別するための識別子は実行側が管理する。人やWorkerが項目に版番号を書き戻す必要はない。
- 項目を計画に昇格する場合は既存の構造化Relationを使う。次は昇格後の文書の抜粋。対象の計画側には逆参照を記録できる。

```yaml
items:
  - item_id: export
    title: 商品一覧をCSV出力できるようにする
    status: promoted
relations:
  - type: promoted_to
    source_item: export
    target: catalog-release-plan
    target_item: export
```

## 複数の外部指示を扱う場合

別の例では、あるバックログ項目について、実装と検証を別々に依頼する。両方の依頼から元の要件をたどり、要件を改訂した後も、どの版を検証したかを説明できるようにする。

[Collection Item Model](../core/collection-item-model.md) の安定アドレス `<document-id>#<item-id>` を使う。以下の JSON は外部システム側で参照を表現する一例であり、PDM Core にフィールドや文書型を追加しない。

```json
{
  "items": [
    {"address": "catalog-backlog#export", "revision": "7"},
    {"address": "quality-backlog#encoding", "revision": "2"}
  ],
  "orders": [
    {"source": "desk", "id": "A", "revision": 1, "purpose": "implement"},
    {"source": "desk", "id": "B", "revision": 1, "purpose": "verify"}
  ],
  "links": [
    {"item": ["catalog-backlog#export", "7"], "order": ["desk", "A", 1]},
    {"item": ["catalog-backlog#export", "7"], "order": ["desk", "B", 1]},
    {"item": ["quality-backlog#encoding", "2"], "order": ["desk", "B", 1]}
  ],
  "attempts": [
    {"order": ["desk", "A", 1], "attempt": 1, "outcome": "interrupted"},
    {"order": ["desk", "A", 1], "attempt": 2, "artifact": "export-build-42"}
  ]
}
```

## この構造で表せること

- 項目のアドレスと参照時点の文書版を分ける。文書が第8版になっても、依頼Aが参照した第7版を追跡できる。
- 項目と指示は多対多で結ぶ。指示Bは2項目に関係するが、指示の件数は1件と数える。
- 指示の改訂と再試行を区別する。Aの再試行では指示の版は変わらない。指示内容を変えた場合は新しい版を識別し、以前の試行は元の版に残す。
- 成果物の存在だけでは検証結果は分からない。Bの記録が得られないときは検証状況を未確認とし、管理項目の完了や文書自体の終了を推定しない。

発行媒体、権限、取消方法、状態の保存先は採用側で定める。参照先が複数の名前空間にまたがる場合は、文書アドレスにも所属する名前空間を添える。
