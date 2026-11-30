---
title: "搜尋"
original_title: "Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search"
lastmod: "2026-11-20T00:25:09+00:00"
---

Search API 的用途是找出與指定查詢相似的 Data Objects，並傳回一份排名結果清單（依相似度排名）。Search API 也支援篩選功能。

Search API 提供多種搜尋 Data Objects 的方式：向量搜尋、全文檢索與語意搜尋。此外，也可以將多個任意類型的搜尋結合起來，實現混合搜尋。

## 向量搜尋

向量搜尋讓您可以提供自己的查詢向量。對於沒有 `embedding-config` 的嵌入欄位，必須使用這種方法搜尋。如果提供多個 `vector_search` 欄位，結果會以相同權重合併。

下列範例示範如何對 ID 為 `COLLECTION_ID` 的 Collection 執行向量搜尋。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法和 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:search
```


請求 JSON 內文：

```
{
  "vector_search": {
    "search_field": "plot_embedding",
    "vector": {
      "values": [
        0.42426406871192845,
        0.565685424949238,
        0.7071067811865475
      ]
    },
    "filter": {
      "genre": {
        "$eq": "Thriller"
      }
    },
    "top_k": 5,
    "output_fields": {
      "data_fields": "*",
      "vector_fields": "*",
      "metadata_fields": "*"
    }
  }
}
```

如要傳送請求，請展開下列任一選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前的有效帳戶。


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:search"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前的有效帳戶。


將請求內文儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:search" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "results": [
    {
      "dataObject": {
        "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/1",
        "createTime": "2026-01-31T20:05:06Z",
        "updateTime": "2026-02-02T13:59:24Z",
        "data": {
          "year": 1991,
          "title": "The Silence of the Lambs",
          "director": "Jonathan Demme",
          "genre": "Thriller"
        },
        "vectors": {
          "plot_embedding": {
            "dense": {
              "values": [
                1,
                1,
                1
              ]
            }
          },
          "sparse_embedding": {
            "sparse": {
              "values": [
                1,
                6,
                3,
                2,
                8,
                5,
                2
              ],
              "indices": [
                4065,
                13326,
                17377,
                25918,
                28105,
                32683,
                42998
              ]
            }
          },
          "genre_embedding": {
            "dense": {
              "values": [
                0.3863801,
                0.73934346,
                0.16189057,
                0.5271367
              ]
            }
          },
          "soundtrack_embedding": {
            "dense": {
              "values": [
                0.5920452,
                0.08301644,
                0.12647335,
                0.619643,
                0.49258286
              ]
            }
          }
        }
      },
      "distance": 1.697
    },
    {
      "dataObject": {
        "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/2",
        "createTime": "2026-02-04T14:35:29Z",
        "updateTime": "2026-02-04T14:37:29Z",
        "data": {
          "year": 1995,
          "title": "Se7en",
          "director": "David Fincher",
          "genre": "Thriller"
        },
        "vectors": {
          "genre_embedding": {
            "dense": {
              "values": [
                0.3863801,
                0.73934346,
                0.16189057,
                0.5271367
              ]
            }
          },
          "plot_embedding": {
            "dense": {
              "values": [
                1,
                1,
                1
              ]
            }
          },
          "sparse_embedding": {
            "sparse": {
              "values": [
                1,
                6,
                3,
                2,
                8,
                5,
                2
              ],
              "indices": [
                4065,
                13326,
                17377,
                25918,
                28105,
                32683,
                42998
              ]
            }
          },
          "soundtrack_embedding": {
            "dense": {
              "values": [
                0.5920452,
                0.08301644,
                0.12647335,
                0.619643,
                0.49258286
              ]
            }
          }
        }
      },
      "distance": 1.75
    }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">SEARCH_VECTOR_FILE</var>：包含要用於搜尋的密集或稀疏向量的 JSON 檔案在本機的路徑。

  密集向量的範例檔案內容：

  ```json
  {
    "dense": {
      "values": [
        0.42426406871192845,
        0.565685424949238,
        0.7071067811865475
      ]
    }
  }
  ```

  稀疏向量的範例檔案內容：

  ```json
  {
    "sparse": {
      "indices": [1, 5, 10],
      "values": [0.1, 0.5, 0.21]
    }
  }
  ```
- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects search \
  --vector-search-field="plot_embedding" \
  --vector-from-file=SEARCH_VECTOR_FILE \
  --json-filter='{"genre": {"$eq": "Thriller"}}' \
  --top-k=5 \
  --output-data-fields='*' \
  --output-vector-fields='*' \
  --output-metadata-fields='*' \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects search `
  --vector-search-field="plot_embedding" `
  --vector-from-file=SEARCH_VECTOR_FILE `
  --json-filter='{"genre": {"$eq": "Thriller"}}' `
  --top-k=5 `
  --output-data-fields='*' `
  --output-vector-fields='*' `
  --output-metadata-fields='*' `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

> [!NOTE]
> **注意：** 如果此指令使用 `'` 來引述內容，請將這些單引號換成雙引號。如果引述有巢狀結構，請使用 `\"` 逸出內層引號。

