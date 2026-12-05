---
title: "CountTokens API"
original_title: "CountTokens API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/count-tokens"
lastmod: "2026-12-04T06:09:51+00:00"
---

CountTokens API 會在向 Gemini API 傳送請求之前，計算輸入 token 的數量。

使用 CountTokens API 可避免請求超出模型的上下文視窗，並根據計費字元或 token 估算潛在費用。

CountTokens API 可以使用與 Gemini API 推論請求相同的 `contents` 參數。

## 支援的模型

#### 點按展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 參數清單

這個類別由兩個主要屬性組成：`role` 與 `parts`。`role` 屬性表示產生內容的個別對象，而 `parts` 屬性包含多個元素，每個元素代表訊息中的一段資料。

| 參數 ||
|---|---|
| `role` | Optional: `string` 建立訊息的實體身分。請將字串設為下列其中之一：- `user`：表示訊息是由真人傳送。例如使用者產生的訊息。- `model`：表示訊息是由模型產生。`model` 值用於在多輪對話期間，將模型的訊息插入對話中。對於非多輪對話，此欄位可留空或不設定。 |
| `parts` | `part` 由多個有序部分組成的清單，這些部分構成單一訊息。不同部分可能具有不同的 [IANA MIME types](https://www.iana.org/assignments/media-types/media-types.xml)。 |

#### `Part`

一種資料類型，包含多部分 `Content` 訊息中的媒體。

| 參數 ||
|---|---|
| `text` | Optional: `string` 文字提示詞或程式碼片段。 |
| `inline_data` | Optional: `Blob` 原始位元組形式的內嵌資料。 |
| `file_data` | Optional: `FileData` 儲存在檔案中的資料。 |

#### `Blob`

內容 blob。如有可能，請以文字而非原始位元組傳送。

| 參數 ||
|---|---|
| `mime_type` | `string` 資料的 [IANA MIME type](https://www.iana.org/assignments/media-types/media-types.xml)。 |
| `data` | `bytes` 原始位元組。 |

#### `FileData`

以 URI 為基礎的資料。

| 參數 ||
|---|---|
| `mime_type` | `string` 資料的 [IANA MIME type](https://www.iana.org/assignments/media-types/media-types.xml)。 |
| `file_uri` | `string` 儲存資料的檔案的 Cloud Storage URI。 |

#### `system_instruction`

這個欄位適用於使用者提供的 `system_instructions`。它與 `contents` 相同，但支援的內容類型有限。

| 參數 ||
|---|---|
| `role` | `string` 資料的 [IANA MIME type](https://www.iana.org/assignments/media-types/media-types.xml)。 系統會在內部忽略此欄位。 |
| `parts` | `Part` 僅限文字。使用者想傳遞給模型的指令。 |

#### `FunctionDeclaration`

依據 [OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)定義的函式宣告結構化表示法，代表模型可為其產生 JSON 輸入的函式。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。 |
| `description` | Optional: `string` 函式的說明與用途。 |
| `parameters` | Optional: `Schema` 以 OpenAPI JSON Schema Object 格式說明函式的參數：[OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)。 |
| `response` | Optional: `Schema` 以 OpenAPI JSON Schema Object 格式說明函式的輸出：[OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)。 |

## 範例

### 取得文字提示詞的 token 數量

本範例會計算單一文字提示詞的 token 數量：

### REST

如要使用 Agent Platform API 取得提示詞的 token 數量與計費字元數，請傳送 `POST` 請求至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要處理請求的區域。可用選項包括下列項目：**點按展開部分可用區域清單**
  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 您要使用的多模態模型的模型 ID。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>: 與內容相關的對話角色。即使在單輪使用案例中，也必須指定角色。可接受的值包括下列項目：
  - `USER`：指定由您傳送的內容。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>: 要加入提示詞的文字指令。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "ROLE",
    "parts": [{
      "text": "TEXT"
    }]
  }]
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "totalTokens": 31,
  "totalBillableCharacters": 96,
  "promptTokensDetails": [
    {
      "modality": "TEXT",
      "tokenCount": 31
    }
  ]
}
```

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
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.count_tokens(
        model="gemini-3.8-flash",
        contents="What's the highest mountain in Africa?",
    )
    print(response)
    # Example output:
    # total_tokens=9
    # cached_content_token_count=None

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

    // countWithTxt shows how to count tokens with text input.
    func countWithTxt(w io.Writer) error {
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
    			{Text: "What's the highest mountain in Africa?"},
    		}},
    	}

    	resp, err := client.Models.CountTokens(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	fmt.Fprintf(w, "Total: %d\nCached: %d\n", resp.TotalTokens, resp.CachedContentTokenCount)

    	// Example response:
    	// Total: 9
    	// Cached: 0

    	return nil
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

    async function countTokens(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const response = await client.models.countTokens({
        model: 'gemini-3.8-flash',
        contents: 'What is the highest mountain in Africa?',
      });

      console.log(response);

      return response.totalTokens;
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
    import com.google.genai.types.CountTokensResponse;
    import com.google.genai.types.HttpOptions;
    import java.util.Optional;

    public class CountTokensWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        countTokens(modelId);
      }

      // Counts tokens with text input
      public static Optional<Integer> countTokens(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          CountTokensResponse response =
              client.models.countTokens(modelId, "What's the highest mountain in Africa?", null);

          System.out.print(response);
          // Example response:
          // CountTokensResponse{totalTokens=Optional[9], cachedContentTokenCount=Optional.empty}
          return response.totalTokens();
        }
      }
    }

<br />

### 取得媒體提示詞的 token 數量

本範例會計算使用各種媒體類型的提示詞的 token 數量。

### REST

如要使用 Agent Platform API 取得提示詞的 token 數量與計費字元數，請傳送 `POST` 請求至發布者模型端點。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 要處理請求的區域。可用選項包括下列項目：**點按展開部分可用區域清單**
  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 您要使用的多模態模型的模型 ID。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>: 與內容相關的對話角色。即使在單輪使用案例中，也必須指定角色。可接受的值包括下列項目：
  - `USER`：指定由您傳送的內容。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>: 要加入提示詞的文字指令。
- <var class="edit" scope="FILE_URI" translate="no">FILE_URI</var>: 要加入提示詞的檔案 URI 或網址。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：**物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP 網址：**檔案網址必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 以上模型每個請求最多接受 3,000 張圖片與 PDF（合計）、1,000 個音訊檔案或 10 部影片（包含純文字檔案時，最多 6,500 個檔案）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 會將 HTTP 或 HTTPS 網址限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片網址：**YouTube 影片必須由您用來登入 Google Cloud 控制台的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片網址。

  指定 `fileURI` 時，也必須指定檔案的媒體類型 (`mimeType`)。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案網址。
- <var class="edit" scope="MIME_TYPE" translate="no">MIME_TYPE</var>: 在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列項目：**點按展開 MIME 類型**
  - `application/pdf`
  - `audio/mpeg`
  - `audio/mp3`
  - `audio/wav`
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `text/plain`
  - `video/mov`
  - `video/mpeg`
  - `video/mp4`
  - `video/mpg`
  - `video/avi`
  - `video/wmv`
  - `video/mpegps`
  - `video/flv`


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "ROLE",
    "parts": [
      {
        "file_data": {
          "file_uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT
      }
    ]
  }]
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:countTokens" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "totalTokens": 31,
  "totalBillableCharacters": 96,
  "promptTokensDetails": [
    {
      "modality": "TEXT","IMAGE"
      "tokenCount": 31
    }
  ]
}
```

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
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    contents = [
        Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
            mime_type="video/mp4",
        ),
        "Provide a description of the video.",
    ]

    response = client.models.count_tokens(
        model="gemini-3.8-flash",
        contents=contents,
    )
    print(response)
    # Example output:
    # total_tokens=16252 cached_content_token_count=None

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

    // countWithTxtAndVid shows how to count tokens with text and video inputs.
    func countWithTxtAndVid(w io.Writer) error {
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
    			{Text: "Provide a description of the video."},
    			{FileData: &genai.FileData{
    				FileURI:  "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
    				MIMEType: "video/mp4",
    			}},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.CountTokens(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	fmt.Fprintf(w, "Total: %d\nCached: %d\n", resp.TotalTokens, resp.CachedContentTokenCount)

    	// Example response:
    	// Total: 16252
    	// Cached: 0

    	return nil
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

    async function countTokens(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const video = {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/video/pixel8.mp4',
          mimeType: 'video/mp4',
        },
      };

      const response = await client.models.countTokens({
        model: 'gemini-3.8-flash',
        contents: [video, 'Provide a description of the video.'],
      });

      console.log(response);

      return response.totalTokens;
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
    import com.google.genai.types.Content;
    import com.google.genai.types.CountTokensResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;
    import java.util.List;
    import java.util.Optional;

    public class CountTokensWithTextAndVideo {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        countTokens(modelId);
      }

      // Counts tokens with text and video inputs
      public static Optional<Integer> countTokens(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          Content content =
              Content.fromParts(
                  Part.fromText("Provide a description of this video"),
                  Part.fromUri("gs://cloud-samples-data/generative-ai/video/pixel8.mp4", "video/mp4"));

          CountTokensResponse response = client.models.countTokens(modelId, List.of(content), null);

          System.out.print(response);
          // Example response:
          // CountTokensResponse{totalTokens=Optional[16707], cachedContentTokenCount=Optional.empty}
          return response.totalTokens();
        }
      }
    }

<br />

## 後續步驟

- 進一步瞭解如何[使用 Gemini API 生成內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference)。