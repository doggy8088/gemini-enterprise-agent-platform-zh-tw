---
title: "從影片中移除物件"
original_title: "Remove Objects From Videos"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/remove-objects-from-videos"
lastmod: "2026-09-16T08:16:35+00:00"
---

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

您可以使用 Gemini Enterprise Agent Platform 上的 Veo，從您生成的影片中移除物件。您提供遮罩和影片物件，然後使用文字提示詞描述您想要的輸出。在 Preview 期間支援 Agent Platform API。支援的介面包括 Google Cloud 控制台和 Gemini Enterprise Agent Platform API。

以下模型支援從影片中移除物件：

- [`veo-2.0-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-001)
- [`veo-2.0-generate-exp`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-exp) preview
- [`veo-2.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-preview) preview

如要進一步瞭解如何撰寫有效的影片生成文字提示詞，請參閱 [Veo 提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

[在 Colab 中試用 Gemini Omni Flash](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_flash_video_gen.ipynb)

## 開始之前

1. 為您的環境設定驗證。

   選取您打算如何使用本頁範例的分頁：

   ### Console


   當您使用 Google Cloud 控制台存取 Google Cloud 服務和 API 時，不需要設定驗證。

   ### Python


   如要在本機開發環境中使用本頁的 Python 範例，請安裝並初始化 gcloud CLI，然後使用您的使用者憑證設定應用程式預設憑證。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者 (IdP)，必須先[使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud)。

   3.

      如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，就不需要執行這個步驟。


      如果傳回驗證錯誤，且您使用外部身分提供者 (IdP)，請確認您已[使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment)。

   ### REST


   如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者 (IdP)，必須先 [使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest)。

## 從影片中移除物件

<br />


### Console

1. 在 Google Cloud 控制台中，前往 **Agent Platform \> Media Studio** 頁面。

   [Media Studio](https://console.cloud.google.com/vertex-ai/studio/media/video)
2. 按一下 **Video**。

3. 在 **Task** 選單中，選取 **Video inpaint (insert)**。

4. 從 **Model** 選單中，從顯示的選項中選取模型。

5. 在 **Input video** 區段中，按一下 **Add**。

6. 在 **Prompt** 方塊中，輸入描述要生成影片的文字提示詞。

7. 選用：調整以下 **Parameters**：

   - **Number of results**：調整滑桿或輸入介於 **1** 和 **4** 之間的值。

   - **Mask behavior**：從顯示的選項中選取一個選項。

   - **Output directory**：按一下 **Browse**，建立或選取用來儲存生成檔案的 [Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/buckets)。

8. 按一下 **Run**。

### Python

#### Install

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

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
    from google.genai.types import GenerateVideosSource, GenerateVideosConfig, Image, Video, VideoGenerationMask, VideoGenerationMaskMode

    client = genai.Client()

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    operation = client.models.generate_videos(
        model="veo-2.0-generate-preview",
        source=GenerateVideosSource(
            video=Video(uri="gs://cloud-samples-data/generative-ai/video/truck.mp4", mime_type="video/mp4")
        ),
        config=GenerateVideosConfig(
            mask=VideoGenerationMask(
                image=Image(
                    gcs_uri="gs://cloud-samples-data/generative-ai/image/truck-inpainting-dynamic-mask.png",
                    mime_type="image/png",
                ),
                mask_mode=VideoGenerationMaskMode.REMOVE,
            ),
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

如要進一步瞭解 Veo API，請參閱以下內容：

- [方法：`endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VideoGenerationModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelInstance)
- [`VideoGenerationModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelParams)
- [`VideoGenerationModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VideoGenerationModelResult)

1. 使用以下指令傳送影片生成請求。這個請求會啟動長時間執行的作業，並將輸出儲存到您指定的 Cloud Storage 值區。


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `MASK_STORAGE_URI` 遮罩物件的 Cloud Storage 值區 URI 路徑。
-
  `MASK_MIME_TYPE` 圖片遮罩的 MIME 類型。只能是以下其中之一：

  - `image/png`
  - `image/jpeg`
  - `image/webp`
- `VIDEO_INPUT_STORAGE_URI` The Cloud Storage bucket URI path video input object.
-
  `VIDEO_MIME_TYPE` The MIME
  type of the video object. Only one of the following:

  - `video/mov`
  - `video/mpeg`
  - `video/mp4`
  - `video/mpg`
  - `video/avi`
  - `video/wmv`
  - `video/mpegps`
  - `video/flv`
- `OUTPUT_STORAGE_URI`: Optional: The Cloud Storage bucket to store the output videos. If not provided, a Base64-bytes encoded video is returned in the response. For example: `gs://video-bucket/output/`.
- `RESPONSE_COUNT`: The number of video files you want to generate. Accepted integer values: 1-4.
- **Additional optional parameters**

  視您的用途使用以下選用變數。在 `"parameters": {}` 物件中加入部分或全部以下參數。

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
  - `ASPECT_RATIO`：選用：描述生成影片長寬比的字串值。您可以使用以下值：
    - `"16:9"` 表示橫向
    - `"9:16"` 表示直向

    預設值為 `"16:9"`
  - `NEGATIVE_PROMPT`：選用：描述您想避免模型生成的內容的字串值。
  - `PERSON_SAFETY_SETTING`：選用：控制生成人物或臉部之安全設定的字串值。您可以使用以下值：
    - `"allow_adult"`：只允許生成成人人物和臉部。
    - `"disallow"`：不生成人物或臉部。

    預設值為 `"allow_adult"`。
  - `RESOLUTION`：選用：控制生成影片解析度的字串值。僅 **Veo 3 模型**支援。您可以使用以下值：
    - `"720p"`
    - `"1080p"`
    - `"4k"`（僅 Veo 3.1 Preview 模型）

    預設值為 `"720p"`。
  - `RESPONSE_COUNT`：選用。描述要生成影片數量的整數值。可接受的值範圍為 `1` 到 `4`。
  - `SEED_NUMBER`：選用。模型用來生成確定性影片的 uint32 值。在不變更其他參數的情況下，在請求中指定種子編號，可引導模型產生相同的影片。可接受的值範圍為 `0` 到 `4294967295`。


HTTP 方法和 URL：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-2.0-generate-preview:predictLongRunning
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "prompt": "TEXT_PROMPT",
      // The following fields can be repeated for up to three total
      // images.
      "mask": {
        "gcsUri": "MASK_STORAGE_URI",
        "mimeType": "MASK_MIME_TYPE",
        "maskMode": "remove"
      },
      "video": {
        "gcsUri": "VIDEO_INPUT_STORAGE_URI",
        "mimeType": "VIDEO_MIME_TYPE"
      }
    }
  ],
  "parameters": {
    "storageUri": "OUTPUT_STORAGE_URI",
    "sampleCount": RESPONSE_COUNT,
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list).


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-2.0-generate-preview:predictLongRunning"
```

#### PowerShell

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list).


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-2.0-generate-preview:predictLongRunning" | Select-Object -Expand Content
```
這個請求會傳回含有不重複作業 ID 的完整作業名稱。使用這個完整作業名稱來輪詢該影片生成請求的狀態。

```
{
  "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-2.0-generate-001/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
}
```

<br />

1. 選用：檢查影片生成長時間執行作業的狀態。


   使用任何請求資料之前，請先進行以下替換：
   - <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。
   - <var translate="no">MODEL_ID</var>：要使用的模型 ID。
   - <var translate="no">OPERATION_ID</var>：原始生成影片請求傳回的不重複作業 ID。


   HTTP 方法和 URL：

   ```
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation
   ```


   請求 JSON 主體：

   ```
   {
     "operationName": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/OPERATION_ID"
   }
   ```

   如要傳送請求，請選擇以下其中一個選項：

   #### curl

   > [!NOTE]
   > **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list).


   將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

   ```
   curl -X POST \
        -H "Authorization: Bearer $(gcloud auth print-access-token)" \
        -H "Content-Type: application/json; charset=utf-8" \
        -d @request.json \
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:fetchPredictOperation"
   ```

   #### PowerShell

   > [!NOTE]
   > **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list).


   將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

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
   這個請求會傳回作業的相關資訊，包括作業是否仍在執行或已完成。

   #### Response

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

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)
- [從文字生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text)
- [進一步瞭解提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)
- [瞭解影片生成的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)