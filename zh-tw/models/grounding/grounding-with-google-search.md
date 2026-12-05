---
title: "使用 Google Search 接地"
original_title: "Grounding with Google Search"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search"
lastmod: "2026-12-04T23:20:07+00:00"
---

<br />

本頁說明如何使用 Google 搜尋引擎（運用公開網頁資料）的結果，為 Gemini 回應接地。此外也說明你的回應中包含的搜尋建議（Search Suggestions）。

## 使用 Google Search 接地

如果你想讓模型連結到世界知識、廣泛的主題範圍，或網際網路上的最新資訊，請使用 Google Search 接地。


**重要事項：** 如果你在回應中收到 Google Search Suggestions，該回應即為*接地結果（Grounded Result）*，受服務專屬條款之[服務條款](https://cloud.google.com/terms/service-terms)章節中的 Google Search 接地條款約束。若要使用 Google Search Suggestions，請參閱[使用 Google Search Suggestions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#use-google-search-suggestions)。

<br />

> [!NOTE]
> **給網頁發行者的注意事項：** Gemini Enterprise Agent Platform 上的 Google Search 接地，不會使用已禁止 Google-Extended 的網頁進行接地。網頁發行者可以[透過 robots.txt 檔案管理在 Google-Extended 中的納入設定](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-extended)。

如需進一步瞭解 Gemini Enterprise Agent Platform 中的模型接地，請參閱[接地總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)。

## 支援的模型

本節列出支援使用 Search 接地的模型。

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

## 支援的語言

如需支援語言清單，請參閱[語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#languages-gemini)。

## 使用 Google Search 接地

使用下列說明，將模型接地於公開網頁資料。

### 注意事項

- 顯示接地結果時，你必須顯示相關聯的 Search Suggestions。你可以依[定價](https://cloud.google.com/model-garden/pricing)頁面上的條件，選擇不顯示這些建議。如需詳細資訊，請參閱[使用 Google Search Suggestions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#use-google-search-suggestions)。

- 為了獲得理想結果，請使用 `1.0` 的 temperature。如需此設定的詳細資訊，請參閱模型參考資料中的 [Gemini API 請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference#request_body)。

- Google Search 接地每天有一百萬個接地提示詞（Grounding Prompts）的上限。如果你需要更多接地提示詞，請聯絡 [Google Cloud 支援](https://cloud.google.com/support-hub) 尋求協助。

- **工具組合：** Gemini API 不支援在同一個 `generateContent` 請求中，將搜尋工具（例如 `googleSearch`）與非搜尋工具（例如函式呼叫或 Gemini Enterprise Agent Platform RAG Engine 的 `retrieval` 工具）結合使用。只有當多個工具全都是搜尋工具時，才支援多個工具。

> [!IMPORTANT]
> **重要事項：** 如果你在回應中收到 Search Suggestions，該回應即為*接地結果*，受[服務專屬條款之服務條款章節](https://cloud.google.com/terms/service-terms)中的 Search 接地條款約束。如需使用 Google Search Suggestions 的詳細資訊，請參閱[使用 Search Suggestions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search#use-google-search-suggestions)。

搜尋結果可以使用經緯度座標，針對最終使用者的特定地理位置進行自訂。如需詳細資訊，請參閱 [Grounding API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding.md.txt)。

### Console

若要搭配 Agent Studio 使用 Google Search 接地，請按照下列步驟操作：

1. 在 Google Cloud 主控台中，前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)
2. 在側邊面板的 **Model settings** 下，前往 **Grounding** 區段，並開啟 **Google Search** 切換開關。
3. 在欄位中輸入你的提示詞，然後按一下 **Submit**。

<br />

<br />

你的提示詞回應現在會使用 Google Search 接地。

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

    from google import genai
    from google.genai.types import (
        GenerateContentConfig,
        GoogleSearch,
        HttpOptions,
        Tool,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="When is the next total solar eclipse in the United States?",
        config=GenerateContentConfig(
            tools=[
                # Use Google Search Tool
                Tool(
                    google_search=GoogleSearch(
                        # Optional: Domains to exclude from results
                        exclude_domains=["domain.com", "domain2.com"]
                    )
                )
            ],
        ),
    )

    print(response.text)
    # Example response:
    # 'The next total solar eclipse in the United States will occur on ...'

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步瞭解，請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // generateWithGoogleSearch shows how to generate text using Google Search.
    func generateWithGoogleSearch(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "When is the next total solar eclipse in the United States?"},
    		},
    			Role: genai.RoleUser},
    	}
    	config := &genai.GenerateContentConfig{
    		Tools: []*genai.Tool{
    			{GoogleSearch: &genai.GoogleSearch{ExcludeDomains: []string{"example.com", "example.org"}}},
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// The next total solar eclipse in the United States will occur on March 30, 2033, but it will only ...

    	return nil
    }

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


    import com.google.genai.Client;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.GoogleSearch;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Tool;

    public class ToolsGoogleSearchWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates content with Google Search tool
      public static String generateContent(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Create a GenerateContentConfig and set Google Search tool
          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder()
                  .tools(Tool.builder().googleSearch(GoogleSearch.builder().build()).build())
                  .build();

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId, "When is the next total solar eclipse in the United States?", contentConfig);

          System.out.print(response.text());
          // Example response:
          // The next total solar eclipse in the United States will occur on...
          return response.text();
        }
      }
    }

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

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function generateGoogleSearch(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: 'When is the next total solar eclipse in the United States?',
        config: {
          tools: [
            {
              googleSearch: {},
            },
          ],
        },
      });

      console.log(response.text);

      // Example response:
      //    'The next total solar eclipse in United States will occur on ...'

      return response.text;
    }

