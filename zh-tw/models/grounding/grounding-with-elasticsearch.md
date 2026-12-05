---
title: "使用 Elasticsearch 接地"
original_title: "Grounding with Elasticsearch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch"
lastmod: "2026-12-04T21:39:34+00:00"
---

本頁說明如何使用你的 Elasticsearch 執行個體，將回應接地於你的資料。

## 使用 Elasticsearch 為 Gemini 接地

[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)是指運用公開與私人資料集，提供脈絡與事實來為大型語言模型（LLM）的回應接地。透過使用 Elasticsearch 接地，你可以利用既有的 Elasticsearch 索引，提升 Gemini 輸出的品質與可靠性，減少幻覺，並協助確保回應與你的資料相關。如此一來，你就能建構強大的 RAG 應用程式，例如：

- 生成式搜尋摘要
- 運用企業資料的問答聊天機器人
- 以你的資料接地的代理程式

你一次最多可以將答案接地於 10 個資料來源。你也可以將使用 Elasticsearch 接地與[使用 Google Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)結合，讓模型連結到世界知識、廣泛的主題範圍，或網際網路上的最新資訊。

## 支援的模型

下列[支援使用 Elasticsearch 接地的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)僅支援文字輸入：

#### Click to expand supported models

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

## 在 Elasticsearch 中設定搜尋範本

本節說明如何使用你的 Elasticsearch 執行個體，將回應接地於儲存在該執行個體中的資料。

### 最佳做法

為了獲得最佳的接地回應，建立搜尋範本時請遵循下列原則：

- 只納入相關且有用的資料。例如在產品型錄中，指定圖片 URL 可能無助於 LLM 回答關於產品屬性的提示詞，除非提示詞特別要求 URL。同樣地，應避免輸出嵌入向量。

- 接地會移除與你的提示詞相關性低的 Elasticsearch 結果。你應該提供較多筆 Elasticsearch 結果，以擷取所有相關脈絡。

- 結果資料可以放在單一欄位中，也可以分散在多個欄位中。

### 範本範例

