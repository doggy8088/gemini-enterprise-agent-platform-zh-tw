---
title: "索引"
original_title: "Indexes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes"
lastmod: "2026-11-20T00:25:24+00:00"
---

若要讓應用程式做好迎接生產規模與效能的準備，您需要建立 Collection Indexes。沒有 Index 時，ANN 搜尋會很慢，因為它執行的是暴力掃描。建立 Index 後，針對已建立索引的向量欄位進行搜尋會非常快速。

## Index 設定

建立 Index 時，您會設定要建立索引的向量欄位，並可視需要設定距離指標、專用基礎架構與 dense ScaNN 設定。

下表列出建立 Index 時可設定的頂層欄位。

| 欄位 | 必要 | 不可變 | 說明 |
|---|---|---|---|
| Index Field | 是 | 是 | 要建立索引的 Collection 向量結構定義欄位。必須參照 Collection 中定義的 dense 向量或 sparse 向量欄位。 |
| Display name | 否 | 否 | Index 的顯示名稱。 |
| Description | 否 | 否 | Index 的說明。 |
| Labels | 否 | 否 | 用於標記資源的鍵值對。 |
| Filter fields | 否 | 是 | 推送至 Index 的資料欄位，以便在近似最近鄰（Approximate Nearest Neighbor，ANN）搜尋期間快速進行行內篩選。 |
| Store fields | 否 | 是 | 推送至 Index 的資料欄位，以便隨搜尋結果一併行內擷取資料。 |
| Distance metric | 否 | 是 | 用於建立索引的距離指標。預設為 `DOT_PRODUCT`。 |
| Dense ScaNN | 否 | 是 | 使用效能最佳化基礎架構時，dense 向量欄位的特徵正規化設定。 |

> [!NOTE]
> **Note:** 服務會指派唯讀欄位 `name`、`create_time` 與 `update_time`。

### 專用基礎架構

選用的專用基礎架構欄位可控制 Index 的最佳化模式與擴展行為。

下表列出可用的欄位。

| 欄位 | 必要 | 說明 |
|---|---|---|
| Autoscaling spec | 否 | 索引副本的自動擴展上下限。 |
| Mode | 否 | 基礎架構效能模式。可以是效能最佳化（預設）或儲存空間最佳化 |

### 自動擴展

選用的自動擴展欄位定義執行自動擴展時的副本數量下限與上限。

下表列出可用的欄位。

| 欄位 | 必要 | 說明 |
|---|---|---|
| Minimum replica count | 否 | 副本數量下限。若未指定或設為 0，預設為 2。必須大於或等於 1，且小於或等於 1000。 |
| Maximum replica count | 否 | 副本數量上限。必須大於或等於副本數量下限，且小於或等於 1000。若未指定或設為 0，則設為兩者中較大者：副本數量下限或 2（v1beta 為 5）。 |

### 基礎架構最佳化模式

選用的基礎架構最佳化模式欄位指定服務硬體是針對效能還是儲存空間進行最佳化。

下表列出可用的模式。

| 模式 | 值 | 說明 |
|---|---|---|
| Performance optimization (default) | `PERFORMANCE_OPTIMIZED` | 服務硬體針對效能進行最佳化。 |
| Storage optimization | `STORAGE_OPTIMIZED` | 服務硬體針對儲存空間進行最佳化。建議用於儲存成本比最低延遲更重要的大型 Index。僅支援 dense 向量。 |

### 距離指標

選用的距離指標欄位決定如何衡量向量相似度。

下表列出可用的距離指標。

| 指標 | 支援的最佳化模式 | 值 | 說明 |
|---|---|---|---|
| Dot product (default) | 效能、儲存空間 | `DOT_PRODUCT` | 內積距離。若未指定距離指標欄位，此為預設值。 |
| Cosine similarity | 效能 | `COSINE_DISTANCE` | 餘弦距離。使用此指標時不需要設定特徵正規化類型；底層最佳化使用單位 L2 正規化。 |

#### 選擇距離指標

為您的 Index 選擇正確的距離指標，對於獲得準確且相關的相似度搜尋結果至關重要。最佳選擇主要取決於您的向量嵌入特性與資料性質。

