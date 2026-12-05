---
title: "接地"
original_title: "Grounding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding"
lastmod: "2026-12-04T00:47:42+00:00"
---

在生成式 AI 中，接地是將模型輸出連結至可驗證資訊來源的能力。如果您讓模型存取特定資料來源，接地會將其輸出繫於這些資料，降低虛構內容的機率。

使用 Gemini Enterprise Agent Platform，您可以透過下列方式為模型輸出接地：

- 使用 Google Search 接地：以公開網路資料為模型接地。
- 使用 Google Maps 接地：以 Google Maps 的地理空間資料為模型接地。
- 接地至您的資料：以 Agent Search 資料存放區中的資料為模型接地。

> [!IMPORTANT]
> **重要事項：**Gemini API 不支援在同一個 `generateContent` 請求中結合搜尋工具（例如 `googleSearch`）與非搜尋工具（例如 Gemini Enterprise Agent Platform RAG Engine 的 `retrieval` 工具或自訂函式宣告）。只有在所有工具皆為搜尋工具時，才支援在單一請求中使用多個工具。

如需進一步瞭解接地，請參閱[接地總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)。

## 支援的模型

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

## 參數清單

實作詳情請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/grounding.md.txt#examples)。

#### `googleSearch`

使用 Google Search 的公開網路資料接地回應。

#### `googleMaps`

使用 Google Maps 的公開地理空間資料接地回應。

API 輸入包含下列參數：

| 輸入參數 ||
|---|---|
| `enable_widget` | Required: `boolean` 可設為 `true` 或 `false` 的旗標。值為 `true` 時，會使用 API 回應傳回 token，您可將該 token 用於 Google Maps 內容小工具使用者介面。 |

API 回應結構包含下列參數：

| 回應參數 |||
|---|---|---|
| `grounding_metadata` | Required: `Object` 包含接地資訊的主要欄位。 | - **`grounding_support`**: 表示接地支援程度的子欄位。 - **`grounding_chunks.maps`**: 包含用於產生接地回應的地點來源的子欄位。 - **`place_answer_sources.review_snippets`** : `grounding_chunks.maps` 中的子欄位，會在使用地點答案回答查詢時出現。地點答案會使用使用者評論等資料，提供特定地點更深入的上下文資訊。地點答案由使用者評論等來源清單佐證。 |

#### 屬性

地點或使用者評論來源具有下列屬性：

| 屬性 ||
|---|---|
| `title` | Required: `Object` 來源的標題。 |
| `uri` | Required: `string` 連結至來源的 URI。 |
| `place_id` | Required: `string` 地點的專屬識別碼。 |
| `review_id` | Required: `string` 評論的專屬識別碼。 |

#### `retrieval`

使用 Agent Search 做為資料存放區的私人資料接地回應。定義模型可呼叫以存取外部知識的檢索工具。

| 參數 ||
|---|---|
| `vertexAiSearch` | Required: `VertexAISearch` 使用 Agent Search 資料來源接地。 |

#### `VertexAISearch`

| 參數 ||
|---|---|
| `datastore` | Required: `string` Agent Search 的完整資料存放區資源 ID，格式如下：`projects/{project}/locations/{location}/collections/default_collection/dataStores/{datastore}` |

## 範例

本節提供使用 Google Search 以公開網路資料接地回應，以及使用 Agent Search 以私人資料接地回應的範例。

### 使用 Google Search 以公開網路資料接地回應

使用 Google Search 公開資料接地回應。請在請求中加入 `google_search_retrieval` 工具。不需要其他參數。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以將 Google Gen AI SDK 與 Vertex AI 搭配使用：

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


詳情請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以將 Google Gen AI SDK 與 Vertex AI 搭配使用：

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


詳情請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以將 Google Gen AI SDK 與 Vertex AI 搭配使用：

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

#### 安裝

```
npm install @google/genai
```


詳情請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以將 Google Gen AI SDK 與 Vertex AI 搭配使用：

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

<br />

### 使用 Agent Search 以私人資料接地回應

使用 Agent Search 資料存放區的資料接地回應。
詳情請參閱 [Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs.md.txt)。

使用私人資料接地回應之前，請先[建立資料存放區](https://docs.cloud.google.com/generative-ai-app-builder/docs/create-data-store-es.md.txt)和[搜尋應用程式](https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es.md.txt)。

警告：目前這個「grounding」介面不支援 Agent Search 的「chunk mode」。

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import (
        GenerateContentConfig,
        HttpOptions,
        Retrieval,
        Tool,
        VertexAISearch,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Load Data Store ID from Vertex AI Search
    # datastore = "projects/111111111111/locations/global/collections/default_collection/dataStores/data-store-id"

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="How do I make an appointment to renew my driver's license?",
        config=GenerateContentConfig(
            tools=[
                # Use Vertex AI Search Tool
                Tool(
                    retrieval=Retrieval(
                        vertex_ai_search=VertexAISearch(
                            datastore=datastore,
                        )
                    )
                )
            ],
        ),
    )

    print(response.text)
    # Example response:
    # 'The process for making an appointment to renew your driver's license varies depending on your location. To provide you with the most accurate instructions...'

## 後續步驟

如需詳細文件，請參閱下列內容：

- [接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)
- [使用 Gemini API 生成內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference)