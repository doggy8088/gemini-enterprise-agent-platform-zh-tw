---
title: "使用您的搜尋 API 進行接地"
original_title: "Grounding with Your Search API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api"
lastmod: "2026-12-04T21:38:00+00:00"
---

您可以透過使用您的搜尋 API 進行接地，將 Gemini 連結至您的外部資料來源。這讓您能使用任何搜尋服務作為 Gemini 的接地來源，協助確保回應是以您系統中最新、最相關的資訊為依據。這對未公開提供的企業專屬資料特別有用。

本頁說明如何設定及使用任何搜尋 API 搭配
Gemini 進行接地。

## 使用您的搜尋 API 進行接地的運作方式

當您使用自己的搜尋 API 進行接地時，Gemini 可以查詢您提供的
外部 API 端點。這讓 Gemini 能將您的自訂搜尋功能當作工具，強化其回應。由於模型能在需要時從您指定的資料來源尋找資訊，因此能實現更動態、更能感知情境的互動。

在生成請求期間，Gemini 可以帶著搜尋查詢呼叫
外部 API 端點。您的 API 接著應回傳相關的資料片段。Gemini 會使用這些片段作為事實依據，生成更準確、更扎實接地的回應。

您可以將使用您的搜尋 API 進行接地，與其他接地來源（例如 Google 搜尋）結合使用。單一生成請求最多支援 10 個接地
來源，以及多工具查詢，讓 Gemini 能運用不同的資訊來源，生成盡可能最佳的答案。

## 支援的模型

本節列出支援使用您的搜尋 API 進行接地的模型。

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

## 開始之前

如要使用您的搜尋 API 進行接地，請完成下列事項：

1. 確認您的 Google Cloud 專案已[啟用 Agent Platform API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com)。
2. 如果您打算依照詳細設定指南建立新的搜尋 API 端點，請確認您已[安裝並
   初始化 Google Cloud CLI](https://docs.cloud.google.com/sdk/docs/install)。

## 搜尋 API 需求

如要搭配 Gemini 使用您現有的搜尋基礎架構，您的 API 端點必須符合下列需求：

### API 結構定義

- **HTTP 方法**：`POST`
- **請求主體（由 Gemini 傳送至您的 API）**：

  ```json
  {
    "query": "the user's search query string"
  }
  ```
- **回應主體（由您的 API 傳送至 Gemini）**：物件組成的 JSON 陣列。每個
  物件代表一筆搜尋結果，且必須包含 snippet 與 uri 欄位。

  ```json
  [
    {
      "snippet": "A text snippet containing the answer or relevant information.",
      "uri": "A URI/URL linking to the source of the information, or a relevant identifier."
    },
    {
      "snippet": "Another piece of information.",
      "uri": "https://example.com/another-source"
    }
  ]
  ```

如果找不到結果，您的 API 端點應回傳空陣列。

### 驗證

使用您的搜尋 API 進行接地支援使用 API 金鑰，以保護您的 API 端點。Gemini 會將此 API 金鑰以名為 `key` 的查詢參數形式傳送。

## 搭配相容端點使用您的搜尋 API 進行接地

如果您已有符合結構定義與驗證需求的 API 端點，就可以直接在 Gemini API
呼叫中設定它。

### 設定 `externalApi` 工具

向 Gemini API 發出請求時，請在 tools
參數中加入為 `externalApi` 設定的檢索工具。主要欄位包括下列各項：

- **`api_spec: "SIMPLE_SEARCH"`**：這會告訴 Gemini 使用預先定義的輸入與輸出結構定義。
- **`endpoint`**：您的 API Gateway 端點完整網址，例如 `https://YOUR_GATEWAY_HOSTNAME/v0/search`。
- **`apiAuth.apiKeyConfig.apiKeyString`**：Gemini 用來向您的 API 驗證身分的 API 金鑰。Gemini 會將此金鑰以 `?key=<YOUR_API_KEY>` 的形式附加在端點網址後面。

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
      ExternalApi,
      Retrieval,
      Tool,
      HttpOptions,
  )

  client = genai.Client(http_options=HttpOptions(api_version="v1"))

  # Replace with your API details
  EXTERNAL_API_ENDPOINT = "YOUR_EXTERNAL_API_ENDPOINT"  # e.g., https://YOUR_GATEWAY_HOSTNAME/v0/search
  EXTERNAL_API_KEY = "YOUR_EXTERNAL_API_KEY"

  tool = Tool(
      retrieval=Retrieval(
          external_api=ExternalApi(
              api_spec="SIMPLE_SEARCH",
              endpoint=EXTERNAL_API_ENDPOINT,
              api_auth={
                  "apiKeyConfig": {
                      "apiKeyString": EXTERNAL_API_KEY
                  }
              }
          )
      )
  )

  response = client.models.generate_content(
      model="gemini-2.5-flash",  # Or another supported model
      contents="What can you tell me about product Y based on my API?", # Your query
      config=GenerateContentConfig(
          tools=[tool],
      ),
  )

  print(response.text)
