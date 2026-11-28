---
title: "Data Objects"
original_title: "Data Objects"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects"
lastmod: "2026-11-20T00:25:09+00:00"
---

在 Agent Retrieval（前身為 Vector Search 2.0）中，Collections 將資料儲存為個別的 JSON 物件，
稱為 Data Objects。本頁說明 Data Object
必須符合的驗證規則，以及如何個別或批次地建立、讀取、更新、匯入、匯出與刪除
Data Objects。

## 資料驗證

Agent Retrieval（前身為 Vector Search 2.0）會在儲存每個 Data Object 之前先進行驗證。驗證會在
兩種情境下進行，兩者強制執行相同的核心規則，但失敗的
回報方式不同：

| 情境 | 適用於 | 失敗時的行為 |
|---|---|---|
| **Data Object 驗證** | 個別與批次寫入：[`create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#create)、[`batchCreate`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#batch-create)、[`update`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#update) 與 [`batchUpdate`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#batch-update) | 請求會立即失敗並傳回 `INVALID_ARGUMENT`。批次寫入具有原子性：只要有任何一筆記錄無效，請求中的所有記錄都不會寫入。 |
| **匯入驗證** | 從 Cloud Storage [`import`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#import) | 每筆記錄獨立驗證。無效的記錄會以 `code = INVALID_ARGUMENT` 寫入錯誤接收端並略過，其餘匯入作業繼續進行。記錄一旦未通過某項檢查，後續檢查就*不會*再對它執行。 |

兩種情境都強制執行相同的核心規則：[ID 規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#id-rules)、
[資料欄位規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#data-field-rules)（當 Collection 宣告了
`dataSchema` 時），以及[嵌入規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#embedding-rules)。匯入還會額外
[解析每筆記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#parsing-import-only)並
[擷取可搜尋欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#searchable-fields-import-only)，因為其輸入
是原始檔案，而非結構化的 API 請求。

為避免陷入「修好一個錯誤、重新擷取、又遇到下一個錯誤」的循環，請在開始匯入或
建置索引之前，先依下列**所有**規則驗證您的
資料集。

### 解析（僅限匯入）

解析僅適用於 [import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#import)，它會將每個原始輸入行或
記錄轉換為內部的 Data Object。個別與批次 API 寫入會略過此
步驟，因為其輸入已是結構化資料。解析會處理兩種受支援的
JSON 形態：**default** 格式（具有頂層 `vectors`/`data` 物件）
與 **v1** 格式（具有 `embedding`、`sparse_embedding`、`restricts` 或
`numeric_restricts`）。格式會依每筆記錄自動偵測。

- **JSON 必須可解析。** 每一行都必須能解析為 JSON 物件。頂層鍵與 default 及 v1 格式都不相符的行，會以 `Unknown JSON format for string: <line>` 遭到拒絕。
- **`id` 為必填。** 每筆記錄都必須包含非 null 的 `id`。否則會出現：`'id' field is missing or null`。
- **嵌入必須存在（僅限 v1 格式）。** v1 格式的記錄必須至少包含 `embedding` 或 `sparse_embedding` 其中之一。否則會出現：`'embedding' or 'sparse_embedding' fields are missing`。
- **Dense 嵌入類型檢查。** dense 嵌入欄位（v1 中的 `embedding`，或 default 格式中 `vectors` 下的任何陣列值）必須是數字組成的 JSON 陣列。無法強制轉換為 `float` 的值，會以 `'<field>' field contains non-float values` 遭到拒絕。
- **Sparse 嵌入結構檢查。** 對每個 sparse 向量：
  - 必須是 JSON 物件。
  - 必須同時包含兩個陣列：`values`（float）與 `indices`（long）；在 v1 中這兩者是 `values` 與 `dimensions`。
  - `values` 不得為空。
  - 索引必須為非負數。
  - `values.length` 必須等於 `indices.length`（或 v1 的 `dimensions.length`）。
- **`data` 欄位類型。** 若存在，`data` 必須是 JSON 物件，不得是陣列、字串或純量。否則會出現：`'data' field is not a JSON object`。
- **`numeric_restricts` 形態（v1 格式）。** `numeric_restricts` 必須是物件組成的 JSON 陣列。每個條目都必須有字串 `namespace`，且必須恰好設定 `value_int`、`value_float` 或 `value_double` 其中**一項**。

大多數「首次失敗」問題都來自這個階段。常見錯誤包括嵌入陣列中
出現字串化的數字、缺少 `id`，或 `values`/`indices`
長度不同。

### ID 規則

Data Object ID 的長度必須**介於 1 至 63 個字元之間**。長度是
Agent Retrieval 對 ID 強制執行的唯一限制；所有字元
都可接受。

下表列出常見範例：

| ID | 是否有效？ | 原因 |
|---|---|---|
| `movie-789` | 是 | 介於 1 至 63 個字元之間 |
| `a` | 是 | 最少為一個字元 |
| `Doc_123` | 是 | 允許大寫字母與底線 |
| `my doc` | 是 | 在長度限制內，任何字元都可接受 |
| *(empty string)* | 否 | 至少需要一個字元 |
| 64 個字元以上 | 否 | 長度上限為 63 |

> [!NOTE]
> **注意：** Agent Retrieval 不會對 Data Object ID 強制執行 [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)（DNS 標籤）格式。儘管如此，將 ID 限制為小寫字母、數字與連字號——符合 `[a-z]([-a-z0-9]{0,61}[a-z0-9])?` 模式——仍是良好的做法，因為這種形式的 ID 能在 URL、檔名、記錄與 CLI 之間安全往返，無需跳脫。

### 資料欄位規則 (JSON Schema)

只有當 Collection 在其 `CollectionConfig` 中宣告了 `dataSchema` 時，
才會執行資料欄位驗證。若未設定架構，便會略過這項檢查。

- **架構合規性。** Data Object 的 `data` 酬載會序列化為 JSON，並依設定的 JSON Schema (Draft 7) 進行驗證。驗證器會針對**每項架構違規各回報一則錯誤**，因此一筆有三個不良欄位的記錄會產生三則錯誤訊息。
  - 訊息：`DataObject with id <id> failed schema validation: <error>`。
- **架構處理錯誤。** 若架構驗證器本身擲出例外（例如不支援的 draft 功能），該記錄會以 `DataObject with id <id> failed schema validation processing: <exception>` 遭到拒絕。

### 嵌入規則

嵌入驗證會先逐一檢查 dense 向量，再檢查 sparse 向量。已出現過的向量名稱
共用單一集合，涵蓋**兩份**清單，因此同一個名稱
不能使用兩次——即使跨越 dense 與 sparse 的邊界也不行。

#### 共用規則（同時適用於 dense 與 sparse）

| 規則 | 為何重要 | 錯誤訊息 |
|---|---|---|
| 同一 Data Object 的 dense 與 sparse 之間**不得有重複的向量名稱** | 兩個具有相同向量名稱的條目會指向同一個儲存鍵，產生未定義的最後寫入者勝出行為 | `... has duplicate embedding field '<name>' across its dense/sparse vectors; each vector name must appear at most once` |
| **向量名稱必須已在 `CollectionConfig` 向量架構中宣告** | 未知的向量名稱無法路由至資料欄 | `... has dense/sparse embedding field '<name>' but this field is not defined in CollectionConfig vector schema` |

#### 僅適用於 dense 向量的規則

| 規則 | 錯誤訊息 |
|---|---|
| 該欄位必須在 Collection 架構中設定為 **dense**。 | `... has dense embedding field '<name>' but CollectionConfig defines it as non-dense` |
| **維度必須與設定的維度相符**。 | `... field '<name>': expected dense embedding dimension <expected>, but got <actual>` |
| **所有值都必須是有限值**——不得有 `NaN`、`+Infinity` 或 `-Infinity`。非有限值會破壞距離計算。 | `... field '<name>': dense embedding contains non-finite value <v> at index <i> (NaN/Infinity values are not allowed)` |

#### 僅適用於 sparse 向量的規則

| 規則 | 錯誤訊息 |
|---|---|
| 該欄位必須在 Collection 架構中設定為 **sparse**。 | `... has sparse embedding field '<name>' but CollectionConfig defines it as non-sparse` |
| **索引／值長度一致**：`indicesCount == valuesCount`。 | `... field '<name>': sparse embedding has <n> indices but <m> values; indices and values must have the same length` |
| **非負索引**：每個索引 \>= 0。 | `... field '<name>': sparse embedding contains negative index <i> at position <p> (indices must be non-negative)` |
| 同一 sparse 向量內的**索引不得重複**。 | `... field '<name>': sparse embedding contains duplicate index <i> (each index must appear at most once)` |
| **所有值都必須是有限值。** | `... field '<name>': sparse embedding contains non-finite value <v> at position <p> (NaN/Infinity values are not allowed)` |

### 可搜尋欄位擷取（僅限匯入）

在 [import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#import) 期間，嵌入驗證成功後，管線會
使用 Collection 的 `dataSchema` 走訪 `data` 酬載，並將架構宣告的欄位
（string、integer/number、boolean、array of string 與
巢狀物件）複製到可搜尋欄位索引中。此處的兩種失敗模式同樣會
拒絕記錄：

- 應為 struct 的路徑包含了純量（例如架構宣告 `author.name` 是字串，但文件中的 `author` 本身卻是字串）。
- 字串陣列欄位包含了非字串元素。

這些情況通常表示文件的形態已偏離
宣告的架構，且不一定能在 JSON Schema 階段被發現。

### 事前檢查清單

在啟動擷取或索引建置之前，請依下列規則驗證整個資料集。
這與管線套用的檢查是同一組，
其排序方式讓用戶端單次走訪就能找出所有問題：

1. **格式**——每一行都能解析為 JSON，且符合 default 或 v1 形態。
2. **ID**——長度介於 1 至 63 個字元之間，且在整個資料集中不重複。
3. **嵌入存在**——每筆記錄至少有一個向量；向量名稱已列在您的 `CollectionConfig` 向量架構中，且 dense 或 sparse 類型正確。
4. **Dense 向量**——維度正確；沒有 `NaN`、`+Inf` 或 `-Inf` 值。
5. **Sparse 向量**——`values.length == indices.length`；所有索引都大於或等於 0 且不重複。不允許非有限值。
6. **向量名稱不重複**——同一筆記錄的 dense 與 sparse 之間不得重複。
7. **資料架構**——若已設定 `dataSchema`，您的 `data` 酬載必須能通過其驗證 (Draft 7)，且每個欄位的實際 JSON 類型都與宣告類型相符（尤其是巢狀物件與字串陣列）。
8. **v1 `numeric_restricts`**——每個條目都有字串 `namespace`，且恰好有 `value_int` / `value_float` / `value_double` 其中一項。

## 建立 Data Object

下列範例示範如何將單一 Data Object 加入 ID 為 `COLLECTION_ID` 的 Collection。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects?dataObjectId=DATA_OBJECT_ID
```


請求 JSON 主體：

```
{
  "data": {
    "director": "Frank Darabont",
    "genre": "Drama",
    "title": "The Shawshank Redemption",
    "year": 1994
  },
  "vectors":{
    "genre_embedding": {
      "dense": {
        "values": [ 0.38638010860523064, 0.739343471733759, 0.16189056837017107, 0.5271366865924485 ]
      }
    },
    "plot_embedding": {
      "dense": {
        "values": [ 0.4752082440607731, 0.09026746166854707, 0.8752307753619009 ]
      }
    },
    "soundtrack_embedding": {
      "dense": {
        "values": [ 0.5920451749052875, 0.08301644173787519, 0.1264733498775969, 0.6196429624200321, 0.4925828581737443 ]
      }
    },
    "sparse_embedding": {
      "sparse": {
        "indices": [ 4065, 13326, 17377, 25918, 28105, 32683, 42998 ],
        "values": [ 1, 6, 3, 2, 8, 5, 2 ]
      }
    }
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects?dataObjectId=DATA_OBJECT_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects?dataObjectId=DATA_OBJECT_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
  "data": {
    "director": "Frank Darabont",
    "title": "The Shawshank Redemption",
    "year": 1994,
    "genre": "Drama"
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
          0.47520825,
          0.090267465,
          0.8752308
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
    }
  }
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">DATA_FILE</var>: 包含 data object 資料部分的 JSON 檔案的本機路徑。

  檔案內容範例：

  ```json
  {
    "director": "Frank Darabont",
    "genre": "Drama",
    "title": "The Shawshank Redemption",
    "year": 1994
  }
  ```
- <var translate="no">VECTORS_FILE</var>: 包含 data object 向量部分的 JSON 檔案的本機路徑。

  檔案內容範例：

  ```json
  {
    "genre_embedding": {
      "dense": {
        "values": [ 0.38638010860523064, 0.739343471733759, 0.16189056837017107, 0.5271366865924485 ]
      }
    },
    "plot_embedding": {
      "dense": {
        "values": [ 0.4752082440607731, 0.09026746166854707, 0.8752307753619009 ]
      }
    },
    "soundtrack_embedding": {
      "dense": {
        "values": [ 0.5920451749052875, 0.08301644173787519, 0.1264733498775969, 0.6196429624200321, 0.4925828581737443 ]
      }
    },
    "sparse_embedding": {
      "sparse": {
        "indices": [ 4065, 13326, 17377, 25918, 28105, 32683, 42998 ],
        "values": [ 1, 6, 3, 2, 8, 5, 2 ]
      }
    }
  }
  ```
- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects create DATA_OBJECT_ID \
  --data=DATA_FILE \
  --vectors=VECTORS_FILE \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects create DATA_OBJECT_ID `
  --data=DATA_FILE `
  --vectors=VECTORS_FILE `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections data-objects create DATA_OBJECT_ID ^
  --data=DATA_FILE ^
  --vectors=VECTORS_FILE ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Created dataObject [DATA_OBJECT_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

# Initialize request
data_object = vectorsearch_v1.DataObject(
    data={
        "title": "The Shawshank Redemption",
        "genre": "Drama",
        "year": 1994,
        "director": "Frank Darabont",
    },
    vectors={
        "plot_embedding": {
            "dense": {"values": [0.1, 0.2, 0.3]}
        },
        "genre_embedding": {
            "dense": {"values": [0.4, 0.5, 0.6, 0.7]}
        },
        "soundtrack_embedding": {
            "dense": {"values": [0.8, 0.9, 1.0, 1.1, 1.2]}
        },
        "sparse_embedding": {
            "sparse": {"values": [1.0, 2.0], "indices": [10, 20]}
        },
    },
)
request = vectorsearch_v1.CreateDataObjectRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    data_object_id="DATA_OBJECT_ID",
    data_object=data_object,
)

# Make the request
response = data_object_service_client.create_data_object(request=request)

# Handle the response
print(response)
```

在 Collection Schema 中指定了自動嵌入（auto-embedding）的嵌入欄位
會自動填入。您也可以自備嵌入 (BYOE)，
來設定未自動填入的向量欄位值。

> [!NOTE]
> **注意：** 建立 Data Objects 是原子操作。所有 Data Objects 都會建立成功，否則只要發生錯誤，整個請求便會失敗。

## 批次建立 Data Objects

若要有效率地大量擷取少量記錄（每個請求最多 **1000 個 Data
Objects**），請使用 `batchCreate`。整個批次具有原子性：要麼
所有 Data Objects 都建立成功，要麼整個請求失敗。對於較大的
資料集，建議從 Cloud Storage [匯入 Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#import)。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchCreate
```


請求 JSON 主體：

```
{
  "requests": [
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId": "movie-1",
      "dataObject": {
        "data": {
          "title": "The Shawshank Redemption",
          "year": 1994
        },
        "vectors": {
          "plot_embedding": {
            "dense": { "values": [0.47, 0.09, 0.87] }
          }
        }
      }
    },
    {
      "parent": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId": "movie-2",
      "dataObject": {
        "data": {
          "title": "The Godfather",
          "year": 1972
        },
        "vectors": {
          "plot_embedding": {
            "dense": { "values": [0.12, 0.55, 0.31] }
          }
        }
      }
    }
  ]
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchCreate"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchCreate" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "dataObjects": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1",
      "data": {
        "title": "The Shawshank Redemption",
        "year": 1994
      },
      "vectors": {
        "plot_embedding": {
          "dense": { "values": [0.47, 0.09, 0.87] }
        }
      }
    },
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2",
      "data": {
        "title": "The Godfather",
        "year": 1972
      },
      "vectors": {
        "plot_embedding": {
          "dense": { "values": [0.12, 0.55, 0.31] }
        }
      }
    }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects batch-create \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --requests='[
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-1",
      "dataObject":{"data":{"title":"The Shawshank Redemption","year":1994},"vectors":{"plot_embedding":{"dense":{"values":[0.47,0.09,0.87]}}}}
    },
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-2",
      "dataObject":{"data":{"title":"The Godfather","year":1972},"vectors":{"plot_embedding":{"dense":{"values":[0.12,0.55,0.31]}}}}
    }
  ]'
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects batch-create `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --requests='[
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-1",
      "dataObject":{"data":{"title":"The Shawshank Redemption","year":1994},"vectors":{"plot_embedding":{"dense":{"values":[0.47,0.09,0.87]}}}}
    },
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-2",
      "dataObject":{"data":{"title":"The Godfather","year":1972},"vectors":{"plot_embedding":{"dense":{"values":[0.12,0.55,0.31]}}}}
    }
  ]'
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 若此指令使用 `'` 來引述內容，請將這些單引號改為雙引號。若引述為巢狀，請使用 `\"` 跳脫內層引號。

