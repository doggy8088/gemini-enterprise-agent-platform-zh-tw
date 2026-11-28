---
title: "篩選"
original_title: "Filtering"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如要查看在 Agent Platform Vector Search 中篩選向量比對結果的範例，
> 請在下列其中一個環境中執行「Create Agent Platform Vector Search index」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fvector_search%2Fsdk_vector_search_for_indexing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb)

在 Vector Search 中，您可以使用布林規則，將向量比對搜尋
限制在索引的子集內。布林述詞會告訴
Vector Search 應忽略索引中的哪些向量。本頁將
說明篩選的運作方式、提供範例，以及依據向量相似度有效查詢
資料的方法。

使用 Vector Search 時，您可以依類別與數值限制來限定結果。
新增限制（即「篩選」您的索引結果）有許多用途，
例如下列範例：

- **提升結果相關性**：Vector Search 是
  尋找語意相似項目的強大工具。篩選可用來從搜尋結果中移除
  不相關的結果，例如語言、類別、價格或日期範圍不正確的項目。

- **減少結果數量**：Vector Search 可能會傳回
  大量結果，尤其是大型資料集。篩選可用來
  將結果數量減少至較易管理的數量，同時仍傳回
  最相關的結果。

- **分段的結果**：篩選可用來依據使用者的個人需求與偏好，
  個人化搜尋結果。例如，使用者可能想要
  篩選結果，只包含他們過去評分較高的項目，或落在特定價格範圍內的項目。

## 向量屬性

在向量資料庫的向量相似度搜尋中，每個向量都
由零個或多個屬性描述。這些屬性在 token 限制中稱為 *tokens*，
在數值限制中稱為 *values*。這些限制可以來自
數個屬性類別中的任一個，這些類別也稱為 *namespaces*。

在下列範例應用程式中，向量標記了 `color`、
`price` 和 `shape`：

- `color`、`price` 和 `shape` 是 *namespaces*。
- `red` 和 `blue` 是 `color` namespace 的 *tokens*。
- `square` 和 `circle` 是 `shape` namespace 的 *tokens*。
- `100` 和 `50` 是 `price` namespace 的 *values*。

### 指定向量屬性

- 如要指定「紅色圓形」：`{color: red}, {shape: circle}`。
- 如要指定「紅色或藍色正方形」：`{color: red, blue}, {shape:
  square}`。
- 如要指定沒有顏色的物件，請在 `restricts` 欄位中省略「color」namespace。
- 如要為物件指定數值限制，請在對應型別的適當欄位中註明 namespace 與值。整數值應指定於 `value_int`，浮點數值應指定於 `value_float`，雙精度值應指定於 `value_double`。同一個 namespace 只能使用一種數字型別。

