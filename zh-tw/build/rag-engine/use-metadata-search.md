---
title: "使用中繼資料搜尋"
original_title: "Use metadata search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-metadata-search"
lastmod: "2026-11-20T00:24:58+00:00"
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

> [!WARNING]
> **VPC Service Controls：**對於在中繼資料搜尋發布預覽版之前就已啟用 VPC Service Controls 的專案，無法使用中繼資料搜尋功能。如果您在預覽版發布後才啟用 VPC Service Controls，則可以使用中繼資料搜尋。

本頁說明如何使用 Gemini Enterprise Agent Platform 上 RAG Engine 以結構定義為基礎的中繼資料搜尋功能。您可以為語料庫定義中繼資料結構定義、將中繼資料附加到該語料庫內的檔案，並在擷取時使用這些中繼資料篩選上下文。
**注意：**中繼資料搜尋僅在 `v1beta1` API 中提供，不支援無伺服器模式。

## 事前準備

如要使用中繼資料搜尋，您必須已有 RAG 語料庫與 RAG 檔案。如需瞭解如何建立語料庫並上傳檔案，請參閱[管理您的 RAG 知識庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt)。

建立語料庫或上傳檔案時，API 會傳回數字形式的 `RAG_CORPUS_ID` 與 `RAG_FILE_ID`（例如 `123456789`）。您必須備妥這些 ID，才能管理中繼資料資源。

## 中繼資料資源

中繼資料搜尋功能使用下列資源階層：

- **RagCorpus：**包含您的 RAG 檔案及其設定的頂層資源。

  - **RagDataSchema：**`RagCorpus` 的子資源。它定義語料庫內單一中繼資料欄位的結構。每個結構定義都會指定一個鍵（例如 `year`）與一種資料類型（`INTEGER`、`FLOAT`、`STRING`、`DATETIME`、`BOOLEAN` 或 `LIST`）。您必須為每個打算用來篩選的中繼資料鍵定義一個 `RagDataSchema`。
  - **RagFile：**`RagCorpus` 的子資源，代表一份已擷取的文件。

    - **RagMetadata：**`RagFile` 的子資源。它代表附加到該特定檔案的單一鍵值中繼資料配對（例如 `year=2024`）。`RagMetadata` 資源中使用的鍵，必須對應到父語料庫的 `RagDataSchema` 中定義的鍵。單一檔案可以附加多個 `RagMetadata` 資源。

## 管理中繼資料結構定義

建立 RAG 語料庫後，請在語料庫層級使用 `RagDataSchema` 資源定義中繼資料結構。您也可以查看及刪除已定義的結構定義。

### 定義中繼資料結構定義

定義結構定義時，您需要指定一個鍵與一種資料類型。鍵可用的有效類型如下：

- `INTEGER`：在中繼資料值中以 `int_value` 傳入。
- `FLOAT`：在中繼資料值中以 `float_value` 傳入。
- `STRING`：在中繼資料值中以 `str_value` 傳入。
- `DATETIME`：在中繼資料值中以 `datetime_value` 傳入（RFC 3339 格式的字串，例如 "2024-01-01T00:00:00Z"）。
- `BOOLEAN`：在中繼資料值中以 `bool_value` 傳入。
- `LIST`：在中繼資料值中以 `list_value` 傳入。下列 REST 範例示範如何批次建立中繼資料結構定義，為語料庫定義 `year` 與 `month` 欄位。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragDataSchemas:batchCreate \
-d '{
  "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'",
  "requests": [
    {
      "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'",
      "rag_data_schema": {
        "key": "year",
        "schema_details": {"type": "INTEGER"}
      }
    },
    {
      "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'",
      "rag_data_schema": {
        "key": "month",
        "schema_details": {"type": "STRING"}
      }
    }
  ]
}'
```

### 列出中繼資料結構定義

下列 REST 範例示範如何列出為語料庫定義的中繼資料結構定義。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragDataSchemas
```

### 刪除中繼資料結構定義

下列 REST 範例示範如何從語料庫批次刪除中繼資料結構定義。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。
- **<var translate="no">RAG_DATA_SCHEMA_KEY_1</var>**：要刪除的第一個中繼資料結構定義的鍵名。
- **<var translate="no">RAG_DATA_SCHEMA_KEY_2</var>**：要刪除的第二個中繼資料結構定義的鍵名。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
RAG_DATA_SCHEMA_KEY_1=RAG_DATA_SCHEMA_KEY_1
RAG_DATA_SCHEMA_KEY_2=RAG_DATA_SCHEMA_KEY_2
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragDataSchemas:batchDelete \
-d '{
  "names": [
    "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragDataSchemas/'"${RAG_DATA_SCHEMA_KEY_1}"'",
    "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragDataSchemas/'"${RAG_DATA_SCHEMA_KEY_2}"'"
  ]
}'
```

## 管理檔案中繼資料

將檔案上傳或匯入語料庫後，您可以附加、更新、查看及刪除與這些檔案相關聯的中繼資料。

### 將中繼資料附加到檔案

附加的中繼資料必須符合為語料庫定義的結構定義。下列 REST 範例示範如何將多個中繼資料值附加到檔案。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。
- **<var translate="no">RAG_FILE_ID</var>**：RAG 檔案的 ID。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
RAG_FILE_ID=RAG_FILE_ID
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles/${RAG_FILE_ID}/ragMetadata:batchCreate \
-d '{
  "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragFiles/'"${RAG_FILE_ID}"'",
  "requests": [
    {
      "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragFiles/'"${RAG_FILE_ID}"'",
      "rag_metadata": {
        "user_specified_metadata": { "key": "year", "value": { "int_value": 2024 } }
      }
    },
    {
      "parent": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragFiles/'"${RAG_FILE_ID}"'",
      "rag_metadata": {
        "user_specified_metadata": { "key": "month", "value": { "str_value": "May" } }
      }
    }
  ]
}'
```

### 列出檔案的中繼資料

下列 REST 範例示範如何列出附加到特定檔案的中繼資料。

### REST


請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。
- **<var translate="no">RAG_FILE_ID</var>**：RAG 檔案的 ID。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
RAG_FILE_ID=RAG_FILE_ID
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles/${RAG_FILE_ID}/ragMetadata
```

### 更新中繼資料

您可以更新附加到檔案的中繼資料值。下列 REST 範例示範如何更新與 `year` 鍵相關聯的中繼資料值。`RAG_METADATA_KEY` 是您建立中繼資料時使用的字串。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。
- **<var translate="no">RAG_FILE_ID</var>**：RAG 檔案的 ID。
- **<var translate="no">RAG_METADATA_KEY</var>**：要更新的中繼資料鍵名。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
RAG_FILE_ID=RAG_FILE_ID
RAG_METADATA_KEY=RAG_METADATA_KEY
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles/${RAG_FILE_ID}/ragMetadata/${RAG_METADATA_KEY} \
-d '{
  "user_specified_metadata": { "key": "'"${RAG_METADATA_KEY}"'", "value": { "int_value": 2025 } }
}'
```

### 從檔案刪除中繼資料

下列 REST 範例示範如何從檔案批次刪除中繼資料值。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。
- **<var translate="no">RAG_FILE_ID</var>**：RAG 檔案的 ID。
- **<var translate="no">RAG_METADATA_KEY_1</var>**：要刪除的第一個中繼資料值的鍵名。
- **<var translate="no">RAG_METADATA_KEY_2</var>**：要刪除的第二個中繼資料值的鍵名。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
RAG_FILE_ID=RAG_FILE_ID
RAG_METADATA_KEY_1=RAG_METADATA_KEY_1
RAG_METADATA_KEY_2=RAG_METADATA_KEY_2
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${RAG_CORPUS_ID}/ragFiles/${RAG_FILE_ID}/ragMetadata:batchDelete \
-d '{
  "names": [
    "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragFiles/'"${RAG_FILE_ID}"'/ragMetadata/'"${RAG_METADATA_KEY_1}"'",
    "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'/ragFiles/'"${RAG_FILE_ID}"'/ragMetadata/'"${RAG_METADATA_KEY_2}"'"
  ]
}'
```

## 使用中繼資料篩選上下文

如要提升結果的相關性，請在擷取上下文時使用檔案中繼資料縮小搜尋範圍。在 `RetrieveContexts` 請求中，使用 [CEL（Common Expression Language）](https://github.com/google/cel-spec) 加入 `metadata_filter` 運算式（例如 `year == 2024 && month == "May"`）。擷取時只會考慮中繼資料符合篩選運算式的檔案。

下列 REST 範例示範如何使用中繼資料篩選條件擷取上下文。

### REST

請替換下列變數：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫的 ID。

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
RAG_CORPUS_ID=RAG_CORPUS_ID
QUERY="except share amounts"
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}:retrieveContexts -d '{
    "vertex_rag_store": {
       "rag_resources": [
         {
           "rag_corpus": "projects/'"${PROJECT_ID}"'/locations/'"${LOCATION}"'/ragCorpora/'"${RAG_CORPUS_ID}"'"
         }
       ]
    },    
    "query": {
      "text": "'"${QUERY}"'", 
      "rag_retrieval_config": {
         "top_k": 10,
         "filter": {
            "vector_distance_threshold": 0.5,
            "metadata_filter": "year == 2024 && month == \"May\""
         }
      }
    }
}'
```

## 後續步驟

- 如需進一步瞭解如何上傳與管理檔案，請參閱[管理您的 RAG 知識庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/manage-your-rag-corpus.md.txt)。
- 如需進一步瞭解 RAG 中的標準向量搜尋，請參閱[搭配 RAG 使用 Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-vertexai-vector-search.md.txt)。
