---
title: "SearchDocuments API"
original_title: "SearchDocuments API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/searchdocuments-api"
lastmod: "2026-12-04T00:47:31+00:00"
---

> [!WARNING]
>
> **Preview**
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

SearchDocuments API 提供一個進入點，可搜尋透過代管擷取管線匯入的非結構化資料與影片資料。您不需要設定嵌入欄位名稱、輸出欄位設定，也不需要處理 Collections、Data Objects 與 Indexes 等底層 Agent Retrieval 基本元素，即可使用這個 API。

SearchDocuments API 接受查詢與資料存放區，並傳回文字（適用於非結構化資料）與偏移量（適用於影片資料）、URI 及其他位置資訊。SearchDocuments API 也可讓您依文件 ID、自訂中繼資料，以及頁碼或時間範圍篩選。

下表列出 Agent Retrieval API 與 SearchDocuments API 之間的差異。

| 功能 | Agent Retrieval API | SearchDocuments API |
|---|---|---|
| 父項 | 從資料存放區讀取 `collectionName`，並將其做為 `parent` 傳入 | 直接將資料存放區本身做為 `parent` 傳入 |
| 向量欄位名稱 | 需知道向量欄位名稱（`multimodal_embedding`） | 不需要；服務會直接從 Collection 讀取 |
| 工作類型 | 將 `task_type` 設為 `RETRIEVAL_QUERY` | 不需要 |
| 輸出欄位 | 設定 `output_fields`，否則不會傳回任何文字 | 根據預設會傳回摘要、頁碼範圍與來源 URI |
| 混合式搜尋 | 使用 `BatchSearchDataObjects` 自行接上混合式搜尋（語意 + 文字） | 混合式搜尋（語意 + 文字）會自動執行 |
| 重新排序 | 手動設定重新排序 | 只需一個開關：`ranking_spec.reranking_spec.enabled` |
| 篩選 | 依儲存的欄位名稱篩選（`category, google_unstructured_details.start_page`），並將影片偏移量換算為奈秒 | 依結果所帶的路徑篩選（`metadata.category, unstructured_details.page_range.start_page, video_details.start_offset`，以秒為單位） |
| 中繼資料 | 在 `output_fields.data_fields` 中逐一列出每個中繼資料屬性 | 在 `output_fields.metadata` 中指定屬性名稱，或傳入「`*`」以取得全部屬性 |

## 事前準備

開始之前，請先完成下列事項：

- 使用代管擷取管線，從您的資料存放區匯入資料。如需更多資訊，請參閱[在資料存放區中搜尋文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt)。

擷取指南「Before you start」一節的全部內容皆適用。您需要：

- 啟用下列 API：`vectorsearch.googleapis.com`、`aiplatform.googleapis.com`

- `vectorsearch.documents.search` 權限。

  - `vectorsearch.viewer` 角色。
- （選用）如果您打算使用重新排序，請啟用 Discovery Engine API。

## 簡單搜尋

下列範例示範如何呼叫 SearchDocuments，對非結構化資料執行基本的文字搜尋。

### curl

```console
PROJECT=acme-prod
LOCATION=us-east4
DATA_STORE=acme-financials
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"

curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10
  }'
```

### python

```python
import google.auth
from google.auth.transport.requests import AuthorizedSession

PROJECT = "acme-prod"
LOCATION = "us-east4"
DATA_STORE = "acme-financials"

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
session = AuthorizedSession(credentials)

response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10
    },
).json()
```