```

### REST

在使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。如要使用 [global 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#use_the_global_endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 `global`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：相容 Gemini 模型的模型 ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="PROMPT" translate="no">PROMPT</var>：要包含在提示詞中的文字指示。
- <var class="edit" scope="EXTERNAL_API_ENDPOINT" translate="no">EXTERNAL_API_ENDPOINT</var>：Gemini 呼叫的、受保護的 API Gateway 端點完整網址，例如 `https://YOUR_GATEWAY_HOSTNAME/v0/search`。此端點必須遵守指定的 API 結構定義。
- <var class="edit" scope="EXTERNAL_API_KEY" translate="no">EXTERNAL_API_KEY</var>：您為
  API Gateway 產生並設定的 API 金鑰。Gemini 使用此金鑰向您的端點驗證身分。

  HTTP 方法與網址：

  ```bash
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
  ```

  請求 JSON 主體：

  ```json
    {
    "contents": [{
        "role": "user",
        "parts": [{
            "text": "PROMPT"
        }]
    }],
    "tools": [{
        "retrieval": {
          "externalApi": {
            "api_spec": "SIMPLE_SEARCH",
            "endpoint": "EXTERNAL_API_ENDPOINT",
            "apiAuth": {
              "apiKeyConfig": {
                "apiKeyString": "EXTERNAL_API_KEY"
              }
            }
          }
        }
    }]
  }
  ```

  如要傳送請求，請使用下列其中一個選項：

  ### curl

  下列指令假設您已透過執行
  gcloud CLI init 或 gcloud CLI auth login 登入
  gcloud CLI 使用者帳戶，或使用 Cloud Shell（會自動將您
  登入 gcloud CLI）。您可以執行
  gcloud CLI auth list 檢查目前使用中的帳戶。

  將請求主體儲存在名為 `request.json` 的檔案中，並執行
  下列指令：

  ```json
  curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d @request.json \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
  ```

  ### Powershell

  下列指令假設您已透過執行
  gcloud CLI init 或 gcloud CLI auth login 登入
  gcloud CLI 使用者帳戶。您可以執行 gcloud CLI auth list 檢查目前使用中的帳戶。

  將請求主體儲存在名為 `request.json` 的檔案中，並執行
  下列指令：

  ```json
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

  ```json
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
                "uri": "https://...",
                "snippet": "Snippet text about driving license renewal"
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

## 設定搜尋 API 端點

如果您沒有符合需求的現有 API 端點，本節將引導您使用 Cloud Functions 與
API Gateway 進行設定。

### 使用 Cloud Functions 建立外部 API 包裝函式

Cloud Function 可以充當中介，接收來自
Gemini 的查詢，向您現有的搜尋
基礎架構（例如資料庫、內部搜尋引擎或向量搜尋）發出適當的查詢，
然後將結果格式化為 Gemini 能理解的結構定義。