### REST


使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。若要使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 global。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：你的 Google Cloud 專案 ID。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：多模態模型的模型 ID。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要納入提示詞的文字指令。
- <var class="edit" scope="EXCLUDE_DOMAINS" translate="no">EXCLUDE_DOMAINS</var>：選用：不用於接地的網域清單。
- <var class="edit" scope="LATITUDE" translate="no">LATITUDE</var>：選用：最終使用者位置的緯度。例如，緯度 `37.7749` 代表舊金山。你可以使用 Google Maps 等服務或其他地理編碼工具取得經緯度座標。
- <var class="edit" scope="LONGITUDE" translate="no">LONGITUDE</var>：選用：最終使用者位置的經度。例如，經度 `-122.4194` 代表舊金山。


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
    "googleSearch": {
      "exclude_domains": [ "domain.com", "domain2.com" ]
    }
  }],
  "toolConfig": {
    "retrievalConfig": {
      "latLng": {
        "latitude": LATITUDE,
        "longitude": LONGITUDE
      }
    }
  },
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

你應該會收到類似以下的 JSON 回應：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The weather in Chicago this weekend, will be partly cloudy. The temperature will be between 49°F (9°C) and 55°F (13°C) on Saturday and between 51°F (11°C) and 56°F (13°C) on Sunday. There is a slight chance of rain on both days.\n"
          }
        ]
      },
      "finishReason": "STOP",
      "groundingMetadata": {
        "webSearchQueries": [
          "weather in Chicago this weekend"
        ],
        "searchEntryPoint": {
          "renderedContent": "..."
        },
        "groundingChunks": [
          {
            "web": {
              "uri": "https://www.google.com/search?q=weather+in+Chicago,+IL",
              "title": "Weather information for locality: Chicago, administrative_area: IL",
              "domain": "google.com"
            }
          },
          {
            "web": {
              "uri": "...",
              "title": "weatherbug.com",
              "domain": "weatherbug.com"
            }
          }
        ],
        "groundingSupports": [
          {
            "segment": {
              "startIndex": 85,
              "endIndex": 214,
              "text": "The temperature will be between 49°F (9°C) and 55°F (13°C) on Saturday and between 51°F (11°C) and 56°F (13°C) on Sunday."
            },
            "groundingChunkIndices": [
              0
            ],
            "confidenceScores": [
              0.8662828
            ]
          },
          {
            "segment": {
              "startIndex": 215,
              "endIndex": 261,
              "text": "There is a slight chance of rain on both days."
            },
            "groundingChunkIndices": [
              1,
              0
            ],
            "confidenceScores": [
              0.62836814,
              0.6488607
            ]
          }
        ],
        "retrievalMetadata": {}
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 10,
    "candidatesTokenCount": 98,
    "totalTokenCount": 108,
    "trafficType": "ON_DEMAND",
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 10
      }
    ],
    "candidatesTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 98
      }
    ]
  },
  "modelVersion": "gemini-2.0-flash",
  "createTime": "2025-05-19T14:42:55.000643Z",
  "responseId": "b0MraIMFoqnf-Q-D66G4BQ"
}
```

<br />

## 使用 Google 圖片搜尋接地

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

使用 Google 圖片搜尋接地可讓模型在產生圖片時，使用從 Google 圖片搜尋擷取的網頁圖片作為視覺脈絡。Google 圖片搜尋是既有 Google Search 接地工具中的一種新搜尋類型，與標準的 Google 網頁搜尋並存。使用 Google 圖片搜尋接地目前為[預覽版](https://cloud.google.com/products#product-launch-stages)，適用於 [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) 與 [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)。

### API 請求設定

若要啟用 Google 圖片搜尋，請在 API 請求中設定 `googleSearch` 工具，並在 `searchTypes` 物件中指定 `imageSearch`。你可以單獨使用 Google 圖片搜尋，或與 Google 網頁搜尋一起使用。

### REST


使用任何請求資料之前，請進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。若要使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#use_the_global_endpoint)，請從端點名稱中排除位置，並將資源的位置設定為 global。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：.
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：多模態模型的模型 ID。
- <var class="edit" scope="SEARCH_TERM" translate="no">SEARCH_TERM</var>：圖片的搜尋字詞。
HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```
請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
        "text": "SEARCH_TERM"
        }
      ]
    }
  ],
  "tools": [
    {
      "googleSearch": {
        "searchTypes": {
          "imageSearch": {},
          "webSearch": {}
        }
      }
    }
  ],
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID"
}
```
如要傳送請求，請選擇下列其中一種方式：

#### curl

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

#### PowerShell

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
你應該會收到成功狀態碼（2xx）與空白回應。

<br />

### 顯示規定

搭配 Google Search 接地使用 Google 圖片搜尋時，你必須遵守下列條件：

- **來源出處標示**：你必須以使用者能辨識為連結的方式，提供包含來源圖片的網頁（「包含頁面」，而非圖片檔案本身）的連結。

- **直接導覽**：如果你也選擇顯示來源圖片，你必須提供從來源圖片直接單擊前往其包含來源網頁的路徑。任何其他會延遲或抽象化最終使用者存取來源網頁的實作方式，包括但不限於多擊路徑或使用中介圖片檢視器，皆不允許。

### 回應

對於使用圖片搜尋的接地回應，API 會提供清楚的出處標示與中繼資料，將其輸出連結至已驗證的來源。`groundingMetadata` 物件包含下列欄位：

- **`imageSearchQueries`**：模型用於視覺脈絡的特定查詢（也稱為「圖片搜尋」）。

- **`groundingChunks`**：包含擷取結果的來源資訊。對於圖片來源，這些會以 `image` 區塊類型傳回為重新導向 URL。每個區塊在 `image` 物件中包含下列欄位：

  - **`sourceUri`**：用於出處標示的網頁 URL（也稱為「到達頁面」）。
  - **`imageUri`**：直接圖片 URL。
  - **`title`**：來源網頁的標題。
  - **`domain`**：來源網頁的網域。
- **`groundingSupports`**：提供將生成內容連結至其在區塊中相關引用來源的特定對應。

- **`searchEntryPoint`**：包含 Google Search 晶片，其中含有用於呈現 Google Search Suggestions 的合規 HTML 與 CSS。

下列範例顯示回應中的 `groundingMetadata` 結構：

```json
{
  "groundingMetadata": {
    "groundingChunks": [
      {
        "image": {
          "sourceUri": "EXAMPLE_SOURCE_URI",
          "imageUri": "EXAMPLE_IMAGE_URI",
          "title": "Example source title",
          "domain": "example.com"
        }
      }
    ],
    "imageSearchQueries": [
      "example search query"
    ]
  }
}
```

## 瞭解你的回應

如果你的模型提示詞透過 Agent Studio 或 API 成功使用 Google Search 接地，那麼回應就會包含帶有來源連結（網頁 URL）的中繼資料。不過，有幾種情況可能不會提供這類中繼資料，提示詞回應也不會接地。這些情況包括模型回應中來源相關性低或資訊不完整。

## 行內引用

行內引用會使用 API 傳回的結構化 `grounding_metadata`，將生成文字的特定片段連結至可驗證的來源。

這項功能支援所有接地方法，包括 Search、Google Maps，以及 Gemini Enterprise Agent Platform 上的 Agent Search，提供在你的應用程式中顯示準確互動式引用所需的精確來源詳細資訊。

```python
response = client.models.generate_content(
   model="gemini-3.5-flash",
   contents="Where will the next FIFA World Cup be held?",
   config=types.GenerateContentConfig(
       tools=[types.Tool(google_search=types.GoogleSearch())],
   ),
)