```bash
gcloud vector-search collections data-objects search ^
  --vector-search-field="plot_embedding" ^
  --vector-from-file=SEARCH_VECTOR_FILE ^
  --json-filter='{"genre": {"$eq": "Thriller"}}' ^
  --top-k=5 ^
  --output-data-fields='*' ^
  --output-vector-fields='*' ^
  --output-metadata-fields='*' ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
---
dataObject:
  createTime: '2026-01-31T20:05:06Z'
  data:
    director: Jonathan Demme
    genre: Thriller
    title: The Silence of the Lambs
    year: 1991
  name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/1
  updateTime: '2026-02-02T13:59:24Z'
  vectors:
    genre_embedding:
      dense:
        values:
        - 0.38638
        - 0.739343
        - 0.161891
        - 0.527137
    plot_embedding:
      dense:
        values:
        - 1.0
        - 1.0
        - 1.0
    soundtrack_embedding:
      dense:
        values:
        - 0.592045
        - 0.0830164
        - 0.126473
        - 0.619643
        - 0.492583
    sparse_embedding:
      sparse:
        indices:
        - 4065
        - 13326
        - 17377
        - 25918
        - 28105
        - 32683
        - 42998
        values:
        - 1.0
        - 6.0
        - 3.0
        - 2.0
        - 8.0
        - 5.0
        - 2.0
distance: 1.697
---
dataObject:
  createTime: '2026-02-04T14:35:29Z'
  data:
    director: David Fincher
    genre: Thriller
    title: Se7en
    year: 1995
  name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/2
  updateTime: '2026-02-04T14:37:29Z'
  vectors:
    genre_embedding:
      dense:
        values:
        - 0.38638
        - 0.739343
        - 0.161891
        - 0.527137
    plot_embedding:
      dense:
        values:
        - 1.0
        - 1.0
        - 1.0
    soundtrack_embedding:
      dense:
        values:
        - 0.592045
        - 0.0830164
        - 0.126473
        - 0.619643
        - 0.492583
    sparse_embedding:
      sparse:
        indices:
        - 4065
        - 13326
        - 17377
        - 25918
        - 28105
        - 32683
        - 42998
        values:
        - 1.0
        - 6.0
        - 3.0
        - 2.0
        - 8.0
        - 5.0
        - 2.0
distance: 1.75
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request
vector_search = vectorsearch_v1.VectorSearch(
    search_field="plot_embedding",
    vector={"values": [0.1, 0.2, 0.3]},
    filter={"genre": {"$eq": "Thriller"}},
    top_k=5,
)
request = vectorsearch_v1.SearchDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    vector_search=vector_search,
)

# Make the request
response = data_object_search_service_client.search_data_objects(request=request)

# Handle the response
print(response)
```

### 調整搜尋準確度與效能

對於嵌入數量超過 100,000 的密集 ANN 索引向量搜尋，Agent Retrieval 預設會嘗試在召回率與延遲之間提供最佳平衡。您可以透過指定目標召回率，依您的使用情境調整這個平衡。

值必須大於或等於 `0.00`，且小於或等於 `1.00`。

