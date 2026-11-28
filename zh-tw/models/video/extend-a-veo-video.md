---
title: "延伸 Veo 影片"
original_title: "Extend a Veo video"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/extend-a-veo-video"
lastmod: "2026-09-16T08:29:53+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 上的 Veo，將影片延伸為 1 至 30 秒的長度。
您可以使用 Google Cloud 控制台或
Agent Platform API 來延伸影片。

以下模型支援延伸影片：

- [`veo-2.0-generate-exp`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-exp) preview
- [`veo-2.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-preview) preview
- [`veo-3.1-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-generate-preview) preview
- [`veo-3.1-fast-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-fast-generate-preview) preview
- [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-generate-001)
- [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-fast-generate-001)
- [`veo-3.1-lite-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-lite-generate-001-preview) preview

如需瞭解如何為影片生成撰寫有效的文字提示詞，
請參閱 [Veo 提示詞
指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

## 開始之前

1. 為您的環境設定驗證。

   請選擇您打算如何使用本頁範例的頁籤：

   ### Console


   當您使用 Google Cloud 控制台存取 Google Cloud 服務與
   API 時，不需要設定驗證。

   ### REST


   如要在本機開發環境中使用本頁的 REST API 範例，您需要使用
   您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者（IdP），必須先[以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud)。


   詳情請參閱 Google Cloud 驗證文件中的
   [使用 REST 的驗證](https://docs.cloud.google.com/docs/authentication/rest)
   。

## 限制

使用 Veo 延伸功能時，輸入影片須符合下列限制：

- 輸入檔案必須為 MP4。
- 長度必須為 1 至 30 秒。
- 影格率必須為每秒 24 個影格。
- 解析度必須為下列其中之一：720p、1080p 或 4k。
- 輸入影片的長寬比可為 9:16 或 16:9。

輸出影片須符合下列限制：

- 輸出檔案為 MP4。
- 延伸後的長度為 7 秒。
- 影格率為每秒 24 個影格。
- 解析度可為 720p、1080p 或 4k。
- 輸出影片的長寬比可為 9:16 或 16:9。

## 延伸影片

下列範例說明如何延伸 Veo 影片：
<br />


### Console

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Media Studio**
   頁面。

   [Media Studio](https://console.cloud.google.com/vertex-ai/studio/media/video)
2. 按一下 **Video**。

3. 在 **Task** 選單中，選取 **Video extension**。

4. 從 **Model** 選單中，從顯示的選項中選取一個模型。

5. 在 **Input video** 區段中，按一下 **Add**。

6. 在 **Prompt** 方塊中，輸入描述要產生之影片的文字提示詞
   。

7. 選用：調整下列 **Parameters**：

   - **Number of results**：調整滑桿或輸入 **1**
     至 **4** 之間的值。

   - **Video length**：從選單中選取影片長度。

   - **Output directory**：按一下 **Browse**，建立或選取一個
     [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/buckets) 來儲存產生的
     檔案。

8. 按一下 **Run**。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import time
    from google import genai
    from google.genai.types import GenerateVideosConfig, Video

    client = genai.Client()

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    operation = client.models.generate_videos(
        model="veo-3.1-generate-preview",
        prompt="a butterfly flies in and lands on the flower",
        video=Video(
            uri="gs://cloud-samples-data/generative-ai/video/flower.mp4",
            mime_type="video/mp4",
        ),
        config=GenerateVideosConfig(
            output_gcs_uri=output_gcs_uri,
        ),
    )

    while not operation.done:
        time.sleep(15)
        operation = client.operations.get(operation)
        print(operation)

    if operation.response:
        print(operation.result.generated_videos[0].video.uri)

    # Example response:
    # gs://your-bucket/your-prefix

### REST

如需 Veo API 的詳細資訊，請參閱下列內容：

- [方法：
  `endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VideoGenerationModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance)
- [`VideoGenerationModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams)
- [`VideoGenerationModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult)

1. 使用下列指令傳送影片生成請求。此
   請求會啟動一項長時間執行作業，並將輸出儲存至您指定的
   Cloud Storage 值區。


   在使用任何請求資料之前，
   請先進行以下替換：
   - `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
   - `MODEL_ID`：代表要使用的模型 ID 的字串。指定第一個或最後一個影片影格時，請使用下列其中之一：
     - **Veo 2: `veo-2.0-generate-001`**
     - **Veo 3: `veo-3.1-generate-001`**
     - **Veo 3: `veo-3.1-fast-generate-001`**
   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `PATH_TO_VIDEO`：代表您要延伸的 Veo 影片的 Cloud Storage 路徑的字串。例如：`"gs://video-bucket/input/veo-video.mp4"`。
   - `OUTPUT_STORAGE_URI`：選用：代表用來儲存輸出影片的 Cloud Storage 值區的字串。若未提供，影片位元組會在回應中傳回。例如：`"gs://video-bucket/output/"`。
   - `RESPONSE_COUNT`：要產生的影片檔案數量。可接受的值範圍為 `1`-`4`。
   - **其他選用參數**

     依您的使用案例使用下列選用變數。在 `"parameters": {}` 物件中加入下列部分或全部參數。

     ```
     "parameters": {
       "aspectRatio": "ASPECT_RATIO",
       "negativePrompt": "NEGATIVE_PROMPT",
       "personGeneration": "PERSON_SAFETY_SETTING",
       // "resolution": RESOLUTION, // Veo 3 models only
       "sampleCount": RESPONSE_COUNT,
       "seed": SEED_NUMBER
     }
     ```
     - `ASPECT_RATIO`：選用：描述所產生影片長寬比的字串值。您可以使用下列值：
       - `"16:9"` 代表橫向
       - `"9:16"` 代表直向

       預設值為 `"16:9"`
     - `NEGATIVE_PROMPT`：選用：描述您不想讓模型產生的內容的字串值。
     - `PERSON_SAFETY_SETTING`：選用：控制人物或臉部生成安全設定的字串值。您可以使用下列值：
       - `"allow_adult"`：僅允許產生成人的人物與臉部。
       - `"disallow"`：不產生人物或臉部。

       預設值為 `"allow_adult"`。
     - `RESOLUTION`：選用：控制所產生影片解析度的字串值。**僅 Veo 3 模型支援。** 您可以使用下列值：
       - `"720p"`
       - `"1080p"`
       - `"4k"`（僅 Veo 3.1 Preview 模型）

       預設值為 `"720p"`。
     - `RESPONSE_COUNT`：選用。描述要產生之影片數量的整數值。可接受的值範圍為 `1`-`4`。
     - `SEED_NUMBER`：選用。模型用來產生確定性影片的 uint32 值。在請求中指定 seed 編號且不變更其他參數，可引導模型產生相同的影片。可接受的值範圍為 `0`-`4294967295`。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
          "video": {
            "gcsUri": "PATH_TO_VIDEO",
            "mimeType": "video/mp4"
          }
       }
     ],
     "parameters": {
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT
     }
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
   ```

   #### PowerShell

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```
   此請求會傳回帶有唯一作業 ID 的完整作業名稱。使用此完整作業名稱來輪詢影片生成請求的狀態。

   ```
   {
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行
   作業的狀態。


   在使用任何請求資料之前，
   請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。
   - <var translate="no">MODEL_ID</var>：要使用的模型 ID。
   - <var translate="no">OPERATION_ID</var>：原始產生影片請求所傳回的唯一作業 ID。


   HTTP 方法與 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation
   ```


   請求 JSON 主體：

   ```
   {
     "operationName": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID"
   }
   ```

   如要傳送請求，請選擇下列其中一種方式：

   #### curl

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


   將請求主體儲存在名為 `request.json` 的檔案中，
   並執行下列指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation"
   ```

   #### PowerShell

   > [!NOTE]
   > **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list) 檢查目前使用中的帳戶。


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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation" | Select-Object -Expand Content
   ```
   此請求會傳回作業的相關資訊，包括作業是否仍在執行或已完成。

   #### 回應

   ```
   {
     "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID",
     "done": true,
     "response": {
       "raiMediaFilteredCount": 0,
       "@type": "type.googleapis.com/cloud.ai.large_models.vision.GenerateVideoResponse",
       "videos": [
         {
           "gcsUri":"gs://BUCKET_NAME/TIMESTAMPED_FOLDER/sample_0.mp4",
           "mimeType": "video/mp4"
         }
       ]
     }
   }
   ```

   <br />

<br />

## 後續步驟

- [Gemini Enterprise Agent Platform 上的 Veo 提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)

- [Gemini Enterprise Agent Platform 上 Veo 的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice)

- [在 Gemini Enterprise Agent Platform 上使用 Veo 從文字提示詞產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text)

- [在 Gemini Enterprise Agent Platform 上使用 Veo 從圖像產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image)

- [在 Gemini Enterprise Agent Platform 上使用 Veo 搭配第一個與最後一個影片
  影格產生影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-first-and-last-frames)

- [瞭解 Gemini Enterprise Agent Platform 上
  Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
