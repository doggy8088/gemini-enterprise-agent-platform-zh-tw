---
title: "使用 RAG 代管的 Vertex AI Vector Search"
original_title: "Use RAG-managed Vertex AI Vector Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-managed-vertex-ai-vector-search"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地（data residency）與 AXT 安全控制。
Gemini Enterprise Agent Platform 上由 Vector Search 2.0 支援的 RAG Engine 語料庫僅在 `us-central1` 提供。

本頁說明 Gemini Enterprise Agent Platform 上的 RAG Engine 如何使用 [Gemini Enterprise Agent Platform Vector Search 2.0](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/overview)。Vector Search 2.0 是 Google Cloud 的產品，是一套完整的儲存與檢索系統，用來儲存與管理文件的向量表示。接著，Gemini Enterprise Agent Platform Vector Search 2.0 會根據文件與指定查詢之間的語意相似度，檢索出相關文件。

RAG 會為您管理 Vector Search 2.0 集合，您可以完整存取專案中的 Vector Search 2.0 集合。

## 選擇 RAG 後端

使用 Gemini Enterprise Agent Platform 上的 RAG Engine 時，您可以為 RAG 語料庫選擇不同的後端儲存選項。下表彙整了主要差異：

| 後端選項 | 底層技術 | RAG Engine 的管理方式 | 專案中的資料可見性 | CMEK 支援 |
|---|---|---|---|---|
| `RagManagedVertexVectorSearch` | Gemini Enterprise Agent Platform Vector Search 2.0 | 由 Google 完全代管。 | 在您的 Google Cloud 專案中可見 | 否 |
| `VertexVectorSearch` | Gemini Enterprise Agent Platform Vector Search 1.0 | 使用者需自行設定、管理與清除 Vector Search 1.0 執行個體。 | 在您的 Google Cloud 專案中可見 | 否 |
| `RagManagedDb` | Spanner | 由 Google 完全代管。 | 無法在專案中直接看到 | 是 |

選擇 `RagManagedVertexVectorSearch` 可獲得最新功能、自動化管理，以及對 Vector Search 2.0 資料的透明可見性。如果 CMEK 支援是必要需求，可考慮 `RagManagedDb`，但要留意後端資料庫無法直接檢視。

## 啟用 Vector Search API