如需瞭解如何建立 ANN 索引，請前往[建立 ANN 索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt#create-ann-index)。

> [!NOTE]
> **注意：** 實際召回率為盡力而為，不保證達成，且可能因資料集大小、分布與其他因素而有所不同。

> [!WARNING]
> **警告：** v1beta [DenseScannParams](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/SearchHint.md.txt#densescannparams) 的 `searchLeavesPct` 與 `initialCandidateCount` 欄位和 `targetRecall` 互斥，不可同時使用。

下列範例示範如何對密集 ANN 索引執行目標召回率為 `0.95` 的向量搜尋。

### REST

HTTP 方法和 URL：

    POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:search

請求 JSON 內文：

```json
{
  "vectorSearch": {
    "searchField": "plot_embedding",
    "vector": {
      "values": [0.42426406871192845, 0.565685424949238, 0.7071067811865475]
    },
    "topK": 10,
    "searchHint": {
      "indexHint": {
        "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
        "denseScannParams": {
          "targetRecall": 0.95
        }
      }
    },
    "outputFields": {
      "dataFields": "*",
      "vectorFields": "*",
      "metadataFields": "*"
    }
  }
}
```

### gcloud

將查詢向量儲存至 JSON 檔案，例如 `vector.json`：

```json
{
  "dense": {
    "values": [0.42426406871192845, 0.565685424949238, 0.7071067811865475]
  }
}
```

接著執行 [`gcloud vector-search collections data-objects search`](https://docs.cloud.google.com/sdk/gcloud/reference/vector-search/collections/data-objects/search.md.txt) 指令：

```bash
gcloud vector-search collections data-objects search \
    --project=PROJECT_ID \
    --location=LOCATION \
    --collection=COLLECTION_ID \
    --vector-search-field=plot_embedding \
    --vector-from-file=vector.json \
    --use-index=INDEX_ID \
    --dense-scann-target-recall=0.95 \
    --top-k=10
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

collection = "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"

# Set the target recall rate on the index hint
search_hint = vectorsearch_v1.SearchHint(
    index_hint=vectorsearch_v1.SearchHint.IndexHint(
        name=f"{collection}/indexes/INDEX_ID",
        dense_scann_params=vectorsearch_v1.SearchHint.IndexHint.DenseScannParams(
            target_recall=0.95,
        ),
    ),
)

# Initialize request
vector_search = vectorsearch_v1.VectorSearch(
    search_field="plot_embedding",
    vector={"values": [0.42426406871192845, 0.565685424949238, 0.7071067811865475]},
    top_k=10,
    search_hint=search_hint,
    output_fields=vectorsearch_v1.OutputFields(
        data_fields=["*"],
        vector_fields=["*"],
        metadata_fields=["*"],
    ),
)
request = vectorsearch_v1.SearchDataObjectsRequest(
    parent=collection,
    vector_search=vector_search,
)

# Make the request
response = data_object_search_service_client.search_data_objects(request=request)

# Handle the response
print(response)
```

## 文字搜尋

這種搜尋會執行不使用稀疏向量的全文檢索。預設的「word」查詢方言會將整段輸入視為個別搜尋詞彙，並隱含 `AND` 運算子。您可以將 `enhanced_query` 設為 `true`，以擴展搜尋詞彙、處理詞幹提取、移除停用詞，並允許使用額外的搜尋運算子：

- `OR`：區分大小寫的析取運算子，比對包含至少一個指定詞彙的文件。僅適用於相鄰的兩個詞彙。

- `"`：（雙引號）用於片語搜尋。

- `-`：否定運算子。排除包含其後任何詞彙的文件。

## 進階文字搜尋

Agent Retrieval 文字搜尋 API 讓您能透過包含一或多個*子查詢*的*結構化查詢*來表達文字搜尋，讓您可以：

- 針對特定的 [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 欄位進行比對。

- 指定要執行的比對[類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#match_type)：

  - 依每個*詞彙*比對，不區分大小寫

  - 完全比對，區分大小寫

- 加入依語言提供的[增強功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#enhancement)，比對詞幹、同義詞、拼字錯誤與停用詞（例如「a」、「an」與「the」）。

- 使用 [`AND`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#and)、[`OR`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#or) 與 [`NOT`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#not) 布林運算子合併子查詢。

- 透過將子查詢[分組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#grouping)，控制評估順序。

- [提升](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#boosts)分數貢獻度，影響排名。

> [!WARNING]
> **警告：** 請勿將結構化查詢與 `search_text` 和 `data_field_name` 欄位一起使用，否則會傳回 `INVALID_ARGUMENT` 錯誤。

子查詢有三種類型：

- [**文字**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#text)：提供搜尋文字與一或多個要比對的欄位。

- [**一元**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#unary)：對單一子查詢套用 [**NOT**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#not) 運算。

- [**合併**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#combined)：套用 [`AND`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#and) 或 [`OR`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#or) 運算子合併子查詢，也可用來將其他合併子查詢[分組](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt#grouping)，以控制評估順序。

> [!NOTE]
> **注意：** 結構化查詢最多可包含 1024 個子查詢，巢狀深度上限為 2。

本頁的範例使用下表所示的 [Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)。它包含六個 Data Objects，並在其資料結構定義中定義了下列欄位：字串 `ID`、`Title`、`Description`，以及字串陣列 `Keywords`。

| ID | Title | Description | Keywords |
|---|---|---|---|
| 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 2 | Lazy Dog Days | The brown dog sleeps. | domestic, pet, house, canine, calm, lazy, obedient |
| 3 | Fox vs Dog | The quick fox outsmarts the dog. | wild, domestic, conflict, caniformia, mammals, interaction |
| 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |
| 5 | A foxy story | The dog jumps high. | cunning, jumps |
| 6 | My Lazy Days of Summer | A short story about relaxing during the summer vacation. | summer, relax, vacation, sun |

### 文字子查詢

文字查詢會針對 Data Object 中的一或多個欄位進行比對。所有結構化查詢都必須包含至少一個文字查詢。

下列範例定義了一個基本文字查詢：

```json
"text_search": {
  "structured_query": {
    "text": {
      "text": "fox vs dog"
    }
  }
}
```

根據預設，文字會分割成個別詞彙，並在指定欄位中搜尋每個詞彙。在前述範例中，詞彙「fox」、「vs」與「dog」會在 `Title` 欄位中搜尋。

文字查詢具有下列選用參數：

- `fields`：要比對的欄位陣列。如果未指定，預設會比對所有欄位。欄位之間以隱含的 `OR` 運算子比對。

- `match_type`：要執行的比對類型。比對類型可以是 `EXACT`，表示欄位必須與搜尋文字完全相符。如果欄位是字串陣列，則會針對陣列中的任一元素進行比對。

- `enhancement`：指定 `enabled` 與 `languageCode`，讓比對能針對 `languageCode` 指定語言（例如 `en-US`）的同義詞、詞幹、拼字錯誤與停用詞進行。預設為不使用增強功能。

- `boost`：選填。套用至查詢分數的乘數。預設值為 `1.0`。

### 比對類型

`match_type` 參數指定搜尋文字如何與欄位值比對。

此參數的值可以是：

- `EXACT`：欄位必須與查詢詞彙完全相符。如果欄位是字串陣列，則會針對陣列中的任一元素進行比對。

下列範例指定了 `EXACT` 比對類型：

```json
"text_search": {
  "structured_query": {
    "text": {
      "text": "Fox vs Dog",
      "fields": [ "Title" ],
      "match_type": "EXACT"
    }
  }
}
```

### 字串陣列的比對類型

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 1.0000 | 3 | Fox vs Dog | The quick fox outsmarts the dog. | wild, domestic, conflict, caniformia, mammals, interaction |

當欄位是字串陣列時，搜尋文字會與任一陣列元素進行比對。

下列範例示範如何在 `Keywords` 字串陣列中搜尋完全相符的文字 `wild`：

```json
"text_search": {
  "structured_query": {
    "text": {
      "text": "wild",
      "fields": [ "Keywords" ],
      "match_type": "EXACT"
    }
  }
}
```

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 1.0000 | 3 | Fox vs Dog | The quick fox outsmarts the dog. | wild, domestic, conflict, caniformia, mammals, interaction |
| 1.0000 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |
| 1.0000 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |

### 查詢增強功能

搜尋查詢可以包含選用的 `queryEnhancement` 參數，指定依語言提供的增強功能，包括比對同義詞、詞幹（例如「jumping」的詞幹「jump」）、不正確的拼字，以及停用詞（例如「a」、「an」與「the」）。

> [!NOTE]
> **注意：** 查詢增強功能可能會造成效能小幅下降

此參數是一個具有下列屬性的物件：

- `enabled`：布林值，指定是否啟用增強功能。

- `languageCode`：字串，指定增強功能使用的語言（例如 `en-US`）。

下列範例為 `en-US` 語言啟用增強功能：

```json
"text_search": {
  "structured_query": {
    "text": {
      "text": {
        "text": "jump",
        "fields": [ "Description" ],
        "queryEnhancement": {
          "enabled": true,
          "languageCode": "en-US"
        }
      }
    }
  }
}
```

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 0.3419 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 0.3419 | 5 | A foxy story | The dog jumps high. | cunning, jumps |

如果未指定 `queryEnhancement`，或 `enabled` 為 `false`，就不會產生任何相符結果。

### 合併子查詢

合併查詢會對兩個以上的子查詢套用布林運算。支援的運算是 `AND` 與 `OR`。

合併查詢具有下列屬性：

- `op`：要套用至子查詢的布林運算子，值可以是 `AND` 或 `OR`。

- `subQueries`：要合併的子查詢陣列。可以是任何支援的子查詢類型，包括其他合併查詢。巢狀深度上限為 2。

  - `boost`：選填。套用至查詢分數的乘數。預設值為 `1.0`。

### 連接詞（`AND`）

`AND` 運算子會比對包含所有子查詢詞彙的 Data Objects。

下列範例示範如何使用 `AND` 運算子合併三個文字查詢：

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "AND",
      "subQueries": [
        {
          "text": {
            "text": "Brown",
            "fields": [ "Title" ]
          }
        },
        {
          "text": {
            "text": "quick",
            "fields": [ "Description" ]
          }
        },
        {
          "text": {
            "text": "forest predator",
            "fields": [ "Keywords" ]
          }
        }
      ]
    }
  }
}
```

在此範例中，只有三個子查詢全部相符時才會產生相符結果。

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 5.0587 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |
| 5.0587 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |

當文字子查詢有多個要比對的欄位時，會套用隱含的 `OR`，如下列範例所示：

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "AND",
      "subQueries": [
        {
          "text": {
            "text": "Brown",
            "fields": [ "Title", "Description" ]
          }
        },
        {
          "text": {
            "text": "quick",
            "fields": [ "Description" ]
          }
        },
        {
          "text": {
            "text": "forest predator",
            "fields": [ "Keywords" ]
          }
        }
      ]
    }
  }
}
```

在前述範例中：

- 第一個子查詢在 `Title` 或 `Description` 欄位中，比對不區分大小寫的詞彙 `Brown`。

- 第二個子查詢在 `Description` 欄位中，比對不區分大小寫的詞彙 `quick`。

- 第三個子查詢在 `Keywords` 字串陣列欄位的任一值中，比對不區分大小寫的詞彙 `forest` 與 `predator`。

- 如果三個子查詢全部相符，合併查詢即產生相符結果。

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 6.3176 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 5.0587 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |

### 析取（`OR`）

`OR` 運算子會比對包含至少一個子查詢詞彙的 Data Objects。

下列範例示範如何使用 `OR` 運算子合併三個文字查詢：

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "OR",
      "subQueries": [
        {
          "text": {
            "text": "Brown",
            "fields": [ "Title", "Description" ]
          }
        },
        {
          "text": {
            "text": "quick",
            "fields": [ "Description" ]
          }
        },
        {
          "text": {
            "text": "forest predator",
            "fields": [ "Keywords" ]
          }
        }
      ]
    }
  }
}
```

在此範例中，只要三個子查詢中有任一個相符，就會產生相符結果。

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 6.3176 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 5.0587 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |

### 分組

合併子查詢可以巢狀置於其他合併子查詢中，以控制評估順序。

> [!NOTE]
> **注意：** 巢狀深度上限為 2。

下列範例示範如何將子查詢分組：

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "AND",
      "subQueries": [
        {
          "combine": {
            "op": "OR",
            "subQueries": [
              {
                "text": {
                  "text": "Fox",
                  "fields": [ "Title" ]
                }
              },
              {
                "text": {
                  "text": "jumps",
                  "fields": [ "Description" ]
                }
              }
            ]
          }
        },
        {
          "unary": {
            "op": "NOT",
            "subQuery": {
              "text": {
                "text": "domestic",
                "fields": [ "Keywords" ]
              }
            }
          }
        }
      ]
    }
  }
}
```

前述範例等同於以下查詢：（`Title` 中不區分大小寫的 `Fox` **OR** `Description` 中不區分大小寫的 `jumps`）**AND NOT** `Keywords` 任一元素中不區分大小寫的 `domestic`。

下表顯示查詢結果：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 3.5178 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 2.2589 | 5 | A foxy story | The dog jumps high. | cunning, jumps |

### 一元子查詢

一元子查詢會對結構化查詢中的單一子查詢套用布林運算。`NOT` 運算子是唯一支援的一元運算。

一元查詢具有下列屬性：

- `op`：要套用至子查詢的布林運算子，值可以是 `NOT`。

- `subQuery`：要套用一元運算的子查詢。

  - `boost`：選填。套用至查詢分數的乘數。預設值為 `1.0`。

> [!NOTE]
> **注意：** 一元查詢只能包含單一子查詢。

### 否定（`NOT`）

`NOT` 運算子會比對不包含子查詢詞彙的 Data Objects。

下列範例示範如何使用 `NOT` 運算子：

```json
"text_search": {
  "structured_query": {
    "unary": {
      "op": "NOT",
      "subQuery": {
        "text": {
          "text": "dog",
          "fields": [ "Description" ]
        }
      }
    }
  }
}
```

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 1.000 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |
| 1.000 | 6 | My Lazy Days of Summer | A short story about relaxing during the summer vacation. | summer, relax, vacation, sun |

套用至字串陣列時，如果詞彙不包含在陣列的任一元素中，`NOT` 運算子即比對該 Data Object。

在此範例中，如果不區分大小寫的詞彙 `orange` 不包含在 `Keywords` 字串陣列的任一元素中，即產生相符結果。

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "AND",
      "subQueries": [
        {
          "text": {
            "text": "Brown",
            "fields": [ "Title" ]
          }
        },
        {
          "text": {
            "text": "quick",
            "fields": [ "Description" ]
          }
        },
        {
          "text": {
            "text": "forest predator",
            "fields": [ "Keywords" ]
          }
        },
        {
          "unary": {
            "op": "NOT",
            "subQuery": {
              "text": {
                "text": "orange",
                "fields": [ "Keywords" ]
              }
            }
          }
        }
      ]
    }
  }
}
```

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 6.0587 | 4 | Brown Bears | Quick movements in the forest. | wild, forest, ursine, apex predator, hibernation, giant |

### 提升分數

任何子查詢都可以有 `boost` 參數，將乘數套用至子查詢的分數。根據預設，所有子查詢的 `boost` 都是 `1.0`。

下列範例示範如何提升子查詢的分數：

```json
"text_search": {
  "structured_query": {
    "combine": {
      "op": "OR",
      "subQueries": [
        {
          "text": {
            "text": "fox",
            "fields": [ "Title" ]
          },
          "boost": 1.0
        },
        {
          "text": {
            "text": "jumps",
            "fields": [ "Description" ]
          },
          "boost": 1.0
        },
        {
          "text": {
            "text": "interaction",
            "fields": [ "Keywords" ]
          },
          "boost": 5.0
        }
      ]
    }
  }
}
```

查詢結果如下表所示：

| Score | ID | Title | Description | Keywords |
|---|---|---|---|---|
| 7.5534 | 3 | Fox vs Dog | The quick fox outsmarts the dog. | wild, domestic, conflict, caniformia, mammals, interaction |
| 2.5178 | 1 | The Quick Brown Fox | A quick brown fox easily jumps over the lazy dog. | wild, forest, mammal, orange, agility, predator |
| 1.2589 | 5 | A foxy story | The dog jumps high. | cunning, jumps |

## 語意搜尋

這種搜尋會將您的文字查詢轉換為嵌入，依語意尋找結果。它使用您結構定義中定義的 `embedding-config` 來產生查詢嵌入。如果提供多個 `vector_search` 欄位，結果會以相同權重合併。

> [!NOTE]
> **注意：** 語意搜尋只能使用由自動嵌入規格管理的向量欄位。

## 使用混合搜尋進行搜尋

使用 `batch_search_data_objects` 平行執行多個搜尋（向量搜尋、文字搜尋與語意搜尋）。結果可選擇使用 **`ReciprocalRankFusion`** 排名器合併與排名，該排名器以 Reciprocal Rank Fusion (RRF) 演算法合併結果集。

### 排序合併結果

> [!WARNING]
>
> **Preview
> --- Sorting combined results**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

使用 `combine.sorts`，依 Collection 資料結構定義中的欄位，重新排序 `batch_search_data_objects` 請求的合併結果，例如價格遞增、年份遞減，或狀態旗標。`combine.sorts` 可在 v1beta [`batchSearch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/reference/rest/v1beta/projects.locations.collections.dataObjects/batchSearch.md.txt) 方法中使用。

排序會在 RRF 之後套用至合併結果；如果有設定 [VertexRanker](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking.md.txt)，則在 VertexRanker 之後套用，並在 `combine.top_k` 截斷之前進行。只有搜尋擷取到的候選結果會被排序，而不是 Collection 中的每個 Data Object。例如，您可以在單一請求中，要求在語意比對最佳的結果裡，依發布時間取最近的三篇文章，並以瀏覽次數打破同分狀況。

本節的範例使用下列 Data Objects。發布時間同時以 ISO 8601 字串與 Unix epoch 數字儲存，兩種格式都會依時間順序排序。

| ID | title | published_at | published_unix | views |
|---|---|---|---|---|
| a1 | Fed holds rates steady | 2026-09-29T14:00:00Z | 1790690400 | 5200 |
| a2 | Markets rally on earnings | 2026-09-29T14:00:00Z | 1790690400 | 8100 |
| a3 | Oil prices slip | 2026-09-28T09:30:00Z | 1790587800 | 12000 |
| a4 | Tech stocks rebound | 2026-09-30T08:15:00Z | 1790756100 | 3000 |
| a5 | Bond yields climb | 2026-09-27T16:45:00Z | 1790527500 | 9000 |

下列範例示範對 v1beta `dataObjects:batchSearch` 方法的請求內文，該請求會傳回最近的三篇文章，同分時以最高瀏覽次數決定順序：

```json
{
  "searches": [
    {
      "vector_search": {
        "search_field": "embedding",
        "vector": { "values": [0.7, 0.3, 0.1] },
        "top_k": 5,
        "output_fields": { "data_fields": ["title", "published_at", "views"] }
      }
    }
  ],
  "combine": {
    "ranker": { "rrf": { "weights": [1.0] } },
    "top_k": 3,
    "sorts": [
      { "field": "published_at", "direction": "DESC" },
      { "field": "views", "direction": "DESC" }
    ]
  }
}
```

請求結果如下表所示。以 `published_unix` 而非 `published_at` 排序，會傳回相同的順序。

| ID | title | published_at | views |
|---|---|---|---|
| a4 | Tech stocks rebound | 2026-09-30T08:15:00Z | 3000 |
| a2 | Markets rally on earnings | 2026-09-29T14:00:00Z | 8100 |
| a1 | Fed holds rates steady | 2026-09-29T14:00:00Z | 5200 |

Data Objects `a2` 與 `a1` 的 `published_at` 值相同，因此由 `views` 決定其順序。Data Object `a3` 的瀏覽次數最多，但時間較早，因此被 `combine.top_k` 排除。

#### 在 `output_fields` 中加入排序欄位以降低延遲

> [!IMPORTANT]
> **重點：** 將每個 `combine.sorts` 欄位加入請求中每個搜尋的 `output_fields`。否則，服務會額外進行一次查詢來擷取缺少的欄位，才能進行排序，這會增加請求的延遲。

如要排序合併結果，服務需要每個候選 Data Object 的每個排序欄位值。服務會從每個搜尋傳回的資料中讀取這些值，而這些資料由該搜尋的 `output_fields` 控制。如果有任何候選結果缺少任何排序欄位，服務會在排序前從儲存空間額外查詢缺少的欄位。

只有當每個搜尋都傳回每個排序欄位時，服務才會略過這次查詢。這包括重新排名器未保留其結果的搜尋，因為排序是對所有搜尋的候選結果進行。如果請求中有一個搜尋省略了排序欄位，請求就會進行這次查詢。

例如，下列請求依 `published_at` 與 `views` 排序。向量搜尋傳回這兩個欄位，但文字搜尋只傳回 `title`，因此服務會進行額外查詢：

```json
{
  "searches": [
    {
      "vector_search": {
        "search_field": "embedding",
        "vector": { "values": [0.7, 0.3, 0.1] },
        "top_k": 5,
        "output_fields": { "data_fields": ["title", "published_at", "views"] }
      }
    },
    {
      "text_search": {
        "search_text": "rates",
        "data_field_names": ["title"],
        "top_k": 5,
        "output_fields": { "data_fields": ["title"] }
      }
    }
  ],
  "combine": {
    "ranker": { "rrf": { "weights": [1.0, 1.0] } },
    "top_k": 3,
    "sorts": [
      { "field": "published_at", "direction": "DESC" },
      { "field": "views", "direction": "DESC" }
    ]
  }
}
```

如要避免這次查詢，也請將 `published_at` 與 `views` 加入文字搜尋的 `output_fields`：

```json
"output_fields": { "data_fields": ["title", "published_at", "views"] }
```

以 `"data_fields": ["*"]` 請求所有欄位，同樣可以避免這次查詢。

如果您不希望排序欄位出現在回應中，仍然可以將它們排除在 `output_fields` 之外。請求會以相同順序傳回相同結果，只是速度較慢。沒有任何搜尋在 `output_fields` 中請求的排序欄位，會從回應中移除。

#### 排序規格

`combine.sorts` 中的每個項目都有下列欄位：

| 欄位 | 必填 | 說明 |
|---|---|---|
| `field` | 是 | 要排序的資料欄位。巢狀欄位使用點路徑，例如 `product.price`。此欄位必須存在於 Collection 結構定義中。 |
| `direction` | 選填 | 排序方向：`ASC` 或 `DESC`。預設值為 `ASC`。 |

項目會依序套用。第一個項目是主要排序鍵，後續每個項目只負責打破前面項目留下的同分狀況。為了在值經常相同時讓順序可預測，請加入更多項目，例如先以 `year` 遞增，再以 `title` 遞增。

當 Data Objects 在每個排序項目上都相同時，排名器分數較高的 Data Object 會排在前面。排名器分數是 RRF 分數；如果有設定重新排名器，則是 VertexRanker 分數。如果分數也相同，Data Objects 會依 Data Object ID 遞增排序，因此相同請求永遠會以相同順序傳回結果。

#### 可排序的欄位類型

您可以依下列結構定義類型的欄位排序：

- **數字**（`number` 或 `integer`）：值會以雙精度浮點數比較，因此大於 2^53^ 的整數可能會被視為相等。

- **布林值**：遞增順序中，`false` 排在 `true` 之前。

- **字串**：值會以 UTF-8 位元組順序比較，區分大小寫。例如 `"Apple"` 排在 `"Zebra"` 之前，`"Zebra"` 又排在 `"apple"` 之前。如需不區分大小寫的排序，請儲存欄位的正規化副本（例如小寫副本），並依該欄位排序。

- **日期與時間戳記**：沒有專用的日期類型。請將這些值以格式一致的 ISO 8601 UTC 字串儲存，或以 Unix epoch 數字儲存。

您無法依陣列或物件欄位排序。

沒有排序欄位值的 Data Objects，會排在所有有值的 Data Objects 之後，無論是 `ASC` 還是 `DESC` 都一樣。

#### 與排名器的互動

- **RRF**：RRF 合併搜尋結果，`combine.sorts` 重新排序合併後的清單，接著 `combine.top_k` 將其截斷。

- **VertexRanker**：`combine.sorts` 會在 `combine.top_k` 截斷之前，重新排序重新排名器的 `top_n` 輸出。最終順序依排序項目決定，而非重新排名器分數。回應的 `search_response_metadata.warnings` 欄位會包含一則警告，代碼為 `FAILED_PRECONDITION`，訊息為 `"Both sort and a Vertex reranker were configured. The final order reflects
  the sort, not the reranker score."` 請求仍會成功。

如果 VertexRanker 呼叫失敗，`combine.sorts` 會改為套用至 RRF 融合結果。詳細資訊請參閱[失敗處理與警告](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking.md.txt#failure_handling_and_warnings)。

#### 錯誤

| 錯誤代碼 | 原因 |
|---|---|
| `INVALID_ARGUMENT` | `combine.sorts[i].field` 為空，或該欄位未在 Collection 結構定義中定義。 |
| `INVALID_ARGUMENT` | `combine.sorts[i].direction` 不是有效值。 |
| `FAILED_PRECONDITION` | `combine.sorts[i].field` 參照了無法排序的欄位，例如陣列或物件欄位。 |
