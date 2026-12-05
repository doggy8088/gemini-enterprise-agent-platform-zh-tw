---
title: "搜尋資料存放區"
original_title: "Search Data Stores"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores"
lastmod: "2026-12-04T00:47:48+00:00"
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

代管擷取管線會將資料存放區中的文件與影片檔案匯入 Agent Retrieval，轉換為您可以用文字查詢搜尋的 [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 與 [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt)，並自動為您處理剖析、切割、嵌入與索引建立。

> [!NOTE]
> 如需查看在資料存放區中匯入並搜尋文件與影片的範例，請在您選擇的環境中執行下列筆記本：
>
> - 「Search Your Documents with SearchDocuments in Agent Retrieval」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-search-documents.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-search-documents.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/agent-retrieval-search-documents.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-search-documents.ipynb)
> - 「Search Inside Videos with Managed Video Ingestion in Agent Retrieval」：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-video-search.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fagent-retrieval-video-search.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/agent-retrieval-video-search.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/agent-retrieval-video-search.ipynb)

## 支援的文件格式

下表列出支援的文件檔案格式與副檔名。

| 文件類型 | 副檔名 |
|---|---|
| HTML | `.html`、`.htm` |
| JSON | `.json` |
| PDF | `.pdf` |
| 純文字 | `.txt` |
| Markdown | `.md` |
| Microsoft Excel | `.xlsx` |
| Microsoft 啟用巨集的 Excel | `.xlsm`（指令碼與巨集會被忽略） |
| Microsoft PowerPoint | `.pptx` |
| Microsoft Word | `.docx` |
| XML | `.xml` |

> [!NOTE]
> **注意：** 代管擷取要求文件具有上表所示的正確副檔名。
>
> 沒有字元集偵測。所有 UTF-8 字元皆有效。不支援 UTF-16。其他字元會盡可能解碼為 Latin-1，無效的位元組會以空格取代。UTF-8 BOM 會保留在搜尋結果中。

## 支援的影片格式與編解碼器

下表列出支援的影片檔案格式與副檔名。

| 影片格式 | 副檔名 |
|---|---|
| AVI | `.avi` |
| Matroska | `.mkv` |
| MPEG 與 MPEG-2 傳輸串流 | `.ts`、`.m2ts` |
| MPEG-4 Part 14 | `.mp4` |
| MXF（僅 OP1A） | `.mxf` |
| QuickTime | `.mov` |
| WebM | `.webm` |
| Windows Media（ASF） | `.wmv` |

下列編解碼器受到支援：

- DNxHD
- DV
- H.264、H.265
- MPEG-1、MPEG-2、MPEG-4 part 2
- ProRes
- Theora
- VC-1
- VP8、VP9
- XAVC
- XDCAM