若要使用 RAG 代管的 Gemini Enterprise Agent Platform Vector Search，必須先啟用 [Vector Search API](https://console.developers.google.com/apis/api/vectorsearch.googleapis.com/)。

### 使用 `RagManagedVertexVectorSearch` 建立 RAG 語料庫

以下程式碼範例示範如何使用 `RagManagedVertexVectorSearch` 建立 RAG 語料庫。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

vector_db = rag.RagManagedVertexVectorSearch()
rag_corpus = rag.create_corpus(
    display_name=DISPLAY_NAME, backend_config=rag.RagVectorDbConfig(vector_db=vector_db))
```

### REST

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的地區。
- **<var translate="no">CORPUS_DISPLAY_NAME</var>**：RAG 語料庫的顯示名稱。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
CORPUS_DISPLAY_NAME=CORPUS_DISPLAY_NAME

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora \
-d '{
      "display_name" : '\""${CORPUS_DISPLAY_NAME}"\"',
      "vector_db_config": {
        "rag_managed_vertex_vector_search": {}
      }
    }'
```

### 將資料匯入 `RagManagedVertexVectorSearch`

您可以使用 `ImportRagFiles` API 或 `UploadRagFile` API，將資料匯入 `RagManagedVertexVectorSearch`。

如要將本機檔案上傳到 RAG 語料庫，請參閱[上傳 RAG 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/media/upload)。如要將資料匯入 RAG 語料庫，請參閱下列程式碼範例，其中示範如何從 Cloud Storage 匯入。如要瞭解支援的資料來源，請參閱 [RAG 支援的資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-data-ingestion#supported-data-sources)。

### Python

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
LOCATION = YOUR_RAG_ENGINE_LOCATION
CORPUS_ID = YOUR_CORPUS_ID
PATHS = ["gs://my_bucket/my_files_dir"]

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

corpus_name = f"projects/{PROJECT_ID}/locations/{LOCATION}/ragCorpora/{CORPUS_ID}"
# This is a non blocking call.
response = await rag.import_files_async(
    corpus_name=corpus_name,
    paths=PATHS,
)

# Wait for the import to complete.
await response.result()
```

### REST

```bash
GCS_URI=GCS_URI

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${CORPUS_ID}/ragFiles:import \
-d '{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": '\""${GCS_URI}"\"',
      },
  }
}'
```

## 為語料庫建立索引

RAG Engine 會為每個語料庫建立一個 Vector Search 2.0 集合，但不會在該集合上建立[索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)。在您建立索引之前，每次檢索都是暴力 KNN 掃描。

暴力掃描比索引搜尋慢，而且 [KNN 只能在最多 100,000 個資料物件的集合上執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query)。RAG Engine 每個資料物件儲存一個區塊（chunk），因此語料庫一旦超過這個上限，在索引建立之前檢索都會失敗。

不要為每個語料庫都建立索引。索引運行在專屬的服務基礎架構上，只要存在就會計費，無論是否被查詢。如要判斷哪些語料庫需要索引，請參閱[判斷要為哪些語料庫建立索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-rag-managed-vertex-ai-vector-search.md.txt#when-to-index)。

索引建立後，檢索會自動使用它。語料庫本身不會改變，資料也不需要重新匯入。

如果要為多個語料庫建立索引，請用指令碼跑迴圈處理：沒有批次建立的途徑。並行的索引作業受配額限制，因此請依序建立，或以小批次建立。詳情請參閱[配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/quotas.md.txt)。

### 事前準備

建立索引需要集合上的 `vectorsearch.indexes.create` 權限，計算資料物件數量則需要 `vectorsearch.dataObjects.query`。Vector Search Admin（`roles/vectorsearch.admin`）角色包含這兩項權限；Vector Search Index Writer（`roles/vectorsearch.indexWriter`）則授予第一項權限。專案上也必須啟用 [Vector Search API](https://console.developers.google.com/apis/api/vectorsearch.googleapis.com/)。

### 找出語料庫 ID

在您的專案中，每個語料庫恰好對應一個集合，名稱為 `vertex-rag-RAG_CORPUS_ID`。列出語料庫即可取得其 ID。

將 **<var translate="no">PROJECT_ID</var>** 替換為您的專案 ID：

```bash
PROJECT_ID=PROJECT_ID
LOCATION=us-central1

curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora?pageSize=100"
```

每個語料庫 `name` 末尾的數字部分就是 <var translate="no">RAG_CORPUS_ID</var>。每個語料庫也會在 `vectorDbConfig.ragManagedVertexVectorSearch.collectionName` 中回報完整的集合資源名稱。

回應最多列出 100 個語料庫；如果省略 `pageSize`，最多列出 25 個。如果回應包含 `nextPageToken`，將該值作為 `pageToken` 傳入即可取得下一頁。

如果您已經知道要建立索引的 <var translate="no">RAG_CORPUS_ID</var>，可以直接取得該語料庫。回應中同樣帶有 `collectionName`：

```bash
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/RAG_CORPUS_ID"
```

### 判斷要為哪些語料庫建立索引

針對每個語料庫，計算其集合中的資料物件數量。傳入空的 `filter` 即可計算整個集合：

```bash
COLLECTION_ID=vertex-rag-RAG_CORPUS_ID

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://vectorsearch.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/collections/${COLLECTION_ID}/dataObjects:aggregate" \
-d '{"aggregate": "COUNT", "filter": {}}'
```

計數結果會在 `aggregateResults` 中回傳：

```json
{
  "aggregateResults": [
    {
      "count": 95217
    }
  ]
}
```

符合下列任一情況時，請為該語料庫建立索引：

- **數量接近或超過 100,000。** 上限計算的是資料物件而非檔案，因此只存放少量大型檔案的語料庫也可能遠遠超過上限。
- **在您的查詢速率下檢索太慢。** 索引搜尋比暴力掃描快，而且集合越大，差距越明顯。

否則就讓語料庫保持未建立索引的狀態，避免服務費用。日後語料庫成長時，隨時可以再加入索引。

> [!NOTE]
> **注意：** `dataObjects:aggregate` 僅支援 `COUNT`，且此呼叫會以掃描集合的方式計費。

### 檢視集合結構定義

RAG Engine 以以下結構定義建立每個集合。指定索引欄位與篩選欄位時，請使用這些名稱。

| 欄位 | 類型 | 說明 |
|---|---|---|
| `text_embedding` | 稠密向量 | 區塊的嵌入。這是您要建立索引的欄位。維度數量與語料庫的嵌入模型相符。 |
| `corpus_id` | 字串 | RAG 語料庫的 ID。 |
| `file_id` | 字串 | 區塊來源 RAG 檔案的 ID。 |
| `chunk_id` | 字串 | 區塊的 ID。 |
| `chunk_data` | 字串 | 區塊文字。 |
| `chunk_data_type` | 字串 | 區塊資料的類型。 |
| `file_original_uri` | 字串 | 來源檔案的原始 URI。 |
| `rag_metadata` | 字串 | 使用者為區塊提供的中繼資料。 |

> [!NOTE]
> **注意：** 集合沒有稀疏向量欄位，因此 RAG Engine 語料庫無法使用混合搜尋。

### 選擇索引設定

> [!IMPORTANT]
> **重要：** `index_field`、`distance_metric`、`filter_fields`、`store_fields` 與基礎架構模式等設定都是永久性的。

`UpdateIndex` 只能變更顯示名稱、說明、標籤與複本數量，因此若要變更本節的任何設定，必須刪除索引並重新建立。

**索引欄位：** 設定為 `text_embedding`，這是集合結構定義中唯一的向量欄位。

**距離度量：** 設定為 cosine。RAG Engine 在檢索請求中一律傳送 `COSINE_DISTANCE`，而 Vector Search 2.0 會拒絕度量與索引不符的檢索請求。省略此設定時，度量預設為 `DOT_PRODUCT`，因此未設定度量的索引會導致該語料庫的檢索失敗。RAG Engine 會將此失敗回報為 `FAILED_PRECONDITION`，訊息為 `Failed to process Rag Managed Vertex Vector Search response.`，但不會指出度量是問題根源。不同介面的寫法不同：REST 內文使用 `COSINE_DISTANCE`，gcloud CLI 旗標則使用 `cosine-distance`。

**基礎架構：** 讓索引維持預設的效能最佳化基礎架構，因為儲存最佳化基礎架構不支援 cosine 距離。索引運行在專屬的服務基礎架構上，只要存在就會計費。在 `v1` 中，`min_replica_count` 與 `max_replica_count` 都預設為 `2`，因此索引預設由兩個複本提供服務，且不會自動調整規模。詳情請參閱[集合索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes)。

**篩選欄位：** 將 `filter_fields` 僅設定為 `file_id`。這是 RAG Engine 在檢索時唯一會篩選的欄位，而且只有在檢索請求限定搜尋特定檔案時才會用到。特別是 `corpus_id` 在同一個集合的每個資料物件中都是相同的值，依此篩選沒有任何好處。

中繼資料篩選也不需要額外的篩選欄位。當檢索請求設定了 `ragRetrievalConfig.filter.metadataFilter` 時，RAG Engine 會先對照您的檔案中繼資料解析該篩選條件，將結果轉換為相符的 RAG 檔案 ID 集合，再以同樣的 `file_id` 篩選傳送給 Vector Search。把 `rag_metadata` 加入 `filter_fields` 只會增加索引大小，不會改變檢索行為。

**儲存欄位：** 讓 `store_fields` 保持未設定。RAG Engine 每次檢索都會請求所有資料欄位，永遠不符合內嵌服務的條件，因此區塊資料無論如何都會從後端資料庫讀取。列在 `store_fields` 中的欄位會被推入索引並計入其大小，設定它們只會增加成本，不會改變檢索行為。

### 建立索引

### Python

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">RAG_CORPUS_ID</var>**：要建立索引的 RAG 語料庫 ID。

```python
from google.cloud import vectorsearch_v1

client = vectorsearch_v1.VectorSearchServiceClient()

