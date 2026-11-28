---
title: "建立脈絡快取"
original_title: "Create a context cache"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用脈絡快取之前，您必須先建立它。您建立的脈絡快取包含大量資料，可用於向 Gemini 模型發出的多個請求。快取內容會儲存在您提出建立快取請求的區域。

快取內容可以是 Gemini 多模態模型支援的任何 MIME 類型。例如，您可以快取大量文字、音訊或影片。您也可以指定多個要快取的檔案。詳情請參閱下列頁面：

- [圖片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)
- [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt)
- [音訊理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt)

您可以使用 blob、文字，或儲存在 Cloud Storage 值區中的檔案路徑，來指定要快取的內容。如果要快取的內容大小超過 10 MB，您必須使用儲存在 Cloud Storage 值區中的檔案 URI 來指定。建立 Cloud Storage 值區以存放檔案的方法，請參閱[建立值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。

快取內容的存續時間有限。脈絡快取的預設到期時間為建立後 60 分鐘。如果您想要不同的到期時間，可以在建立脈絡快取時使用 `ttl` 或 `expire_time` 屬性指定。您也可以更新尚未到期的脈絡快取的到期時間。指定 `ttl` 與 `expire_time` 的方法，請參閱[更新到期時間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt)。

脈絡快取到期後即無法再使用。如果您想在日後的提示詞請求中引用已到期脈絡快取中的內容，您需要重新建立該脈絡快取。

### 位置支援

脈絡快取支援[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)。

### 加密金鑰支援

脈絡快取支援客戶管理的加密金鑰（CMEK），讓您掌控快取資料的加密方式，並以您自行管理與擁有的加密金鑰保護機密資訊，提供額外的安全與法規遵循保障。

詳情請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt#context-cache-cmek)。

使用全域端點時不支援 CMEK。

### Access Transparency 支援

脈絡快取支援 [Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt)。

## 建立脈絡快取範例

下列範例說明如何建立脈絡快取。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import Content, CreateCachedContentConfig, HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    system_instruction = """
    You are an expert researcher. You always stick to the facts in the sources provided, and never make up new facts.
    Now look at these research papers, and answer the following questions.
    """

    contents = [
        Content(
            role="user",
            parts=[
                Part.from_uri(
                    file_uri="gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
                    mime_type="application/pdf",
                ),
                Part.from_uri(
                    file_uri="gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
                    mime_type="application/pdf",
                ),
            ],
        )
    ]

    content_cache = client.caches.create(
        model="gemini-3.5-flash",
        config=CreateCachedContentConfig(
            contents=contents,
            system_instruction=system_instruction,
            # (Optional) For enhanced security, the content cache can be encrypted using a Cloud KMS key
            # kms_key_name = "projects/.../locations/.../keyRings/.../cryptoKeys/..."
            display_name="example-cache",
            ttl="86400s",
        ),
    )

    print(content_cache.name)
    print(content_cache.usage_metadata)
    # Example response:
    #   projects/111111111111/locations/.../cachedContents/1111111111111111111
    #   CachedContentUsageMetadata(audio_duration_seconds=None, image_count=167,
    #       text_count=153, total_token_count=43130, video_duration_seconds=None)

### Go

了解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"encoding/json"
    	"fmt"
    	"io"
    	"time"

    	genai "google.golang.org/genai"
    )

    // createContentCache shows how to create a content cache with an expiration parameter.
    func createContentCache(w io.Writer) (string, error) {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return "", fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-2.5-flash"

    	systemInstruction := "You are an expert researcher. You always stick to the facts " +
    		"in the sources provided, and never make up new facts. " +
    		"Now look at these research papers, and answer the following questions."

    	cacheContents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{FileData: &genai.FileData{
    					FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
    					MIMEType: "application/pdf",
    				}},
    				{FileData: &genai.FileData{
    					FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
    					MIMEType: "application/pdf",
    				}},
    			},
    			Role: genai.RoleUser,
    		},
    	}
    	config := &genai.CreateCachedContentConfig{
    		Contents: cacheContents,
    		SystemInstruction: &genai.Content{
    			Parts: []*genai.Part{
    				{Text: systemInstruction},
    			},
    		},
    		DisplayName: "example-cache",
    		TTL:         time.Duration(time.Duration.Seconds(86400)),
    	}

    	res, err := client.Caches.Create(ctx, modelName, config)
    	if err != nil {
    		return "", fmt.Errorf("failed to create content cache: %w", err)
    	}

    	cachedContent, err := json.MarshalIndent(res, "", "  ")
    	if err != nil {
    		return "", fmt.Errorf("failed to marshal cache info: %w", err)
    	}

    	// See the documentation: https://pkg.go.dev/google.golang.org/genai#CachedContent
    	fmt.Fprintln(w, string(cachedContent))

    	// Example response:
    	// {
    	//   "name": "projects/111111111111/locations/us-central1/cachedContents/1111111111111111111",
    	//   "displayName": "example-cache",
    	//   "model": "projects/111111111111/locations/us-central1/publishers/google/models/gemini-2.5-flash",
    	//   "createTime": "2025-02-18T15:05:08.29468Z",
    	//   "updateTime": "2025-02-18T15:05:08.29468Z",
    	//   "expireTime": "2025-02-19T15:05:08.280828Z",
    	//   "usageMetadata": {
    	//     "imageCount": 167,
    	//     "textCount": 153,
    	//     "totalTokenCount": 43125
    	//   }
    	// }

    	return res.Name, nil
    }

