---
title: "產生虛擬試穿圖像"
original_title: "Generate Virtual Try On Images"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/generate-virtual-try-on-images"
lastmod: "2026-11-24T17:59:22+00:00"
---

Virtual Try-On 可讓您產生人物虛擬試穿服飾
產品的圖像。您提供一張人物圖像和一張服飾產品圖像，
Virtual Try-On 便會產生該人物穿著該
產品的圖像。

下列模型支援產生虛擬試穿圖像：

#### 點按展開支援的模型

- [`virtual-try-on-001`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt)
- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)

[在 Colab 中試用 Virtual Try-On](https://colab.sandbox.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/virtual_try_on.ipynb)

## 事前準備

1. 為您的環境設定驗證。

   選取與您打算如何使用本頁範例相對應的分頁：

   ### Python


   若要在本機開發環境中使用本頁的 Python 範例，請安裝並
   初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者 (IdP)，必須先
      [使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.

      如果您使用本機殼層，請為您的使用者
      帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，則不需要這麼做。


      如果回傳驗證錯誤，且您使用的是外部身分提供者
      (IdP)，請確認您已
      [使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   詳情請參閱 Google Cloud 驗證文件中的
   [為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)
   。

   ### REST


   若要在本機開發環境中使用本頁的 REST API 範例，請使用
   您提供給 gcloud CLI 的憑證。
   1. [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。
   2. 如果您使用外部身分提供者 (IdP)，必須先 [使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   詳情請參閱 Google Cloud 驗證文件中的
   [驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)
   。

## 產生圖像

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

```python
from google import genai
from google.genai.types import RecontextImageSource, ProductImage

client = genai.Client()

# TODO(developer): Update and un-comment below line
# output_file = "output-image.png"

image = client.models.recontext_image(
    model="virtual-try-on-001",
    source=RecontextImageSource(
        person_image=Image.from_file(location="test_resources/man.png"),
        product_images=[
            ProductImage(product_image=Image.from_file(location="test_resources/sweater.jpg"))
        ],
    ),
)

image.generated_images[0].image.save(output_file)

print(f"Created output image using {len(image.generated_images[0].image.image_bytes)} bytes")
# Example response:
# Created output image using 1234567 bytes
```

### REST

如要進一步瞭解 Virtual Try-On API，請參閱下列內容：

- [方法：
  `endpoints.predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict)
- [`VirtualTryOnModelInstance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelInstance.md.txt)
- [`VirtualTryOnModelParams`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelParams.md.txt)
- [`VirtualTryOnModelResult`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/VirtualTryOnModelResult.md.txt)


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">REGION</var>：您的專案所在的區域。如要進一步瞭解支援的區域，請參閱 [部署
  與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">BASE64_PERSON_IMAGE</var>：以 Base64 編碼的人物圖像。
- <var translate="no">BASE64_PRODUCT_IMAGE</var>：以 Base64 編碼的產品圖像。
- <var translate="no">IMAGE_COUNT</var>：要產生的圖像數量。可接受的值範圍為 `1` 到 `4`。
- <var translate="no">GCS_OUTPUT_PATH</var>：用來儲存虛擬試穿輸出的 Cloud Storage 路徑。


HTTP 方法與 URL：

```
POST https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/publishers/google/models/virtual-try-on-001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "personImage": {
        "image": {
          "bytesBase64Encoded": "BASE64_PERSON_IMAGE"
        }
      },
      "productImages": [
        {
          "image": {
            "bytesBase64Encoded": "BASE64_PRODUCT_IMAGE"
          }
        }
      ]
    }
  ],
  "parameters": {
    "sampleCount": IMAGE_COUNT,
    "storageUri": "GCS_OUTPUT_PATH"
  }
}
```

如要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) , or by using [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt), which automatically logs you into the `gcloud` CLI . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/publishers/google/models/virtual-try-on-001:predict"
```

#### PowerShell

> [!NOTE]
> **Note:** The following command assumes that you have logged in to the `gcloud` CLI with your user account by running [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) or [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) . You can check the currently active account by running [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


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
    -Uri "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/publishers/google/models/virtual-try-on-001:predict" | Select-Object -Expand Content
```
請求會回傳圖像物件。在此範例中，會回傳兩個圖像物件，其中包含兩個以 Base64 編碼圖像形式存在的預測物件。

```
{
  "predictions": [
    {
      "mimeType": "image/png",
      "bytesBase64Encoded": "BASE64_IMG_BYTES"
    },
    {
      "bytesBase64Encoded": "BASE64_IMG_BYTES",
      "mimeType": "image/png"
    }
  ]
}
```

<br />