如需更多資訊，請參閱 [Cloud Run functions 文件](https://docs.cloud.google.com/functions/docs.md.txt)。

#### Cloud Function 設定範例（Python）

此範例使用寫死的產品清單進行示範。您需要
將資料擷取邏輯換成對您實際搜尋系統的呼叫。

1. `main.py`

   ```python
   import functions_framework
   import json
   from flask import jsonify

   @functions_framework.http
   def custom_search_wrapper(request):
       """
       HTTP Cloud Function to provide a minimal, fixed response for Gemini grounding.
       """
       if request.method != 'POST':
           return 'Only POST requests are accepted', 405

       request_json = request.get_json(silent=True)

       if not request_json or 'query' not in request_json:
           return jsonify({"error": "Invalid request. JSON body with 'query' field is required."}), 400

       user_query = request_json['query']
       print(f"Received query: '{user_query}'. Responding with fixed data.")

       # --- FIXED RESPONSE ---
       # This is a hardcoded response. In a real scenario, you would
       # use the 'user_query' to fetch relevant data.
       fixed_results = [
           {
               "snippet": "This is a fixed snippet from your custom Search API. The original query was: " + user_query,
               "uri": "https://example.com/docs/fixed-test-data"
           },
           {
               "snippet": "Another piece of fixed information to demonstrate the list format.",
               "uri": "https://example.com/another-fixed-source"
           }
       ]
       # --- END OF FIXED RESPONSE ---

       return jsonify(fixed_results)
   ```
2. `requirements.py`

   ```bash
   functions-framework>=3.0.0
   Flask>=2.0.0
   ```
3. 部署：前往包含 `main.py` 與
   `requirements.txt` 的目錄並執行：

   ```bash
   gcloud functions deploy custom_search_wrapper \
     --runtime python311 \
     --trigger-http \
     --entry-point custom_search_wrapper \
     --region YOUR_REGION \
     --allow-unauthenticated \
     --gen2
   ```
   - 將 YOUR_REGION 換成您選定的 Google Cloud 區域，例如 `us-central1`。
   - 指定 `--allow-unauthenticated` 是因為 API Gateway 會處理驗證。

   > [!IMPORTANT]
   > **重要事項：** 部署後的觸發網址格式為 `https://....run.app`。下一個步驟設定 API Gateway 時，請使用這個格式。

### 使用 API Gateway 與 API 金鑰保護 Cloud Functions

API Gateway 為您的
Cloud Functions 提供安全、代管的入口點，並讓您強制執行 API 金鑰驗證。

如需更多資訊，請參閱 [API Gateway 文件](https://docs.cloud.google.com/api-gateway/docs.md.txt)。

1. **建立 OpenAPI 規格（`openapi-spec.yaml`）**：此檔案定義
   API Gateway 如何公開您的 Cloud Functions。它
   指定閘道預期收到對 `/v0/search` 路徑的 `POST` 請求，
   並要求以名為 `key` 的查詢參數傳送 API 金鑰。

   ```bash
   swagger: '2.0'
   info:
     title: Custom Search API for Gemini Grounding
     description: Wraps an internal search function, secured by API Key for Gemini.
     version: 1.0.0
   schemes:
     - https
   produces:
     - application/json
   consumes:
     - application/json
   paths:
     /v0/search: # TODO: This will be part of API endpoint URL change if necessary
       post:
         summary: Custom search endpoint for Gemini
         operationId: customSearchForGemini # TODO: Change if needed
         x-google-backend:
           address: YOUR_CLOUD_FUNCTION_TRIGGER_URL # TODO: Replace with your Cloud Function trigger URL
         parameters:
           - name: body
             in: body
             required: true
             schema:
               type: object
               properties:
                 query:
                   type: string
         security:
           - api_key_query: []
         responses:
           '200':
             description: Search results
             schema:
               type: array
               items:
                 type: object
                 properties:
                   snippet:
                     type: string
                   uri:
                     type: string
           '400':
             description: Invalid request
           '401':
             description: Unauthorized (Missing or invalid API key)
           '500':
             description: Internal server error
   securityDefinitions:
     api_key_query:
       type: apiKey
       name: key # Gemini will send its API key using this query parameter name
       in: query
   ```

   > [!IMPORTANT]
   > **重要事項：** 將 `YOUR_CLOUD_FUNCTION_TRIGGER_URL` 換成您在部署 Cloud Functions 時記下的觸發網址。

2. **部署 API Gateway**：替換下列
   變數後，執行 gcloud CLI 指令：

   - **<var translate="no">YOUR_PROJECT_ID</var>**：您的 Google Cloud 專案 ID。
   - **<var translate="no">YOUR_REGION</var>**：您為 Cloud Functions 使用的 Google Cloud 區域，例如 `us-central1`。

   ```bash
   # 1. Create an API
   gcloud api-gateway apis create custom-search-gemini-api --project=YOUR_PROJECT_ID

   # 2. Create an API Config from your OpenAPI spec
   gcloud api-gateway api-configs create v1 \
     --api=custom-search-gemini-api \
     --openapi-spec=openapi-spec.yaml \
     --project=YOUR_PROJECT_ID \
     --display-name="Version 1"

   # 3. Create a Gateway
   gcloud api-gateway gateways create custom-search-gateway \
     --api=custom-search-gemini-api \
     --api-config=v1 \
     --location=YOUR_REGION \
     --project=YOUR_PROJECT_ID
   ```

   部署後，主機名稱（閘道網址）的格式如下：

   `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev`

   您可以使用主機名稱為
   Gemini 建構完整的端點網址。例如：

   `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev/v0/search`
3. **建立並限制 API 金鑰**：您必須建立一組 API 金鑰，
   供 Gemini 存取您的 API Gateway 端點。
   如需更多資訊，請參閱[管理 API 金鑰](https://docs.cloud.google.com/docs/authentication/api-keys.md.txt)。

   如要建立並限制 API 金鑰，請完成下列事項：
   1. 在 Google Cloud 控制台中前往 **API Gateway / Enable APIs** 頁面。

      [前往 **API Gateway API / Enable APIs**](https://console.cloud.google.com/api-gateway/enable_api)

      <br />

   2. 如果 API Gateway API 尚未啟用，請點按 **Launch**，然後點按
      **Enable**。

   3. 選取 **Credentials**。

   4. 點按 **Create credentials**，然後選取 **API key**。

   5. 點按 **Show key**，並複製產生的 API 金鑰。將金鑰儲存在
      安全的位置。此金鑰由 Gemini 使用。

   6. 點按 **Edit API key**，或點按金鑰名稱。

   7. 在 **API restrictions** 區段中，執行下列操作：

      1. 選取 **Restrict key** 選項。

      2. 選取您的 API Gateway 代管服務。它必須以您的 API
         命名，例如 `Custom Search API for Gemini Grounding API`。

      3. 如果金鑰未包含在內，或您打算使用此金鑰透過
         API 管理閘道，請確認已選取
         **API Gateway API**（`apigateway.googleapis.com`）。
         就接地而言，金鑰需要能存取由 API Gateway 代管的您的特定 API
         服務。

      > [!NOTE]
      > **注意：** 管理作業通常使用另一組金鑰或服務帳戶。

   8. 點按 **Save**。您的 API Gateway 端點已受到保護，
      當您使用 API Gateway 端點時，必須將 API
      金鑰以查詢參數形式傳遞。例如：

      `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev/v0/search?key=YOUR_GENERATED_API_KEY`

## 您的搜尋 API 的考量事項

請查看下列考量事項，協助您選擇搜尋 API：

- **片段品質**：您的 API 回傳的片段文字至關重要。它應該簡潔，但又要包含足夠資訊，讓 Gemini 能以此作為回應的事實依據。
- **延遲**：您的搜尋 API 應快速回應。API 的高延遲會增加 Gemini 的整體回應時間。
- **錯誤處理**：在您的 Cloud Functions 或搜尋 API 中實作穩健的錯誤處理。如果您的 API 經常出錯或逾時，會對 Gemini 生成接地回應的能力造成負面影響。

## 後續步驟

- [使用
  Search 進行接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search)。