> [!NOTE]
> **注意：** 如要擷取影片檔案，影片格式必須受到支援並具有對應的副檔名，且影片編解碼器必須受到支援。如需最新的支援影片格式與影片編解碼器清單，請參閱[支援的輸入格式](https://docs.cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats.md.txt)。

## 事前準備

開始之前，您需要：

- 一個 Google Cloud 專案。如需瞭解如何建立 Google Cloud 專案，請參閱[設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)。

- 一個 Cloud Storage [值區](https://docs.cloud.google.com/storage/docs/buckets.md.txt)，其中包含您要搜尋的[文件或影片檔案](https://docs.cloud.google.com/storage/docs/objects.md.txt)。

- 在值區所屬專案中，將 [`roles/vectorsearch.serviceAgent`](https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch.md.txt#vectorsearch.serviceAgent) 權限授予服務代理程式 `service-<var>PROJECT_NUMBER</var>@gcp-sa-vectorsearch.iam.gserviceaccount.com`。

## 範例

本頁的範例以下列範例檔案為基礎。

### curl

```console
PROJECT=acme-prod
LOCATION=us-east4
BASE=https://vectorsearch.googleapis.com/v1alpha
INGEST=${BASE}/projects/${PROJECT}/locations/${LOCATION}
AUTH="Authorization: Bearer $(gcloud auth print-access-token)"
```

### Python

```python
import time
import google.auth
from google.auth.transport.requests import AuthorizedSession

PROJECT = "acme-prod"          # Replace with your project ID
LOCATION = "us-east4"          # Replace with your region

credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
session = AuthorizedSession(credentials)

BASE = "https://vectorsearch.googleapis.com/v1alpha"
INGEST = BASE + "/projects/" + PROJECT + "/locations/" + LOCATION

def wait(operation, poll_seconds=10):
    """Poll a long-running operation until it finishes, then return it."""
    name = operation["name"]
    while True:
        op = session.get(BASE + "/" + name).json()
        if op.get("done"):
            if "error" in op:
                raise RuntimeError(op["error"])
            return op
        meta = op.get("metadata", {})
        print("in progress:", meta)
        time.sleep(poll_seconds)
```

## 代管擷取管線

代管擷取管線會將您資料存放區中的文件與影片匯入 Agent Retrieval，並為您完成大部分 [Data Objects](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/data-objects/data-objects.md.txt) 與 [Collections](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/collections/collections.md.txt) 的設定工作。

> [!NOTE]
> **注意：** 每個資料存放區僅支援一種類型的檔案（文件或影片）。

您只需要：

1. [準備您的文件或影片檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#stage)。

2. [建立資料存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#create-data-store)。

3. [匯入您的影片或文件檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#import)。

4. 以文字查詢[搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#search)您的檔案。

## 1. 準備您的文件或影片檔案

[建立值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)並[加入您要搜尋的文件或影片檔案](https://docs.cloud.google.com/storage/docs/uploading-objects.md.txt)。您不需要建立資訊清單。

文件代管擷取會：

- 略過大於 200 MB 的文件檔案。

- 一次最多匯入 100,000 份文件。

- 忽略 Microsoft 啟用巨集的 Excel（`.xlsm`）文件檔案中的巨集與指令碼。

  <br />

影片代管擷取會：

- 略過大於 600 GB 的影片檔案。

- 略過長度超過 15 小時的影片檔案。對於可串流的影片格式，如果預估長度超過上限或無法判斷，則會略過該檔案。

- 一次最多匯入 100 部影片。

- 忽略沒有影片串流的影片檔案。

  <br />

> [!NOTE]
> **注意：** 您也可以準備定義文件與影片檔案中繼資料的 [JSONL](https://jsonlines.org/)。詳細資訊請參閱[為您的檔案加入中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata)。

## 2. 建立資料存放區

準備好您要搜尋的檔案後，接著需要建立資料存放區。資料存放區是代管擷取管線的來源，並提供指定檔案擷取方式的設定。

代管擷取僅適用於位於 `us-east4` 或 `europe-west4` 地區的資料存放區。

如要建立資料存放區，請向 `dataStores` API 發出 `POST` 請求，並提供下列參數：

- **`data_store_id`**：要建立的資料存放區 ID。必須以小寫字母開頭、以小寫字母或數字結尾、僅包含小寫字母、數字與連字號，長度為 1 到 63 個字元。

JSON 酬載包含代管擷取用來建立資料存放區並處理您所準備檔案的 JSON 設定。

JSON 酬載必須包含頂層屬性 `document_type`，用來指定要從資料存放區匯入的檔案類型。有效值為：

- `UNSTRUCTURED`：資料存放區包含文件檔案。支援格式清單請參閱[支援的文件格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#document-formats-supported)。

- `VIDEO`：資料存放區包含影片檔案。支援格式與編解碼器清單請參閱[支援的影片格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#video-formats-supported)。

下列屬性為選填：

- `display_name`：（`STRING`）資料存放區的顯示名稱。大小上限為 1024 位元組。預設值為空字串。

- `description`：（`STRING`）資料存放區的說明。大小上限為 1024 位元組。預設值為空字串。

- `labels`：（`STRING` 陣列）鍵值對陣列。詳細資訊請前往[使用標籤整理資源](https://docs.cloud.google.com/compute/docs/labeling-resources.md.txt)。預設值為空陣列。

- `processing_config`：（`OBJECT`）：代管擷取如何處理資料存放區中資料的設定。可以使用 `PATCH` 請求[更新](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#update-processing-config)。省略時的預設設定，請參閱[文件資料存放區的選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#optional-settings-document)。

- `document_metadata_schema`：（`OBJECT`）：與資料存放區中文件相關聯的中繼資料結構定義。詳細資訊請參閱[加入中繼資料結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata)。預設值為空物件（無中繼資料結構定義）。

> [!NOTE]
> **注意：** 代管擷取使用的嵌入模型固定為 [`gemini-embedding-2`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#use-gemini)，輸出維度為 768，無法變更。

### 文件資料存放區的選用設定

文件資料存放區可使用下列選用設定：

- `processing_config.unstructured_processing_config.segmentation_config`：（`OBJECT`）如何切割文件的擷取設定（搜尋結果是以區段為單位，而非整份文件）。詳細資訊請參閱[文件切割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#document-segmentation)。空物件會導致請求以 `INVALID_ARGUMENT` 狀態遭到拒絕。如果提供此設定，必須包含下列*其中一項*：
  - `page_segmentation_config`：（`OBJECT`）此物件沒有屬性。
  - `chunk_segmentation_config`：（`OBJECT`）具有下列屬性：
    - `chunk_size`：（`INTEGER`）區段中 token 的數量上限。最小值為 300，最大值為 500。預設值為 500。
    - `include_ancestor_headings`：（`BOOL`）在每個區塊前加上章節標題鏈以提供脈絡。預設值為 `false`。
- `processing_config.unstructured_processing_config.parsing_config`：（`OBJECT`）如何剖析文件的擷取設定。空物件會導致請求以 `INVALID_ARGUMENT` 狀態遭到拒絕。如果提供此設定，必須包含下列*其中一項*：
  - `layout_parsing_config`：（`OBJECT`）將使用版面剖析。此物件沒有屬性。
  - `digital_parsing_config`：（`OBJECT`）將使用數位剖析。此物件沒有屬性。
- `processing_config.unstructured_processing_config.embedding_config.mode`：（`STRING`）要使用的嵌入模式。可以是：

  - `TEXT`：僅嵌入擷取出的文字，圖片會被忽略。預設值為 `TEXT`。

  <br />

您也可以為資料存放區加入中繼資料。詳細資訊請參閱[為您的檔案加入中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata)。

#### 範例

下列範例示範如何建立文件資料存放區。

### curl

```console
  curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores?data_store_id=acme-financials" \
  -d '{
    "display_name": "Acme financial reports",
    "document_type": "UNSTRUCTURED",
    "processing_config": {
      "unstructured_processing_config": {
        "segmentation_config": {
          "chunk_segmentation_config": {
            "chunk_size": 300,
            "include_ancestor_headings": true
          }
        },
        "parsing_config": {
          "layout_parsing_config": {}
        }
      }
    }
  }'
```

### Python

```python
  op = session.post(
    INGEST + "/dataStores",
    params={"data_store_id": "acme-financials"},
    json={
        "display_name": "Acme financial reports",
        "document_type": "UNSTRUCTURED",
        "processing_config": {
            "unstructured_processing_config": {
                "segmentation_config": {
                    "chunk_segmentation_config": {
                        "chunk_size": 300,
                        "include_ancestor_headings": True,
                    }
                },
                "parsing_config": {"layout_parsing_config": {}},
            }
        },
    },
).json()

wait(op)
```

**範例回應**

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials",
  "documentType": "UNSTRUCTURED",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-financials"
}
```

### 影片資料存放區的選用設定

下列選用設定適用於影片資料存放區：

- `processing_config.video_processing_config.segmentation_config`：（`OBJECT`）如何切割影片的擷取設定。空物件會導致請求以 `INVALID_ARGUMENT` 狀態遭到拒絕。如果提供此設定，擷取設定必須包含：
  - `fixed_window_config`：（`OBJECT`）具有下列屬性：
    - `segment_duration`：（`STRING`）區段中的秒數上限。最小值為 `5.01s`，最大值為 `80s`。預設值為 `30s`。
- `processing_config.video_processing_config.embedding_config.audio_mode`：（`STRING`）要使用的音訊模式。僅在 `document_type` 為 `VIDEO` 時受到支援。如果未指定，預設值為 `DISABLED`。詳細資訊請參閱[影片音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#video-audio)。可以是：
  - `ENABLED`：將第一個音軌與影格一起多工至嵌入中。
  - `DISABLED`：僅使用影格。
  - `AUDIO_MODE_UNSPECIFIED`：與 `DISABLED` 相同。

#### 範例

下列範例示範如何建立影片資料存放區。

### curl

```console
  curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores?data_store_id=acme-training-video" \
  -d '{
    "display_name": "Acme training video",
    "document_type": "VIDEO",
    "processing_config": {
      "video_processing_config": {
        "segmentation_config": {
          "fixed_window_config": {
            "segment_duration": "20s"
          }
        },
        "embedding_config": {
          "audio_mode": "ENABLED"
        }
      }
    }
  }'
```

### Python

```python
  op = session.post(
    INGEST + "/dataStores",
    params={"data_store_id": "acme-training-video"},
    json={
        "display_name": "Acme training video",
        "document_type": "VIDEO",
        "processing_config": {
            "video_processing_config": {
                "segmentation_config": {
                    "fixed_window_config": {"segment_duration": "20s"}
                },
                "embedding_config": {"audio_mode": "ENABLED"},
            }
        },
    },
  ).json()

  wait(op)
```

**範例回應**

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-training-video",
  "documentType": "VIDEO",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-training-video"
}
```

### 為您的檔案加入中繼資料

您可以為希望代管擷取匯入的檔案定義中繼資料屬性。這些屬性可以從管線建立的對應 Data Objects 中擷取，對於[篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)搜尋結果很有幫助。

如要定義中繼資料：

1. 建立一個 [JSONL](https://jsonlines.org/) 檔案，副檔名應為 `json` 或 `jsonl`。

2. 為每個要匯入的檔案新增一行 JSON 物件，並包含下列屬性：

   - **`name`**：檔案在資料存放區中的名稱。名稱的最後一段會用作管線為該檔案建立的 Data Object 的 ID。

   - **`content.gcsUri`**：檔案在 Cloud Storage 中的 URI。

   - **`metadata.value`**：檔案的中繼資料。中繼資料屬性定義在您建立資料存放區時指定的結構定義中。詳細資訊請參閱[加入中繼資料結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata-schema)。

下列範例示範包含 `category`、`year`、`tags` 與 `issuer` 中繼資料屬性的中繼資料 JSONL。

```json
{"name":"projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/q3-earnings","content":{"gcsUri":"gs://acme-docs/reports/2025-q3-earnings.pdf"},"metadata":{"value":{"category":"earnings","year":2025,"tags":["revenue"],"issuer":{"country":"US"}}}}
{"name":"projects/acme-prod/locations/us-east4/dataStores/acme-financials/documents/covenants","content":{"gcsUri":"gs://acme-docs/reports/covenant-summary.docx"},"metadata":{"value":{"category":"covenant","year":2024,"tags":["credit","debt"]}}}
```

這些屬性必須與您建立資料存放區時提供的結構定義相符。

在[匯入檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#import)時，您會將建立的 JSONL 檔案用作輸入 URI。

#### 加入中繼資料結構定義

您可以在資料存放區 JSON 設定的頂層 `document_metadata_schema` 屬性中提供中繼資料結構定義。這定義了您可以與文件相關聯的中繼資料契約，這些中繼資料可以依檔案擷取，或用來[篩選](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)搜尋結果。

中繼資料屬性必須與您建立資料存放區時提供的結構定義相符。此結構定義大致遵循 JSON Schema Draft 7。支援下列資料類型：

- `string`
- `number`
- `integer`
- `boolean`
- `object`（包括屬性）
- `array`

屬性名稱只能使用字母、數字、底線（`_`）與連字號（`-`），且不得以 `google` 開頭（不區分大小寫），這是服務寫入的屬性保留的前綴。

您之後可以使用 `PATCH` 請求加入屬性。結構定義中的屬性無法移除，也無法變更其資料類型。詳細資訊請參閱[更新處理設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#update-processing-config)。

下列範例定義了包含 `category`、`year`、`tags` 與 `issuer` 中繼資料屬性的中繼資料結構定義。

```json
"document_metadata_schema": {
  "schema": {
    "type": "object",
    "properties": {
      "category": {"type": "string"},
      "year":     {"type": "integer"},
      "tags":     {"type": "array", "items": {"type": "string"}},
      "issuer":   {"type": "object", "properties": {"country": {"type": "string"}}}
    }
  }
}
```

中繼資料對影片特別有用。下列範例定義了包含 `series`、`language` 與 `year` 中繼資料屬性的影片中繼資料結構定義。

```json
"document_metadata_schema": {
  "schema": {
    "type": "object",
    "properties": {
      "series":     {"type": "string"},
      "language":   {"type": "string"},
      "year":       {"type": "integer"}
    }
  }
}
```

### 更新處理設定

資料存放區建立後，您可以使用 `PATCH` 請求更新處理設定（`processing_config`）。

可以更新下列屬性：

- `display_name`
- `description`
- `labels`
- `document_metadata_schema`（只能加入額外屬性）

要更新的屬性必須包含在 `update_mask` 查詢參數中。

> [!NOTE]
> **注意：** 變更只會影響在更新請求之後匯入或修改的檔案。

下列範例示範如何更新處理設定的 `display_name` 與 `document_metadata_schema` 屬性。

### curl

```console
curl -X PATCH -H "${AUTH}" -H "Content-Type: application/json" \
"${INGEST}/dataStores/acme-financials?update_mask=display_name,document_metadata_schema" \
-d '{"display_name": "Acme reports",
"document_metadata_schema": {"schema": {"type": "object", "properties": {
"category": {"type": "string"}, "year": {"type": "integer"},
"region": {"type": "string"}}}}}'
```

### 文件檔案切割

[建立資料存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#create-data-store)時，您可以指定代管擷取管線應如何切割您的文件檔案：

- [依頁切割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#page-segmentation)（`processing_config.segmentation_config.page_segmentation_config`）：代管擷取會嘗試依頁切割文件檔案。

- [區塊切割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#chunk-segmentation)（`processing_config.segmentation_config.chunk_segmentation_config`）：代管擷取會將文件檔案切割成獨立的區塊。

如果未指定，預設為區塊切割。如果兩者都指定，請求會失敗。

#### 依頁切割

指定依頁切割（`processing_config.segmentation_config.page_segmentation_config`）會指示代管擷取管線依頁或頁面範圍切割文件。如果文件不包含頁面資訊（例如文字檔），會切割為大小上限 2.5 MB 的頁面。

依頁切割針對文件擷取進行最佳化，例如在每個搜尋結果中傳回 PDF 或 Word 文件的應用程式。詳細資訊請參閱[為 RAG 切割文件](https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents.md.txt#parse-chunk-rag)。

#### 區塊切割

指定區塊切割（`processing_config.segmentation_config.chunk_segmentation_config`）會指示代管擷取管線將文件切割為最多 `processing_config.segmentation_config.chunk_segmentation_config.chunk_size` 個 token 的區塊。根據預設，區塊大小為 500 個 token（區塊大小上限）。區塊大小下限為 300。

大型區塊：

- 承載更多脈絡。
- 產生的區段較少。
- 可能涵蓋數個與查詢不符的主題，可能埋沒相關資訊。

小型區塊：

- 承載範圍較窄的文字片段。
- 較可能只包含與查詢相符的資訊。
- 承載的脈絡較少，可能將相關資訊拆分到多個區段中。

對於大多數長篇內容，500 個 token 的區塊大小效果很好。較小的區塊大小更適合簡短、以事實為主的內容，或擷取精簡、精確的文字段落。

### 影片切割

較短的區段長度（`10s` 至 `20s`）能提供更精確的時間戳記與答案，適合查詢對應到特定時刻的情況：示範步驟、投影片、產品畫面。

較長的區段長度（`60s` 至 `80s`）能讓每次嵌入承載更多脈絡，並大幅減少需要儲存與搜尋的區段數量。

預設值（`30s`）在兩者之間取得平衡。

擷取後若未重新匯入，您無法變更區段長度，但您可以 `PATCH` 資料存放區並重新匯入；每個檔案的文件 ID 是穩定的，因此重新匯入會取代舊區段，而非額外新增。

### 影片音訊

當 `processing_config.video_processing_config.embedding_config.audio_mode` 設為 `ENABLED` 時，代管擷取會使用影片中的對話音訊內容來產生嵌入。第一個音軌會與其所在的影片檔案一起多工至同一個多模態嵌入中，搜尋查詢只要符合對話音訊或影片內容其中一者，就會符合該影片。

僅會使用第一個音軌。如果影片有多個音軌，其他音軌會被忽略。如果您需要使用不同的音軌，請將其加入另一個影片檔案作為第一個音軌，然後重新匯入。

> [!NOTE]
> **注意：** 如果音訊存在，一律會進行轉碼。將 `audio_mode` 設為 `ENABLED` 只會影響嵌入的產生。

### 輸入 URI

`gcs_source.input_uris` JSON 屬性是一個字串陣列，指定代管擷取請求的輸入，例如要從資料存放區匯入哪些檔案，或要從 Agent Retrieval 中清除哪些檔案。

如果 `gcs_source.source_format` 未指定或設為 `SOURCE_FORMAT_UNSPECIFIED`（預設），輸入 URI 可以是：

- 一或多個特定 URI。
- 一或多個[萬用字元模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#wildcards)。
- 一或多個文字檔。
  - 文件 ID 每行定義一個。空行會被忽略，每行前後的空白會被修剪。

如果 `gcs_source.source_format` 設為 `SOURCE_FORMAT_DOCUMENT_JSON`，輸入 URI 會以 JSONL 格式定義。詳情請參閱[為文件加入中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata)。

#### 萬用字元

| 模式 | 相符項目 |
|---|---|
| `gs://acme/files/hello_world.xyz` | 指定的檔案。 |
| `gs://acme/files/*` | 直接位於 `gs://acme/files/` 中、符合指定 `document_type` 的每個檔案。 |
| `gs://acme/files/*.xyz` | 副檔名為 `.xyz` 的每個檔案。 |

萬用字元不具遞迴性。例如，指定 `gs://acme/files/*` 不會匯入 `gs://acme/files/2025/` 底下的檔案。萬用字元 `**` 的解讀方式與 `*` 相同。您可以將階層攤平，或為每個層級各傳入一個模式來因應。

如果某個模式沒有相符項目，請求會失敗。例如，如果您傳入四個 URI，其中一個有錯字，匯入不會繼續處理其他三個 URI。發出匯入請求前，請確保每個 URI 都正確無誤。

## 3. 匯入您的檔案

管線的下一個階段是呼叫 `importDocuments`，並傳入您希望擷取的資料存放區檔案 URI。

> [!WARNING]
> **警告：** `importDocuments` 呼叫是[長時間執行的作業](https://developers.google.com/workspace/drive/api/guides/long-running-operations)，會立即傳回，並在回應中包含作業名稱。請等候作業完成後，再次呼叫 `importDocuments`。否則，呼叫會以 `409 ABORTED` 狀態失敗（`unable to queue the operation`）。如需瞭解如何監控匯入工作的進度，請參閱[追蹤匯入進度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#tracking-import-progress)。

下列範例示範如何匯入文件。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores/acme-financials:importDocuments" \
  -d '{
    "gcs_source": {
      "input_uris": ["gs://acme-docs/reports/*"]
    },
    "import_output_config": {
      "error_gcs_prefix": "gs://acme-docs/import-errors/"
    }
  }'
```

### Python

```python
op = session.post(
    INGEST + "/dataStores/acme-financials:importDocuments",
    json={
        "gcs_source": {"input_uris": ["gs://acme-docs/reports/*"]},
        "import_output_config": {
            "error_gcs_prefix": "gs://acme-docs/import-errors/"
        },
    },
).json()

result = wait(op)
print(result["metadata"]["successCount"], "imported")
# failureCount is not set on import metadata; check error files instead.
```

您可以選擇連同中繼資料一起匯入。詳細資訊請參閱[為文件加入中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#add-metadata)。

下列範例示範如何匯入中繼資料 JSONL 檔案。

### curl

```console
gcloud storage cp docs.jsonl gs://acme-docs/manifests/docs.jsonl
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "${INGEST}/dataStores/acme-financials:importDocuments" \
  -d '{
    "gcs_source": {
      "input_uris": ["gs://acme-docs/manifests/docs.jsonl"],
      "source_format": "SOURCE_FORMAT_DOCUMENT_JSON"
    },
    "import_output_config": {
      "error_gcs_prefix": "gs://acme-docs/import-errors-json/"
    }
  }'
```

### Python

```python
op = session.post(
    INGEST + "/dataStores/acme-financials:importDocuments",
    json={
        "gcs_source": {
            "input_uris": ["gs://acme-docs/manifests/docs.jsonl"],
            "source_format": "SOURCE_FORMAT_DOCUMENT_JSON",
        },
        "import_output_config": {
            "error_gcs_prefix": "gs://acme-docs/import-errors-json/"
        },
    },
).json()

result = wait(op)
```

#### 代管擷取建立的 Collection

當您建立資料存放區時，代管擷取會使用公開的 Agent Retrieval API 在 Agent Retrieval 中建立一個 Collection，其使用方式與其他 Agent Retrieval Collection 相同。Collection 在匯入作業完成前是空的。

如需瞭解如何查詢 Collection，請參閱[搜尋您的檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#search)。

> [!WARNING]
> **警告：** 請勿修改 Collection 結構定義。代管擷取管線會依此結構定義寫入。

下列範例示範如何從資料存放區取得 Collection 名稱。

### curl

```console
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials"
```

### Python

```python
data_store = session.get(INGEST + "/dataStores/acme-financials").json()
collection_name = data_store["collectionName"]
print(collection_name)
```

下列 JSON 範例示範典型的回應。

```json
{
  "name": "projects/acme-prod/locations/us-east4/dataStores/acme-financials",
  "documentType": "UNSTRUCTURED",
  "state": "ACTIVE",
  "collectionName": "projects/acme-prod/locations/us-east4/collections/google-acme-financials"
}
```

#### 追蹤匯入進度

如要追蹤匯入工作的進度，請輪詢作業，而不是檢查值區的狀態。回應中的 `successCount` 欄位提供已成功匯入的檔案數量。

您可以修正錯誤並再發出一次匯入請求重試。詳細資訊請參閱[重新執行匯入作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#rerun-import)。

下列範例示範如何輪詢作業。

### curl

```console
curl -H "${AUTH}" "${BASE}/{OPERATION_NAME}"
```

### Python

```python
# To check once, without blocking, using the op returned by the import call:
status = session.get(BASE + "/" + op["name"]).json()
print(status.get("done"), status.get("metadata", {}))
```

下列範例示範如何在匯入作業完成後，取得已匯入檔案的清單。

### curl

```console
curl -H "${AUTH}" "${INGEST}/dataStores/acme-financials/documents"
```

### Python

```python
docs = session.get(INGEST + "/dataStores/acme-financials/documents").json()
print(len(docs.get("documents", [])))
```

> [!NOTE]
> **注意：** 匯入影片檔案預計會比匯入文件檔案花費大幅更長的時間。影片會逐段轉碼與嵌入。請注意，計數是以檔案為單位，長時間的影片匯入在轉碼與嵌入進行期間可能看起來像是停滯。

#### 重新執行匯入作業

在同一個值區上執行額外的匯入作業，只會處理已修改或新增的檔案。已匯入且未變更的檔案會被略過。

> [!NOTE]
> **注意：** 如果檔案已匯入後又被重新命名或移動，會再次被匯入。這可能導致檔案內容在搜尋結果中重複出現。如要修正此問題，請參閱[清除檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#purge)。

## 搜尋您的檔案

代管擷取為您建立的 [Collection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#collection) 就如同一般的 Agent Retrieval Collection。您可以[查詢它並篩選結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/query.md.txt)、[重新排名](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/reranking.md.txt)、建立[索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/indexes/indexes.md.txt)等等。

您可以使用底層的 Agent Retrieval API，或使用代管擷取 SearchDocuments API，簡化許多常見的搜尋工作。詳細資訊請參閱[使用 SearchDocuments API 搜尋代管擷取資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/searchdocuments-api.md.txt)。

> [!IMPORTANT]
> **重要：** 您的請求應為 `task_type` 指定 `RETRIEVAL_QUERY`。您不需要指定嵌入模型；伺服器會從 Collection 讀取，並以嵌入區段時使用的相同模型嵌入您的查詢文字。嵌入呼叫會以您的憑證執行，因此您需要在專案中擁有 `roles/aiplatform.user`；否則搜尋會在 `aiplatform.endpoints.predict` 上以 `403 PERMISSION_DENIED` 失敗。

### 範例

下列範例示範如何搜尋從資料存放區匯入的檔案內容。

### curl

```console
COLLECTION=projects/${PROJECT}/locations/${LOCATION}/collections/google-acme-financials

curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
  "https://vectorsearch.googleapis.com/v1/${COLLECTION}/dataObjects:search" \
  -d '{
    "semantic_search": {
      "search_text": "what is the total revenue?",
      "search_field": "multimodal_embedding",
      "task_type": "RETRIEVAL_QUERY",
      "top_k": 10,
      "output_fields": {
        "data_fields": ["google_document_id", "google_customer_uri", "google_unstructured_details.content_snippet"]
      }
    }
  }'
```

### Python

```python
from google.cloud import vectorsearch_v1

# Create the client
search_client = vectorsearch_v1.DataObjectSearchServiceClient()

# Initialize request argument(s)
semantic_search = vectorsearch_v1.SemanticSearch(
    search_text="what is the total revenue?",
    search_field="multimodal_embedding",
    task_type=vectorsearch_v1.EmbeddingTaskType.RETRIEVAL_QUERY,
    top_k=10,
    output_fields=vectorsearch_v1.OutputFields(
        data_fields=["google_document_id", "google_customer_uri", "google_unstructured_details.content_snippet"],
    ),
)
request = vectorsearch_v1.SearchDataObjectsRequest(
    parent="projects/PROJECT_ID/locations/LOCATION/collections/COLLECTION_ID",
    semantic_search=semantic_search,
)

# Make the request
response = search_client.search_data_objects(request=request)

# Handle the response
for hit in response.results:
    data = dict(hit.data_object.data)
    print(hit.distance, data["google_customer_uri"][0])
    print(data["google_unstructured_details"]["content_snippet"][:200])
```

父項是 Collection 的 ID，而非資料存放區的 ID。請使用[上一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#collection)取得的 Collection 名稱。

不論資料存放區包含文件檔案或影片檔案，`search_field` 都必須是 `multimodal_embedding`。

### 搜尋結果

您必須在搜尋請求中指定 `output_fields`，以指定要傳回的屬性。如果未指定 `output_fields`，只會傳回 `distance` 與 `data_object_id`。

搜尋結果可以包含下列屬性：

| 屬性 | 類型 | 說明 |
|---|---|---|
| `google_document_id` | string | 區段來源的文件。 |
| `google_customer_uri` | string array | 您原始的 `gs://` URI，用於引用。 |
| `google_modality` | string | `UNSTRUCTURED` 或 `VIDEO`。 |
| `google_unstructured_details` | object | 非結構化內容的詳細資訊。如果 `google_modality` 為 `VIDEO`，則為空。 |
| `google_unstructured_details.content_snippet` | string | 區段文字。 |
| `google_unstructured_details.start_page` / `end_page` | integer | 區塊的頁面範圍。僅在依頁切割時填入，且需要數位剖析；區塊切割時為空。 |
| `google_video_details` | object | 影片內容的詳細資訊。如果 `google_modality` 為 `UNSTRUCTURED`，則為空。 |
| `google_video_details.start_offset_nanos` / `end_offset_nanos` | integer | 影片區段的時間範圍（以奈秒為單位）。 |
| `multimodal_embedding` | Vector, dense, 768 dims | 來自 `gemini-embedding-2` 的區塊嵌入。 |
| `metadata` | object | 從文件複製到其每個區段，不加前綴，並依宣告巢狀排列（例如 `category` 或 `issuer.country`）。 |

對於文件檔案，只有在資料存放區[建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#create-data-store)時指定了[依頁切割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#page-segmentation)，`start_page` 與 `end_page` 才會填入。

偏移量以奈秒為單位，並相對於來源影片。除以 1,000,000,000 即可取得建立深層連結或播放器跳轉所需的秒數。

`metadata` 中的屬性對應[匯入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#import-data-store)時提供的 JSON 結構定義。

對於影片檔案，同一個查詢通常會符合同一部影片中數個連續的區段。請依 `google_document_id` 將相符項目分組，並在每個連續區段群組中保留最早的 `start_offset_nanos`，如果您希望每個場景只得到一個結果，而非每個區段一個結果。

## 清除檔案

如要從資料存放區清除檔案，請將一或多個文字檔上傳至 Cloud Storage，每行包含一個您要清除的檔案 ID。將文字檔的 URI 傳入 `purgeDocuments`。

回應不會指出哪些檔案已被清除。如要驗證檔案是否已清除，請呼叫 `GetDocument`，回應會傳回狀態 `404`。

將 `force` 設為 `false`，可先測試清除作業。這會將將被清除的檔案記錄至您指定的 `error_gcs_prefix`。

檔案清除後，您可以[刪除包含已清除檔案的資料存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search-2/query-search/search-data-stores.md.txt#delete-data-store)。

下列範例示範如何清除檔案。

### curl

```console
curl -X POST -H "${AUTH}" -H "Content-Type: application/json" \
"${INGEST}/dataStores/acme:purgeDocuments" \
-d '{
  "gcs_source": {
    "input_uris": ["gs://acme/purge/purge-ids.txt"]
  },
  "purge_output_config": {
    "error_gcs_prefix": "gs://acme/purge-force-errors/"
  },
  "force": true
}'
```

### Python

```python
op = session.post(
  INGEST + "/dataStores/acme:purgeDocuments",
  json={
      "gcs_source": {
            "input_uris": ["gs://acme/purge/purge-ids.txt"],
        },
        "purge_output_config": {
            "error_gcs_prefix": "gs://acme/purge-force-errors/",
        },
        "force": True,
    },
).json()

result = wait(op)
```

## 刪除資料存放區

傳送帶有資料存放區 URI 的 `DELETE` 請求，即可刪除資料存放區。如果 `force` 設為 `true`，且資料存放區仍包含檔案，請求會以 `FAILED_PRECONDITION` 狀態失敗，並附帶訊息 `DataStore deletion is not allowed because it still contains documents. Set force=true to delete the DataStore and all its Documents.`。

將 `backing_collection_deleted` 設為 `true`，即可刪除匯入資料存放區後建立的 Collection 與 Data Objects。如果不這麼做，Collection 與 Data Objects 會保留並持續占用配額，且任何以相同 ID 建立新資料存放區的請求都會以 `FAILED_PRECONDITION (BACKING_COLLECTION_ALREADY_EXISTS)` 訊息失敗。

刪除請求執行期間，`get` 請求會傳回 `DELETING` 狀態，完成後則傳回 `404` 錯誤。

下列範例示範如何刪除資料存放區。

### curl

```console
curl -X DELETE -H "${AUTH}" \
  "${INGEST}/dataStores/acme-financials?force=true&backing_collection_deleted=true"
```

### Python

```python
op = session.delete(
  INGEST + "/dataStores/acme-financials",
  params={"force": "true", "backing_collection_deleted": "true"},
).json()

result = wait(op)
```