以下是 JSON 回應範例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/d8a3f...",
        "content": {
          "gcsUri": "gs://my-bucket-1/my-file-1"
        }
      },
      "unstructuredDetails": {
        "contentSnippet": "The credit agreement includes a leverage covenant capping total debt to EBITDA at 3.0x...",
        "pageRange": {
          "startPage": 14,
          "endPage": 14
        }
      }
    }
  ]
}
```

每個結果都是一份文件的一個片段，而非整份文件（除非該文件只有一個片段）。`document.name` 欄位會告訴您結果來自哪份文件，`document.content.gcs_uri` 則提供該份已擷取文件的相關 Cloud Storage URI。如果有多個片段符合條件，多個結果可能會指向同一份文件。

## 搜尋影片資料存放區

搜尋影片資料與搜尋非結構化資料類似，但有下列差異：

- **每個結果以 `video_details` 取代 `unstructured_details`**。一個結果就是一個影片片段。`start_offset` 與 `end_offset` 會指出該片段在來源影片中的起訖位置。影片片段沒有文字，因此沒有 `content_snippet`。

- **僅執行語意搜尋**。查詢會與片段的嵌入向量比對：包括影格，以及資料存放區設定 `audio_mode: ENABLED` 時的音訊。不會進行關鍵字比對。

- **不支援重新排序**。將 `ranking_spec.reranking_spec.enabled` 設為 `true` 的請求會失敗，並傳回 `INVALID_ARGUMENT`。

下列範例示範如何搜尋影片資料存放區。

### curl

```console
DATA_STORE=acme-training-video
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "otters swimming underwater"
    },
    "top_k": 2
  }'

```

### python

```python
VIDEO_PARENT = (
    "https://vectorsearch.googleapis.com/v1beta/projects/" + PROJECT
    + "/locations/" + LOCATION + "/dataStores/acme-training-video"
)
response = session.post(
    VIDEO_PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "otters swimming underwater"
        },
        "top_k": 2,
    },
).json()
```

以下是 JSON 回應範例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/animals",
        "content": {
          "gcsUri": "gs://acme-media/training/animals.mp4"
        }
      },
      "videoDetails": {
        "startOffset": "60s",
        "endOffset": "70s"
      }
    },
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/animals",
        "content": {
          "gcsUri": "gs://acme-media/training/animals.mp4"
        }
      },
      "videoDetails": {
        "startOffset": "50s",
        "endOffset": "60s"
      }
    }
  ]
}
```

在回應中，`startOffset` 與 `endOffset` 是以秒為單位的持續時間，後面加上 `s` 後綴，例如 `60s`。小數值的形式為 `57.210s`。片段長度與資料存放區的 `segment_duration` 一致，但影片的最後一個片段可能較短。

這個範例顯示，一次查詢可以比對到同一部影片的多個片段。搜尋結果經常會比對到同一部影片中相鄰的片段，如範例所示。如果您希望每個場景只得到一個結果，而非每個片段一個結果，請依 `document.name` 將結果分組。

### 跳至結果描述的時間點

開始偏移量是相對於來源檔案開頭的時間。使用 `video_details.start_offset` 可以跳至片段的開頭。

下列範例示範如何取得每個結果的開始與結束偏移量。

```python
for result in response.get("results", []):
    uri = result["document"]["content"]["gcsUri"]
    start_s = float(result["videoDetails"]["startOffset"].rstrip("s"))
    end_s = float(result["videoDetails"]["endOffset"].rstrip("s"))
    print(f"{uri}  {start_s:.0f}s - {end_s:.0f}s")
```

## 傳回文件的中繼資料

根據預設，結果不帶中繼資料。請將 `output_fields.metadata` 設為您希望每個結果包含的屬性，名稱依照結構定義中的宣告（不加 `metadata` 前綴）。傳入 `*` 可傳回所有已宣告的屬性。

下列範例示範如何傳回文件的中繼資料。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10,
    "output_fields": {
      "metadata": ["category", "year", "issuer.country"]
    }
  }'
```

### python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10,
        "output_fields": {
            "metadata": ["category", "year", "issuer.country"]
        },
    },
).json()
```

以下是 JSON 回應範例。

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/q3-earnings",
        "content": {
          "gcsUri": "gs://acme-docs/reports/2025-q3-earnings.pdf"
        },
        "metadata": {
          "value": {
            "category": "earnings",
            "year": 2025,
            "issuer": {"country": "US"}
          }
        }
      },
      "unstructuredDetails": {
        "contentSnippet": "The credit agreement includes a leverage covenant capping total debt to EBITDA at 3.0x...",
        "pageRange": {
          "startPage": 14,
          "endPage": 14
        }
      }
    }
  ]
}
```

回應會維持與中繼資料結構定義相同的結構（巢狀屬性會以相同的巢狀結構傳回）。如果某個屬性沒有值，就不會傳回。如果文件沒有任何請求的屬性，就不會包含 `metadata` 屬性。

## 依中繼資料、頁碼範圍或時間範圍篩選

傳入 `filter`，即可只搜尋符合篩選條件的片段。

下列範例示範如何篩選結果。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "covenant capping leverage at 3x"
    },
    "top_k": 10,
    "filter": {
      "$and": [
        {"metadata.category": {"$eq": "earnings"}},
        {"metadata.year": {"$gte": 2024}},
        {"unstructured_details.page_range.start_page": {"$lte": 20}}
      ]
    }
  }'
```