```bash
gcloud vector-search collections data-objects batch-create ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --requests='[
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-1",
      "dataObject":{"data":{"title":"The Shawshank Redemption","year":1994},"vectors":{"plot_embedding":{"dense":{"values":[0.47,0.09,0.87]}}}}
    },
    {
      "parent":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
      "dataObjectId":"movie-2",
      "dataObject":{"data":{"title":"The Godfather","year":1972},"vectors":{"plot_embedding":{"dense":{"values":[0.12,0.55,0.31]}}}}
    }
  ]'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

parent = "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"

# Build per-DataObject create requests.
requests = [
    vectorsearch_v1.CreateDataObjectRequest(
        parent=parent,
        data_object_id="movie-1",
        data_object=vectorsearch_v1.DataObject(
            data={"title": "The Shawshank Redemption", "year": 1994},
            vectors={
                "plot_embedding": {"dense": {"values": [0.47, 0.09, 0.87]}},
            },
        ),
    ),
    vectorsearch_v1.CreateDataObjectRequest(
        parent=parent,
        data_object_id="movie-2",
        data_object=vectorsearch_v1.DataObject(
            data={"title": "The Godfather", "year": 1972},
            vectors={
                "plot_embedding": {"dense": {"values": [0.12, 0.55, 0.31]}},
            },
        ),
    ),
]

request = vectorsearch_v1.BatchCreateDataObjectsRequest(
    parent=parent,
    requests=requests,
)

# Make the request
response = data_object_service_client.batch_create_data_objects(request=request)

# Handle the response
for data_object in response.data_objects:
    print(data_object.name)
```