index = vectorsearch_v1.Index(
    index_field="text_embedding",
    distance_metric=vectorsearch_v1.DistanceMetric.COSINE_DISTANCE,
    filter_fields=["file_id"],
)
request = vectorsearch_v1.CreateIndexRequest(
    parent="projects/PROJECT_ID/locations/us-central1/collections/vertex-rag-RAG_CORPUS_ID",
    index_id="vertex-rag-RAG_CORPUS_ID-index",
    index=index,
)

operation = client.create_index(request=request)

# Wait for the result (note this may take up to several minutes).
operation.result()
```

### REST

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">RAG_CORPUS_ID</var>**：要建立索引的 RAG 語料庫 ID。

```bash
PROJECT_ID=PROJECT_ID
RAG_CORPUS_ID=RAG_CORPUS_ID
LOCATION=us-central1
COLLECTION_ID=vertex-rag-${RAG_CORPUS_ID}
INDEX_ID=${COLLECTION_ID}-index

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://vectorsearch.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/collections/${COLLECTION_ID}/indexes?indexId=${INDEX_ID}" \
-d '{
      "index_field": "text_embedding",
      "distance_metric": "COSINE_DISTANCE",
      "filter_fields": ["file_id"]
    }'
```

### gcloud

請替換以下變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">RAG_CORPUS_ID</var>**：要建立索引的 RAG 語料庫 ID。

```bash
gcloud vector-search collections indexes create vertex-rag-RAG_CORPUS_ID-index \
  --collection=vertex-rag-RAG_CORPUS_ID \
  --index-field=text_embedding \
  --distance-metric=cosine-distance \
  --filter-fields=file_id \
  --location=us-central1 \
  --project=PROJECT_ID
```

除非傳入 `--async`，否則此指令會一直等到作業完成。

### 輪詢完成狀態

建立索引會回傳一個長時間執行的作業：

```json
{
  "name": "projects/PROJECT_ID/locations/us-central1/operations/operation-1770302393524-64a14a54fa197-0dea326c-5a90efda",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vectorsearch.v1.OperationMetadata",
    "createTime": "2026-02-05T14:39:53.558308609Z",
    "target": "projects/PROJECT_ID/locations/us-central1/collections/vertex-rag-RAG_CORPUS_ID/indexes/vertex-rag-RAG_CORPUS_ID-index",
    "verb": "create",
    "apiVersion": "v1"
  },
  "done": false
}
```

使用該回應中的名稱輪詢作業：

```bash
OPERATION_NAME=OPERATION_NAME

curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://vectorsearch.googleapis.com/v1/${OPERATION_NAME}"
```

當 `done` 為 `true` 時，出現 `response` 欄位表示索引建立成功，出現 `error` 欄位則表示失敗原因。建立索引需要幾分鐘，大型語料庫需要更久。

如要列出專案與位置中的作業，請執行下列指令：

```bash
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://vectorsearch.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/operations"
```

如要檢查現有的索引，請執行下列指令：

```bash
gcloud vector-search collections indexes describe vertex-rag-RAG_CORPUS_ID-index \
  --collection=vertex-rag-RAG_CORPUS_ID \
  --location=us-central1 \
  --project=PROJECT_ID
```

如要刪除索引（變更任何永久設定時必須這麼做），請執行下列指令。在替代索引建立完成之前，檢索會退回暴力 KNN 掃描；如果語料庫超過 100,000 個區塊，檢索將完全失敗。

```bash
gcloud vector-search collections indexes delete vertex-rag-RAG_CORPUS_ID-index \
  --collection=vertex-rag-RAG_CORPUS_ID \
  --location=us-central1 \
  --project=PROJECT_ID
```

## 後續步驟

- 如要從 Google Drive 或 Cloud Storage 匯入檔案與資料夾，請參閱 [Import RAG files 範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/import)。

- 如要列出 RAG 檔案，請參閱 [List RAG files 範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/list)。

- 如要在檢索時使用重新排序器，請參閱 [Gemini Enterprise Agent Platform RAG Engine 的重新排序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking)

- 如要調整索引基礎架構、距離度量與 ScaNN 參數，請參閱[集合索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)。