### python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "covenant capping leverage at 3x"
        },
        "top_k": 10,
        "filter": {
            "$and": [
                {"metadata.category": {"$eq": "earnings"}},
                {"metadata.year": {"$gte": 2024}},
                {"unstructured_details.page_range.start_page": {"$lte": 20}},
            ]
        },
    },
).json()
```

| 路徑 | 資料存放區 `document_type` | 附註 |
|---|---|---|
| `metadata.<property>` | 任何 | 必須在資料存放區的 `document_metadata_schema` 中宣告。巢狀屬性請使用點分隔路徑指定，例如 `metadata.issuer.country`。 |
| `unstructured_details.page_range.start_page` / `end_page` | `UNSTRUCTURED` | 頁碼範圍取決於檔案類型。PDF、PowerPoint 與 Excel 的結果一律帶有頁碼範圍。對於 HTML、純文字、Markdown、JSON、XML 與 Word 檔案，只有在資料存放區使用 `page_segmentation_config` 搭配數位剖析時，才會設定頁碼範圍。 |
| `video_details.start_offset` / `end_offset` | `VIDEO` | 以秒為單位。允許小數。 |

比較運算子包括 `$eq`、`$ne`、`$lt`、`$lte`、`$gt`、`$gte`、`$in`、`$nin`、`$all` 與 `$exists`。請使用 `$and`、`$or` 與 `$not` 組合條件，邏輯運算子最多可巢狀兩層（例如 `$and` 內含 `$or`）。

每個物件只包含一個欄位或一個運算子，如下列範例所示：

```json
{"metadata.year": {"$eq": 2025}}
```

省略 `$eq` 運算子會導致失敗（例如 `{"metadata.year": 2025}`）。

下列範例示範如何依陣列屬性篩選。

```json
{"metadata.tags": {"$in": ["credit", "debt"]}}
```

這會比對到帶有 `credit` 或 `debt` 任一值的文件。如果改用 `$all` 運算子，則必須同時具備兩個屬性才會比對成功。

請留意下列事項：

- **頁碼範圍需要頁面分割**。頁碼範圍取決於檔案類型。PDF、PowerPoint 與 Excel 的結果一律帶有頁碼範圍。對於 HTML、純文字、Markdown、JSON、XML 與 Word 檔案，只有在資料存放區使用 `page_segmentation_config` 搭配數位剖析時，才會設定頁碼範圍；否則頁碼範圍篩選不會比對到任何這類檔案，而且不會傳回錯誤。

- **缺少的屬性也可能比對成功**：`$ne` 與 `$not` 也會比對到沒有該屬性的文件。請加入 `{"metadata.<property>": {"$exists": true}}` 以排除這類文件。

- **`$in` 與 `$nin` 需要字串**。數值型 `$in` 或 `$nin` 會傳回 `INVALID_ARGUMENT`，並附上一般性訊息。對於數字，請使用範圍或以 `$or` 組合多個 `$eq` 條件。

### 依時間範圍與中繼資料篩選

您可以依 `video_details.start_offset` 與 `video_details.end_offset`（以秒為單位，允許小數）以及資料存放區宣告的任何 `metadata.<property>` 篩選。影片資料存放區不接受頁碼範圍路徑的篩選條件。

下列範例示範如何依影片中繼資料與時間範圍篩選。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "smartphone camera features"
    },
    "top_k": 3,
    "filter": {
      "$and": [
        {"metadata.category": {"$eq": "product"}},
        {"video_details.start_offset": {"$gte": 10}},
        {"video_details.end_offset": {"$lte": 60}}
      ]
    },
    "output_fields": {
      "metadata": ["category", "year"]
    }
  }'
```

### python

