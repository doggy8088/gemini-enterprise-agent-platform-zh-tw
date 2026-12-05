---
title: "使用脈絡快取"
original_title: "Use a context cache"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use"
lastmod: "2026-12-04T19:53:22+00:00"
---

您可以使用 REST API 或 Python SDK，在生成式 AI 應用程式中引用儲存在脈絡快取中的內容。在使用之前，您必須先
[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)。

您在程式碼中使用的脈絡快取物件包含下列屬性：

- `name`：脈絡快取的資源名稱。其格式為
  `projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID`。
  建立脈絡快取時，其資源名稱會在回應中傳回。專案編號是您專案的專屬識別碼。
  快取 ID 是您快取的 ID。在程式碼中指定脈絡快取時，您必須使用完整的脈絡快取資源名稱。以下範例說明如何在請求主體中指定快取內容的資源名稱：

  ```bash
  "cached_content": "projects/123456789012/locations/us-central1/123456789012345678"
  ```
- `model`：用於建立快取的模型資源名稱。
  其格式為
  `projects/PROJECT_NUMBER/locations/LOCATION/publishers/PUBLISHER_NAME/models/MODEL_ID`。

- `createTime`：一個 `Timestamp`，指定脈絡快取的建立時間。

- `updateTime`：一個 `Timestamp`，指定脈絡快取最近一次的更新時間。脈絡快取建立後、尚未更新之前，其 `createTime` 與 `updateTime` 相同。

- `expireTime`：一個 `Timestamp`，指定脈絡快取到期的時間。預設的 `expireTime` 為 `createTime` 後 60 分鐘。您可以為快取更新到期時間。詳情請參閱
  [更新脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt)。
  快取到期後會被標記為待刪除，您不應假設它還能使用或更新。如果您需要使用已到期的脈絡快取，您需要以適當的到期時間重新建立它。

## 脈絡快取的使用限制

如果下列功能已在建立脈絡快取時指定，您就不應在請求中再次指定它們：

- `GenerativeModel.system_instructions` 屬性。這個屬性用於在模型收到使用者指令之前，先向模型指定指令。詳情請參閱
  [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt)。

- `GenerativeModel.tool_config` 屬性。
  [`tool_config`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt) 屬性用於指定 Gemini 模型使用的工具，例如
  [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 功能所使用的工具。

- `GenerativeModel.tools` 屬性。`GenerativeModel.tools` 屬性用於指定函式，以建立函式呼叫應用程式。詳情請參閱
  [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。

## 使用脈絡快取的範例

以下說明如何使用脈絡快取。使用脈絡快取時，您無法指定下列屬性：

- `GenerativeModel.system_instructions`
- `GenerativeModel.tool_config`
- `GenerativeModel.tools`

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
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

    from google import genai
    from google.genai.types import GenerateContentConfig, HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    # Use content cache to generate text response
    # E.g cache_name = 'projects/.../locations/.../cachedContents/1111111111111111111'
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Summarize the pdfs",
        config=GenerateContentConfig(
            cached_content=cache_name,
        ),
    )
    print(response.text)
    # Example response
    #   The Gemini family of multimodal models from Google DeepMind demonstrates remarkable capabilities across various
    #   modalities, including image, audio, video, and text....

### Go

了解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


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

    // useContentCacheWithTxt shows how to use content cache to generate text content.
    func useContentCacheWithTxt(w io.Writer, cacheName string) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		"gemini-3.8-flash",
    		genai.Text("Summarize the pdfs"),
    		&genai.GenerateContentConfig{
    			CachedContent: cacheName,
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to use content cache to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// The provided research paper introduces Gemini 1.5 Pro, a multimodal model capable of recalling
    	// and reasoning over information from very long contexts (up to 10 million tokens).  Key findings include:
    	//
    	// * **Long Context Performance:**
    	// ...

    	return nil
    }

### Java

了解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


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
    import com.google.genai.types.HttpOptions;

    public class ContentCacheUseWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        // E.g cacheName = "projects/111111111111/locations/global/cachedContents/1111111111111111111"
        String cacheName = "your-cache-name";
        contentCacheUseWithText(modelId, cacheName);
      }

      // Shows how to generate text using cached content
      public static String contentCacheUseWithText(String modelId, String cacheName) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  "Summarize the pdfs",
                  GenerateContentConfig.builder().cachedContent(cacheName).build());

          System.out.println(response.text());
          // Example response
          // The Gemini family of multimodal models from Google DeepMind demonstrates remarkable
          // capabilities across various
          // modalities, including image, audio, video, and text....
          return response.text();
        }
      }
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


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

    async function useContentCache(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION,
      cacheName = 'example-cache'
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
        },
      });

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: 'Summarize the pdfs',
        config: {
          cachedContent: cacheName,
        },
      });

      console.log(response.text);

      return response.text;
    }
    // Example response
    //    The Gemini family of multimodal models from Google DeepMind demonstrates remarkable capabilities across various
    //    modalities, including image, audio, video, and text....

### REST


您可以使用 REST，透過 Agent Platform API 向發布者模型端點傳送 POST 請求，藉此在提示詞中使用脈絡快取。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)請求的區域。
- <var class="edit" scope="PROMPT_TEXT" translate="no">PROMPT_TEXT</var>：要提交給模型的文字提示詞。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "cachedContent": "projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID",
  "contents": [
      {"role":"user","parts":[{"text":"PROMPT_TEXT"}]}
  ],
  "generationConfig": {
      "maxOutputTokens": 8192,
      "temperature": 1,
      "topP": 0.95,
  },
  "safetySettings": [
      {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_HARASSMENT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      }
  ],
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "MODEL_RESPONSE"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.21866937,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.19946389
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "MEDIUM",
          "probabilityScore": 0.6880493,
          "severity": "HARM_SEVERITY_MEDIUM",
          "severityScore": 0.43374163
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.4442634,
          "severity": "HARM_SEVERITY_LOW",
          "severityScore": 0.37903354
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10502681,
          "severity": "HARM_SEVERITY_LOW",
          "severityScore": 0.28170192
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 55927,
    "candidatesTokenCount": 105,
    "totalTokenCount": 56032
  }
}
```

### curl 指令範例

```bash
LOCATION="us-central1"
MODEL_ID="gemini-3.5-flash"
PROJECT_ID="test-project"

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" -d \
'{
  "cachedContent": "projects/${PROJECT_NUMBER}/locations/${LOCATION}/cachedContents/${CACHE_ID}",
  "contents": [
      {"role":"user","parts":[{"text":"What are the benefits of exercise?"}]}
  ],
  "generationConfig": {
      "maxOutputTokens": 8192,
      "temperature": 1,
      "topP": 0.95,
  },
  "safetySettings": [
    {
      "category": "HARM_CATEGORY_HATE_SPEECH",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
      "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
      "category": "HARM_CATEGORY_HARASSMENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    }
  ],
}'
```

<br />

## 後續步驟

- 瞭解如何[更新脈絡快取的到期時間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt)。
- 瞭解如何[建立新的脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)。
- 瞭解如何[取得與 Google Cloud 專案相關聯的所有脈絡快取的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt)。
- 瞭解如何[刪除脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-delete.md.txt)。