## 取得 Data Object

下列範例示範如何從 ID 為 `COLLECTION_ID` 的 Collection 中，取得 ID 為
`DATA_OBJECT_ID` 的 Data Object。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
  "createTime": "2026-01-31T20:05:06Z",
  "updateTime": "2026-01-31T20:05:06Z",
  "data": {
    "title": "The Shawshank Redemption",
    "director": "Frank Darabont",
    "year": 1994,
    "genre": "Drama"
  },
  "vectors": {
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
    "plot_embedding": {
      "dense": {
        "values": [
          0.47520825,
          0.090267465,
          0.8752308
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
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects describe DATA_OBJECT_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects describe DATA_OBJECT_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections data-objects describe DATA_OBJECT_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID
data:
  director: Frank Darabont
  genre: Drama
  title: The Shawshank Redemption
  year: 1994
vectors:
  genre_embedding:
    dense:
      values:
      - 0.3863801
      - 0.73934346
      - 0.16189057
      - 0.5271367
  plot_embedding:
    dense:
      values:
      - 0.47520825
      - 0.090267465
      - 0.8752308
  soundtrack_embedding:
    dense:
      values:
      - 0.5920452
      - 0.08301644
      - 0.12647335
      - 0.619643
      - 0.49258286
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
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

# Initialize request
request = vectorsearch_v1.GetDataObjectRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
)

# Make the request
response = data_object_service_client.get_data_object(request=request)

# Handle the response
print(response)
```

## 更新 Data Object

下列範例示範如何更新 ID 為 `COLLECTION_ID` 的 Collection 中，
ID 為 `DATA_OBJECT_ID` 的 Data Object 的 `title` 資料欄位
與 `plot_embedding` 向量值。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
PATCH https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID
```


請求 JSON 主體：

```
{
  "data": {
    "title": "The Shawshank Redemption (updated)"
  },
  "vectors": {
    "plot_embedding": {
      "dense": {
        "values": [
          1.0,
          1.0,
          1.0
        ]
      }
    }
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
  "data": {
    "title": "The Shawshank Redemption (updated)"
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
    }
  }
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects update DATA_OBJECT_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --data='{"title": "The Shawshank Redemption (updated)"}' \
  --update-vectors='{"plot_embedding": {"dense": {"values": [1.0, 1.0, 1.0]}}}'
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects update DATA_OBJECT_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --data='{"title": "The Shawshank Redemption (updated)"}' `
  --update-vectors='{"plot_embedding": {"dense": {"values": [1.0, 1.0, 1.0]}}}'
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 若此指令使用 `'` 來引述內容，請將這些單引號改為雙引號。若引述為巢狀，請使用 `\"` 跳脫內層引號。

```bash
gcloud vector-search collections data-objects update DATA_OBJECT_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --data='{"title": "The Shawshank Redemption (updated)"}' ^
  --update-vectors='{"plot_embedding": {"dense": {"values": [1.0, 1.0, 1.0]}}}'
```

您應該會收到類似下列的回應：

```
Updated dataObject [DATA_OBJECT_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

# Initialize request
data_object = vectorsearch_v1.DataObject(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
    data={"title": "The Shawshank Redemption (updated)"},
    vectors={
        "plot_embedding": {
            "dense": {"values": [1., 1., 1.]}
        },
    },
)
request = vectorsearch_v1.UpdateDataObjectRequest(
    data_object=data_object,
)

# Make the request
response = data_object_service_client.update_data_object(request=request)

# Handle the response
print(response)
```

## 批次更新 Data Objects

若要一次更新多個 Data Objects，請使用 `batchUpdate`。單一批次最多可更新 **1000 個
Data Objects**。每個逐筆請求
會指定 `dataObject`（必須包含其完整資源 `name` 以及
您想變更的欄位）與列出要覆寫哪些欄位的 `updateMask`。
未列在遮罩中的欄位會保持不變。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchUpdate
```


請求 JSON 主體：

```
{
  "requests": [
    {
      "dataObject": {
        "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1",
        "data": { "genre": "Thriller" }
      },
      "updateMask": "data.genre"
    },
    {
      "dataObject": {
        "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2",
        "vectors": {
          "plot_embedding": {
            "dense": { "values": [0.21, 0.34, 0.55] }
          }
        }
      },
      "updateMask": "vectors.plot_embedding"
    }
  ]
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchUpdate"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchUpdate" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects batch-update \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --requests='[
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1","data":{"genre":"Thriller"}},
      "updateMask":"data.genre"
    },
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2","vectors":{"plot_embedding":{"dense":{"values":[0.21,0.34,0.55]}}}},
      "updateMask":"vectors.plot_embedding"
    }
  ]'
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects batch-update `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --requests='[
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1","data":{"genre":"Thriller"}},
      "updateMask":"data.genre"
    },
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2","vectors":{"plot_embedding":{"dense":{"values":[0.21,0.34,0.55]}}}},
      "updateMask":"vectors.plot_embedding"
    }
  ]'
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 若此指令使用 `'` 來引述內容，請將這些單引號改為雙引號。若引述為巢狀，請使用 `\"` 跳脫內層引號。

```bash
gcloud vector-search collections data-objects batch-update ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --requests='[
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1","data":{"genre":"Thriller"}},
      "updateMask":"data.genre"
    },
    {
      "dataObject":{"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2","vectors":{"plot_embedding":{"dense":{"values":[0.21,0.34,0.55]}}}},
      "updateMask":"vectors.plot_embedding"
    }
  ]'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1
from google.protobuf import field_mask_pb2

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

parent = "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"

# Each entry specifies the DataObject to update (with its full resource
# name) and an update_mask listing the fields to overwrite. Fields not
# listed in the mask are left unchanged.
requests = [
    vectorsearch_v1.UpdateDataObjectRequest(
        data_object=vectorsearch_v1.DataObject(
            name=f"{parent}/dataObjects/movie-1",
            data={"genre": "Thriller"},
        ),
        update_mask=field_mask_pb2.FieldMask(paths=["data.genre"]),
    ),
    vectorsearch_v1.UpdateDataObjectRequest(
        data_object=vectorsearch_v1.DataObject(
            name=f"{parent}/dataObjects/movie-2",
            vectors={
                "plot_embedding": {"dense": {"values": [0.21, 0.34, 0.55]}},
            },
        ),
        update_mask=field_mask_pb2.FieldMask(paths=["vectors.plot_embedding"]),
    ),
]

request = vectorsearch_v1.BatchUpdateDataObjectsRequest(
    parent=parent,
    requests=requests,
)

# Make the request
data_object_service_client.batch_update_data_objects(request=request)
```

## 匯入 Data Objects

下列範例示範如何將 Data Objects 從 Cloud Storage
匯入 ID 為 `COLLECTION_ID` 的 Collection。大型資料集請使用匯入；
較小的大量擷取（最多 1000 筆記錄）可考慮
[批次建立 Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt#batch-create)。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:importDataObjects
```


請求 JSON 主體：

```
{
  "gcsImport": {
    "contentsUri": "gs://your-bucket/path/to/your-data.json",
    "errorUri": "gs://your-bucket/path/to/import-errors/",
    "outputUri": "gs://your-bucket/path/to/import-output/"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:importDataObjects"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:importDataObjects" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770039043815-649d75471f76e-08de3049-276a02be",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.ImportDataObjectsMetadata",
    "createTime": "2026-02-02T13:30:43.874527852Z"
  },
  "done": false
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections import-data-objects COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --gcs-import-contents-uri="gs://your-bucket/path/to/your-data.json" \
  --gcs-import-error-uri="gs://your-bucket/path/to/import-errors/" \
  --gcs-import-output-uri="gs://your-bucket/path/to/import-output/" \
  --async
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections import-data-objects COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --gcs-import-contents-uri="gs://your-bucket/path/to/your-data.json" `
  --gcs-import-error-uri="gs://your-bucket/path/to/import-errors/" `
  --gcs-import-output-uri="gs://your-bucket/path/to/import-output/" `
  --async
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections import-data-objects COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --gcs-import-contents-uri="gs://your-bucket/path/to/your-data.json" ^
  --gcs-import-error-uri="gs://your-bucket/path/to/import-errors/" ^
  --gcs-import-output-uri="gs://your-bucket/path/to/import-output/" ^
  --async
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.ImportDataObjectsRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    gcs_import={
      "contents_uri": "gs://your-bucket/path/to/your-data/",
      "error_uri": "gs://your-bucket/path/to/import-errors/",
    },
)

# Make the request
operation = vector_search_service_client.import_data_objects(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

資料夾 `gs://your-bucket/path/to/your-data/` 可以包含一或多個檔案，
每個檔案包含多個 Data Objects。
分散在多個檔案中的大型資料集請使用這種結構。
Agent Retrieval 支援下列檔案格式：

- JSONL：每一行都是一個 JSON 物件，具有 `id`、`data` 與 `vectors` 三個頂層屬性。當您希望輸入內容易於閱讀、方便人工檢視與編輯時，新的 Agent Retrieval 資料集請使用這種格式。
- AVRO：當您需要精簡且經過架構驗證的二進位格式時，新的 Agent Retrieval 資料集請使用這種格式——通常用於由 Dataflow、Beam 或 Spark 等資料管線工具產生的大型資料集。
- Vector Search JSON：僅在遷移現有的 Vector Search (Vector Search 1.0) JSON 資料集並希望原樣重複使用時，才使用這種格式。
- Vector Search AVRO：僅在遷移現有的 Vector Search (Vector Search 1.0) AVRO 資料集並希望原樣重複使用時，才使用這種格式。

### JSONL

下列範例顯示具有必填屬性的 JSONL 格式。輸入檔案中的
每一行都是一個 Data Object，具有頂層 `id`、`data`
與 `vectors` 屬性。

```json
{
  "id": "movie-789",
  "data": {
    "title":"The Shawshank Redemption",
    "plot": "...",
    "year":1994,
    "avg_rating": 8.5,
    "movie_runtime_info": {
        "hours": 2,
        "minutes": 5
    },
  },
  "vectors": {
    "title_embedding": [-0.23, 0.88, 0.11, ...],
    "sparse_embedding": {
      "values": [0.01, -0.93, 0.27, ...],
      "indices": [23, 83, 131, ...]
    }
  }
}
```

### AVRO

對於 AVRO 檔案，每筆記錄都必須符合所示的 `DataObject` Avro 架構。
其欄位與 JSONL 格式相對應：

- `id`（必填 `string`）。
- `vectors`（`map`，預設 `{}`）。每個條目以向量名稱為鍵，其值可以是 `float` 的 `array`（dense 向量），或是具有 `values`（`float` 陣列）與 `indices`（`long` 陣列）的 `SparseVector` 記錄。
- `data`（可為 null 的 `map`，預設 `null`）。鍵為資料欄位名稱。每個值都是一個 `DataValue` 記錄，其 `value` 欄位是受支援原始型別（`boolean`、`int`、`long`、`float`、`double`、`string`）的聯集，再加上用於巢狀結構的 `DataValue` `array`，以及 `string` 對應 `DataValue` 的 `map`。
- `etag`（可為 null 的 `string`，預設 `null`）。

```json
{
  "namespace": "com.google.cloud.ai.vectorsearch",
  "type": "record",
  "name": "DataObject",
  "fields": [
    {
      "name": "id",
      "type": "string"
    },
    {
      "name": "vectors",
      "type": {
        "type": "map",
        "values": [
          {
            "type": "array",
            "items": "float"
          },
          {
            "type": "record",
            "name": "SparseVector",
            "fields": [
              {
                "name": "values",
                "type": { "type": "array", "items": "float" }
              },
              {
                "name": "indices",
                "type": { "type": "array", "items": "long" }
              }
            ]
          }
        ]
      },
      "default": {}
    },
    {
      "name": "data",
      "type": [
        "null",
        {
          "type": "map",
          "values": {
            "type": "record",
            "name": "DataValue",
            "fields": [
              {
                "name": "value",
                "type": [
                  "boolean",
                  "int",
                  "long",
                  "float",
                  "double",
                  "string",
                  {
                    "type": "array",
                    "items": "DataValue"
                  },
                  {
                    "type": "map",
                    "values": "DataValue"
                  }
                ]
              }
            ]
          }
        }
      ],
      "default": null
    },
    {
      "name": "etag",
      "type": [
        "null",
        "string"
      ],
      "default": null
    }
  ]
}
```

下列片段顯示單一 AVRO 記錄的概念內容，
與前面的 JSONL 範例相符。請注意，在此架構下，`data` 中的每個
條目都被包裝在 `DataValue` 記錄中（具有單一 `value`
欄位），這是 AVRO 表示 `data` 中異質型別
的方式：

```json
{
  "id": "movie-789",
  "vectors": {
    "title_embedding": [-0.23, 0.88, 0.11],
    "sparse_embedding": {
      "values": [0.01, -0.93, 0.27],
      "indices": [23, 83, 131]
    }
  },
  "data": {
    "title": { "value": "The Shawshank Redemption" },
    "plot": { "value": "..." },
    "year": { "value": 1994 },
    "avg_rating": { "value": 8.5 },
    "movie_runtime_info": {
      "value": {
        "hours":   { "value": 2 },
        "minutes": { "value": 5 }
      }
    }
  }
}
```

> [!NOTE]
> **注意：** `plot_embedding` 會自動填入，不應在 JSONL 或 AVRO 檔案中指定。

## 匯出 Data Objects

下列範例示範如何將 Collection 中的每個 Data Object
以 JSONL 格式匯出至 Cloud Storage。目的地 bucket 必須
與 Collection 位於相同區域。匯出是長時間執行作業。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:exportDataObjects
```


請求 JSON 主體：

```
{
  "gcsDestination": {
    "exportUri": "gs://your-bucket/path/to/export-dir/",
    "format": "JSONL"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:exportDataObjects"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID:exportDataObjects" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770039043815-649d75471f76e-08de3049-276a02be",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.ExportDataObjectsMetadata",
    "createTime": "2026-02-02T13:30:43.874527852Z"
  },
  "done": false
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections export-data-objects COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --gcs-destination-export-uri="gs://your-bucket/path/to/export-dir/" \
  --gcs-destination-format="jsonl" \
  --async
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections export-data-objects COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --gcs-destination-export-uri="gs://your-bucket/path/to/export-dir/" `
  --gcs-destination-format="jsonl" `
  --async
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections export-data-objects COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --gcs-destination-export-uri="gs://your-bucket/path/to/export-dir/" ^
  --gcs-destination-format="jsonl" ^
  --async
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.ExportDataObjectsRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    gcs_destination={
        "export_uri": "gs://your-bucket/path/to/export-dir/",
        "format": vectorsearch_v1.ExportDataObjectsRequest.GcsExportDestination.Format.JSONL,
    },
)

# Make the request
operation = vector_search_service_client.export_data_objects(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

## 刪除 Data Object

下列範例顯示如何從 ID 為
`COLLECTION_ID` 的 Collection 中刪除單一 Data Object
`DATA_OBJECT_ID`。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
DELETE https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770039043815-649d75471f76e-08de3049-276a02be",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.ExportDataObjectsMetadata",
    "createTime": "2026-02-02T13:30:43.874527852Z"
  },
  "done": false
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">DATA_OBJECT_ID</var>: Data Object 的 ID。
- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects delete DATA_OBJECT_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects delete DATA_OBJECT_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections data-objects delete DATA_OBJECT_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Deleted dataObject [DATA_OBJECT_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

# Initialize request
request = vectorsearch_v1.DeleteDataObjectRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/DATA_OBJECT_ID",
)

# Make the request
data_object_service_client.delete_data_object(request=request)
```

## 批次刪除 Data Objects

若要一次刪除多個 Data Objects，請使用 `batchDelete` 並傳入
完整 Data Object 資源名稱的清單。單一批次最多可刪除 **1000 個 Data Objects**。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchDelete
```


請求 JSON 主體：

```
{
  "requests": [
    { "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1" },
    { "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2" }
  ]
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchDelete"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:batchDelete" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects batch-delete \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --requests='[
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1"},
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2"}
  ]'
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects batch-delete `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --requests='[
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1"},
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2"}
  ]'
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 若此指令使用 `'` 來引述內容，請將這些單引號改為雙引號。若引述為巢狀，請使用 `\"` 跳脫內層引號。

```bash
gcloud vector-search collections data-objects batch-delete ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --requests='[
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-1"},
    {"name":"projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects/movie-2"}
  ]'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
data_object_service_client = vectorsearch_v1.DataObjectServiceClient()

parent = "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"

requests = [
    vectorsearch_v1.DeleteDataObjectRequest(
        name=f"{parent}/dataObjects/movie-1",
    ),
    vectorsearch_v1.DeleteDataObjectRequest(
        name=f"{parent}/dataObjects/movie-2",
    ),
]

request = vectorsearch_v1.BatchDeleteDataObjectsRequest(
    parent=parent,
    requests=requests,
)

# Make the request
data_object_service_client.batch_delete_data_objects(request=request)
```

## 計算 Data Objects 數量

若要計算 Collection 包含多少個 Data Objects，請使用
`aggregate` 操作搭配 `COUNT` 聚合方法。同一個呼叫
也接受選用的 JSON 篩選運算式，讓您只計算
符合述詞的 Data Objects（例如 `genre == "sci-fi"`）。

若要計算 Collection 中的**每個** Data Object，請省略篩選條件。

### REST


使用任何請求資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate
```


請求 JSON 主體：

```
{
  "aggregate": "COUNT",
  "filter": { "genre": { "$eq": "sci-fi" } }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/dataObjects:aggregate"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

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
    { "count": "42" }
  ]
}
```

<br />

### gcloud


使用下列任何指令資料之前，
請進行下列替換：

- <var translate="no">COLLECTION_ID</var>: Collection 的 ID。
- <var translate="no">LOCATION</var>: 您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列

指令：

#### Linux, macOS, or Cloud Shell

```bash
gcloud vector-search collections data-objects aggregate \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID \
  --aggregation-method=count \
  --json-filter='{"genre": {"$eq": "sci-fi"}}'
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections data-objects aggregate `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID `
  --aggregation-method=count `
  --json-filter='{"genre": {"$eq": "sci-fi"}}'
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 若此指令使用 `'` 來引述內容，請將這些單引號改為雙引號。若引述為巢狀，請使用 `\"` 跳脫內層引號。

```bash
gcloud vector-search collections data-objects aggregate ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID ^
  --aggregation-method=count ^
  --json-filter='{"genre": {"$eq": "sci-fi"}}'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1
from google.protobuf import struct_pb2
from google.protobuf import json_format

# Create the client
search_client = vectorsearch_v1.DataObjectSearchServiceClient()

parent = "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID"

# Optional: build a JSON filter. Omit `filter=` to count everything.
filter_struct = json_format.ParseDict(
    {"genre": {"$eq": "sci-fi"}}, struct_pb2.Struct()
)

request = vectorsearch_v1.AggregateDataObjectsRequest(
    parent=parent,
    aggregate=vectorsearch_v1.AggregationMethod.COUNT,
    filter=filter_struct,
)

# Make the request
response = search_client.aggregate_data_objects(request=request)

# The count value is returned in aggregate_results[0].
for result in response.aggregate_results:
    print(result)
```

## 後續步驟

- 瞭解如何[使用 ETags 進行 Data Object 並行控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/using-etags-for-concurrency-control.md.txt)。
- 瞭解 [Collection Indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)。
- 查看如何[查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)與[搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt) Data Objects。