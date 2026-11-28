---
title: "查詢"
original_title: "Query"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query"
lastmod: "2026-11-20T00:25:30+00:00"
---

Query API 的用途是使用篩選條件從 Collection 中擷取 Data Objects，類似查詢資料庫資料表並使用 SQL 的 `WHERE` 子句。您也可以使用彙總功能，取得符合篩選條件的 Data Objects 數量。

> [!NOTE]
> **注意：** KNN 查詢可傳送至最多包含 100,000 個 Data Objects 的 Collections。

## 篩選運算式語言

除了 KNN/ANN 搜尋功能外，Agent Retrieval 還透過自訂查詢語言提供多樣化的查詢功能。下表說明此查詢語言。

| 篩選條件 | 說明 | 支援的類型 | 範例 |
|---|---|---|---|
| **$eq** | 比對欄位值**等於**指定值的 Data Objects。 | 數字、字串、布林值 | `{"genre": {"$eq": "documentary"}}` |
| **$ne** | 比對欄位值**不等於**指定值的 Data Objects。 | 數字、字串、布林值 | `{"genre": {"$ne": "drama"}}` |
| **$gt** | 比對欄位值**大於**指定值的 Data Objects。 | 數字 | `{"year": {"$gt": 2019}}` |
| **$gte** | 比對欄位值**大於或等於**指定值的 Data Objects。 | 數字 | `{"year": {"$gte": 2020}}` |
| **$lt** | 比對欄位值**小於**指定值的 Data Objects。 | 數字 | `{"year": {"$lt": 2020}}` |
| **$lte** | 比對欄位值**小於或等於**指定值的 Data Objects。 | 數字 | `{"year": {"$lte": 2020}}` |
| **$in** | 比對欄位值**位於**指定陣列中的 Data Objects。 | 字串 | `{"genre": {"$in": ["comedy", "documentary"]}}` |
| **$nin** | 比對欄位值**不在**指定陣列中的 Data Objects。 | 字串 | `{"genre": {"$nin": ["comedy", "documentary"]}}` |
| **$and** | 以邏輯 **AND** 連接查詢子句。 | - | `{"$and": [{"genre": {"$eq": "drama"}}, {"year": {"$gte": 2020}}]}` |
| **$or** | 以邏輯 **OR** 連接查詢子句。 | - | `{"$or": [{"genre": {"$eq": "drama"}}, {"year": {"$gte": 2020}}]}` |
| **$all** | 選取欄位陣列值包含所有指定值的文件。 | - | `{"colors": {"$all": ["red", "blue"]}}` |
| **$search** | 比對欄位值中包含與指定值相符 token 的 Data Objects。**此運算子僅在美國多區域中、作為索引向量搜尋的一部分使用時才可使用。** | 字串 | `{"content": {"$search": "blue"}}` |

> [!NOTE]
> **注意：** 篩選運算式的巢狀深度不得超過兩層。

## 查詢 Collections