### Java

了解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.CachedContent;
    import com.google.genai.types.Content;
    import com.google.genai.types.CreateCachedContentConfig;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;
    import java.time.Duration;
    import java.util.Optional;

    public class ContentCacheCreateWithTextGcsPdf {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        contentCacheCreateWithTextGcsPdf(modelId);
      }

      // Creates a cached content using text and gcs pdfs files
      public static Optional<String> contentCacheCreateWithTextGcsPdf(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Set the system instruction
          Content systemInstruction =
              Content.fromParts(
                  Part.fromText(
                      "You are an expert researcher. You always stick to the facts"
                          + " in the sources provided, and never make up new facts.\n"
                          + "Now look at these research papers, and answer the following questions."));

          // Set pdf files
          Content contents =
              Content.fromParts(
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf", "application/pdf"),
                  Part.fromUri(
                      "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf", "application/pdf"));

          // Configuration for cached content using pdfs files and text
          CreateCachedContentConfig config =
              CreateCachedContentConfig.builder()
                  .systemInstruction(systemInstruction)
                  .contents(contents)
                  .displayName("example-cache")
                  .ttl(Duration.ofSeconds(86400))
                  .build();

          CachedContent cachedContent = client.caches.create(modelId, config);
          cachedContent.name().ifPresent(System.out::println);
          cachedContent.usageMetadata().ifPresent(System.out::println);
          // Example response:
          // projects/111111111111/locations/global/cachedContents/1111111111111111111
          // CachedContentUsageMetadata{audioDurationSeconds=Optional.empty, imageCount=Optional[167],
          // textCount=Optional[153], totalTokenCount=Optional[43125],
          // videoDurationSeconds=Optional.empty}
          return cachedContent.name();
        }
      }
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';
    async function generateContentCache(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
        },
      });

      const systemInstruction = `
      You are an expert researcher. You always stick to the facts in the sources provided, and never make up new facts.
      Now look at these research papers, and answer the following questions.
      `;

      const contents = [
        {
          role: 'user',
          parts: [
            {
              fileData: {
                fileUri:
                  'gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf',
                mimeType: 'application/pdf',
              },
            },
            {
              fileData: {
                fileUri: 'gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf',
                mimeType: 'application/pdf',
              },
            },
          ],
        },
      ];

      const contentCache = await client.caches.create({
        model: 'gemini-2.5-flash',
        config: {
          contents: contents,
          systemInstruction: systemInstruction,
          displayName: 'example-cache',
          ttl: '86400s',
        },
      });

      console.log(contentCache);
      console.log(contentCache.name);

      // Example response:
      //  projects/111111111111/locations/us-central1/cachedContents/1111111111111111111
      //  CachedContentUsageMetadata(audio_duration_seconds=None, image_count=167,
      //  text_count=153, total_token_count=43130, video_duration_seconds=None)

      return contentCache.name;
    }

### REST


