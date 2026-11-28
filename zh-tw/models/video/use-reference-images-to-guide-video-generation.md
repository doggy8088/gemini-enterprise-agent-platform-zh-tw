---
title: "使用參考圖片引導影片生成"
original_title: "Use Reference Images to Guide Video Generation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/use-reference-images-to-guide-video-generation"
lastmod: "2026-09-16T08:29:37+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 上的 Gemini Omni Flash 或 Veo，使用參考圖片來引導影片生成。

## Gemini Omni Flash

Gemini Omni Flash 讓您在生成影片時使用參考圖片，為模型提供額外輸入。以下 Gemini Omni Flash 模型支援參考圖片：

#### 按一下展開支援的模型

- [`gemini-omni-flash-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview) preview

## Veo

Gemini Enterprise Agent Platform 上的 Veo 讓您使用參考圖片來引導生成影片的內容和藝術風格。使用 Veo 的參考圖片時，您可以選擇使用以下其中之一：

- **Subject image**：您提供單一人物、角色或產品的最多三張圖片。Veo 會在輸出影片中保留主體的外觀。

  以下模型支援以參考素材圖片生成影片：

  #### 按一下展開支援的模型

  - [`veo-2.0-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-001)
  - [`veo-2.0-generate-exp`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-exp) preview
  - [`veo-2.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-preview) preview
  - [`veo-3.1-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-generate-preview) preview
  - [`veo-3.1-fast-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-fast-generate-preview) preview
  - [`veo-3.1-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-generate-001)
  - [`veo-3.1-fast-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate#3.1-fast-generate-001)

  <br />

- **Style image**：您提供單張風格圖片。Veo 會將您上傳圖片的風格套用到輸出影片。

  以下模型支援以參考風格圖片生成影片：

  #### 按一下展開支援的模型

  - [`veo-2.0-generate-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-001)
  - [`veo-2.0-generate-exp`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-exp) preview
  - [`veo-2.0-generate-preview`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/2-0-generate#2.0-generate-preview) preview

  <br />

如要進一步瞭解如何撰寫有效的影片生成文字提示詞，請參閱 [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

[在 Colab 中試用 Gemini Omni Flash](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_omni_flash_video_gen.ipynb)

[在 Colab 中試用 Veo](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/veo3_reference_to_video.ipynb)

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

## 使用 Gemini Omni Flash 和參考資料生成影片

### REST

如要進一步瞭解 Gemini Omni Flash API，請參閱 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api)。

影片生成可能需要一分鐘以上才能完成。如要在完成後立即下載影片，請使用同步請求。如要生成稍後可下載的影片，請將 `background` 參數設定為 `true`，傳送非同步請求。非同步互動最多保留 14 天。

### Synchronous request


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_INPUT_URI`：代表含有輸入媒體的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：選用：代表用來儲存輸出影片的 Cloud Storage 值區的字串。如果未提供，影片位元組會在回應中傳回。例如：`"gs://video-bucket/output/"`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。如果未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表生成影片檔案長度的字串。允許的字串為 `3` 到 `10` 之間的整數，後面加上表示秒數的 "s"。例如 `"10s"`


HTTP 方法和 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "input": [
    {
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_INPUT_URI",
      "mime_type": "image/png"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動，其中包括模型的思考內容和輸出影片。

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type":"thought",
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ],
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "uri":"gs://some/output_path/123.mp4",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction"
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z",
}
```

### Asynchronous request


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `MODEL_ID`：代表要使用的模型 ID 的字串。可接受的值如下：
  - `"gemini-omni-flash-preview"`
- `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
- `CLOUD_STORAGE_INPUT_URI`：代表含有輸入媒體的 Cloud Storage 值區的字串。例如：`"gs://video-bucket/input/"`。
- `CLOUD_STORAGE_OUTPUT_URI`：選用：代表用來儲存輸出影片的 Cloud Storage 值區的字串。如果未提供，影片位元組會在回應中傳回。例如：`"gs://video-bucket/output/"`。
- `ASPECT_RATIO`：選用：代表輸出影片預期長寬比的字串。如果未提供，長寬比會從提示詞推斷。可接受的值如下：
  - `"16:9"`
  - `"9:16"`
- `DURATION`：代表生成影片檔案長度的字串。允許的字串為 `3` 到 `10` 之間的整數，後面加上表示秒數的 "s"。例如 `"10s"`


HTTP 方法和 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "input": [
    {
      "background": true,
      "type": "text",
      "text": "TEXT_PROMPT"
    },
    {
      "type": "image",
      "uri": "CLOUD_STORAGE_INPUT_URI",
      "mime_type": "image/png"
    }
  ],
  "response_format": [
    {
      "type": "video",
      "delivery": "uri",
      "gcs_uri": "CLOUD_STORAGE_OUTPUT_URI",
      "aspect_ratio": "ASPECT_RATIO",
      "duration": "DURATION"
    }
  ],
  "generation_config": {
    "video_config": {
      "task": "reference_to_video"
    }
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell


將請求主體儲存在名為 `request.json` 的檔案中，然後執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
回應包含一個互動 ID，您可以使用它來取得您生成的影片。

```
{
  "id":"INTERACTION_ID",
  "status":"in_progress",
  "object":"interaction"
}
```
稍後，使用 <var translate="no">INTERACTION_ID</var> 取得生成的影片：


使用任何請求資料之前，請先進行以下替換：

- `PROJECT_ID`：代表您的 Google Cloud 專案 ID 的字串。
- `INTERACTION_ID`：非同步請求中的互動 ID。


HTTP 方法和 URL：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

如要傳送請求，請選擇以下其中一個選項：

#### curl


執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell


執行以下指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```
回應的格式與以下類似：

```
{
  "id":"INTERACTION_ID",
  "model":"gemini-omni-flash-preview",
  "status":"completed",
  "usage":{
    "total_tokens":479,
    "total_input_tokens":26,
    "input_tokens_by_modality":[
      {
        "modality":"text",
        "tokens":26
      },
      {
        "modality":"image",
        "tokens":124
      }
    ],
    "output_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28832
      }
    ],
    "total_output_tokens":28832,
    "total_thought_tokens":453
  },
  "steps":[
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "5 second, 9:16 video. Use the image as the first frame."
        },
        {
          "type": "image",
          "uri": "gs://some/path",
          "mime_type": "image/png"
        }
      ]
    },
    {
      "type":"thought"
      "summary":[
        {
          "type":"text",
          "text":"MODEL THOUGHTS"
        }
      ],
    },
    { 
      "type":"model_output",
      "content":[
        {
          "type":"video",
          "data":"VIDEO DATA",
          "mime_type":"video/mp4" 
        }
      ]
    }
  ],
  "object":"interaction"
  "role":"model",
  "created":"2026-05-29T02:17:56Z",
  "updated":"2026-05-29T02:17:56Z",
}
```

<br />

## 使用 Veo 和參考資料生成影片

以下各節說明如何使用 Veo 從參考資料生成影片。

### 使用素材圖片生成影片

請執行以下操作：
<br />


### Console

1.
   在 Google Cloud 控制台中，前往 **Agent Platform \> Agent Platform Studio** 頁面。


   [前往 Agent Platform Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=video)
2.
   按一下 **Generate media**。

3.
   按一下 **Video**。

4. 在 **Task** 選單中，選取 **Reference-to-video (Subject)**。

5. 在 **Model** 選單中，從可用選項中選取模型。

   > [!NOTE]
   > **Note:** `veo-3.1-generate-preview` only returns 8 second videos when you use subject images.

6. 在 **Subject Images** 區段中，按一下 **Add**。

   畫面會顯示檔案選取對話框。從您的電腦選擇一到三張圖片上傳。
7. 選用：在 **Parameters** 區段中，調整以下設定：

   - **Aspect ratio**：選取 **16:9** 或 **9:16**。
   - **Number of results**：調整滑桿或輸入介於 **1** 和 **4** 之間的值。
   - **Video length**：選取 **8**、**6** 或 **4** 秒。
   - **Output resolution**：選取以下其中之一：
     - **720p**
     - **1080p**
     - **4k**
8. 選用：在 **Safety** 區段中，選取以下其中一個 **Person generation** 設定：

   - **Allow (Adults only)**：預設值。只生成成人人物或臉部。不生成青少年或兒童的人物或臉部。

   - **Don't allow**：不生成人物或臉部。

9. 選用：在 **Advanced options** 區段中，輸入用來隨機化影片生成的 **Seed** 值。

10. 在 **Prompt** 方塊中，輸入描述要生成影片的文字提示詞。

11. 按一下 **Run**。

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
    from google.genai.types import GenerateVideosConfig, Image, VideoGenerationReferenceImage

    client = genai.Client()

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    operation = client.models.generate_videos(
        model="veo-3.1-generate-preview",
        prompt="A person walks in carrying a vase full of flowers and places the vase on a kitchen table.",
        config=GenerateVideosConfig(
            reference_images=[
                VideoGenerationReferenceImage(
                    image=Image(
                        gcs_uri="gs://cloud-samples-data/generative-ai/image/vase.png",
                        mime_type="image/png",
                    ),
                    reference_type="asset",
                ),
            ],
            aspect_ratio="9:16",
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
   - `MODEL_ID`：代表要使用的模型 ID 的字串。支援以下模型：
   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `BASE64_ENCODED_IMAGE`：以 base64 位元組編碼的主體圖片。您可以重複這個欄位和 `mimeType`，最多指定三張主體圖片。
   -
     `IMAGE_MIME_TYPE`：輸入圖片的 MIME 類型。只能是以下其中之一：

     - `image/jpeg`
     - `image/png`


     您可以重複這個欄位和 `bytesBase64Encoded`，最多指定三張主體圖片。
   -
     `ASPECT_RATIO`：選用：生成影片的長寬比。只能是以下其中之一：

     - `"16:9"`
     - `"9:16"`

     預設值為 `"16:9"`。
   - `OUTPUT_STORAGE_URI`：選用：用來儲存輸出影片的 Cloud Storage 值區。如果未提供，以 Base64 位元組編碼的影片會在回應中傳回。例如：`gs://video-bucket/output/`。
   - `RESPONSE_COUNT`：您想生成的影片檔案數量。可接受的整數值：1-4。
   -
     `VIDEO_RESOLUTION`：選用：生成影片的解析度。只能是以下其中之一：

     - `"720p"`
     - `"1080p"`
     - `"4k"` (Veo 3.1 Preview models only)


     預設值為 `"720p"`。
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
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
         // The following fields can be repeated for up to three total
         // images.
         "referenceImages": [
           {
             "image": {
               "bytesBase64Encoded": "BASE64_ENCODED_IMAGE",
               "mimeType": "IMAGE_MIME_TYPE"
             },
             "referenceType": "asset"
           }
         ]
       }
     ],
     "parameters": {
       "aspectRatio":, "ASPECT_RATIO,
       "durationSeconds": 8,
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT,
       "resolution": "VIDEO_RESOLUTION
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
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```
   這個請求會傳回含有不重複作業 ID 的完整作業名稱。使用這個完整作業名稱來輪詢該影片生成請求的狀態。

   ```
   {
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行作業的狀態。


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

### 使用風格圖片生成影片

請執行以下操作：
<br />


### Console

1.
   在 Google Cloud 控制台中，前往 **Agent Platform \> Agent Platform Studio** 頁面。


   [前往 Agent Platform Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=video)
2.
   按一下 **Generate media**。

3.
   按一下 **Video**。

4. 在 **Task** 選單中，選取 **Reference-to-video (Style)**。

5. 在 **Model** 選單中，從可用選項中選取模型。

6. 在 **Style image** 區段中，按一下 **Add**。

   畫面會顯示檔案選取對話框。從您的電腦選擇一張圖片上傳。
7. 選用：在 **Parameters** 區段中，調整以下設定：

   - **Aspect ratio**：選取 **16:9** 或 **9:16**。
   - **Number of results**：調整滑桿或輸入介於 **1** 和 **4** 之間的值。
   - **Video length**：選取 **8**、**7**、**6** 或 **5** 秒。
8. 選用：在 **Safety** 區段中，選取以下其中一個 **Person generation** 設定：

   - **Allow (Adults only)**：預設值。只生成成人人物或臉部。不生成青少年或兒童的人物或臉部。

   - **Don't allow**：不生成人物或臉部。

9. 選用：在 **Advanced options** 區段中，輸入用來隨機化影片生成的 **Seed** 值。

10. 在 **Prompt** 方塊中，輸入描述要生成影片的文字提示詞。

11. 按一下 **Run**。

### REST

如要進一步瞭解 Veo API，請參閱 [Gemini Enterprise Agent Platform 上的 Veo API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)。

1. 使用以下指令傳送影片生成請求。這個請求會啟動長時間執行的作業，並將輸出儲存到您指定的 Cloud Storage 值區。


   使用任何請求資料之前，請先進行以下替換：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   -
     `MODEL_ID`：代表要使用的模型 ID 的字串。支援以下模型：


     <br />

     > [!IMPORTANT]
     > **Important:** Veo 3.1 models don't support `referenceImages.style`. Use `veo-2.0-generate-exp` when using style images.

   - `TEXT_PROMPT`：用來引導影片生成的文字提示詞。
   - `BASE64_ENCODED_IMAGE`：以 base64 位元組編碼的風格圖片。
   - `IMAGE_MIME_TYPE`：輸入圖片的 MIME 類型。只能是以下其中之一：
     - `image/jpeg`
     - `image/png`
   - `OUTPUT_STORAGE_URI`：選用：用來儲存輸出影片的 Cloud Storage 值區。如果未提供，影片位元組會在回應中傳回。例如：`gs://video-bucket/output/`。
   - `RESPONSE_COUNT`：您想生成的影片檔案數量。可接受的整數值：1-4。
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
   POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning
   ```


   請求 JSON 主體：

   ```
   {
     "instances": [
       {
         "prompt": "TEXT_PROMPT",
         "referenceImages": [
           {
             "image": {
               "bytesBase64Encoded": "BASE64_ENCODED_IMAGE",
               "mimeType": "IMAGE_MIME_TYPE"
             },
             "referenceType": "style"
           }
         ]
       }
     ],
     "parameters": {
       "durationSeconds": 8,
       "storageUri": "OUTPUT_STORAGE_URI",
       "sampleCount": RESPONSE_COUNT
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
        "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning"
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
       -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID:predictLongRunning" | Select-Object -Expand Content
   ```
   這個請求會傳回含有不重複作業 ID 的完整作業名稱。使用這個完整作業名稱來輪詢該影片生成請求的狀態。

   ```
   {
     "name":
     "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
   }
   ```

   <br />

2. 選用：檢查影片生成長時間執行作業的狀態。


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
- [瞭解 Gemini Enterprise Agent Platform 上 Veo 的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)