最關鍵的規則是使用您的嵌入模型訓練時所用的距離指標。嵌入模型經過最佳化，產生的向量表示能以特定的距離計算方式最佳捕捉相似度。使用不同的指標可能導致搜尋結果不理想或不正確。

- **查看您的嵌入模型文件：** 這是判斷預期距離指標最可靠的方法。

- **考量您的使用情境：** 若要尋找語意相似的文字或圖片，Cosine Similarity 通常是最佳選擇。若向量大小所代表的「強度」或「力度」很重要，則可考量 L2 Distance。

- **分析您的向量：** 判斷您的向量是否已正規化。若已正規化，您可以使用 Cosine Similarity 或 Dot Product，預期會得到相似的排名。

仔細考量這些因素後，您就能為 Index 選出最合適的距離指標，得到更準確且更有意義的相似度搜尋結果。

### Dense ScaNN 與特徵正規化

對於 dense 向量欄位，選用的 dense ScaNN 設定欄位可讓您控制特徵在建立索引前如何正規化。dense 向量欄位包含選用的特徵正規化類型欄位。僅在您需要特定正規化方式且基礎架構模式為效能最佳化時才設定此項。未指定時，服務會套用合適的預設值。

下表提供可用的特徵正規化值。

| 特徵正規化 | 值 | 說明 |
|---|---|---|
| None | `NONE` | 不應正規化任何特徵。 |
| Unit L2 | `UNIT_L2_NORM` | 將向量正規化為單位 L2 範數。 |

> [!NOTE]
> **Note:** 若基礎架構模式為儲存空間最佳化，請勿指定特徵正規化。

## 建立 ANN Index

Data Object 的字串、數值與布林欄位會下推至 Index，以支援行內篩選。

為了最佳化運算成本，您可以精確指定哪些欄位應可篩選（`filter_fields`），哪些欄位僅應作為酬載儲存（`store_fields`）。

> [!NOTE]
> **Note:** Index 一律參照您在 Collection 向量結構定義中宣告的單一向量欄位。請先建立 Collection 及其向量結構定義，再針對其向量欄位建立 Index。

下列範例示範如何 在 ID 為 `COLLECTION_ID` 的 Collection 中建立 Index `INDEX_ID`。

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
POST https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID
```


請求 JSON 主體：

```
{
    "index_field": "plot_embedding",
    "filter_fields": [
      "year",
      "genre"
    ],
    "store_fields": [
      "title"
    ]
}
```


若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes?indexId=INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770302393524-64a14a54fa197-0dea326c-5a90efda",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-02-05T14:39:53.558308609Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

<br />

### gcloud


在使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **Note:** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 的驗證與專案；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud vector-search collections indexes create INDEX_ID \
  --collection=COLLECTION_ID \
  --index-field=plot_embedding \
  --filter-fields=year,genre \
  --store-fields=title \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

> [!NOTE]
> **Note:** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 的驗證與專案；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud vector-search collections indexes create INDEX_ID `
  --collection=COLLECTION_ID `
  --index-field=plot_embedding `
  --filter-fields=year,genre `
  --store-fields=title `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

> [!NOTE]
> **Note:** 請確認您已透過執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 初始化 Google Cloud CLI 的驗證與專案；或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)。

```bash
gcloud vector-search collections indexes create INDEX_ID ^
  --collection=COLLECTION_ID ^
  --index-field=plot_embedding ^
  --filter-fields=year,genre ^
  --store-fields=title ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Created index [INDEX_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create a client
client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request argument(s)
index = vectorsearch_v1.Index(
    index_field="plot_embedding",
    filter_fields=["year", "genre"],
    store_fields=["title"],
)
request = vectorsearch_v1.CreateIndexRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    index_id="INDEX_ID",
    index=index,
)

# Make the request
operation = client.create_index(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

在本範例中，請求指定 `year` 與 `genre` 為可篩選（作為篩選欄位傳遞至 Index），酬載欄位 `title` 則不可篩選。

## 取得 Index

以下示範如何取得儲存在 ID 為 `COLLECTION_ID` 的 Collection 中的現有 Index `INDEX_ID`。

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
```