下列範例示範如何使用篩選條件，查詢 ID 為 `COLLECTION_ID` 的 Collection 中的 Data Objects。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法和 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:query
```


請求 JSON 內文：

```
{
  "page_size": 10,
  "page_token": "",
  "filter": {
    "$or": [
      {
        "director": {
          "$eq": "Akira Kurosawa"
        }
      },
      {
        "$and": [
          {
            "director": {
              "$eq": "David Fincher"
            }
          },
          {
            "genre": {
              "$ne": "Thriller"
            }
          }
        ]
      }
    ]
  },
  "output_fields": {
    "data_fields": "*",
    "vector_fields": "*",
    "metadata_fields": "*"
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
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:query"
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
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:query" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "dataObjects": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/1",
      "createTime": "2026-02-04T14:35:29Z",
      "updateTime": "2026-02-04T14:37:29Z",
      "data": {
        "title": "Seven Samurai",
        "director": "Akira Kurosawa",
        "genre": "Action",
        "year": 1954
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
        "plot_embedding": {
          "dense": {
            "values": [
              1,
              1,
              1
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
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/2",
      "createTime": "2026-02-04T15:35:29Z",
      "updateTime": "2026-02-04T15:37:29Z",
      "data": {
        "title": "The Social Network",
        "director": "David Fincher",
        "genre": "Drama",
        "year": 2010
      },
      "vectors": {
        "genre_embedding": {
          "dense": {
            "values": [
              0.1,
              0.2,
              0.3,
              0.4
            ]
          }
        },
        "sparse_embedding": {
          "sparse": {
            "values": [
              1
            ],
            "indices": [
              1000
            ]
          }
        },
        "plot_embedding": {
          "dense": {
            "values": [
              0.1,
              0.1,
              0.1
            ]
          }
        },
        "soundtrack_embedding": {
          "dense": {
            "values": [
              0.1,
              0.2,
              0.3,
              0.4,
              0.5
            ]
          }
        }
      }
    }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects query \
  --json-filter='{"$or": [{"director": {"$eq": "Akira Kurosawa"}},{"$and": [{"director": {"$eq": "David Fincher"}},{"genre": {"$ne": "Thriller"}}]}]}' \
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
gcloud vector-search collections data-objects query `
  --json-filter='{"$or": [{"director": {"$eq": "Akira Kurosawa"}},{"$and": [{"director": {"$eq": "David Fincher"}},{"genre": {"$ne": "Thriller"}}]}]}' `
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
gcloud vector-search collections data-objects query ^
  --json-filter='{"$or": [{"director": {"$eq": "Akira Kurosawa"}},{"$and": [{"director": {"$eq": "David Fincher"}},{"genre": {"$ne": "Thriller"}}]}]}' ^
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
createTime: '2026-02-04T14:35:29Z'
data:
  director: Akira Kurosawa
  genre: Action
  title: Seven Samurai
  year: 1954
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/1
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
---
createTime: '2026-02-04T15:35:29Z'
data:
  director: David Fincher
  genre: Drama
  title: The Social Network
  year: 2010
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/2
updateTime: '2026-02-04T15:37:29Z'
vectors:
  genre_embedding:
    dense:
      values:
      - 0.1
      - 0.2
      - 0.3
      - 0.4
  plot_embedding:
    dense:
      values:
      - 0.1
      - 0.1
      - 0.1
  soundtrack_embedding:
    dense:
      values:
      - 0.1
      - 0.2
      - 0.3
      - 0.4
      - 0.5
  sparse_embedding:
    sparse:
      indices:
      - 1000
      values:
      - 1.0
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request
request = vectorsearch_v1.QueryDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    filter={
        "$or": [
            {"director": {"$eq": "Akira Kurosawa"}},
            {
                "$and": [
                    {"director": {"$eq": "David Fincher"}},
                    {"genre": {"$ne": "Thriller"}},
                ]
            },
        ]
    },
)

# Make the request
page_result = data_object_search_service_client.query_data_objects(request=request)

# Handle the response
for response in page_result:
    print(response)
```

如要執行彙總，您需使用 `aggregate` 端點，並在請求內文中指定彙總類型。

下列範例示範如何計算 ID 為 `COLLECTION_ID` 的 Collection 中的所有 Data Objects 數量。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法和 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate
```


請求 JSON 內文：

```
{
  "aggregate": "count"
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
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate"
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
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "aggregateResults": [
    {
      "count": 1000
    }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：Collection 的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects aggregate \
  --aggregation-method=count \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects aggregate `
  --aggregation-method=count `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 請確保您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或同時執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，完成 Google Cloud CLI 的驗證與專案初始化。

```bash
gcloud vector-search collections data-objects aggregate ^
  --aggregation-method=count ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
aggregateResults:
- count: 1000
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_search_service_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request
request = vectorsearch_v1.AggregateDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    aggregate="COUNT",
)

# Make the request
response = data_object_search_service_client.aggregate_data_objects(request=request)

# Handle the response
print(response)
```

## 後續步驟

- 瞭解如何[搜尋 Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt)。
