---
title: "從影片生成圖片"
original_title: "Video to Image Generation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-to-image-generation"
lastmod: "2026-11-24T17:58:05+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.

<br />

> [!NOTE]
> 如需查看使用 Gemini 從影片生成圖片的範例，
> 請在下列任一環境中執行「Gemini Nano Banana 2.1 Image Generation in Gemini Enterprise Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)

您可以使用 Gemini 從影片生成圖片，這很適合用來
為影片製作縮圖圖片。支援的介面包括
Google Cloud 主控台與 Agent Platform API。

下列 Gemini 模型支援從
影片生成圖片：

#### Click to expand supported models

- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)

## 從影片生成圖片

以下說明如何使用 Agent Studio 或 API
從影片生成圖片。

如需瞭解提示詞設計最佳做法的詳細資訊，請參閱[設計多模態
提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts#fundamentals)。

### Console

如要使用 Gemini 從影片生成圖片，請按照下列步驟操作：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** \> **Image**。

   [前往 Vertex AI Studio](https://console.cloud.google.com/agent-platform/generative/multimodal;mode=prompt)
2. 在 **Model settings** 中，選取顯示的其中一個模型。

3. 在 **Prompt** 文字區域中，按一下
   add **add** 按鈕，然後
   選取影片檔案的來源：

   ### Upload

   選取要上傳的檔案，然後按一下 **Open**。您可以
   直接上傳最多 7 MiB 的影片檔案（或暫存至
   Cloud Storage、上限 50 MiB）。

   ### By URL

   輸入要使用的檔案 URL，然後按一下 **Insert**。

   ### YouTube

   輸入要使用的 YouTube 影片 URL，然後按一下
   **Insert**。

   您可以使用任何公開影片，或您用來登入 Google Cloud 主控台的帳號所擁有的
   影片。

   ### Cloud Storage

   選取值區，再從值區中選取
   要匯入的檔案，然後按一下 **Select**。

   ### Google Drive

   1. 選擇帳號，並在第一次選取此選項時，同意授權 Vertex AI Studio 存取您的帳號。您可以上傳多個檔案，總大小上限為 10 MB。單一檔案不得超過 7 MB。
   2. 按一下要加入的檔案。
   3. 按一下 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。畫面也會顯示
      token 總數。如果提示詞資料超過 token 上限，
      超出的 token 會遭到截斷，不會納入資料處理。
4. 在 **Prompt** 文字區域的文字框中，寫下您想生成的圖片
   說明。

5. 按一下 **Prompt** () 按鈕。

Gemini 會根據您的說明生成圖片。這個
過程需要幾秒鐘，但視容量而定，速度可能相對較慢。

### Python

#### Install

```
pip install --upgrade google-genai
```


如需瞭解詳情，請參閱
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
    from google.genai.types import GenerateContentConfig, Modality, Part
    from PIL import Image
    from io import BytesIO

    client = genai.Client()

    # A video on 'The ABCs of agent building'
    video = "https://www.youtube.com/watch?v=rjoMZyxncUI"

    response = client.models.generate_content(
        model="gemini-3.1-flash-image",
        contents=[
            Part.from_uri(
                file_uri=video,
                mime_type="video/mp4"
            ), 
            "Generate an infographic of the topics covered in this video."
        ],
        config=GenerateContentConfig(response_modalities=[Modality.TEXT, Modality.IMAGE]),
    )
    for part in response.candidates[0].content.parts:
        if part.text:
            print(part.text)
        elif part.inline_data:
            image = Image.open(BytesIO((part.inline_data.data)))
            image.save("output_folder/video-image.png")

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的[專案 ID。](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)
-
  `FILE_URI`：要納入提示詞的檔案 URI 或
  URL。可接受的值包括
  下列項目：

  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。傳送至 `gemini-3.1-flash-image` 的請求，每個請求最多可接受 14 張圖片或 10 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須是您用來登入 Google Cloud 主控台的帳號所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。


  指定 `fileURI` 時，您也必須指定檔案的媒體
  類型（`mimeType`）。如果已啟用 VPC Service Controls，
  則不支援為 `fileURI` 指定媒體檔案 URL。


  如果您在 Cloud Storage 中沒有影片檔案，可以使用
  下列公開檔案：
  `gs://cloud-samples-data/video/animals.mp4`，mime 類型為
  `video/mp4`。如要查看這部影片，
  請[開啟範例 MP4](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4) 檔案。
- `MIME_TYPE`：在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列項目：**Click to expand MIME types**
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
- `TEXT`：要納入提示詞的文字指示。例如 `What is in the video?`

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
這個檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
這個檔案：

```
@'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent" | Select-Object -Expand Content
```
下列為回應範例：

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "inlineData": {
              "mimeType": "image/png",
              "data": "IMAGE_BASE64_BYTES"
            }
          }
        ]
      },
      "finishReason": "STOP"
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 350,
    "candidatesTokenCount": 258,
    "totalTokenCount": 608
  }
}
```
關於這個範例的 URL，請注意下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後再傳回。如要降低真人觀眾感受到的延遲，請在回應生成時使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法串流傳輸回應。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。這個範例可能也支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會遭到忽略。

## 後續步驟

如需瞭解 Gemini 圖片生成的詳細資訊，請參閱下列連結：

- [使用
  Gemini 編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images)

- [Gemini 圖片生成最佳
  做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices)

- [Gemini 圖片生成與負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
