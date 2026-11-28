---
title: "LLM 解析器"
original_title: "LLM Parser"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/llm-parser"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 上的 RAG Engine 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地（data residency）與 AXT 安全控制。

本頁說明如何使用 Gemini Enterprise Agent Platform 上 RAG Engine 的 LLM 解析器。

## 簡介

RAG Engine 使用 LLM 來解析文件。LLM 能以下列方式有效處理文件：

- 理解並詮釋各種格式的語意內容。
- 擷取相關的文件區塊（chunk）。
- 從文件中萃取有意義的資訊。
- 辨識文件中的相關章節。
- 準確摘要複雜文件。
- 理解視覺內容並與之互動。
- 從圖表與圖解中萃取資料。
- 描述圖片。
- 理解圖表與文字之間的關係。
- 提供脈絡更豐富、更準確的回應。

RAG Engine 的這些能力大幅提升了生成回應的品質。

## 支援的模型

下列模型支援 RAG Engine 的 LLM 解析器：

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)

## 支援的檔案類型

LLM 解析器支援下列檔案類型：

- `application/pdf`
- `image/png`
- `image/jpeg`
- `image/webp`
- `image/heic`
- `image/heif`

## 定價與配額

定價詳情請參閱 [Gemini Enterprise Agent Platform
定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

適用的配額請參閱[速率
配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#rate_quotas)。

LLM 解析器會呼叫 Gemini 模型來解析您的文件，這會產生額外費用，並向您的專案收費。費用可用下列公式粗略估算：

```
cost = number_of_document_files * average_pages_per_document *
(average_input_tokens * input_token_pricing_of_selected_model +
average_output_tokens * output_token_pricing_of_selected_model)
```

舉例來說，您有 1,000 個 PDF 檔案，每個 PDF 檔案有 50 頁。平均每頁 PDF 有 500 個 token，提示還需要額外的 100 個 token。平均輸出為 100 個 token。

> [!NOTE]
> **注意：** 本範例僅供教育用途，說明如何估算費用，並不反映您每次使用 LLM 解析器建立索引請求時實際支付的費用。

```
cost = 1,000 * 50 * (600 * 0.075 / 1M + 100 * 0.3 / 1M) = 3.75
```

費用為 $3.75。

## 啟用 `LlmParser` 匯入檔案

請將下列程式碼範例中使用的變數值換成您的值：

- **<var translate="no">PROJECT_ID</var>**：您的 Google Cloud 專案 ID。

- **<var translate="no">LOCATION</var>**：處理您請求的區域。

- **<var translate="no">RAG_CORPUS_RESOURCE</var>**：您的語料庫 ID。

- **<var translate="no">GCS_URI</var>**：您要匯入檔案的 Cloud Storage URI。

- **<var translate="no">GOOGLE_DRIVE_URI</var>**：您要匯入檔案的 Google Drive URI。

- **<var translate="no">MODEL_NAME</var>**：用於解析的模型資源名稱。

  格式：`projects/{project_id}/locations/{location}/publishers/google/models/{model_id}`

  > [!NOTE]
  > **注意：** Gemini 3.x 模型（例如 `gemini-3.8-flash`）僅在 `global`、`us` 與 `eu` 位置提供服務。Gemini 2.5 模型已淘汰，將於 2027 年 3 月 31 日停用。

- **<var translate="no">CUSTOM_PARSING_PROMPT</var>**：選填：由客戶設定、供 LLM 解析器解析文件時使用的自訂
  提示詞。

- **<var translate="no">MAX_PARSING_REQUESTS_PER_MIN</var>** ：選填：此工作每分鐘可向 Agent Platform 模型發出的請求
  數量上限。詳情請參閱 [Generative AI on
  Agent Platform 速率
  限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas) 與您專案的 [Quotas \& System
  Limits](https://console.cloud.google.com/iam-admin/quotas) 頁面，以設定
  適當的值。

### REST

```bash
  curl -X POST \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/RAG_CORPUS_RESOURCE/ragFiles:import" -d '{
    "import_rag_files_config": {
      "gcs_source": {
        "uris":  ["GCS_URI", "GOOGLE_DRIVE_URI"]
      },
      "rag_file_chunking_config": {
        "chunk_size": 512,
        "chunk_overlap": 102
      },
      "rag_file_parsing_config": {
        "llm_parser": {
          "model_name": "MODEL_NAME",
          "custom_parsing_prompt": "CUSTOM_PARSING_PROMPT"
          "max_parsing_requests_per_min": "MAX_PARSING_REQUESTS_PER_MIN"
        }
      }
    }
  }'
```

### Python

如要瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱[安裝
Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。
詳情請參閱 [Python API 參考
文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

```bash
  from vertexai import rag
  import vertexai

  PROJECT_ID = "PROJECT_ID"
  CORPUS_NAME = "RAG_CORPUS_RESOURCE"
  LOCATION = "LOCATION"
  MODEL_ID = "MODEL_ID"
  MODEL_NAME = "projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}"
  MAX_PARSING_REQUESTS_PER_MIN = MAX_PARSING_REQUESTS_PER_MIN # Optional
  CUSTOM_PARSING_PROMPT = "Your custom prompt" # Optional

  PATHS = ["https://drive.google.com/file/123", "gs://my_bucket/my_files_dir"]

  # Initialize Agent Platform API once per session
  vertexai.init(project={PROJECT_ID}, location={LOCATION})

  transformation_config = rag.TransformationConfig(
      chunking_config=rag.ChunkingConfig(
          chunk_size=1024, # Optional
          chunk_overlap=200, # Optional
      ),
  )

  llm_parser_config = rag.LlmParserConfig(
      model_name = MODEL_NAME,
      max_parsing_requests_per_min=MAX_PARSING_REQUESTS_PER_MIN, # Optional
      custom_parsing_prompt=CUSTOM_PARSING_PROMPT, # Optional
  )

  rag.import_files(
      CORPUS_NAME,
      PATHS,
      llm_parser=llm_parser_config,
      transformation_config=transformation_config,
  )
```

## 提示詞設計

Gemini Enterprise Agent Platform 上 RAG Engine 的 LLM 解析器使用預先定義並調校過的提示詞
來解析文件。不過，如果您有特殊文件，可能不適合使用通用提示詞，您可以在使用 API 時指定自訂
解析提示詞。當您請求 Gemini 解析
文件時，RAG Engine 會在您的預設
系統提示詞後附加一段提示詞。

### 提示詞範本表

為了協助解析文件，下表提供了一個提示詞範本
範例，引導您建立 RAG Engine 可用來解析文件的提示詞：

| **指示** | **範本陳述** | **範例** |
|---|---|---|
| 指定角色。 | You are a/an \[Specify the role, such as a factual data extractor or an information retriever\]. | You are an information retriever. |
| 指定工作。 | Extract \[Specify the type of information, such as factual statements, key data, or specific details\] from the \[Specify the document source, such as a document, text, article, image, table\]. | Extract key data from the sample.txt file. |
| 說明您希望 LLM 如何依據您的文件生成輸出。 | Present each fact in a \[Specify the output format, such as a structured list or text format\], and link to its \[Specify the source location, such as a page, paragraph, table, or row\]. | Present each fact in a structured list, and link to its sample page. |
| 強調 LLM 應著重的重點。 | Extract \[Specify the key data types, such as the names, dates, numbers, attributes, or relationships\] exactly as stated. | Extract names and dates. |
| 強調您希望 LLM 避免的事項。 | \[List the actions to avoid, such as analysis, interpretation, summarizing, inferring, or giving opinions\]. Extract only what the document explicitly says. | No giving opinions. Extract only what the document explicitly says. |

### 一般指引

撰寫要傳送給 LLM 解析器的提示詞時，請遵循下列指引。

- **具體（Specific）**：清楚定義工作，以及要萃取的資訊類型。
- **詳盡（Detailed）**：針對輸出格式、來源出處標示，以及不同資料結構的處理方式，提供詳細指示。
- **設限（Constraining）**：明確說明 AI 不應做的事，例如分析或詮釋。
- **清楚（Clear）**：使用清楚、指令式的語言。
- **結構化（Structured）**：使用編號清單或項目符號，有邏輯地組織指示，提升可讀性。

## 解析品質分析

下表列出客戶使用
Gemini Enterprise Agent Platform 上 RAG Engine 執行情境的結果。回饋顯示 LLM 解析器提升了
文件解析的品質。

| **情境** | **結果** |
|---|---|
| 跨投影片解析資訊並連結章節 | LLM 解析器成功將一張投影片上的章節標題，連結到後續投影片上呈現的詳細資訊。 |   |
| 理解表格並從中萃取資訊 | LLM 解析器正確地將大型表格中的欄與標題相互對應，以回答特定問題。 |
| 詮釋流程圖 | LLM 解析器能遵循流程圖的邏輯，萃取正確的動作順序與對應資訊。 |
| 從圖表中萃取資料 | LLM 解析器能詮釋不同類型的圖表（例如折線圖），並依據查詢萃取特定的資料點。 |
| 掌握標題與文字之間的關係 | LLM 解析器在提示詞的引導下，會留意標題結構，並能擷取與特定主題或章節相關的所有資訊。 |
| 透過提示詞工程克服 embedding 限制的潛力 | 雖然在某些使用情境中起初受限於 embedding 模型的限制，但進一步的實驗顯示，精心設計的 LLM 解析器提示詞有可能緩解這些問題，即使 embedding 模型本身難以理解語意，也能擷取正確資訊。 |

LLM 解析器強化了 LLM 理解文件脈絡並進行推理的能力，
進而帶來更準確、更完整的
回應。

## 擷取查詢

當您輸入一段要傳送給生成式 AI 模型的提示詞後，RAG 中的擷取
元件會搜尋其知識庫，找出與
查詢相關的資訊。如要進一步瞭解如何從
語料庫擷取 RAG 檔案，請參閱 [Method:
ragFiles.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.ragCorpora.ragFiles/get)。

## 後續步驟

- 如要進一步瞭解 Gemini Enterprise Agent Platform 上的 RAG Engine，請參閱
  [Gemini Enterprise Agent Platform 上的 RAG Engine 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。

- 如要進一步瞭解 Gemini Enterprise Agent Platform 上的 RAG Engine，請參閱
  下列參考文件：

  - [`GenerateContentResponse`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)

  - [`RagEngineConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagEngineConfig.md.txt)

  - [`RagChunk`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagChunk.md.txt)

  - [`RagContexts`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagContexts.md.txt)

  - [`RagFileTransformationConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig.md.txt)

  - [`RagQuery`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagQuery.md.txt)
