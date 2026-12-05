---
title: "使用 Vertex AI Search 進行接地"
original_title: "Grounding with Vertex AI Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search"
lastmod: "2026-12-04T23:19:01+00:00"
---

本頁說明如何使用您在
Agent Search 中的資料來接地回應。

## 將 Gemini 接地至您的資料

如果您想進行檢索增強生成（RAG），將模型連結至
您的網站資料或文件集，請使用[使用
Agent Search 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search#prerequisites)。

接地至您的資料最多支援 10 個 Agent Search
資料來源，並可與[使用
Google 搜尋進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search)結合使用。

## 支援的模型

本節列出支援使用您的資料進行接地的模型。

#### 點按展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 事前準備

在將模型輸出接地至您的資料之前，請先完成下列事項：

1. 在 Google Cloud 控制台中前往 **IAM** 頁面，搜尋
   `discoveryengine.servingConfigs.search` 權限，這是接地服務運作所必需的
   權限。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)

   如要取得使用 Agent Search 進行接地所需的
   權限，請管理員授予您下列
   IAM 角色：
   - 讀取所有 Discovery Engine 資源：**Discovery Engine
     Viewer**（`roles/discoveryengine.viewer`）。

   - 讀取及寫入所有 Discovery Engine 資源，並建立
     Agent Search 執行個體：**Discovery Engine Editor**
     （`roles/discoveryengine.editor`）。

   如需 IAM 的更多資訊，請參閱 [IAM 角色
   與權限](https://docs.cloud.google.com/gemini/enterprise/docs/access-control)。
2. [啟用 AI Applications](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt#enable) 並啟用 API。

3. [建立 AI Applications 資料來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt#create-data-store) 與
   應用程式。

   如需更多資訊，請參閱 [Agent Search 簡介](https://docs.cloud.google.com/generative-ai-app-builder/docs/enterprise-search-introduction)。

### 啟用 AI Applications

如要使用 Agent Search 接地回應，您必須依照下列步驟啟用
Agent Search 服務：

1. 在 Google Cloud 控制台中前往 **AI Applications** 頁面。

   [前往 AI Applications](https://console.cloud.google.com/gen-app-builder/engines)
2. 選用：查看[資料使用條款](https://cloud.google.com/retail/data-use-terms)。

AI Applications 可在 `global` 位置，或
`eu` 與 `us` 多區域中使用。如需進一步瞭解，請參閱 [AI Applications
位置](https://docs.cloud.google.com/generative-ai-app-builder/docs/locations#multi_regions)。

### 在 AI Applications 中建立資料存放區

如要在 AI Applications 中建立資料存放區，您可以選擇
使用網站資料或文件進行接地。

### 網站

1. 從 Google Cloud 控制台開啟[**建立資料
   存放區**](https://console.cloud.google.com/gen-app-builder/data-stores/create) 頁面。

2. 在 **Website Content** 方塊中，點按 **Select**。  
   **Specify the
   websites for your data store** 窗格隨即顯示。

3. 如果 **Advanced website indexing** 尚未勾選，請選取 **Advanced
   website indexing** 核取方塊將其開啟。  
   **Configure your data store**
   窗格隨即顯示。

4. 在 **Specify URL patterns to index** 區段中，執行下列操作：

   - 為 **Sites to include** 新增網址。
   - 選用：為 **Sites to exclude** 新增網址。
5. 點按 **Continue**。

6. 在 **Configure your data store** 窗格中，

   1. 從 **Location of your data store** 清單中選取值。
   2. 在 **Your data store name** 欄位中輸入名稱。系統會自動產生 ID。使用資料存放區生成接地回應時，請使用這個 ID。如需更多資訊，請參閱[使用您的資料存放區生成接地回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search#generate-grounded-responses-with-data-store)。
   3. 點按 **Create**。

### 文件

1. 從 Google Cloud 控制台開啟[**建立資料
   存放區**](https://console.cloud.google.com/gen-app-builder/data-stores/create) 頁面。

2. 在 **Cloud Storage** 方塊中，點按 **Select**。  
   **Import data from
   Cloud Storage** 窗格隨即顯示。

3. 在 **Unstructured documents (PDF, HTML, TXT and more)** 區段中，選取
   **Unstructured documents (PDF, HTML, TXT and more)**。

4. 選取 **Synchronization frequency** 選項。

5. 選取 **Select a folder or a file you want to import** 選項，並
   在欄位中輸入路徑。

6. 點按 **Continue**。  
   **Configure your data store** 窗格隨即顯示。

7. 在 **Configure your data store** 窗格中，

   1. 從 **Location of your data store** 清單中選取值。
   2. 在 **Your data store name** 欄位中輸入名稱。系統會產生 ID。
   3. 如要為文件選取剖析與分塊選項，請展開 **Document Processing Options** 區段。如需不同剖析器的更多資訊，請參閱[剖析
      文件](https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents#parsing)。
   4. 點按 **Create**。
8. 點按 **Create**。

## 使用您的資料存放區生成接地回應

請依照下列說明，使用您的資料對模型進行接地。最多
支援 10 個資料存放區。

如果您不知道自己的資料存放區 ID，請依照下列步驟操作：

1. 在 Google Cloud 控制台中前往 **AI Applications** 頁面，並
   在導覽選單中點按 **Data stores**。

   [前往 Data stores 頁面](https://console.cloud.google.com/gen-app-builder/data-stores)
2. 點按您的資料存放區名稱。

3. 在資料存放區的 **Data** 頁面中，取得資料存放區 ID。

### 控制台

如要透過 Google Cloud 控制台中的 Agent Studio，將模型輸出接地至 Agent Search，請依照下列步驟操作：

1. 在 Google Cloud 控制台中前往 **Agent Studio** 頁面。

   [前往
   Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 如要開啟接地，請依照下列步驟操作：
   1. 在側邊面板的 **Model settings** 下，選取您的模型。
   2. 前往 **Grounding** 區段，開啟 **Your data** 切換開關。設定窗格隨即顯示。
      1. 從下表中選取接地來源選項：

      | **接地選項** | **說明** | **輸入** |
      |---|---|---|
      | RAG Engine | 使用您的資料與自行組裝的元件進行接地。 | 如果您沒有語料庫，必須先建立一個。否則，請輸入您的語料庫。 |
      | Agent Search | 使用 Google 代管的搜尋引擎，以您的資料進行接地。 | 在 **Gemini Enterprise Agent Platform datastore path** 欄位中輸入您的路徑。 |
      | Elasticsearch | 使用 Elasticsearch 進行接地。 | 輸入下列資訊：1. 在 **Elasticsearch endpoint** 欄位中輸入值。2. 在 **Elasticsearch API Key** 欄位中輸入值。3. 在 **Elasticsearch index** 欄位中輸入值。4. 在 **Elasticsearch search template** 欄位中輸入值。 |

      2. 點按 **Save**。
3. 在欄位中輸入您的提示詞，然後點按 **Submit**。您的提示詞回應會以 Agent Search 進行接地。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

```python
from google import genai
from google.genai.types import (
    GenerateContentConfig,
    VertexAISearch,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your Agent Search data store details
DATASTORE_PATH = "projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID"

tool = Tool(
    retrieval=Retrieval(
        vertex_ai_search=VertexAISearch(
            datastore=DATASTORE_PATH
        )
    )
)

response = client.models.generate_content(
    model="gemini-2.5-flash",  # Or another supported model
    contents="What information can you find about topic X in the provided documents?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

如要使用 Agent Platform API 測試文字提示詞，請將 POST 請求傳送至
發布者模型端點。


在使用任何請求資料之前，
請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。如要使用 [`global`
  端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#global-endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：多模態模型的模型 ID。
- <var class="edit" scope="PROMPT" translate="no">PROMPT</var>：要傳送給模型的提示詞。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "PROMPT"
    }]
  }],
  "tools": [{
    "retrieval": {
      "vertexAiSearch": {
        "datastore": projects/PROJECT_ID/locations/global/collections/default_collection/dataStores/DATASTORE_ID
      }
    }
  }],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 使用者帳戶，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI 使用者帳戶。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "You can make an appointment on the website https://dmv.gov/"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        "..."
      ],
      "groundingMetadata": {
        "retrievalQueries": [
          "How to make appointment to renew driving license?"
        ],
        "groundingChunks": [
          {
            "retrievedContext": {
              "uri": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AXiHM.....QTN92V5ePQ==",
              "title": "dmv"
            }
          }
        ],
        "groundingSupport": [
          {
            "segment": {
              "startIndex": 25,
              "endIndex": 147
            },
            "segment_text": "ipsum lorem ...",
            "supportChunkIndices": [1, 2],
            "confidenceScore": [0.9541752, 0.97726375]
          },
          {
            "segment": {
              "startIndex": 294,
              "endIndex": 439
            },
            "segment_text": "ipsum lorem ...",
            "supportChunkIndices": [1],
            "confidenceScore": [0.9541752, 0.9325467]
          }
        ]
      }
    }
  ],
  "usageMetadata": {
    "..."
  }
}
```

<br />

## 瞭解您的回應

兩個 API 的回應都包含 LLM 生成的文字，稱為
*候選內容（candidate）*。如果您的模型提示詞成功接地至資料來源，
回應就會包含接地中繼資料，用以指出回應中源自您資料的
部分。不過，在某些情況下可能不會提供這類中繼資料，
提示詞回應也就不會經過接地。這些原因包括來源相關性低，或模型回應中的資訊不完整。

以下是輸出資料的細目：

- **Role**：指出接地答案的傳送者。由於回應一律包含接地文字，角色一律為 `model`。
- **Text**：LLM 生成的接地答案。
- **Grounding metadata**：接地來源的相關資訊，包含下列元素：
  - **Grounding chunks**：來自您的索引、用以佐證答案的結果清單。
  - **Grounding supports**：答案中特定主張的相關資訊，可用來顯示引用：
  - **Segment**：模型答案中由接地區塊佐證的部分。
  - **Grounding chunk index**：接地區塊清單中與此主張對應的接地區塊索引。
  - **Confidence scores**：介於 0 到 1 之間的數字，表示該主張在所提供的接地區塊集合中的接地程度。Gemini 2.5 及後續版本不提供此項。

## 後續步驟

- 如需瞭解如何傳送聊天提示詞請求，請參閱[多輪聊天](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 如需瞭解負責任 AI 的最佳做法與 Agent Platform 的安全篩選器，請參閱[安全最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