```python
response = session.post(
    VIDEO_PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "smartphone camera features"
        },
        "top_k": 3,
        "filter": {
            "$and": [
                {"metadata.category": {"$eq": "product"}},
                {"video_details.start_offset": {"$gte": 10}},
                {"video_details.end_offset": {"$lte": 60}},
            ]
        },
        "output_fields": {
            "metadata": ["category", "year"]
        },
    },
).json()
```

這會傳回 `category` 為 `product` 的影片中，不早於 0:10 開始、且在 1:00 前結束的片段。每個結果都帶有 `category` 與 `year`：

```json
{
  "results": [
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/pixel8",
        "content": {
          "gcsUri": "gs://acme-media/training/pixel8.mp4"
        },
        "metadata": {
          "value": {
            "category": "product",
            "year": 2023
          }
        }
      },
      "videoDetails": {
        "startOffset": "30s",
        "endOffset": "40s"
      }
    },
    {
      "document": {
        "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video/documents/pixel8",
        "content": {
          "gcsUri": "gs://acme-media/training/pixel8.mp4"
        },
        "metadata": {
          "value": {
            "category": "product",
            "year": 2023
          }
        }
      },
      "videoDetails": {
        "startOffset": "10s",
        "endOffset": "20s"
      }
    }
  ]
}
```

## 限制在特定文件中搜尋

傳入 `document_ids`，即可只在指定的文件中搜尋。當您已經知道哪些文件相關、想要縮小搜尋範圍時，這個做法很有用。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "dividend payout ratio"
    },
    "top_k": 5,
    "document_ids": [
      "d8a3f1b2c4e5f6a7b8c9d0e1f2a3b4c5",
      "da1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d"
    ]
  }'
```

### python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "dividend payout ratio"
        },
        "top_k": 5,
        "document_ids": [
            "d8a3f1b2c4e5f6a7b8c9d0e1f2a3b4c5",
            "da1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d",
        ],
    },
).json()
```

您最多可以傳入 100 個文件 ID。您可以從資料存放區列出文件 ID，如下列範例所示。

### curl

```console
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials/documents"
```

### Python

```python
docs = session.get(INGEST + "/dataStores/acme-financials/documents").json()
print(len(docs.get("documents", [])))
```

## 啟用重新排序

> [!NOTE]
> **注意：**重新排序需要在您的專案中啟用 Discovery Engine API。如果尚未啟用，呼叫會傳回 `FAILED_PRECONDITION`。

根據預設，結果會依 RRF 融合順序傳回（結合語意與文字搜尋分數）。啟用重新排序後，會使用 Vertex 排名模型（`semantic-ranker-fast@latest`）進行第二輪處理，雖然會增加一些延遲，但可提升相關性。重新排序僅適用於 `UNSTRUCTURED` 資料存放區；在 `VIDEO` 資料存放區上，請求會失敗並傳回 `INVALID_ARGUMENT`。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1beta/projects/${PROJECT}/locations/${LOCATION}/dataStores/${DATA_STORE}/documents:search" \
  -d '{
    "text_query": {
      "text": "risk factors related to supply chain"
    },
    "top_k": 10,
    "ranking_spec": {
      "reranking_spec": {
        "enabled": true
      }
    }
  }'
```

### python

```python
response = session.post(
    PARENT + "/documents:search",
    json={
        "text_query": {
            "text": "risk factors related to supply chain"
        },
        "top_k": 10,
        "ranking_spec": {
            "reranking_spec": {
                "enabled": True
            }
        },
    },
).json()
```

啟用重新排序後，服務會先擷取 `min(rank_oversampling_factor * top_k, 200)` 個候選結果進行重新排序，再縮減至指定的 `top_k`。預設的超取樣係數為 5，因此如果 `top_k` 為 10，服務會從每種搜尋類型各擷取 50 個候選結果，重新排序後傳回前 10 名。

如下列範例所示，請在 `ranking_spec` 中加入 `rank_oversampling_factor`，以明確控制超取樣。

```json
"ranking_spec": {
  "reranking_spec": {
    "enabled": true,
    "rank_oversampling_factor": 3
  }
}
```

將 `rank_oversampling_factor` 設為 1，即可只針對初始結果集重新排序，不進行超取樣。

> [!WARNING]
> **警告：**如果排名服務暫時無法使用，呼叫仍會成功，結果會以 RRF 融合順序傳回。回應中的警告會告知您已略過重新排序。
