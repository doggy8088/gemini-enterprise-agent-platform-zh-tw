---
title: "版面解析器整合"
original_title: "Layout Parser Integration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與 CMEK。不支援資料落地與 AXT 安全控制。

本頁介紹 Document AI 版面解析器，以及它如何與 RAG Engine 搭配使用。

## Document AI

[Document AI](https://docs.cloud.google.com/document-ai) 是一個 [文件處理與文件理解平台](https://en.wikipedia.org/wiki/Document_processing)，可將文件中的非結構化資料轉換為適合儲存在資料庫中的欄位。結構化資料能讓資料變得可理解、可分析、可運用。

Document AI 建立在 Gemini Enterprise Agent Platform 內的產品之上，並結合生成式 AI，協助您建立可擴展、端到端、雲端架構的文件處理應用程式。使用這些產品無需專門的機器學習專業知識。

## Document AI 版面解析器

版面解析器會從文件中擷取內容元素，例如文字、表格與清單。接著，版面解析器會建立具上下文感知的區塊，促進生成式 AI 與探索應用程式中的資訊檢索。

用於檢索與 LLM 產生時，系統會在區塊分割過程中考量文件的版面，從而提升語意連貫性並減少內容中的雜訊。同一個區塊中的所有文字都來自同一個版面實體，例如標題、副標題或清單。

關於用於版面偵測的檔案類型，請參閱 [各檔案類型的版面偵測](https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk#parser-types)。

## 在 RAG Engine 中使用版面解析器

如要在 RAG Engine 中使用版面解析器，您必須建立語料庫。如要建立語料庫，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **RAG Engine** 頁面。

   [前往 RAG Engine](https://console.cloud.google.com/agent-platform/rag/)
2. 選取 **Create corpus**。

3. 在 **Region** 欄位中，選取您的區域。

4. 在 **Corpus name** 欄位中，輸入您的語料庫名稱。

5. 在 **Description** 欄位中，輸入說明。

6. 在 **Data** 區段中，選取您要上傳資料的位置。

7. 展開 **Advanced options** 區段。

   1. 在 **Chunking strategy** 區段中，建議使用下列預設大小：

      - **Chunking size**：1024
      - **Chunk overlap**：256
   2. 在 **Layout parser** 區段中，選取 **Document AI layout parser** 選項，此選項對含有圖片或圖表的文件具有最高的準確度。

      1. 從 **Model** 欄位中，選取您的模型。

      2. 選用：在 **Maximum parsing requests per min** 欄位中，輸入您每分鐘最大解析請求數。

      3. 選用：在 **Custom parsing prompt** 欄位中，輸入您的解析提示詞。

      4. 按一下 **Continue**。

8. 在 **Configure vector store** 頁面中，執行下列操作：

   1. 在 **Embedding model** 欄位中，選取您的嵌入模型。

   2. 在 **Vector database** 區段中，選取您的資料庫。

9. 按一下 **Create corpus**。

### 限制

`ImportRagFiles` API 支援版面解析器，不過有下列限制：

- 所有檔案類型的輸入檔案大小上限為 20 MB。
- 每個 PDF 檔案最多 500 頁。

Document AI 的 [配額](https://docs.cloud.google.com/document-ai/quotas.md.txt) 與 [定價](https://cloud.google.com/document-ai/pricing) 適用。

### 啟用 Document AI API

您必須為專案啟用 Document AI API。如需啟用 API 的詳細資訊，請參閱 [Service Usage 文件](https://docs.cloud.google.com/service-usage/docs/enable-disable)。


若 Document AI API 尚未啟用，請將其啟用。


**啟用 API 所需的角色**


如要啟用 API，您需要 `serviceusage.services.enable` 權限。若您是專案的建立者，您很可能已透過擁有者角色 (`roles/owner`) 擁有此權限。否則，您可透過 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得此權限。
[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

[啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=documentai.googleapis.com)

### 開啟您的版面解析器

如要開啟版面解析器，請按照下列步驟操作：

1. 依照 [建立及管理處理器](https://docs.cloud.google.com/document-ai/docs/create-processor.md.txt) 中的指示，建立版面解析器。

   處理器類型名稱為 `LAYOUT_PARSER_PROCESSOR`。
2. 依照 [啟用處理器](https://docs.cloud.google.com/document-ai/docs/create-processor.md.txt#enable-processor) 中的指示，啟用版面解析器。

### 您的 RAG 知識庫（語料庫）

若您沒有 RAG 語料庫，請建立一個 RAG 語料庫。範例請參閱 [建立 RAG 語料庫範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-pinecone.md.txt#create-rag-corpus)。

若您已有 RAG 語料庫，先前未使用版面解析器匯入的現有檔案，在您 [使用版面解析器匯入檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration#importing_files_using_layout_parser) 時不會重新匯入。若您想對檔案使用版面解析器，請先刪除檔案。範例請參閱 [刪除 RAG 檔案範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora.ragFiles/delete)。

### 使用版面解析器匯入檔案

來自各種來源的檔案與資料夾，都可使用版面解析器匯入。

### Python

如要瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱 [安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

請將程式碼範例中使用的下列變數加以替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫資源的 ID。
- **<var translate="no">GCS_URIS</var>** ：Cloud Storage 位置清單。例如：`"gs://my-bucket1"`、`"gs://my-bucket2"`。
- **<var translate="no">LAYOUT_PARSER_PROCESSOR_NAME</var>** ：所建立版面解析器處理器的資源路徑。例如：`"projects/{project}/locations/{location}/processors/{processor_id}"`。
- **<var translate="no">CHUNK_SIZE</var>**：選用：每個區塊應含有的 token 數量。

```python
from vertexai import rag
import vertexai

PROJECT_ID = YOUR_PROJECT_ID
corpus_name = "projects/{PROJECT_ID}/locations/us-central1/ragCorpora/{rag_corpus_id}"
paths = ["https://drive.google.com/file/123", "gs://my_bucket/my_files_dir"]  # Supports Cloud Storage and Google Drive.

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location="LOCATION")

response = rag.import_files(
    corpus_name=corpus_name,
    paths=paths,
    transformation_config=rag.TransformationConfig(
        rag.ChunkingConfig(chunk_size=1024, chunk_overlap=256)
    ),
    import_result_sink="gs://sample-existing-folder/sample_import_result_unique.ndjson",  # Optional: This must be an existing storage bucket folder, and the filename must be unique (non-existent).
    layout_parser=rag.LayoutParserConfig(
      processor_name="projects/{PROJECT_ID}/locations/us/processors/{processor_id}/processorVersions/{processor_version_id}",
      max_parsing_requests_per_min=120,
    ),
    max_embedding_requests_per_min=900,  # Optional
)
print(f"Import response: {response}")
```

### REST

此程式碼範例示範如何使用版面解析器匯入 Cloud Storage 檔案。如需更多設定選項，包括從其他來源匯入檔案，請參閱 [`ImportRagFilesConfig` 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import#ImportRagFilesConfig)。

使用任何請求資料前，請將程式碼範例中使用的下列變數加以替換：

- **<var translate="no">PROJECT_ID</var>**：您的專案 ID。
- **<var translate="no">LOCATION</var>**：處理請求的區域。
- **<var translate="no">RAG_CORPUS_ID</var>**：RAG 語料庫資源的 ID。
- **<var translate="no">GCS_URIS</var>** ：Cloud Storage 位置清單。例如：`"gs://my-bucket1"`、`"gs://my-bucket2"`。
- **<var translate="no">LAYOUT_PARSER_PROCESSOR_NAME</var>** ：所建立版面解析器處理器的資源路徑。例如：`"projects/{project}/locations/{location}/processors/{processor_id}"`。
- **<var translate="no">CHUNK_SIZE</var>**：選用：每個區塊應含有的 token 數量。

```bash
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import
```

請求 JSON 主體：

```bash
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": "GCS_URIS"
    },
    "rag_file_parsing_config": {
      "layout_parser": {
        "processor_name": "LAYOUT_PARSER_PROCESSOR_NAME"
      }
    },
    "rag_file_transformation_config": {
      "rag_file_chunking_config": {
        "fixed_length_chunking": {
          "chunk_size": CHUNK_SIZE
        }
      }
    },
  }
}
```

如要傳送您的請求，請選擇下列其中一種方式：

### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 gcloud CLI `init` 或 gcloud CLI `auth login`，以您的使用者帳戶登入 Google Cloud CLI，或使用會自動為您登入 gcloud CLI 的 Cloud Shell。您可以執行 gcloud CLI `auth list` 檢查目前使用的帳戶。

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import"
```

### Powershell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 gcloud CLI `init` 或 gcloud CLI `auth login`，以您的使用者帳戶登入 gcloud CLI。您可以執行 gcloud CLI `auth list` 檢查目前使用的帳戶。

將請求主體儲存在名為 request.json 的檔案中，然後執行下列指令：

```bash
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_ID/ragFiles:import" | Select-Object -Expand Content
```

## 檢索查詢

當使用者提出問題或提供提示詞時，RAG 中的檢索元件會搜尋其知識庫，找出與查詢相關的資訊。

如需依據查詢文字從語料庫檢索 RAG 檔案的範例，請參閱 [檢索查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/retrieveContexts)。

## 預測

預測會使用檢索到的上下文，產生有接地依據的回應。範例請參閱 [產生](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/generateContent.md.txt)。

## 後續步驟

- [RAG Engine 中的向量資料庫選擇](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/vector-db-choices)

- 如需匯入 RAG 檔案的資訊，請參閱 [方法：ragFiles.import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/import)