若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
  "createTime": "2026-02-05T14:39:53.550302019Z",
  "updateTime": "2026-02-05T14:39:53.550302019Z",
  "distanceMetric": "DOT_PRODUCT",
  "indexField": "plot_embedding",
  "filterFields": [
    "year",
    "genre"
  ],
  "storeFields": [
    "title"
  ]
}
```

<br />

### gcloud


在使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes describe INDEX_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes describe INDEX_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes describe INDEX_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
createTime: '2026-02-05T1T14:39:53.550302019Z'
distanceMetric: DOT_PRODUCT
filterFields:
- year
- genre
indexField: plot_embedding
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
storeFields:
- title
updateTime: '2026-02-05T14:39:53.550302019Z'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.GetIndexRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
)

# Make the request
response = vector_search_service_client.get_index(request=request)

# Handle the response
print(response)
```

## 列出 Index

下列範例示範如何列出 ID 為 `COLLECTION_ID` 的 Collection 中的所有 Index。

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
GET https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes
```


若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes"
```

#### PowerShell (Windows)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "indexes": [
    {
      "name": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
      "createTime": "2026-02-05T14:39:53.550302019Z",
      "updateTime": "2026-02-05T14:39:53.550302019Z",
      "distanceMetric": "DOT_PRODUCT",
      "indexField": "plot_embedding",
      "filterFields": [
        "year",
        "genre"
      ],
      "storeFields": [
        "title"
      ]
    }
  ]
}
```

<br />

### gcloud


在使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes list \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes list `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes list ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
---
createTime: '2026-02-05T14:39:53.550302019Z'
distanceMetric: DOT_PRODUCT
filterFields:
- year
- genre
indexField: plot_embedding
name: projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
storeFields:
- title
updateTime: '2026-02-05T14:39:53.550302019Z'
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.ListIndexesRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
)

# Make the request
page_result = vector_search_service_client.list_indexes(request=request)

# Handle the response
for response in page_result:
    print(response)
```

## 刪除 Index

下列範例示範如何從 ID 為 `COLLECTION_ID` 的 Collection 中刪除現有 Index `INDEX_ID`。

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


HTTP 方法與 URL：

```
DELETE https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID
```


若要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **Note:** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳號登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前有效的帳號。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/operation-1770303323075-64a14dcb7734e-eb6a75d5-6798cef3",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-02-05T14:55:23.086771813Z",
    "target": "projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
    "verb": "delete",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

<br />

### gcloud


在使用下列任何指令資料之前，請先進行下列替換：

- <var translate="no">INDEX_ID</var>：索引的 ID。
- <var translate="no">COLLECTION_ID</var>：集合的 ID。
- <var translate="no">LOCATION</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。


執行下列指令：

#### Linux、macOS 或 Cloud Shell

```bash
gcloud vector-search collections indexes delete INDEX_ID \
  --collection=COLLECTION_ID \
  --location=LOCATION \
  --project=PROJECT_ID
```

#### Windows (PowerShell)

```bash
gcloud vector-search collections indexes delete INDEX_ID `
  --collection=COLLECTION_ID `
  --location=LOCATION `
  --project=PROJECT_ID
```

#### Windows (cmd.exe)

```bash
gcloud vector-search collections indexes delete INDEX_ID ^
  --collection=COLLECTION_ID ^
  --location=LOCATION ^
  --project=PROJECT_ID
```

您應該會收到類似下列的回應：

```
Deleted index [INDEX_ID].
```

<br />

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
vector_search_service_client = vectorsearch_v1.VectorSearchServiceClient()

# Initialize request
request = vectorsearch_v1.DeleteIndexRequest(
    name="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID/indexes/INDEX_ID",
)

# Make the request
operation = vector_search_service_client.delete_index(request=request)

# Wait for the result (note this may take up to several minutes)
operation.result()
```

## 後續步驟

- 瞭解如何[查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt) Data Object。
- 瞭解如何使用語意搜尋或混合搜尋[搜尋 Data Object](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search.md.txt)。