您可以使用 REST，透過 Agent Platform API 向發布者模型端點傳送 POST 請求，來建立脈絡快取。下列範例說明如何使用儲存在 Cloud Storage 值區中的檔案建立脈絡快取。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域，也是快取內容的儲存位置。支援的區域清單請參閱[可用的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
- <var class="edit" scope="CACHE_DISPLAY_NAME" translate="no">CACHE_DISPLAY_NAME</var>：有意義的顯示名稱，用來描述並協助您識別每個脈絡快取。
- <var class="edit" scope="MIME_TYPE" translate="no">MIME_TYPE</var>：要快取之內容的 MIME 類型。
- <var class="edit" scope="CONTENT_TO_CACHE_URI" translate="no">CONTENT_TO_CACHE_URI</var>: 要快取之內容的 Cloud Storage URI。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：用於快取的模型。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents
```


請求 JSON 主體：

```
{
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID",
  "displayName": "CACHE_DISPLAY_NAME",
  "contents": [{
    "role": "user",
      "parts": [{
        "fileData": {
          "mimeType": "MIME_TYPE",
          "fileUri": "CONTENT_TO_CACHE_URI"
        }
      }]
  },
  {
    "role": "model",
      "parts": [{
        "text": "This is sample text to demonstrate explicit caching."
      }]
  }]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/cachedContents/CACHE_ID",
  "model": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-3.5-flash",
  "createTime": "2024-06-04T01:11:50.808236Z",
  "updateTime": "2024-06-04T01:11:50.808236Z",
  "expireTime": "2024-06-04T02:11:50.794542Z"
}
```

### curl 指令範例

```bash
LOCATION="us-central1"
MODEL_ID="gemini-3.5-flash"
PROJECT_ID="test-project"
MIME_TYPE="video/mp4"
CACHED_CONTENT_URI="gs://path-to-bucket/video-file-name.mp4"

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents -d \
'{
  "model":"projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}",
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "${MIME_TYPE}",
            "fileUri": "${CACHED_CONTENT_URI}"
          }
        }
      ]
    }
  ]
}'
```

<br />

## 使用 CMEK 建立脈絡快取

如要以 CMEK 實作脈絡快取，請按照[操作說明](https://docs.cloud.google.com/kms/docs/create-key.md.txt)建立 CMEK，並確認 Gemini Enterprise Agent Platform 的每產品、每專案服務帳戶（P4SA）對該金鑰具備必要的 Cloud Key Management Service CryptoKey Encrypter/Decrypter 權限。如此一來，您就能安全地建立及管理快取內容，並進行 {`List`, `Update`, `Delete`, `Get`} 等其他 `CachedContent` 呼叫，無須反覆指定 Cloud KMS 金鑰。

### REST


您可以使用 REST，透過 Agent Platform API 向發布者模型端點傳送 POST 請求，來建立脈絡快取。下列範例說明如何使用儲存在 Cloud Storage 值區中的檔案建立脈絡快取。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域，也是快取內容的儲存位置。支援的區域清單請參閱[可用的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: gemini-3.5-flash.
- <var class="edit" scope="CACHE_DISPLAY_NAME" translate="no">CACHE_DISPLAY_NAME</var>：有意義的顯示名稱，用來描述並協助您識別每個脈絡快取。
- <var class="edit" scope="MIME_TYPE" translate="no">MIME_TYPE</var>：要快取之內容的 MIME 類型。
- <var class="edit" scope="CACHED_CONTENT_URI" translate="no">CACHED_CONTENT_URI</var>: 要快取之內容的 Cloud Storage URI。
- <var class="edit" scope="KMS_KEY_NAME" translate="no">KMS_KEY_NAME</var>：Cloud KMS 金鑰名稱。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents
```


請求 JSON 主體：

```
{
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.5-flash",
  "displayName": "CACHE_DISPLAY_NAME",
  "contents": [{
    "role": "user",
      "parts": [{
        "fileData": {
          "mimeType": "MIME_TYPE",
          "fileUri": "CONTENT_TO_CACHE_URI"
        }
      }]}],
    "encryptionSpec": {
      "kmsKeyName": "KMS_KEY_NAME"
    }
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/cachedContents/CACHE_ID",
  "model": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-3.5-flash",
  "createTime": "2024-06-04T01:11:50.808236Z",
  "updateTime": "2024-06-04T01:11:50.808236Z",
  "expireTime": "2024-06-04T02:11:50.794542Z"
}
```

### curl 指令範例

