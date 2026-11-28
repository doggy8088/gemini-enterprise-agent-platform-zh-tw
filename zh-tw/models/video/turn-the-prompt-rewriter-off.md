---
title: "關閉提示詞重寫工具"
original_title: "Turn the Prompt Rewriter Off"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/turn-the-prompt-rewriter-off"
lastmod: "2026-09-16T08:24:33+00:00"
---

Veo 提供以 LLM 為基礎的提示詞增強工具，也稱為提示詞重寫工具。提示詞重寫工具可讓您選擇重寫提示詞，為提示詞加入影片描述、攝影機動作、轉錄內容和音效。更詳細的提示詞能產生更高品質的影片。

如果您停用提示詞增強功能，影片的品質以及輸出與您所提供提示詞的相符程度可能會受到影響。這項功能在 `veo-2.0-generate-001` 中預設為啟用。

> [!IMPORTANT]
> **Important:** You can't disable the prompt rewriter when using Veo 3 and 3.1 models.

只有當原始提示詞少於 30 個字時，重寫後的提示詞才會透過 API 回應傳回。

如要進一步瞭解如何撰寫有效的影片生成文字提示詞，請參閱 [Veo 提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)。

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

## 關閉提示詞重寫工具

如要關閉提示詞增強功能，請執行以下操作：

### Console

1. 在 Google Cloud 控制台中，前往 **Agent Platform Studio \> Media Studio** 頁面。

   [前往 Media Studio](https://console.cloud.google.com/vertex-ai/studio/media/generate;tab=video)
2. 按一下 **Veo**。

3. 在 **Settings** 中，按一下 **Enable prompt enhancement toggle**。

4. 在 **Write your prompt** 方塊中輸入您的提示詞，然後按一下 **Generate**。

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
    from google.genai.types import GenerateVideosConfig

    client = genai.Client()

    # TODO(developer): Update and un-comment below line
    # output_gcs_uri = "gs://your-bucket/your-prefix"

    operation = client.models.generate_videos(
        model="veo-2.0-generate-001",
        prompt="a cat reading a book",
        config=GenerateVideosConfig(
            aspect_ratio="16:9",
            output_gcs_uri=output_gcs_uri,
            number_of_videos=1,
            duration_seconds=5,
            person_generation="dont_allow",
            enhance_prompt=False,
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

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)。
- <var translate="no">MODEL_ID</var>：要使用的模型 ID。可用值如下：
  - `veo-2.0-generate-001`
- <var translate="no">TEXT_PROMPT</var>：用來引導影片生成的文字提示詞。
- <var translate="no">OUTPUT_STORAGE_URI</var>：選用：用來儲存輸出影片的 Cloud Storage 值區。如果未提供，影片位元組會在回應中傳回。例如：`gs://video-bucket/output/`。
- <var translate="no">RESPONSE_COUNT</var>：您想生成的影片檔案數量。可接受的整數值：1-4。
- <var translate="no">DURATION</var>：您想生成的影片檔案長度。可接受的整數值為 5-8。
- <var translate="no">ENHANCED_PROMPT</var>：是否使用增強後的提示詞。您可以使用以下其中之一：
  - **`True`**：（預設）使用 Gemini 增強您的提示詞。
  - **`False`**：不使用 Gemini 增強您的提示詞。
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
      "prompt": "TEXT_PROMPT"
    }
  ],
  "parameters": {
    "storageUri": "OUTPUT_STORAGE_URI",
    "sampleCount": "RESPONSE_COUNT",
    "durationSeconds": "DURATION",
    "enhancePrompt": ENHANCED_PROMPT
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
  "name": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/MODEL_ID/operations/a1b07c8e-7b5a-4aba-bb34-3e1ccb8afcc8"
}
```

## 後續步驟

- [影片生成提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)
- [從文字生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-text)
- [從圖片生成影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/generate-videos-from-an-image)
- [進一步瞭解提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/video-gen-prompt-guide)
- [瞭解影片生成的負責任 AI 與使用指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)