你可以使用自己的搜尋範本。不過，我們建議你搭配 Elasticsearch 接地使用通用的 kNN 搜尋範本。如需更多搜尋範本，請參閱 [GitHub 存放區](https://github.com/elastic/elasticsearch-labs/tree/main/supporting-blog-content/Cloud-Vertex-AI/search-templates)。

這個搭配 Gemini Enterprise Agent Platform 的語意搜尋是通用的 kNN 搜尋。

```json
    PUT _scripts/google-template-knn-multioutput
    {
      "script": {
        "lang": "mustache",
        "source": {
          "_source": {
            "excludes": [ "title_embedding", "description_embedding", "images"]
          },
            "size": "num_hits",
              "knn" : [
              {
                "field": "description_embedding",
                "k": 5,
                "num_candidates": 10,
                "query_vector_builder": {
                  "text_embedding": {
                    "model_id": "googlevertexai_embeddings_004",
                    "model_text": "query"
                  }
                },
                "boost": 0.4
              },
              {
                "field": "title_embedding",
                "k": 5,
                "num_candidates": 10,
                "query_vector_builder": {
                  "text_embedding": {
                    "model_id": "googlevertexai_embeddings_004",
                    "model_text": "query"
                }
              },
              "boost": 0.6
              }
              ]
        }
      }
    }
```

## 使用 Elasticsearch 產生接地回應

本節說明如何使用 Agent Platform API 為你的 LLM 回應接地。

### 事前準備

在使用 Elasticsearch 為 LLM 回應接地之前，你必須完成下列事項：

1. **啟用 Agent Platform API**：確保你的 Google Cloud 專案已啟用 Agent Platform API。

2. **安裝 Google Cloud CLI 並登入**：安裝並初始化 gcloud CLI [指令列工具](https://docs.cloud.google.com/sdk/docs/install)。

3. **Elasticsearch 設定**：使用你想用於接地的既有 Elasticsearch 叢集與索引。從你的 Elasticsearch 設定中取得下列資訊：

   - **Endpoint**：你的 Elasticsearch 叢集的 URL。
   - **Index Name**：你想搜尋的索引名稱，例如 *my-data-index*。
   - **API Key**：可存取你的 Elasticsearch 叢集的 API 金鑰。API 金鑰必須以 *ApiKey* 前置字串開頭。
4. **建立 Elasticsearch 搜尋範本**：使用 Elasticsearch 資料來源，其參照的[範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-elasticsearch.md.txt#sample-templates)會傳回用於接地的結果資料。

### 產生接地回應

### Console

若要在 Google Cloud 主控台中使用 Elasticsearch 接地，請按照下列步驟操作：

1. 前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 在側邊面板的 **Model settings** 下，前往 **Grounding** 區段，並開啟 **Your data** 切換開關。

3. 在設定窗格中，選取 **Elasticsearch**。

4. 在 **Elasticsearch endpoint** 欄位中輸入端點。

5. 在 **Elasticsearch API Key** 欄位中輸入 `ApiKey YOUR_API_KEY`。

6. 在 **Elasticsearch index** 欄位中輸入索引。

7. 在 **Elasticsearch search template** 欄位中輸入搜尋範本。

8. 拖動 **Number of hits** 滑桿，調整命中筆數。

9. 按一下 **Save**。

10. 輸入你的提示詞。

11. 按一下 **Submit**。

### 瞭解你的回應

如果你的模型提示詞透過 Agent Studio 或 API 成功接地至 Elasticsearch 資料存放區，那麼模型的回應就會包含帶有引用與來源內容的中繼資料。如果模型的回應中出現來源相關性低或資訊不完整的情況，則可能不會提供中繼資料，提示詞回應也不會接地。

### Python

#### Install

```
pip install --upgrade google-genai
```


如需進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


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
    Elasticsearch,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your Elasticsearch details
ELASTIC_SEARCH_ENDPOINT = "YOUR_ELASTICSEARCH_ENDPOINT"
ELASTIC_SEARCH_API_KEY = "YOUR_ELASTICSEARCH_API_KEY"
INDEX_NAME = "YOUR_INDEX_NAME"
SEARCH_TEMPLATE_NAME = "YOUR_SEARCH_TEMPLATE_NAME"
NUM_HITS = 5

tool = Tool(
    retrieval=Retrieval(
        external_api=Elasticsearch(
            api_spec="ELASTIC_SEARCH",
            endpoint=ELASTIC_SEARCH_ENDPOINT,
            api_auth={
                "apiKeyConfig": {
                    "apiKeyString": f"ApiKey {ELASTIC_SEARCH_API_KEY}"
                }
            },
            elastic_search_params={
                "index": INDEX_NAME,
                "searchTemplate": SEARCH_TEMPLATE_NAME,
                "numHits": NUM_HITS,
            },
        )
    )
)

response = client.models.generate_content(
    model="gemini-2.5-flash",  # Or another supported model
    contents="What are the main features of product X?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

若要傳送文字提示詞並使用 Elasticsearch 為其接地，請向 Agent Platform API 傳送 POST 請求。你至少必須提供請求主體。請務必進行下列替換：

- <var class="edit" scope="PROMPT" translate="no">PROMPT</var>：要接地的文字提示詞。
- <var class="edit" scope="ELASTIC_SEARCH_ENDPOINT" translate="no">ELASTIC_SEARCH_ENDPOINT</var>：要使用的 Elasticsearch 資源的絕對端點路徑。
- <var class="edit" scope="ELASTIC_SEARCH_API_KEY" translate="no">ELASTIC_SEARCH_API_KEY</var>：Elasticsearch 資料端點的 API 金鑰。
- <var class="edit" scope="INDEX_NAME" translate="no">INDEX_NAME</var>：用於接地的 Elasticsearch 索引名稱。
- <var class="edit" scope="SEARCH_TEMPLATE_NAME" translate="no">SEARCH_TEMPLATE_NAME</var>：用於接地的 Elasticsearch 搜尋範本。
- <var class="edit" scope="NUM_HITS" translate="no">NUM_HITS</var>：從 Elasticsearch 資料來源傳回並用於接地的結果筆數。

  HTTP 方法與 URL：

  ```bash
  POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
  ```

  請求 JSON 主體：

  ```json
    {
      "contents": [
        {
          "role": "user",
          "parts": [
            {
              "text": "PROMPT"
            }
          ]
        }
      ],
      "tools": [{
        "retrieval": {
          "externalApi": {
            "api_spec": "ELASTIC_SEARCH",
            "endpoint": "ELASTIC_SEARCH_ENDPOINT",
            "apiAuth": {
              "apiKeyConfig": {
                "apiKeyString": "ApiKey ELASTIC_SEARCH_API_KEY"
              }
            },
            "elasticSearchParams": {
              "index": "INDEX_NAME",
              "searchTemplate": "SEARCH_TEMPLATE_NAME",
              "numHits": "NUM_HITS",
            }
          }
        }
      }]
    }
  ```

如需其他 API 欄位（例如系統指令與多輪對話）的詳細資訊，請參閱[生成式 AI 入門指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide)。

#### 傳送 API 請求

你可以將請求主體儲存在名為 `request.json` 的檔案中。接著執行 POST API 請求，並進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。若要使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#use_the_global_endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 `global`。
- **<var translate="no">PROJECT_ID</var>**：你的 Google Cloud 專案 ID。如需專案 ID 的詳細資訊，請參閱[建立及管理專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- **<var translate="no">MODEL_ID</var>**：多模態模型的模型 ID。

```bash
  curl -X POST \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json; charset=utf-8" \
      -d @request.json \
  "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

你應該會收到類似以下的 JSON 回應：

```json
  {
    "candidates": [
      {
        "content": {
          "role": "model",
          "parts": [
            {
              "text": "Based on the information ..."
            }
          ]
        },
        "finishReason": "STOP",
        "safetyRatings": [ "..." ],
        "groundingMetadata": {
          "groundingChunks": [
            {
              "retrievedContext": {
                "text": "ipsum lorem ..."
              }
            },
            {...},
            {...},
          ],
          "groundingSupports": [
            {
              "segment": {
                "startIndex": 25,
                "endIndex": 147,
                "text": "ipsum lorem ..."
              },
              "groundingChunkIndices": [1,2],
              "confidenceScores": [0.6626542, 0.82018316],
            },
          ],
        },
      }
    ],
  }
```

### 瞭解你的回應

這兩個 API 的回應都包含 LLM 產生的文字，稱為*候選內容（candidate）*。如果你的模型提示詞成功接地至你的 Elasticsearch 資料來源，那麼回應就會包含接地中繼資料，指出回應中哪些部分源自你的 Elasticsearch 資料。不過，有幾種情況可能不會提供這類中繼資料，提示詞回應也不會接地。這些情況包括模型回應中來源相關性低或資訊不完整。

以下是輸出資料的明細：

- **Role**：指出接地答案的傳送者。由於回應一律包含接地文字，因此角色一律為 `model`。
- **Text**：LLM 產生的接地答案。
- **Grounding metadata**：關於接地來源的資訊，包含下列元素：
  - **Grounding chunks**：來自你的 Elasticsearch 索引、支持答案的結果清單。
  - **Grounding supports**：關於答案中特定主張的資訊，可用來顯示引用：
  - **Segment**：模型答案中由接地區塊佐證的部分。
  - **Grounding chunk index**：接地區塊清單中與此主張對應的接地區塊索引。
  - **Confidence scores**：介於 0 到 1 之間的數字，表示該主張在所提供的接地區塊集合中的接地程度。Gemini 2.5 Pro 與 Gemini 2.5 Flash 及後續版本不提供此項。

## 後續步驟

- 如需瞭解如何傳送對話提示詞請求，請參閱[多輪對話](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 如需瞭解負責任 AI 最佳做法與 Agent Platform 的安全篩選器，請參閱[安全最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
