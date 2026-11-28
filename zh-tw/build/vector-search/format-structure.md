---
title: "輸入資料格式與結構"
original_title: "Format Structure"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure"
lastmod: "2026-11-20T00:25:30+00:00"
---

如要建立新索引或更新現有索引，請以下列章節所述的格式與結構，
將向量提供給
Vector Search。

### 必要條件

將您的輸入資料儲存在 Google Cloud 專案中的 [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。

輸入資料檔案應以下列方式組織：

- 每批輸入資料檔案應位於單一 Cloud Storage 目錄之下。
- 資料檔案應直接放在 `batch_root` 之下，並以下列副檔名命名：`.csv`、`.json` 和 `.avro`。
- 批次根目錄中的物件（檔案）數量上限為 5000 個。
- 每個資料檔案都會被解讀為一組紀錄。紀錄的格式由檔案名稱的副檔名決定，其格式需求說明如下。請參閱[資料檔案格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure.md.txt#data-file-formats)。
- 每筆紀錄應有一個 `id`、一個特徵向量，以及 Gemini Enterprise Agent Platform Feature Store 支援的選用欄位，例如 restricts 與 crowding。
- 可以有一個名為 `delete` 的子目錄。直接位於 `batch_root`/`delete` 之下的每個檔案，都會被視為 `id` 紀錄的文字檔案，每行一個 `id`。
- 不允許其他子目錄。
- 不支援將 [gzip 壓縮檔案轉碼](https://docs.cloud.google.com/storage/docs/transcoding.md.txt)作為輸入資料。

### 輸入資料處理

- 所有資料檔案（包括 `delete` 之下的檔案）的所有紀錄，構成單一批次的輸入。
- 資料檔案內紀錄的相對順序並不重要。
- 單一 ID 在一個批次中只能出現一次。如果有相同 ID 的重複紀錄，會顯示為一個向量計數。
- ID 不可以同時出現在一般資料檔案和刪除資料檔案中。
- 刪除資料檔案中的所有 ID 都會使它從下一個索引版本中移除。
- 一般資料檔案的紀錄會包含在下一個版本中，覆寫舊索引版本中的值。

以下是密集、稀疏與混合嵌入的範例：

- 密集嵌入：

  ```json
  {"id": "1", "embedding": [1,1,1]}
  {"id": "2", "embedding": [2,2,2]}
  ```
- 稀疏嵌入：

  ```json
  {"id": "3", "sparse_embedding": {"values": [0.1, 0.2], "dimensions": [1, 4]}}
  {"id": "4", "sparse_embedding": {"values": [-0.4, 0.2, -1.3], "dimensions": [10, 20, 20]}}
  ```
- 混合嵌入：

  ```json
  {"id": "5", "embedding": [5, 5, -5], "sparse_embedding": {"values": [0.1], "dimensions": [500]}}
  {"id": "6", "embedding": [6, 7, -8.1], "sparse_embedding": {"values": [0.1, -0.2], "dimensions": [40, 901]}}
  ```

以下是一個有效的輸入資料檔案組織範例：

```json
batch_root/
  feature_file_1.csv
  feature_file_2.csv
  delete/
    delete_file.txt
```

`feature_file_1.csv` 與 `feature_file_2.csv` 檔案包含 CSV
格式的紀錄。`delete_file.txt` 檔案包含要從下一個索引版本刪除的紀錄 ID 清單。

### 資料檔案格式

### JSON

- 使用 UTF-8 編碼 JSON 檔案。
- JSON 檔案的每一行都會被解讀為一個獨立的 JSON 物件。
- 每筆紀錄必須包含一個 `id` 欄位，用來指定向量的 ID。
- 每筆紀錄必須包含 `embedding` 或 `sparse_embedding` 至少其中之一。
- `embedding` 欄位是一個由 `N` 個浮點數組成的陣列，代表特徵向量，其中 `N` 是建立索引時所設定的特徵向量維度。此欄位僅可用於密集嵌入。
  - `configs.dimensions`（在建立索引時指定）的長度必須與 `embeddings` 相同。`configs.dimensions` 僅適用於 `embedding`，不適用於 `sparse_embedding`。
- `sparse_embedding` 欄位是一個具有 `values` 與 `dimensions` 欄位的物件。`values` 欄位是一個浮點數清單，代表特徵向量；`dimensions` 欄位是一個整數清單，代表對應值所在的維度。例如，看起來像 `[0,0.1,0,0,0.2]` 的稀疏嵌入可以表示為 `"sparse_embedding": {"values": [0.1, 0.2], "dimensions": [1,4]}`。此欄位僅可用於稀疏嵌入。
  - `sparse_embedding.values` 的長度必須與 `sparse_embedding.dimensions` 的長度相同。它們不需要與 `configs.dimensions` 的長度相同，`configs.dimensions` 是[在建立索引時指定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt#index-metadata-file)的，且不適用於 `sparse_embedding`。
- 可以包含選用的 `restricts` 欄位，用來指定 restricts 中的 `TokenNamespace` 物件陣列。針對每個物件：
  - 指定一個 `namespace` 欄位，即 `TokenNamespace.namespace`。
  - 可以將選用的 `allow` 欄位設為字串陣列，即 `TokenNamespace.string_tokens` 清單。
  - 可以將選用的 `deny` 欄位設為字串陣列，即 `TokenNamespace.string_blacklist_tokens` 清單。
  - `crowding_tag` 欄位的值（如有提供）必須是字串。
- 可以包含選用的 `numeric_restricts` 欄位，用來指定 `NumericRestrictNamespace` 陣列。針對每個物件：
  - 指定一個 `namespace` 欄位，即 `NumericRestrictNamespace.namespace`。
  - 值欄位 `value_int`、`value_float` 與 `value_double` 其中之一。
  - 不可以有名為 op 的欄位。此欄位僅供查詢使用。

### Avro

- 使用有效的 [Avro](https://avro.apache.org/docs/1.2.0/) 檔案。
- 如要表示僅稀疏的資料點，請在 `sparse_embedding` 欄位中提供稀疏嵌入，並在 `embedding` 欄位中輸入空清單。
- 建立符合下列結構的紀錄：

      {
        "type": "record",
        "name": "FeatureVector",
        "fields": [
          {
            "name": "id",
            "type": "string"
          },
          {
            "name": "embedding",
            "type": {
              "type": "array",
              "items": "float"
            }
          },
          {
            "name": "sparse_embedding",
            "type": [
              "null",
              {
                "type": "record",
                "name": "sparse_embedding",
                "fields": [
                  {
                    "name": "values",
                    "type": {
                      "type": "array",
                      "items": "float"
                    }
                  },
                  {
                    "name": "dimensions",
                    "type": {
                      "type": "array",
                      "items": "long"
                    }
                  }
                ]
              }
            ]
          },
          {
            "name": "restricts",
            "type": [
              "null",
              {
                "type": "array",
                "items": {
                  "type": "record",
                  "name": "Restrict",
                  "fields": [
                    {
                      "name": "namespace",
                      "type": "string"
                    },
                    {
                      "name": "allow",
                      "type": [
                        "null",
                        {
                          "type": "array",
                          "items": "string"
                        }
                      ]
                    },
                    {
                      "name": "deny",
                      "type": [
                        "null",
                        {
                          "type": "array",
                          "items": "string"
                        }
                      ]
                    }
                  ]
                }
              }
            ]
          },
          {
            "name": "numeric_restricts",
            "type": [
              "null",
              {
                "type": "array",
                "items": {
                  "name": "NumericRestrict",
                  "type": "record",
                  "fields": [
                    {
                      "name": "namespace",
                      "type": "string"
                    },
                    {
                      "name": "value_int",
                      "type": [ "null", "int" ],
                      "default": null
                    },
                    {
                      "name": "value_float",
                      "type": [ "null", "float" ],
                      "default": null
                    },
                    {
                      "name": "value_double",
                      "type": [ "null", "double" ],
                      "default": null
                    }
                  ]
                }
              }
            ],
            "default": null
          },
          {
            "name": "crowding_tag",
            "type": [
              "null",
              "string"
            ]
          }
        ]
      }

### CSV

- 格式：`ID,N feature vector values,Any number of dimension:value sparse values,name=value lists`
- 使用 UTF-8 編碼 CSV 檔案。
- CSV 的每一行必須恰好包含一筆紀錄。
- 每行的第一個值必須是向量 ID，且必須是有效的 UTF-8 字串。
- 在 ID 之後，必須指定密集嵌入或稀疏嵌入至少其中之一。
- 對於密集嵌入，接下來的 `N` 個值代表特徵向量，其中 `N` 是建立索引時所設定的特徵向量維度。
- 對於稀疏嵌入，可以指定任意數量的 `dimension:value`，其中 `value` 會被解析為 float，`dimension` 會被解析為 `long`。
- 對於同時具有密集與稀疏嵌入的混合嵌入，必須先指定密集嵌入，再指定稀疏嵌入。
- 特徵向量值必須是 [Java 語言規格](https://docs.oracle.com/javase/specs/jls/se8/html/jls-3.html#jls-3.10.2)所定義的浮點數字面值。
- 額外的值可以是 `name=value` 的形式。
- 名稱 `crowding_tag` 會被解讀為 crowding tag，且在一筆紀錄中只能出現一次。
- 所有其他 `name=value` 配對都會被解讀為 token namespace 限制。
  如果一個 namespace 中有多個值，同一個名稱可以重複出現。

  例如，`color=red,color=blue` 代表這個 `TokenNamespace`：

      {
        "namespace": "color"
        "string_tokens": ["red", "blue"]
      }

- 如果值以 `!` 開頭，字串的其餘部分會被解讀為
  排除值。

  例如，`color=!red` 代表這個 `TokenNamespace`：

      {
        "namespace": "color"
        "string_blacklist_tokens": ["red"]
      }

- 帶有數字型別後綴的 `#name=numericValue` 配對會被解讀為
  數值 namespace 限制。數字型別後綴：int 為 `i`，float 為
  `f`，double 為 `d`。同一個名稱不應重複出現，因為
  每個 namespace 應該只關聯單一值。

  例如，`#size=3i` 代表這個 `NumericRestrictNamespace`：

      {
        "namespace": "size"
        "value_int": 3
      }

  `#ratio=0.1f` 代表這個 `NumericRestrictNamespace`：

      {
        "namespace": "ratio"
        "value_float": 0.1
      }

  `#weight=0.3d` 代表這個 `NumericRestriction`：

      {
        "namespace": "weight"
        "value_double": 0.3
      }

- 下列範例是一個資料點，其 `id: "6"`、`embedding: [7,
  -8.1]`、`sparse_embedding: {values: [0.1, -0.2, 0.5], dimensions: [40,
  901, 1111]}`、crowding tag 為 `test`、token 允許清單為 `color: red, blue`、
  token 拒絕清單為 `color: purple`，以及數值限制 `ratio` 的
  float 值為 `0.1`：

      6,7,-8.1,40:0.1,901:-0.2,1111:0.5,crowding_tag=test,color=red,color=blue,color=!purple,ratio=0.1f

## 後續步驟

- 瞭解如何[建立與管理您的索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt)