```bash
LOCATION="us-central1"
MODEL_ID="gemini-3.5-flash"
PROJECT_ID="test-project"
MIME_TYPE="video/mp4"
CACHED_CONTENT_URI="gs://path-to-bucket/video-file-name.mp4"
KMS_KEY_NAME="projects/${PROJECT_ID}/locations/{LOCATION}/keyRings/your-key-ring/cryptoKeys/your-key"

curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents -d \
'{

"model": "projects/{PROJECT_ID}}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}",
  "contents" : [
    {
      "role": "user",
      "parts": [
        {
          "file_data": {
            "mime_type":"{MIME_TYPE}",
            "file_uri":"{CACHED_CONTENT_URI}"
          }
        }
      ]
    }
  ],
  "encryption_spec" :
  {
    "kms_key_name":"{KMS_KEY_NAME}"
  }
}'

```

### GenAI SDK for Python

**安裝**

```bash
pip install --upgrade google-genai
```

詳情請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。

設定環境變數，以便搭配 Gemini Enterprise Agent Platform 使用 Google Gen AI SDK：

```python
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
import os
from google import genai
from google.genai.types import Content, CreateCachedContentConfig, HttpOptions, Part

os.environ['GOOGLE_CLOUD_PROJECT'] = 'vertexsdk'
os.environ['GOOGLE_CLOUD_LOCATION'] = 'us-central1'
os.environ['GOOGLE_GENAI_USE_ENTERPRISE'] = 'True'

client = genai.Client(http_options=HttpOptions(api_version="v1"))

system_instruction = """
You are an expert researcher. You always stick to the facts in the sources provided, and never make up new facts.
Now look at these research papers, and answer the following questions.
"""

contents = [
    Content(
        role="user",
        parts=[
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
                mime_type="application/pdf",
            ),
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
                mime_type="application/pdf",
            ),
        ],
    )
]

content_cache = client.caches.create(
    model="gemini-3.5-flash",
    config=CreateCachedContentConfig(
        contents=contents,
        system_instruction=system_instruction,
        display_name="example-cache",
        kms_key_name="projects/vertexsdk/locations/us-central1/keyRings/your-project/cryptoKeys/your-key",
        ttl="86400s",
    ),
)

print(content_cache.name)
print(content_cache.usage_metadata)

```

### GenAI SDK for Go

了解如何安裝或更新 [Google Gen AI SDK for Go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview.md.txt)。

詳情請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。

設定環境變數，以便搭配 Gemini Enterprise Agent Platform 使用 Google Gen AI SDK：

```go

import (
    "context"
    "encoding/json"
    "fmt"
    "io"

    genai "google.golang.org/genai"
)

// createContentCache shows how to create a content cache with an expiration parameter.
func createContentCache(w io.Writer) (string, error) {
    ctx := context.Background()

    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta1"},
    })
    if err != nil {
        return "", fmt.Errorf("failed to create genai client: %w", err)
    }

    modelName := "gemini-3.5-flash"

    systemInstruction := "You are an expert researcher. You always stick to the facts " +
        "in the sources provided, and never make up new facts. " +
        "Now look at these research papers, and answer the following questions."

    cacheContents := []*genai.Content{
        {
            Parts: []*genai.Part{
                {FileData: &genai.FileData{
                    FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
                    MIMEType: "application/pdf",
                }},
                {FileData: &genai.FileData{
                    FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
                    MIMEType: "application/pdf",
                }},
            },
            Role: "user",
        },
    }
    config := &genai.CreateCachedContentConfig{
        Contents: cacheContents,
        SystemInstruction: &genai.Content{
            Parts: []*genai.Part{
                {Text: systemInstruction},
            },
        },
        DisplayName: "example-cache",
        KmsKeyName:  "projects/vertexsdk/locations/us-central1/keyRings/your-project/cryptoKeys/your-key",
        TTL:         "86400s",
    }

    res, err := client.Caches.Create(ctx, modelName, config)
    if err != nil {
        return "", fmt.Errorf("failed to create content cache: %w", err)
    }

    cachedContent, err := json.MarshalIndent(res, "", "  ")
    if err != nil {
        return "", fmt.Errorf("failed to marshal cache info: %w", err)
    }

    // See the documentation: https://pkg.go.dev/google.golang.org/genai#CachedContent
    fmt.Fprintln(w, string(cachedContent))

    return res.Name, nil
}

```

## 後續步驟

- 了解如何[使用脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use.md.txt)。
- 了解如何[更新脈絡快取的到期時間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update.md.txt)。