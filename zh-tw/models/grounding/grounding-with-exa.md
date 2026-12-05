---
title: "使用 Exa 接地"
original_title: "Grounding with Exa"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa"
lastmod: "2026-12-04T21:39:16+00:00"
---

[Exa](https://exa.ai/) 提供搜尋 API，可存取已針對大型語言模型回應接地最佳化的公開網頁資料。本頁說明如何使用 Exa 為 Gemini 回應接地。

在 Gemini Enterprise Agent Platform 上使用 Exa 網頁搜尋接地，是一項獨立產品（Separate Offering，如你的 Google Cloud 協議所定義），可將 Gemini 模型連結至 [Exa 搜尋 API](https://exa.ai/docs/reference/search-api-guide) 所提供的公開網頁資料。

> [!NOTE]
> **注意：** 對網頁發行者而言，Gemini Enterprise Agent Platform 上的 Exa 接地會尊重「noindex」標籤等退出訊號。網頁發行者可依照 [Exa 文件](https://exa.ai/docs/reference/faqs#does-exa-have-a-crawler) 中的說明，管理自己的退出偏好設定。

## 使用案例

使用 Exa 接地可讓模型存取新鮮且相關的網頁資料，進而提升準確度並減少幻覺。常見的使用案例包括：

- **一般代理程式與聊天機器人**：擷取最新資訊，產生更可靠的答案。
- **研究代理程式**：跨多個來源進行深入的網頁研究。
- **程式設計代理程式**：擷取最新的程式碼片段、文件與技術參考資料。
- **語音代理程式**：透過網頁擷取支援即時、低延遲的語音互動。
- **垂直領域專用代理程式**：擷取針對特定產業或知識垂直領域的最新領域專屬資訊。
- **資料擴充**：以目前的網頁脈絡與中繼資料擴充內部資料集。
- **自動化工作流程**：定期收集新聞、人物、公司或其他經常更新的資料，供內部或正式環境工作流程使用。

**範例**

*誰贏得了 2026 年超級盃？*

| 未接地 | 已接地 |
|---|---|
| 我無法告訴你誰贏得了 2026 年超級盃，因為該賽事尚未舉行。 | 西雅圖海鷹隊於 2026 年 2 月 8 日贏得第 LX 屆超級盃，以 29-13 的最終比分擊敗新英格蘭愛國者隊。**來源：** domain1.com、domain2.com、... |

## 支援的模型

本節列出支援使用 Exa 網頁搜尋接地的模型。

#### Click to expand supported models

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 事前準備

若要使用 Exa 接地，你需要從 [Exa 的網站](https://exa.ai/docs/reference/search-api-guide) 取得 API 金鑰。此 API 金鑰會用於你傳送給 Gemini 的請求中。

## 使用 Exa 為 Gemini 回應接地

使用 Google Gen AI SDK 或 REST API，向 Gemini 請求接地回應。為了獲得最佳效能，除非你確實需要非預設值，否則建議選用參數使用預設設定。

執行範例之前，請先完成[事前準備](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa.md.txt#before-you-begin)，包括取得 Exa API 金鑰。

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

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa.md.txt#supported-models)的 ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：你用於 Exa 網頁搜尋的 API 金鑰。
- <var class="edit" scope="SEARCH_TYPE" translate="no">SEARCH_TYPE</var>：選用：要執行的 Exa 搜尋類型。支援的值為 `fast` 與 `instant`。預設為 `fast`，可提供全面的結果並降低延遲，適合面向使用者的搜尋與互動式工作流程。若體驗需要最低延遲（例如聊天、語音代理程式與自動完成），請使用 `instant`；它會優先考量速度而非搜尋深度，將回應時間降到最低。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從搜尋結果中排除的網域清單。若有指定，這些網域不會傳回任何結果。若要排除多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入搜尋的網域清單。若有指定，結果只會來自這些網域。若要納入多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="MAX_CHARACTERS" translate="no">MAX_CHARACTERS</var>：選用：重點摘要要傳回的字元數上限。控制每個 URL 傳回的重點摘要文字總長度。
- <var class="edit" scope="NUM_RESULTS" translate="no">NUM_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `5`。

<br />

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="MODEL_ID",
    contents="TEXT",
    config=types.GenerateContentConfig(
        tools=[
            types.Tool(
                exa_ai_search=types.ToolExaAiSearch(
                    # Required. Your API key for Exa web search.
                    api_key="API_KEY",
                    # Optional. Customize the search. Click a placeholder to
                    # enter a value, or remove the line to accept the default.
                    custom_configs={
                        "type": "SEARCH_TYPE",
                        "excludeDomains": ["EXCLUDE_DOMAINS"],
                        "includeDomains": ["INCLUDE_DOMAINS"],
                        "contents": {
                            "highlights": {
                                "maxCharacters": MAX_CHARACTERS,
                            },
                        },
                        "numResults": NUM_RESULTS,
                    },
                )
            )
        ],
    ),
)

print(response.text)

# The grounding metadata contains the web sources used to ground the response.
print(response.candidates[0].grounding_metadata.grounding_chunks)
```

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步瞭解，請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa.md.txt#supported-models)的 ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：你用於 Exa 網頁搜尋的 API 金鑰。
- <var class="edit" scope="SEARCH_TYPE" translate="no">SEARCH_TYPE</var>：選用：要執行的 Exa 搜尋類型。支援的值為 `fast` 與 `instant`。預設為 `fast`，可提供全面的結果並降低延遲，適合面向使用者的搜尋與互動式工作流程。若體驗需要最低延遲（例如聊天、語音代理程式與自動完成），請使用 `instant`；它會優先考量速度而非搜尋深度，將回應時間降到最低。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從搜尋結果中排除的網域清單。若有指定，這些網域不會傳回任何結果。若要排除多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入搜尋的網域清單。若有指定，結果只會來自這些網域。若要納入多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="MAX_CHARACTERS" translate="no">MAX_CHARACTERS</var>：選用：重點摘要要傳回的字元數上限。控制每個 URL 傳回的重點摘要文字總長度。
- <var class="edit" scope="NUM_RESULTS" translate="no">NUM_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `5`。

<br />

```java
import com.google.genai.Client;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.Tool;
import com.google.genai.types.ToolExaAiSearch;
import java.util.List;
import java.util.Map;

public class ExaGroundingSample {
  public static void main(String[] args) {
    try (Client client = Client.builder().build()) {

      GenerateContentConfig config =
          GenerateContentConfig.builder()
              .tools(
                  Tool.builder()
                      .exaAiSearch(
                          ToolExaAiSearch.builder()
                              // Required. Your API key for Exa web search.
                              .apiKey("API_KEY")
                              // Optional. Customize the search. Click a
                              // placeholder to enter a value, or remove the
                              // entry to accept the default.
                              .customConfigs(
                                  Map.of(
                                      "type", "SEARCH_TYPE",
                                      "excludeDomains",
                                      List.of("EXCLUDE_DOMAINS"),
                                      "includeDomains",
                                      List.of("INCLUDE_DOMAINS"),
                                      "contents",
                                      Map.of(
                                          "highlights",
                                          Map.of(
                                              "maxCharacters",
                                              MAX_CHARACTERS)),
                                      "numResults", NUM_RESULTS))
                              .build())
                      .build())
              .build();

      GenerateContentResponse response =
          client.models.generateContent(
              "MODEL_ID", "TEXT", config);

      System.out.println(response.text());

      // The grounding metadata contains the web sources used to ground the response.
      System.out.println(
          response.candidates().get().get(0).groundingMetadata().get().groundingChunks().get());
    }
  }
}
```

### Node.js

#### Install

```
npm install @google/genai
```


如需進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

執行範例之前，請進行下列替換：

- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的[支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-exa.md.txt#supported-models)的 ID，例如 `gemini-2.5-flash`。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：你用於 Exa 網頁搜尋的 API 金鑰。
- <var class="edit" scope="SEARCH_TYPE" translate="no">SEARCH_TYPE</var>：選用：要執行的 Exa 搜尋類型。支援的值為 `fast` 與 `instant`。預設為 `fast`，可提供全面的結果並降低延遲，適合面向使用者的搜尋與互動式工作流程。若體驗需要最低延遲（例如聊天、語音代理程式與自動完成），請使用 `instant`；它會優先考量速度而非搜尋深度，將回應時間降到最低。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從搜尋結果中排除的網域清單。若有指定，這些網域不會傳回任何結果。若要排除多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入搜尋的網域清單。若有指定，結果只會來自這些網域。若要納入多個網域，請將每個網域以獨立的引號字串加入清單（例如 `["example.com", "example.net"]`）。最多可指定 1200 個網域。
- <var class="edit" scope="MAX_CHARACTERS" translate="no">MAX_CHARACTERS</var>：選用：重點摘要要傳回的字元數上限。控制每個 URL 傳回的重點摘要文字總長度。
- <var class="edit" scope="NUM_RESULTS" translate="no">NUM_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `5`。

<br />

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});

const response = await ai.models.generateContent({
  model: 'MODEL_ID',
  contents: 'TEXT',
  config: {
    tools: [
      {
        exaAiSearch: {
          // Required. Your API key for Exa web search.
          apiKey: 'API_KEY',
          // Optional. Customize the search. Click a placeholder to enter a
          // value, or remove the line to accept the default.
          customConfigs: {
            type: 'SEARCH_TYPE',
            excludeDomains: ['EXCLUDE_DOMAINS'],
            includeDomains: ['INCLUDE_DOMAINS'],
            contents: {
              highlights: {
                maxCharacters: MAX_CHARACTERS,
              },
            },
            numResults: NUM_RESULTS,
          },
        },
      },
    ],
  },
});

console.log(response.text);

// The grounding metadata contains the web sources used to ground the response.
console.log(response.candidates[0].groundingMetadata.groundingChunks);
```

### REST


使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。若要使用全域端點，請從端點名稱中排除位置，並將資源的位置設定為 \`global\`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：要使用的模型 ID。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要傳送給模型的文字提示詞。
- <var class="edit" scope="API_KEY" translate="no">API_KEY</var>：你用於 Exa 網頁搜尋的 API 金鑰。
- <var class="edit" scope="SEARCH_TYPE" translate="no">SEARCH_TYPE</var>：選用：要執行的 Exa 搜尋類型。支援的值為 `fast` 與 `instant`。預設為 `fast`，可提供全面的結果並降低延遲，適合面向使用者的搜尋與互動式工作流程。若體驗需要最低延遲（例如聊天、語音代理程式與自動完成），請使用 `instant`；它會優先考量速度而非搜尋深度，將回應時間降到最低。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：要從搜尋結果中排除的網域清單。若有指定，這些網域將不會傳回任何結果。最多可指定 1200 個網域。
- <var class="edit" scope="INCLUDE_DOMAINS" translate="no">INCLUDE_DOMAINS</var>：選用：要納入搜尋的網域清單。若有指定，結果只會來自這些網域。最多可指定 1200 個網域。
- <var class="edit" scope="MAX_CHARACTERS" translate="no">MAX_CHARACTERS</var>：選用：重點摘要要傳回的字元數上限。控制每個 URL 傳回的重點摘要文字總長度。
- <var class="edit" scope="NUM_RESULTS" translate="no">NUM_RESULTS</var>：選用：用於接地的搜尋結果數量上限。若未指定，預設為 `5`。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "TEXT"
    }]
  }],
  "tools": [{
    "exaAiSearch": {
        "api_key": "API_KEY",
        "customConfigs": {
            "type": "SEARCH_TYPE",
            "excludeDomains": ["EXCLUDE_DOMAINS"],
            "includeDomains": ["INCLUDE_DOMAINS"],
            "contents": {
                "highlights": {
                    "maxCharacters": MAX_CHARACTERS
                }
            },
            "numResults": NUM_RESULTS
        }
    }
}],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動將你登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設你已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。你可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

你應該會收到類似以下的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The Seattle Seahawks won Super Bowl LX on February 8, 2026, defeating the New England Patriots with a final score of 29-13."
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "webSearchQueries": [
          "who won the last super bowl"
        ],
        "groundingChunks": [
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LX",
              "domain": "domain.com"
            }
          },
          {
            "web": {
              "uri": "https://...",
              "title": "Super Bowl LX Results",
              "domain": "domain.com"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "endIndex": 125,
              "text": "The Seattle Seahawks won Super Bowl LX on February 8, 2026, defeating the New England Patriots with a final score of 29-13."
            },
            "groundingChunkIndices": [
              0,
              1
            ]
          }
        ]
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 33,
    "candidatesTokenCount": 106,
    "totalTokenCount": 284,
    "billablePromptUsage": {
      "textCount": 142
    },
    "trafficType": "ON_DEMAND",
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 33
      }
    ],
    "candidatesTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 106
      }
    ],
    "toolUsePromptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 39
      }
    ],
    "toolUsePromptTokenCount": 39,
    "thoughtsTokenCount": 106
  },
  "modelVersion": "MODEL_VERSION",
  "createTime": "CREATE_TIME",
  "responseId": "RESPONSE_ID"
}
```

## 配額

預設配額為每分鐘 200 個提示詞。如果你需要提高速率限制，請聯絡 [support@exa.ai](mailto:support@exa.ai) 與你的 Google 客戶團隊，說明你的使用案例與需求。

## 計費

使用 Exa 接地會產生下列費用：

- **Gemini token 用量**：提示詞 token、思考 token、輸出 token。如需詳細資訊，請參閱[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。
- **Gemini 的以你的資料接地**：如需詳細資訊，請參閱[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。
- **Exa 搜尋 API 的使用定價**：如需詳細資訊，請參閱 [Exa 的定價頁面](https://exa.ai/pricing)。