display(Markdown(response.text))
print(response.candidates[0].grounding_metadata.grounding_chunks)
display(HTML(response.candidates[0].grounding_metadata.search_entry_point.rendered_content))
```

輸出範例：

    ...

    Citations:
    Wikipedia. "2026 FIFA World Cup." Retrieved February 11, 2026. (https://en.wikipedia.org/wiki/2026_FIFA_World_Cup)
    US Soccer Players. "2026 FIFA World Cup FAQ --- Dates, Hosts, Tickets, Teams & More." (https://ussoccerplayers.com/2026-fifa-world-cup-faq)
    Holafly. "2026 World Cup host cities and countries: Full list of stadiums." (https://travel.holafly.com/esims/2026-world-cup-host-cities/)
    ...

## 接地支持

必須顯示接地支持，因為它能協助你驗證來自發行者的回應，並增加進一步學習的管道。

來自網頁來源回應的接地支持，應同時以行內與彙總方式顯示。例如，請參閱下圖，瞭解如何呈現的建議方式。

![接地支持範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/citations3.png)

## 使用替代搜尋引擎選項

使用 Google Search 接地時，客戶應用程式可以：

- 提供替代搜尋引擎選項、
- 將其他搜尋引擎設為預設選項、
- 顯示自有或第三方的搜尋建議或搜尋結果，前提是：任何非 Google 的結果都必須與 Google 的接地結果及 Search Suggestions 分開顯示，且顯示方式不得混淆使用者或暗示這些結果來自 Google。

## 優點

當你將 Google Search 接地作為工具使用時，可以完成下列需要規劃、推理與思考的複雜提示詞與工作流程：

- 你可以接地，協助確保回應奠基於最新且最準確的資訊。
- 你可以從網路擷取產物進行分析。
- 你可以找到相關的圖片、影片或其他媒體，協助多模態推理或任務產生。
- 你可以執行程式設計、技術疑難排解及其他專門任務。
- 你可以找到地區專屬資訊，或協助準確翻譯內容。
- 你可以找到相關網站進行瀏覽。

## 使用 Google Search Suggestions

當你收到附有接地結果的 Search Suggestions 時，你必須在正式環境與你的應用程式中顯示這些建議。你可以依[服務專屬條款](https://cloud.google.com/terms/service-terms)中的 Google Search 接地條款，以及[定價](https://cloud.google.com/model-garden/pricing)頁面上的條件，省略顯示。

當你顯示 Search Suggestions 時，你必須顯示接地回應中繼資料所包含的搜尋查詢。回應包含：

- **`"content"`**：LLM 產生的回應。
- **`"webSearchQueries"`**：要用於 Search Suggestions 的查詢。

例如，在下列程式碼片段中，Gemini 回應了一個 Search 接地提示詞，該提示詞詢問一種熱帶植物。

```json
"predictions": [
  {
    "content": "Monstera is a type of vine that thrives in bright indirect light...",
    "groundingMetadata": {
      "webSearchQueries": ["What's a monstera?"],
    }
  }
]
```

你可以採用這個輸出，並使用 Search Suggestions 加以顯示。

### Search Suggestions 的規定

當你顯示 Search Suggestions 時，適用下列規定：

| **規定** | **說明** |
|---|---|
| 應該做 | - 在遵守[顯示規定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt#display-requirements)的前提下，Search Suggestion 會完全依照所提供的樣貌顯示，不做任何變更。- 當你與 Search Suggestion 互動時，你會直接前往搜尋結果頁面（SRP）。 |
| 不應該做 | - 在使用者的點按與 SRP 顯示之間納入任何畫面或額外步驟。- 在 Search Suggestion 或相關聯的接地 LLM 回應旁邊，顯示任何其他搜尋結果或建議。 |

#### 顯示規定

顯示規定如下：

- 完全依照所提供的樣貌顯示 Search Suggestion，不要對顏色、字體或外觀做任何修改。確保 Search Suggestion 依照下列模擬圖（例如淺色與深色模式）所指定的方式呈現：

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/entrypoints-preview.png)

- 只要顯示接地回應，其對應的 Search Suggestion 就應保持可見。
- 在品牌方面，你必須嚴格遵循 Google 在[歡迎來到我們的品牌資源中心](https://about.google/brand-resource-center/)中，針對第三方使用 Google 品牌特徵的指南。
- 當你使用 Search 接地時，Search Suggestion 晶片會顯示。包含 Search Suggestions 晶片的欄位，必須與來自 LLM 的接地回應寬度相同。

#### 點按時的行為

當使用者點按晶片時，他們會直接前往該晶片所顯示搜尋字詞的搜尋結果頁面（SRP）。SRP 可以在你的應用程式內瀏覽器中開啟，或在獨立的瀏覽器應用程式中開啟。重要的是，不要以任何方式最小化、移除或遮擋 SRP 的顯示。下列動畫模擬圖說明了點按前往 SRP 的互動方式。

#### 點按時的行為

![app/desktop 範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/weather-chicago-3.gif)

### 實作 Search Suggestion 的程式碼

當你使用 API 將回應接地至搜尋時，模型回應會在 `renderedContent` 欄位中提供合規的 HTML 與 CSS 樣式，供你實作以在應用程式中顯示 Search Suggestions。

> [!NOTE]
> **注意：** API 回應中提供的 HTML 與 CSS 所提供的樣式，會自動配合你的裝置設定，依據你你所表示的 `@media(prefers-color-scheme)` 偏好，以淺色或深色模式顯示。

此外，Search Suggestions 以前稱為 *Search Entry Points*。雖然你可能會在某些 API 欄位中看到 Search Entry Points 的參照，但這兩個詞彙指的都是你會在 API 回應中收到的目前 Search Suggestions。

下列顯示了將回應接地至搜尋的 curl 使用範例：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent -d '{
    "contents": {
      "role": "user",
      "parts": {
        "text": "Why is the sky blue?"
      }
    },
    "tools": [
      {
        "googleSearch": {}
      }
    ]
  }'
```

## Gemini 3 的計費變更

當你在 Gemini 3 模型上使用 Google Search 接地時，計費會依 Gemini 產生並傳送至 Search 的每個搜尋查詢計算。單一提示詞可能會產生一或多個搜尋查詢。

### 範例

這個範例顯示一個使用者提示詞範例，以及可能被收費的搜尋查詢。

- 使用者提示詞：*Tell me about the life of Albert Einstein.*
- Gemini 可能會產生這些搜尋查詢：
  - Albert Einstein birth and early life education
  - Albert Einstein theory of relativity
  - Albert Einstein life in the US

在這個範例中，這三個搜尋查詢會被收費。

## 後續步驟

- 如需進一步瞭解接地，請參閱[接地總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)。
- 瞭解如何[傳送對話提示詞請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini)。
- 瞭解[負責任 AI 最佳做法與 Gemini Enterprise Agent Platform 安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai)。