如需指定這類資料所用結構的資訊，請參閱
[在輸入資料中指定 namespaces 與 tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering.md.txt#specify-namespaces-tokens-or-values)。

### 查詢

- 查詢在 namespaces 之間表達 AND 邏輯運算子，在每個 namespace 內表達 OR 邏輯運算子。指定 `{color: red, blue}, {shape: square, circle}` 的查詢，會比對所有滿足 `(red || blue) && (square || circle)` 的資料庫資料點。
- 指定 `{color: red}` 的查詢，會比對所有種類的 `red` 物件，對 `shape` 不做任何限制。
- 查詢中的數值限制需要 `namespace`、來自 `value_int`、`value_float` 與 `value_double` 其中之一的數值，以及運算子 `op`。
- 運算子 `op` 是 `LESS`、`LESS_EQUAL`、`EQUAL`、`GREATER_EQUAL` 與 `GREATER` 其中之一。例如，如果使用 `LESS_EQUAL` 運算子，資料點的值小於或等於查詢中使用的值時即符合資格。

下列程式碼範例識別範例
應用程式中的向量屬性：

```json
[
  {
    "namespace": "price",
    "value_int": 20,
    "op": "LESS"
  },
  {
    "namespace": "length",
    "value_float": 0.3,
    "op": "GREATER_EQUAL"
  },
  {
    "namespace": "width",
    "value_double": 0.5,
    "op": "EQUAL"
  }
]

```

### 拒絕清單

為了支援更進階的情境，Google 支援一種稱為
*denylist tokens* 的否定形式。當查詢將某個 token 列入拒絕清單時，任何具有
該拒絕清單 token 的資料點都會被排除在比對之外。如果查詢 namespace 只有
拒絕清單 tokens，則所有未被明確列入拒絕清單的資料點都會符合，
與空 namespace 符合所有資料點的方式完全相同。

資料點也可以將某個 token 列入拒絕清單，排除與任何指定
該 token 的查詢的比對。

例如，定義下列具有指定 tokens 的資料點：

```
A: {}                  // empty set matches everything
B: {red}               // only a 'red' token
C: {blue}              // only a 'blue' token
D: {orange}            // only an 'orange' token
E: {red, blue}         // multiple tokens
F: {red, !blue}        // deny the 'blue' token
G: {red, blue, !blue}  // An unlikely edge-case
H: {!blue}             // deny-only (similar to empty-set)
```

系統的行為如下：

- 空的查詢 namespaces 是符合全部的萬用字元。例如，Q:`{}` 符合 DB:`{color:red}`。
- 空的資料點 namespaces 不是符合全部的萬用字元。例如，
  Q:`{color:red}` 不符合 DB:`{}`。

  ![Query and database points.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/build/vector-search/images/query-vs-database-points.png)

### 在輸入資料中指定 namespaces 與 tokens 或值

如需整體輸入資料結構的資訊，請參閱[輸入資料
格式與結構](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure)。

下列分頁標籤說明如何指定與每個輸入向量相關聯的 namespaces 與 tokens。

### JSON

- 針對每個向量的紀錄，新增一個名為 `restricts` 的欄位，
  內含一個物件陣列，每個物件都是一個 namespace。

  - 每個物件都必須有一個名為 `namespace` 的欄位。此欄位即 `TokenNamespace.namespace` namespace。
  - `allow` 欄位的值（如有提供）是一個字串陣列。此字串陣列即 `TokenNamespace.string_tokens` 清單。
  - `deny` 欄位的值（如有提供）是一個字串陣列。此字串陣列即 `TokenNamespace.string_denylist_tokens` 清單。

以下是 JSON 格式的兩筆範例紀錄：

```json
[
  {
    "id": "42",
    "embedding": [
      0.5,
      1
    ],
    "restricts": [
      {
        "namespace": "class",
        "allow": [
          "cat",
          "pet"
        ]
      },
      {
        "namespace": "category",
        "allow": [
          "feline"
        ]
      }
    ]
  },
  {
    "id": "43",
    "embedding": [
      0.6,
      1
    ],
    "sparse_embedding": {
      "values": [
        0.1,
        0.2
      ],
      "dimensions": [
        1,
        4
      ]
    },
    "restricts": [
      {
        "namespace": "class",
        "allow": [
          "dog",
          "pet"
        ]
      },
      {
        "namespace": "category",
        "allow": [
          "canine"
        ]
      }
    ]
  }
]
```

- 針對每個向量的紀錄，新增一個名為 `numeric_restricts` 的欄位，
  內含一個物件陣列，每個物件都是一個數值限制。

  - 每個物件都必須有一個名為 `namespace` 的欄位。此欄位即 `NumericRestrictNamespace.namespace` namespace。
  - 每個物件都必須有 `value_int`、`value_float` 與 `value_double` 其中之一。
  - 每個物件都不可以有名為 `op` 的欄位。此欄位僅供查詢使用。

以下是 JSON 格式的兩筆範例紀錄：

```json
[
  {
    "id": "42",
    "embedding": [
      0.5,
      1
    ],
    "numeric_restricts": [
      {
        "namespace": "size",
        "value_int": 3
      },
      {
        "namespace": "ratio",
        "value_float": 0.1
      }
    ]
  },
  {
    "id": "43",
    "embedding": [
      0.6,
      1
    ],
    "sparse_embedding": {
      "values": [
        0.1,
        0.2
      ],
      "numeric_restricts": [
        {
          "namespace": "weight",
          "value_double": 0.3
        }
      ]
    }
  }
]
```

### Avro


Avro 紀錄使用下列結構：

```json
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
```

### CSV

- Token 限制

  - 針對每個向量的紀錄，新增格式為
    `name=value` 的逗號分隔配對，以指定 token namespace 限制。同一個名稱可以
    重複出現，如果一個 namespace 中有多個值的話。

    例如，`color=red,color=blue` 代表這個 `TokenNamespace`：

        {
          "namespace": "color"
          "string_tokens": ["red", "blue"]
        }

  - 針對每個向量的紀錄，新增格式為
    `name=!value` 的逗號分隔配對，以指定 token namespace 限制的排除值。

    例如，`color=!red` 代表這個 `TokenNamespace`：

        {
          "namespace": "color"
          "string_blacklist_tokens": ["red"]
        }

- 數值限制

  - 針對每個向量的紀錄，新增格式為
    `#name=numericValue` 且帶有數字型別後綴的逗號分隔配對，以指定數值
    namespace 限制。

    數字型別後綴：int 為 `i`，float 為 `f`，
    double 為 `d`。同一個名稱不應重複出現，因為每個 namespace 應該只
    關聯單一值。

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

  - 以下是一個資料點範例，其 `id: "6"`、`embedding: [7, -8.1]`、`sparse_embedding:
    {values: [0.1, -0.2, 0.5]`, `dimensions: [40, 901, 1111]}}`、crowding tag 為 `test`、token 允許清單為 `color: red, blue`、token 拒絕清單為 `color: purple`，以及數值限制 `ratio` 的 float 值為 `0.1`：

        6,7,-8.1,40:0.1,901:-0.2,1111:0.5,crowding_tag=test,color=red,color=blue,color=!purple,
        ratio=0.1f

### 後續步驟

- 瞭解[如何查詢您的索引以找出其最近鄰居](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/query-index-public-endpoint.md.txt)。
