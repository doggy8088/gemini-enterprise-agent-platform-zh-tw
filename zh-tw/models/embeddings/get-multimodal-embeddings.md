---
title: "取得多模態嵌入"
original_title: "Get Multimodal Embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如要查看多模態嵌入的範例，
> 請在下列其中一個環境中執行 "Intro to multimodal embeddings" 筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro_multimodal_embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fintro_multimodal_embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/intro_multimodal_embeddings.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro_multimodal_embeddings.ipynb)

[Video](https://www.youtube.com/watch?v=d4foqxCzRuA)

<br />

多模態嵌入模型會根據您提供的輸入產生多維向量，輸入可以包括圖片、文字與影片
資料的組合。嵌入向量接著可以用於後續工作，例如圖片
分類或影片內容審查。

圖片與文字嵌入向量位於相同的語意
空間，具有相同的維度。因此，這些向量可以
互換使用，例如以文字搜尋圖片，或以圖片搜尋影片。


對於純文字嵌入用途，我們建議改用 Gemini Enterprise Agent Platform
的文字嵌入 API。例如，文字嵌入 API 可能更適合
以文字為基礎的語意搜尋、叢集、長篇文件分析，
以及其他文字擷取或問答用途。如要進一步瞭解，
請參閱 [Get text embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。

## 支援的模型

您可以使用下列模型取得多模態嵌入：

- `gemini-embedding-2`

- `multimodalembedding@001`

## 最佳做法

使用多模態嵌入模型時，請考慮下列輸入面向：

- **圖片中的文字** - 模型可以辨識圖片中的文字，類似光學字元辨識（OCR）。如果您需要區分圖片內容的說明與圖片內的文字，可以考慮使用提示詞工程來指定目標內容。例如：不要只寫 "cat"，而是依您的用途指定 "picture of a cat" 或 "the text 'cat'"。

  |---|---|
  | **the text** 'cat' | !['cat' 一詞以粗體字顯示。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/embeddings/images/txt-embedding-cat.png) *'cat' 一詞以大號粗體字算繪。* |
  | **picture of** a cat | ![一隻貓坐在木地板上。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/embeddings/images/img-embedding-cat.jpg) *圖片來源：[Manja Vitolic](https://unsplash.com/photos/gKXKBY-C-Dk)，攝於 [Unsplash](https://unsplash.com/)。* |

- **嵌入相似度** - 嵌入的內積不是校準過的機率。內積是一種相似度指標，在不同用途下可能有不同的分數分布。因此，請避免使用固定值閾值來衡量品質。改用排名方式進行擷取，或使用 sigmoid 進行分類。

## Use `gemini-embedding-2`

`gemini-embedding-2` 模型接受跨圖片、文字、文件、音訊與影片模態的交錯輸入。

### 指定工作指示以提升效能

> [!NOTE]
> **注意：**您無法使用 `task_type` 欄位為 `gemini-embedding-2` 模型指定嵌入工作。請改為將工作以指示形式納入提示詞中，如本節所述。如要進一步瞭解舊版模型的工作類型，請參閱 [task types](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt)。

您可以將嵌入用於各式各樣的工作，從分類到
文件搜尋。指定正確的工作指示有助於針對預期的關係最佳化
嵌入，將準確度與效率最大化。

下列表格展示如何使用 `gemini-embedding-2`
模型，為對稱與非對稱用途格式化查詢與文件。

**擷取用途（非對稱格式）**

| 用途 | 查詢結構 | 文件結構 |
|---|---|---|
| 搜尋查詢 | `task: search result | query: {content}` | `title: {title} | text: {content}` 如果沒有標題，使用 `title: none`。 |
| 問答 | `task: question answering | query: {content}` | `title: {title} | text: {content}` |
| 事實查核 | `task: fact checking | query: {content}` | `title: {title} | text: {content}` |
| 程式碼擷取 | `task: code retrieval | query: {content}` | `title: {title} | text: {content}` |

> [!NOTE]
> **注意：**在非對稱擷取用途中，請對您要嵌入與擷取的內容使用文件結構。

**單一輸入用途（對稱格式）**

| 用途 | 輸入結構 |
|---|---|
| 分類 | `task: classification | query: {content}` |
| 叢集 | `task: clustering | query: {content}` |
| 語意相似度 | `task: sentence similarity | query: {content}` 不要將此用於搜尋或擷取。這是為語意文字相似度設計的。 |

**Python 使用範例**

### Python

```python
# Generate embedding for a search query
def prepare_query(query):
    return f"task: search result | query: {query}"

# Generate embedding for a search document
def prepare_document(content, title=None):
    if title is None:
        title = "none"
    return f"title: {title} | text: {content}"

# Generate embedding for classification
def prepare_classification_input(content):
    return f"task: classification | query: {content}"
      
```

### API 使用方式

#### API 限制

使用 `gemini-embedding-2` 模型時，適用下列限制。

| 限制 | 值與說明 |
|---|---|
|   | **文字、圖片、文件、影片與音訊資料** |
| 輸入 token 上限 | 8192 tokens 超過 8192 tokens 的輸入會被無聲截斷。所有模態共用總計 8192 tokens 的上下文視窗。每種模態的 token 計算方式如下：- 音訊：每秒 25 tokens - 影片：每影格 66 tokens - 圖片：每張圖片 258 tokens - 文件（PDF）：以圖片形式算繪，因此每頁 258 tokens。如果啟用 OCR，會擷取額外的文字 tokens。 |
| 輸出維度 | 3072（預設，可使用 `output_dimensionality` 參數設定） |
| 圖片限制 | 每個請求 6 張圖片 |
| 圖片格式 | JPEG, PNG, WebP, BMP, HEIC, HEIF, AVIF |
| 圖片尺寸 | 每張圖片最大 16384 x 16384 像素 |
| 文件限制 | 每個請求 1 個檔案，最多 6 頁 我們強烈建議每個 PDF 1 頁，以獲得最佳品質。 |
| 文件格式 | PDF |
|   | **影片與音訊資料** |
| 影片限制 | 每個請求 1 部影片，最多 120 個影格 120 秒上限是根據預設的 1 FPS 設定。當您設定不同的 FPS 時，長度會有所不同：長度 = 120 / FPS。依預設，影片的音訊擷取為停用狀態。啟用音軌擷取選項時，長度受音訊長度上限 180 秒限制，且影片總長度同時受音訊上限與 token 上下文視窗（8192 tokens）限制。 |
| 影片格式 | 容器：MOV, MP4。編解碼器：AV1, H264, H265, VP9。 |
| 音訊限制 | 每個請求 180 秒 音訊支援針對語音最佳化。環境聲音與音樂可能無法達到最高品質。 |
| 音訊格式 | MP3, WAV |

#### 啟用音訊擷取時的影片長度

由於所有模態共用總計 8192 tokens 的上下文視窗，啟用 `audio_track_extraction` 時，影片的最長長度會有所不同：

| 模態 | token 數量 |
|---|---|
| 音訊 | 每秒 25 tokens |
| 影片影格 | 每影格 66 tokens |
| 時間戳記 | 每秒 10 tokens（每秒兩個時間戳記，格式為 "mm:ss"） |
| FPS | 由 FPS 設定決定（預設為 1） |

影片總長度同時受音訊支援上限 180 秒與 8192 token 上下文視窗限制。

**計算範例：**

如果您以預設的 1 FPS 取樣率處理影片並啟用音訊
擷取：

- **消耗速率**：每秒影片消耗 66 tokens（1 個影格）+ 25 tokens（1 秒音訊）+ 10 tokens（時間戳記）= 101 tokens。
- **最長長度**：在 8192 token 上限下，最長長度約為 8192 / 101 ≈ 81 秒。

如果輸入超過上下文視窗，超出的部分會被無聲
截斷。

### 取得多模態嵌入

## REST

```bash
PROJECT_ID="YOUR_PROJECT_ID"
LOCATION="us"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.${LOCATION}.rep.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/gemini-embedding-2:embedContent" \
  -d '{
  "content": {
    "parts": [
      {
        "text": "Whats this"
      },
      {
        "file_data": {
          "mime_type": "video/mp4",
          "file_uri": "gs://cloud-samples-data/generative-ai/video/pixel8.mp4"
        }
      }
    ]
  }
}'
      
```

## Python

```python
from google import genai
from google.genai import types

# Initialize the client.
client = genai.Client(vertexai=True, project="YOUR_PROJECT_ID", location="us")

content = types.Content(
    parts=[
        types.Part.from_text(text="Audio AI"),
        types.Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/Chirp-3-Docs-Dive.mp3",
            mime_type="audio/mpeg",
        ),
    ],
)

response = client.models.embed_content(
    model="gemini-embedding-2",
    contents=[content]
)

print(response.embeddings[0].values)
      
```

### 位置

位置是您可以在請求中指定的 [region](https://cloud.google.com/about/locations)，
用來控制資料的靜態儲存位置。可用區域清單請參閱 [Agent Platform
locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。

### 配額

如要查看 `gemini-embedding-2` 的配額上限，請參閱
[Agent Platform quotas and system limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

> [!NOTE]
> **注意：**`gemini-embedding-2` 使用所有位置共用的全域配額。您可能也會看到區域配額，那是來自預覽模型 `gemini-embedding-2-preview`。該預覽模型及其區域配額未來可能會被刪除。

### 維度

使用 `gemini-embedding-2` 模型時，您可以使用 `EmbedContentConfig` 中的 `output_dimensionality` 參數
指定較低的維度。

下列範例傳回 `128` 維向量。對於
`gemini-embedding-2`，非預設維度的輸出嵌入已經過 L2 正規化
（與 `gemini-embedding-001` 不同）。

### Python

```python
import numpy as np
from google import genai
from google.genai import types

# Initialize the client.
client = genai.Client(vertexai=True, project="YOUR_PROJECT_ID", location="us")

content = types.Content(
    parts=[
        types.Part.from_uri(
            file_uri="gs://cloud-samples-data/generative-ai/audio/Chirp-3-Docs-Dive.mp3",
            mime_type="audio/mpeg",
        ),
    ],
)

response = client.models.embed_content(
    model="gemini-embedding-2",
    contents=[content],
    config=types.EmbedContentConfig(output_dimensionality=128),
)

embedding_values_np = np.array(response.embeddings[0].values)

print(f"Embedding length: {len(embedding_values_np)}")
print(f"Norm of embedding: {np.linalg.norm(embedding_values_np):.6f}") # Should be very close to 1
      
```

### 參數

預設影片取樣率為每秒 1 個影格（FPS）。可以使用
`video_metadata` 加入額外參數：

### Python

```python
from google import genai
from google.genai import types

# Initialize the client.
client = genai.Client(vertexai=True, project="YOUR_PROJECT_ID", location="us")

content = types.Content(
    parts=[
        types.Part(
            file_data=types.FileData(
                file_uri="gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
                mime_type="video/mp4",
            ),
            video_metadata=types.VideoMetadata(
                fps=0.5,
                start_offset="10s",
                end_offset="20s",
            ),
        ),
    ]
)

response = client.models.embed_content(
    model="gemini-embedding-2",
    contents=[content]
)

print(response.embeddings[0].values)
      
```

`EmbedContentConfig` 中還有額外選項。

| 選項 | 類型 | 說明 |
|---|---|---|
| `output_dimensionality` | `int` | 降低輸出嵌入的維度。 |
| `document_ocr` | `bool` | 為文件輸入啟用 OCR。 |
| `audio_track_extraction` | `bool` | 從影片輸入擷取音訊。 |

## Use `multimodalembedding@001`

使用 `multimodalembedding@001`
模型取得文字與圖片嵌入時，適用下列限制：

| 限制 | 值與說明 |
|---|---|
|   | **文字與圖片資料** |
| 每個專案每分鐘的 API 請求數量上限 | 120-600，依區域而定 |
| 文字長度上限 | 32 tokens（\~32 個字） 文字長度上限為 32 tokens（約 32 個字）。如果輸入超過 32 tokens，模型會在內部將輸入縮短至此長度。 |
| 語言 | English |
| 圖片格式 | BMP, GIF, JPG, PNG |
| 圖片大小 | Base64 編碼圖片：20 MB（轉碼為 PNG 時） Cloud Storage 圖片：20MB（原始檔案格式） 可接受的圖片大小上限為 20 MB。為避免網路延遲增加，請使用較小的圖片。此外，模型會將圖片調整為 512 x 512 像素解析度。因此，您不需要提供更高解析度的圖片。 |
|   | **影片資料** |
| 是否支援音訊 | N/A - 模型在產生影片嵌入時不考慮音訊內容 |
| 影片格式 | AVI, FLV, MKV, MOV, MP4, MPEG, MPG, WEBM 與 WMV |
| 影片長度上限（Cloud Storage） | 無上限。不過，一次只能分析 2 分鐘的內容。 |

### 事前準備

> [!NOTE]
> Agent Platform 中的某些工作需要您使用 Agent Platform 以外的其他 Google Cloud 產品。例如，在大多數情況下，建立自訂訓練管線時必須使用 Cloud Storage 與 Artifact Registry。您可能需要執行額外的設定工作，才能使用其他 Google Cloud 產品。

1. 為您的環境設定驗證。

   選取與您打算如何使用本頁範例相符的分頁：

   ### Java


   如要在本機開發環境中使用本頁的 Java 範例，請安裝並
   初始化 gcloud CLI，然後以您的使用者憑證設定 Application Default Credentials。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者（IdP），必須先
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.
      初始化 gcloud CLI 後，更新它並安裝必要元件：

      ```bash
      gcloud components update
      gcloud components install beta
      ```
   4.

      如果您使用本機 shell，請為您的使用者
      帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，就不需要這麼做。


      如果傳回驗證錯誤，且您使用外部身分提供者
      （IdP），請確認您已
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的
   [Set up ADC for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

   ### Node.js


   如要在本機開發環境中使用本頁的 Node.js 範例，請安裝並
   初始化 gcloud CLI，然後以您的使用者憑證設定 Application Default Credentials。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者（IdP），必須先
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.
      初始化 gcloud CLI 後，更新它並安裝必要元件：

      ```bash
      gcloud components update
      gcloud components install beta
      ```
   4.

      如果您使用本機 shell，請為您的使用者
      帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，就不需要這麼做。


      如果傳回驗證錯誤，且您使用外部身分提供者
      （IdP），請確認您已
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的
   [Set up ADC for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

   ### Python


   如要在本機開發環境中使用本頁的 Python 範例，請安裝並
   初始化 gcloud CLI，然後以您的使用者憑證設定 Application Default Credentials。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者（IdP），必須先
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.
      初始化 gcloud CLI 後，更新它並安裝必要元件：

      ```bash
      gcloud components update
      gcloud components install beta
      ```
   4.

      如果您使用本機 shell，請為您的使用者
      帳戶建立本機驗證憑證：

      ```bash
      gcloud auth application-default login
      ```

      如果您使用 Cloud Shell，就不需要這麼做。


      如果傳回驗證錯誤，且您使用外部身分提供者
      （IdP），請確認您已
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的
   [Set up ADC for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

   ### REST


   如要在本機開發環境中使用本頁的 REST API 範例，請使用您提供給
   gcloud CLI 的憑證。
   1.
      [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   2. 如果您使用外部身分提供者（IdP），必須先
      [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   3.
      初始化 gcloud CLI 後，更新它並安裝必要元件：

      ```bash
      gcloud components update
      gcloud components install beta
      ```


   如要進一步瞭解，請參閱 Google Cloud 驗證文件中的
   [Authenticate for using REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。
2. 如要使用 Python SDK，請按照 [Install the Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt) 中的指示操作。如要進一步瞭解，請參閱 [Agent Platform SDK for Python API reference documentation]()。
3. 選用。查看此功能的[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。嵌入的定價取決於您傳送的資料類型（例如圖片或文字），也取決於您對某些資料類型使用的模式（例如 Video Plus、Video Standard 或 Video Essential）。

### 位置

位置是您可以在請求中指定的 [region](https://cloud.google.com/about/locations)，
用來控制資料的靜態儲存位置。可用區域清單請參閱 [Agent Platform
locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。

### 錯誤訊息

本節說明您可能遇到的常見錯誤訊息。

#### 超出配額錯誤

    google.api_core.exceptions.ResourceExhausted: 429 Quota exceeded for
    aiplatform.googleapis.com/online_prediction_requests_per_base_model with base
    model: multimodalembedding. Please submit a quota increase request.

如果這是您第一次收到此錯誤，請使用 Google Cloud 控制台
為您的專案[申請配額調整](https://docs.cloud.google.com/docs/quotas/help/request_increase)。申請調整前，請使用
下列篩選條件：

- `Service ID: aiplatform.googleapis.com`
- `metric: aiplatform.googleapis.com/online_prediction_requests_per_base_model`
- `base_model:multimodalembedding`

[前往
Quotas](https://console.cloud.google.com/iam-admin/quotas?service=aiplatform.googleapis.com&metric=aiplatform.googleapis.com/online_prediction_requests_per_base_model&base_model=multimodalembedding)

如果您已送出配額調整申請，請稍候再送出另一個
申請。如果您需要進一步提高配額，請附上持續提高配額的理由，
重複提出配額調整申請。

### 指定較低維度的嵌入

視所使用的模型而定，嵌入請求會傳回 1408
維浮點向量或 3072 維浮點向量。您可以為文字與圖片資料指定較低維度的
嵌入，以最佳化延遲與儲存空間，或
品質。較低維度的嵌入可降低儲存需求，並為後續嵌入工作（例如搜尋或推薦）提供較低的延遲。
較高維度的嵌入為這些工作提供更高的準確度，但
儲存需求與延遲也較高。

下表說明每個模型的預設維度與可用的較低
維度：

| 模型 | 預設維度（最高） | 支援的維度（範圍） | 建議的較低維度 |
|---|---|---|---|
| `gemini-embedding-2` | 3072 | 128 to 3072 | 128, 768 or 1536 |
| `multimodalembedding@001` | 1408 | 128 to 1408 | 128, 256, or 512 |

使用下列範例產生較低維度的嵌入：

### REST

<br />

加入 `parameters.dimension` 欄位即可存取較低維度。
此參數接受該模型可用的任何維度值。
例如，使用 `multimodalembedding@001` 模型時，您可以指定 `128`、`256`、`512` 或 `1408`。回應包含
所指定維度的嵌入。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">IMAGE_URI</var>: 要取得嵌入之目標圖片的 Cloud Storage URI。例如 `gs://my-bucket/embeddings/supermarket-img.png`。您也可以將圖片以 base64 編碼位元組
  字串提供：

  ```
        [...]
        "image": {
          "bytesBase64Encoded": "B64_ENCODED_IMAGE"
        }
        [...]
        
  ```
- <var translate="no">TEXT</var>: 要取得嵌入的目標文字。例如 `a
  cat`。
- <var translate="no">EMBEDDING_DIMENSION</var>: 嵌入維度的數量。較低的值在將這些嵌入用於後續工作時延遲較低，較高的值則提供更好的準確度。可用值：`128`、`256`、`512` 與 `1408`（預設）。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "image": {
        "gcsUri": "IMAGE_URI"
      },
      "text": "TEXT"
    }
  ],
  "parameters": {
    "dimension": EMBEDDING_DIMENSION
  }
}
```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict" | Select-Object -Expand Content
```
模型傳回的嵌入是您所指定維度的浮點向量。下列範例回應已為節省篇幅而縮短。


**128 維度：**

```
{
  "predictions": [
    {
      "imageEmbedding": [
        0.0279239565,
        [...128 dimension vector...]
        0.00403284049
      ],
      "textEmbedding": [
        0.202921599,
        [...128 dimension vector...]
        -0.0365431122
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

**256 維度：**

```
{
  "predictions": [
    {
      "imageEmbedding": [
        0.248620048,
        [...256 dimension vector...]
        -0.0646447465
      ],
      "textEmbedding": [
        0.0757875815,
        [...256 dimension vector...]
        -0.02749932
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

**512 維度：**

```
{
  "predictions": [
    {
      "imageEmbedding": [
        -0.0523675755,
        [...512 dimension vector...]
        -0.0444030389
      ],
      "textEmbedding": [
        -0.0592851527,
        [...512 dimension vector...]
        0.0350437127
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

<br />

### Python

```python
import os

from google import genai

# TODO (Developer) Set environment variables
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION_ID = "global"

# Supported dimensions: 128, 256, 512, 1408 (or up to 3072 for gemini-embedding-2)
EMBEDDING_DIMENSION = 128
IMAGE_URI = "gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png"
EMBEDDING_MODEL = "gemini-embedding-2"
CONTEXTUAL_TEXT = "Colosseum"


def generate_embeddings_with_lower_dimension() -> genai.types.EmbedContentResponse:
    """Generates multimodal embeddings (image + text) with custom lower dimensionality

    using the modern google-genai SDK.
    """

    client = genai.Client(
        vertexai=True,
        project=PROJECT_ID,
        location=LOCATION_ID,
    )

    image_part = genai.types.Part.from_uri(
        file_uri=IMAGE_URI,
        mime_type="image/png",
    )

    text_part = genai.types.Part.from_text(text=CONTEXTUAL_TEXT)

    contents = genai.types.Content(parts=[image_part, text_part])

    config = genai.types.EmbedContentConfig(output_dimensionality=EMBEDDING_DIMENSION)

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=[contents],
        config=config,
    )

    if response.embeddings:

        embeddings = response.embeddings[0].values

        print(f"Embeddings (dim={len(embeddings)}): {embeddings[:3]}...\n")

    print(response)

    return response

```

### Go

```go
import (
	"context"
	"encoding/json"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
	"google.golang.org/protobuf/encoding/protojson"
	"google.golang.org/protobuf/types/known/structpb"
)

// generateWithLowerDimension shows how to generate lower-dimensional embeddings for text and image inputs.
func generateWithLowerDimension(w io.Writer, project, location string) error {
	// location = "us-central1"
	ctx := context.Background()
	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	if err != nil {
		return fmt.Errorf("failed to construct API client: %w", err)
	}
	defer client.Close()

	model := "multimodalembedding@001"
	endpoint := fmt.Sprintf("projects/%s/locations/%s/publishers/google/models/%s", project, location, model)

	// This is the input to the model's prediction call. For schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#request_body
	instance, err := structpb.NewValue(map[string]any{
		"image": map[string]any{
			// Image input can be provided either as a Google Cloud Storage URI or as
			// base64-encoded bytes using the "bytesBase64Encoded" field.
			"gcsUri": "gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png",
		},
		"text": "Colosseum",
	})
	if err != nil {
		return fmt.Errorf("failed to construct request payload: %w", err)
	}

	// TODO(developer): Try different dimenions: 128, 256, 512, 1408
	outputDimensionality := 128
	params, err := structpb.NewValue(map[string]any{
		"dimension": outputDimensionality,
	})
	if err != nil {
		return fmt.Errorf("failed to construct request params: %w", err)
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint: endpoint,
		// The model supports only 1 instance per request.
		Instances:  []*structpb.Value{instance},
		Parameters: params,
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return fmt.Errorf("failed to generate embeddings: %w", err)
	}

	instanceEmbeddingsJson, err := protojson.Marshal(resp.GetPredictions()[0])
	if err != nil {
		return fmt.Errorf("failed to convert protobuf value to JSON: %w", err)
	}
	// For response schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#response-body
	var instanceEmbeddings struct {
		ImageEmbeddings []float32 `json:"imageEmbedding"`
		TextEmbeddings  []float32 `json:"textEmbedding"`
	}
	if err := json.Unmarshal(instanceEmbeddingsJson, &instanceEmbeddings); err != nil {
		return fmt.Errorf("failed to unmarshal JSON: %w", err)
	}

	imageEmbedding := instanceEmbeddings.ImageEmbeddings
	textEmbedding := instanceEmbeddings.TextEmbeddings

	fmt.Fprintf(w, "Text embedding (length=%d): %v\n", len(textEmbedding), textEmbedding)
	fmt.Fprintf(w, "Image embedding (length=%d): %v\n", len(imageEmbedding), imageEmbedding)
	// Example response:
	// Text Embedding (length=128): [0.27469793 -0.14625867 0.022280363 ... ]
	// Image Embedding (length=128): [0.06225733 -0.040650766 0.02604402 ... ]

	return nil
}
```

## 取得圖片與文字嵌入（`multimodalembedding@001`）

> [!NOTE]
> **注意：**對於純文字嵌入用途，我們建議改用 Gemini Enterprise Agent Platform 的文字嵌入 API。例如，文字嵌入 API 可能更適合以文字為基礎的語意搜尋、叢集、長篇文件分析，以及其他文字擷取或問答用途。如要進一步瞭解，請參閱 [Get text embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。

使用下列程式碼範例傳送包含圖片與文字
資料的嵌入請求。這些範例展示如何同時傳送兩種資料類型，但您也可以
只使用單一資料類型來使用此服務。

### 取得文字與圖片嵌入

### REST


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">TEXT</var>: 要取得嵌入的目標文字。例如 `a
  cat`。
- <var translate="no">B64_ENCODED_IMG</var>: 要取得嵌入的目標圖片。圖片必須以 [base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt) 位元組字串指定。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "text": "TEXT",
      "image": {
        "bytesBase64Encoded": "B64_ENCODED_IMG"
      }
    }
  ]
}
```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict" | Select-Object -Expand Content
```
模型傳回的嵌入是 1408 維浮點向量。下列範例回應已為節省篇幅而縮短。

```
{
  "predictions": [
    {
      "textEmbedding": [
        0.010477379,
        -0.00399621,
        0.00576670747,
        [...]
        -0.00823613815,
        -0.0169572588,
        -0.00472954148
      ],
      "imageEmbedding": [
        0.00262696808,
        -0.00198890246,
        0.0152047109,
        -0.0103145819,
        [...]
        0.0324628279,
        0.0284924973,
        0.011650892,
        -0.00452344026
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Python


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google import genai
from google.genai import types


def embed_content() -> types.EmbedContentResponse:
    client = genai.Client()

    content = types.Content(
        parts=[
            types.Part.from_uri(
                file_uri="gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png",
                mime_type="image/png",
            ),
            types.Part.from_text(text="Colosseum"),
        ],
    )

    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=[content],
        config=types.EmbedContentConfig(
            output_dimensionality=1408,
        ),
    )
    print(response)
    # Example response:
    # embeddings=[ContentEmbedding(values=[-0.0123147098, 0.0727171078, ...])]
    return response

```

### Node.js


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';
// const baseImagePath = 'YOUR_BASE_IMAGE_PATH';
// const textPrompt = 'YOUR_TEXT_PROMPT';
const aiplatform = require('@google-cloud/aiplatform');

// Imports the Google Cloud Prediction service client
const {PredictionServiceClient} = aiplatform.v1;

// Import the helper module for converting arbitrary protobuf.Value objects.
const {helpers} = aiplatform;

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};
const publisher = 'google';
const model = 'multimodalembedding@001';

// Instantiates a client
const predictionServiceClient = new PredictionServiceClient(clientOptions);

async function predictImageFromImageAndText() {
  // Configure the parent resource
  const endpoint = `projects/${project}/locations/${location}/publishers/${publisher}/models/${model}`;

  const fs = require('fs');
  const imageFile = fs.readFileSync(baseImagePath);

  // Convert the image data to a Buffer and base64 encode it.
  const encodedImage = Buffer.from(imageFile).toString('base64');

  const prompt = {
    text: textPrompt,
    image: {
      bytesBase64Encoded: encodedImage,
    },
  };
  const instanceValue = helpers.toValue(prompt);
  const instances = [instanceValue];

  const parameter = {
    sampleCount: 1,
  };
  const parameters = helpers.toValue(parameter);

  const request = {
    endpoint,
    instances,
    parameters,
  };

  // Predict request
  const [response] = await predictionServiceClient.predict(request);
  console.log('Get image embedding response');
  const predictions = response.predictions;
  console.log('\tPredictions :');
  for (const prediction of predictions) {
    console.log(`\t\tPrediction : ${JSON.stringify(prediction)}`);
  }
}

await predictImageFromImageAndText();
```

### Java


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1beta1.EndpointName;
import com.google.cloud.aiplatform.v1beta1.PredictResponse;
import com.google.cloud.aiplatform.v1beta1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1beta1.PredictionServiceSettings;
import com.google.gson.Gson;
import com.google.gson.JsonObject;
import com.google.protobuf.InvalidProtocolBufferException;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Base64;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class PredictImageFromImageAndTextSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace this variable before running the sample.
    String project = "YOUR_PROJECT_ID";
    String textPrompt = "YOUR_TEXT_PROMPT";
    String baseImagePath = "YOUR_BASE_IMAGE_PATH";

    // Learn how to use text prompts to update an image:
    // https://cloud.google.com/vertex-ai/docs/generative-ai/image/edit-images
    Map<String, Object> parameters = new HashMap<String, Object>();
    parameters.put("sampleCount", 1);

    String location = "us-central1";
    String publisher = "google";
    String model = "multimodalembedding@001";

    predictImageFromImageAndText(
        project, location, publisher, model, textPrompt, baseImagePath, parameters);
  }

  // Update images using text prompts
  public static void predictImageFromImageAndText(
      String project,
      String location,
      String publisher,
      String model,
      String textPrompt,
      String baseImagePath,
      Map<String, Object> parameters)
      throws IOException {
    final String endpoint = String.format("%s-aiplatform.googleapis.com:443", location);
    final PredictionServiceSettings predictionServiceSettings =
        PredictionServiceSettings.newBuilder().setEndpoint(endpoint).build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (PredictionServiceClient predictionServiceClient =
        PredictionServiceClient.create(predictionServiceSettings)) {
      final EndpointName endpointName =
          EndpointName.ofProjectLocationPublisherModelName(project, location, publisher, model);

      // Convert the image to Base64
      byte[] imageData = Base64.getEncoder().encode(Files.readAllBytes(Paths.get(baseImagePath)));
      String encodedImage = new String(imageData, StandardCharsets.UTF_8);

      JsonObject jsonInstance = new JsonObject();
      jsonInstance.addProperty("text", textPrompt);
      JsonObject jsonImage = new JsonObject();
      jsonImage.addProperty("bytesBase64Encoded", encodedImage);
      jsonInstance.add("image", jsonImage);

      Value instanceValue = stringToValue(jsonInstance.toString());
      List<Value> instances = new ArrayList<>();
      instances.add(instanceValue);

      Gson gson = new Gson();
      String gsonString = gson.toJson(parameters);
      Value parameterValue = stringToValue(gsonString);

      PredictResponse predictResponse =
          predictionServiceClient.predict(endpointName, instances, parameterValue);
      System.out.println("Predict Response");
      System.out.println(predictResponse);
      for (Value prediction : predictResponse.getPredictionsList()) {
        System.out.format("\tPrediction: %s\n", prediction);
      }
    }
  }

  // Convert a Json string to a protobuf.Value
  static Value stringToValue(String value) throws InvalidProtocolBufferException {
    Value.Builder builder = Value.newBuilder();
    JsonFormat.parser().merge(value, builder);
    return builder.build();
  }
}
```

### Go


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Go 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"encoding/json"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
	"google.golang.org/protobuf/encoding/protojson"
	"google.golang.org/protobuf/types/known/structpb"
)

// generateForTextAndImage shows how to use the multimodal model to generate embeddings for
// text and image inputs.
func generateForTextAndImage(w io.Writer, project, location string) error {
	// location = "us-central1"
	ctx := context.Background()
	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	if err != nil {
		return fmt.Errorf("failed to construct API client: %w", err)
	}
	defer client.Close()

	model := "multimodalembedding@001"
	endpoint := fmt.Sprintf("projects/%s/locations/%s/publishers/google/models/%s", project, location, model)

	// This is the input to the model's prediction call. For schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#request_body
	instance, err := structpb.NewValue(map[string]any{
		"image": map[string]any{
			// Image input can be provided either as a Google Cloud Storage URI or as
			// base64-encoded bytes using the "bytesBase64Encoded" field.
			"gcsUri": "gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png",
		},
		"text": "Colosseum",
	})
	if err != nil {
		return fmt.Errorf("failed to construct request payload: %w", err)
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint: endpoint,
		// The model supports only 1 instance per request.
		Instances: []*structpb.Value{instance},
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return fmt.Errorf("failed to generate embeddings: %w", err)
	}

	instanceEmbeddingsJson, err := protojson.Marshal(resp.GetPredictions()[0])
	if err != nil {
		return fmt.Errorf("failed to convert protobuf value to JSON: %w", err)
	}
	// For response schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#response-body
	var instanceEmbeddings struct {
		ImageEmbeddings []float32 `json:"imageEmbedding"`
		TextEmbeddings  []float32 `json:"textEmbedding"`
	}
	if err := json.Unmarshal(instanceEmbeddingsJson, &instanceEmbeddings); err != nil {
		return fmt.Errorf("failed to unmarshal JSON: %w", err)
	}

	imageEmbedding := instanceEmbeddings.ImageEmbeddings
	textEmbedding := instanceEmbeddings.TextEmbeddings

	fmt.Fprintf(w, "Text embedding (length=%d): %v\n", len(textEmbedding), textEmbedding)
	fmt.Fprintf(w, "Image embedding (length=%d): %v\n", len(imageEmbedding), imageEmbedding)
	// Example response:
	// Text embedding (length=1408): [0.0023026613 0.027898183 -0.011858357 ... ]
	// Image embedding (length=1408): [-0.012314269 0.07271844 0.00020170923 ... ]

	return nil
}
```

<br />

## 取得影片、圖片或文字嵌入（`multimodalembedding@001`）

傳送嵌入請求時，您可以只指定輸入影片，或
指定影片、圖片與文字資料的組合。

### 影片嵌入模式

影片嵌入可以使用三種模式：Essential、Standard 或
Plus。模式對應所產生嵌入的密度，可以透過請求中的 `interval_sec` 設定來指定。每個長度為
`interval_sec` 的影片區間都會產生一個嵌入。影片區間長度下限為 4 秒。區間長度超過 120 秒
可能會對所產生嵌入的品質造成負面影響。

影片嵌入的定價取決於您使用的模式。如要進一步瞭解，
請參閱 [定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

下表彙總您可以使用的三種影片嵌入模式：

| 模式 | 每分鐘嵌入數量上限 | 影片嵌入間隔（最小值） |
|---|---|---|
| Essential | 4 | 15 相當於： `intervalSec` \>= 15 |
| Standard | 8 | 8 相當於： 8 \<= `intervalSec` \< 15 |
| Plus | 15 | 4 相當於： 4 \<= `intervalSec` \< 8 |

### 影片嵌入最佳做法

傳送影片嵌入請求時，請考慮下列事項：

- 如要為任意長度輸入影片的前兩分鐘產生單一嵌入，
  請使用下列 `videoSegmentConfig` 設定：

  `request.json`:

  ```javascript
  // other request body content
  "videoSegmentConfig": {
    "intervalSec": 120
  }
  // other request body content
  ```
- 如要為長度超過兩分鐘的影片產生嵌入，
  您可以傳送多個請求，在
  `videoSegmentConfig` 中指定開始與結束時間：

  `request1.json`:

  ```javascript
  // other request body content
  "videoSegmentConfig": {
    "startOffsetSec": 0,
    "endOffsetSec": 120
  }
  // other request body content
  ```

  `request2.json`:

  ```javascript
  // other request body content
  "videoSegmentConfig": {
    "startOffsetSec": 120,
    "endOffsetSec": 240
  }
  // other request body content
  ```

  ### 取得影片嵌入

使用下列範例只取得影片內容的嵌入。

### REST

下列範例使用位於 Cloud Storage 的影片。您也可以
使用 `video.bytesBase64Encoded` 欄位，提供影片的
[base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)字串表示。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">VIDEO_URI</var>: 要取得嵌入之目標影片的 Cloud Storage URI。例如 `gs://my-bucket/embeddings/supermarket-video.mp4`。您也可以將影片以 base64 編碼位元組
  字串提供：

  ```
  [...]
  "video": {
    "bytesBase64Encoded": "B64_ENCODED_VIDEO"
  }
  [...]
        
  ```
- `videoSegmentConfig` (<var translate="no">START_SECOND</var>, <var translate="no">END_SECOND</var>, <var translate="no">INTERVAL_SECONDS</var>)。選用。要產生嵌入的特定影片片段（以秒為單位）。

  > [!CAUTION]
  > 您為 `videoSegmentConfig.intervalSec` 設定的值會影響您的計費定價層級。如要進一步瞭解，請參閱 [video embedding modes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#video-modes) 一節與 [pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 頁面。

  例如：

  ```
  [...]
  "videoSegmentConfig": {
    "startOffsetSec": 10,
    "endOffsetSec": 60,
    "intervalSec": 10
  }
  [...]
  ```


  使用此設定可指定 10 秒至 60 秒的影片資料，並
  為下列 10 秒影片區間產生嵌入：\[10, 20)、
  \[20, 30)、\[30, 40)、\[40, 50)、\[50, 60)。此影片區間
  （`"intervalSec": 10`）屬於 [Standard
  影片嵌入模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#video-modes)，您將按 [Standard 模式定價費率](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 收費。


  如果您省略 `videoSegmentConfig`，服務會使用下列
  預設值：`"videoSegmentConfig": { "startOffsetSec": 0,
  "endOffsetSec": 120, "intervalSec": 16 }`。此影片區間
  （`"intervalSec": 16`）屬於 [Essential
  影片嵌入模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#video-modes)，使用者將按 [Essential 模式定價費率](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 收費。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "video": {
        "gcsUri": "VIDEO_URI",
        "videoSegmentConfig": {
          "startOffsetSec": START_SECOND,
          "endOffsetSec": END_SECOND,
          "intervalSec": INTERVAL_SECONDS
        }
      }
    }
  ]
}
```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict" | Select-Object -Expand Content
```
模型傳回的嵌入是 1408 維浮點向量。下列範例回應已為節省篇幅而縮短。

**回應（7 秒影片，未指定 `videoSegmentConfig`）：**

```
{
  "predictions": [
    {
      "videoEmbeddings": [
        {
          "endOffsetSec": 7,
          "embedding": [
            -0.0045467657,
            0.0258095954,
            0.0146885719,
            0.00945400633,
            [...]
            -0.0023291884,
            -0.00493789,
            0.00975185353,
            0.0168156829
          ],
          "startOffsetSec": 0
        }
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

**回應（59 秒影片，使用下列影片片段設定：`"videoSegmentConfig": { "startOffsetSec": 0, "endOffsetSec": 60, "intervalSec": 10 }`）：**

```
{
  "predictions": [
    {
      "videoEmbeddings": [
        {
          "endOffsetSec": 10,
          "startOffsetSec": 0,
          "embedding": [
            -0.00683252793,
            0.0390476175,
            [...]
            0.00657121744,
            0.013023301
          ]
        },
        {
          "startOffsetSec": 10,
          "endOffsetSec": 20,
          "embedding": [
            -0.0104404651,
            0.0357737206,
            [...]
            0.00509833824,
            0.0131902946
          ]
        },
        {
          "startOffsetSec": 20,
          "embedding": [
            -0.0113538112,
            0.0305239167,
            [...]
            -0.00195809244,
            0.00941874553
          ],
          "endOffsetSec": 30
        },
        {
          "embedding": [
            -0.00299320649,
            0.0322436653,
            [...]
            -0.00993082579,
            0.00968887936
          ],
          "startOffsetSec": 30,
          "endOffsetSec": 40
        },
        {
          "endOffsetSec": 50,
          "startOffsetSec": 40,
          "embedding": [
            -0.00591270532,
            0.0368893594,
            [...]
            -0.00219071587,
            0.0042470959
          ]
        },
        {
          "embedding": [
            -0.00458270218,
            0.0368121453,
            [...]
            -0.00317760976,
            0.00595594104
          ],
          "endOffsetSec": 59,
          "startOffsetSec": 50
        }
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Python


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google import genai
from google.genai import types


def embed_content() -> types.EmbedContentResponse:
    client = genai.Client()

    part = types.Part(
        file_data=types.FileData(
            file_uri="gs://cloud-samples-data/vertex-ai-vision/highway_vehicles.mp4",
            mime_type="video/mp4",
        ),
        video_metadata=types.VideoMetadata(end_offset="1s"),
    )

    content = types.Content(parts=[part])

    response = client.models.embed_content(
        model="gemini-embedding-2",
        contents=[content],
    )
    print(response)
    # Example response:
    # embeddings=[ContentEmbedding(values=[-0.0123147098, 0.0727171078, ...])]
    return response

```

### Go


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Go 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"time"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
	"google.golang.org/protobuf/encoding/protojson"
	"google.golang.org/protobuf/types/known/structpb"
)

// generateForVideo shows how to use the multimodal model to generate embeddings for video input.
func generateForVideo(w io.Writer, project, location string) error {
	// location = "us-central1"

	// The default context timeout may be not enough to process a video input.
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Second)
	defer cancel()

	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	if err != nil {
		return fmt.Errorf("failed to construct API client: %w", err)
	}
	defer client.Close()

	model := "multimodalembedding@001"
	endpoint := fmt.Sprintf("projects/%s/locations/%s/publishers/google/models/%s", project, location, model)

	// This is the input to the model's prediction call. For schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#request_body
	instances, err := structpb.NewValue(map[string]any{
		"video": map[string]any{
			// Video input can be provided either as a Google Cloud Storage URI or as base64-encoded
			// bytes using the "bytesBase64Encoded" field.
			"gcsUri": "gs://cloud-samples-data/vertex-ai-vision/highway_vehicles.mp4",
			"videoSegmentConfig": map[string]any{
				"startOffsetSec": 1,
				"endOffsetSec":   5,
			},
		},
	})
	if err != nil {
		return fmt.Errorf("failed to construct request payload: %w", err)
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint: endpoint,
		// The model supports only 1 instance per request.
		Instances: []*structpb.Value{instances},
	}
	resp, err := client.Predict(ctx, req)
	if err != nil {
		return fmt.Errorf("failed to generate embeddings: %w", err)
	}

	instanceEmbeddingsJson, err := protojson.Marshal(resp.GetPredictions()[0])
	if err != nil {
		return fmt.Errorf("failed to convert protobuf value to JSON: %w", err)
	}
	// For response schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#response-body
	var instanceEmbeddings struct {
		VideoEmbeddings []struct {
			Embedding      []float32 `json:"embedding"`
			StartOffsetSec float64   `json:"startOffsetSec"`
			EndOffsetSec   float64   `json:"endOffsetSec"`
		} `json:"videoEmbeddings"`
	}
	if err := json.Unmarshal(instanceEmbeddingsJson, &instanceEmbeddings); err != nil {
		return fmt.Errorf("failed to unmarshal json: %w", err)
	}
	// Get the embedding for our single video segment (`.videoEmbeddings` object has one entry per
	// each processed segment).
	videoEmbedding := instanceEmbeddings.VideoEmbeddings[0]

	fmt.Fprintf(w, "Video embedding (seconds: %.f-%.f; length=%d): %v\n",
		videoEmbedding.StartOffsetSec,
		videoEmbedding.EndOffsetSec,
		len(videoEmbedding.Embedding),
		videoEmbedding.Embedding,
	)
	// Example response:
	// Video embedding (seconds: 1-5; length=1408): [-0.016427778 0.032878537 -0.030755188 ... ]

	return nil
}
```

<br />

### 取得圖片、文字與影片嵌入

使用下列範例取得影片、文字與圖片內容的嵌入。

### REST

下列範例使用圖片、文字與影片資料。您可以在請求主體中使用這些
資料類型的任何組合。

此外，此
範例使用位於 Cloud Storage 的影片。您也可以
使用 `video.bytesBase64Encoded` 欄位，提供影片的
[base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)字串表示。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_ID</var>: 您的 Google Cloud [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">TEXT</var>: 要取得嵌入的目標文字。例如 `a
  cat`。
- <var translate="no">IMAGE_URI</var>: 要取得嵌入之目標圖片的 Cloud Storage URI。例如 `gs://my-bucket/embeddings/supermarket-img.png`。
  您也可以將圖片以 base64 編碼位元組字串提供：

  ```
  [...]
  "image": {
    "bytesBase64Encoded": "B64_ENCODED_IMAGE"
  }
  [...]
  ```
- <var translate="no">VIDEO_URI</var>: 要取得嵌入之目標影片的 Cloud Storage URI。例如 `gs://my-bucket/embeddings/supermarket-video.mp4`。您也可以將影片以 base64 編碼位元組
  字串提供：

  ```
  [...]
  "video": {
    "bytesBase64Encoded": "B64_ENCODED_VIDEO"
  }
  [...]
  ```
- `videoSegmentConfig` (<var translate="no">START_SECOND</var>, <var translate="no">END_SECOND</var>, <var translate="no">INTERVAL_SECONDS</var>)。選用。要產生嵌入的特定影片片段（以秒為單位）。

  > [!CAUTION]
  > 您為 `videoSegmentConfig.intervalSec` 設定的值會影響您的計費定價層級。如要進一步瞭解，請參閱 [video embedding modes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#video-modes) 一節與 [pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 頁面。

  例如：

  ```
  [...]
    "videoSegmentConfig": {
      "startOffsetSec": 10,
      "endOffsetSec": 60,
      "intervalSec": 10
    }
    [...]
  ```


  使用此設定可指定 10 秒至 60 秒的影片資料，並
  為下列 10 秒影片區間產生嵌入：\[10, 20)、
  \[20, 30)、\[30, 40)、\[40, 50)、\[50, 60)。此影片區間
  （`"intervalSec": 10`）屬於 [Standard
  影片嵌入模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#video-modes)，您將按 [Standard 模式定價費率](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 收費。


  如果您省略 `videoSegmentConfig`，服務會使用下列
  預設值：`"videoSegmentConfig": { "startOffsetSec": 0,
  "endOffsetSec": 120, "intervalSec": 16 }`。此影片區間
  （`"intervalSec": 16`）屬於 [Essential
  影片嵌入模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings#video-modes)，使用者將按 [Essential 模式定價費率](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing) 收費。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "text": "TEXT",
      "image": {
        "gcsUri": "IMAGE_URI"
      },
      "video": {
        "gcsUri": "VIDEO_URI",
        "videoSegmentConfig": {
          "startOffsetSec": START_SECOND,
          "endOffsetSec": END_SECOND,
          "intervalSec": INTERVAL_SECONDS
        }
      }
    }
  ]
}
```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/multimodalembedding@001:predict" | Select-Object -Expand Content
```
模型傳回的嵌入是 1408 維浮點向量。下列範例回應已為節省篇幅而縮短。

```
{
  "predictions": [
    {
      "textEmbedding": [
        0.0105433334,
        -0.00302835181,
        0.00656806398,
        0.00603460241,
        [...]
        0.00445805816,
        0.0139605571,
        -0.00170318608,
        -0.00490092579
      ],
      "videoEmbeddings": [
        {
          "startOffsetSec": 0,
          "endOffsetSec": 7,
          "embedding": [
            -0.00673126569,
            0.0248149596,
            0.0128901172,
            0.0107588246,
            [...]
            -0.00180952181,
            -0.0054573305,
            0.0117037306,
            0.0169312079
          ]
        }
      ],
      "imageEmbedding": [
        -0.00728622358,
        0.031021487,
        -0.00206603738,
        0.0273937676,
        [...]
        -0.00204976718,
        0.00321615417,
        0.0121978866,
        0.0193375275
      ]
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Python


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python

import os

from google import genai

# Environment configuration
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
LOCATION_ID = "global"

EMBEDDING_MODEL = "gemini-embedding-2"
IMAGE_URI = "gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png"
VIDEO_URI = "gs://cloud-samples-data/vertex-ai-vision/highway_vehicles.mp4"
CONTEXTUAL_TEXT = "Cars on Highway"


def get_image_video_text_embeddings() -> genai.types.EmbedContentResponse:
    """Generates multimodal embeddings from image, video, and text using the google-genai SDK."""

    client = genai.Client(
        vertexai=True,
        project=PROJECT_ID,
        location=LOCATION_ID,
    )

    image_part = genai.types.Part.from_uri(
        file_uri=IMAGE_URI,
        mime_type="image/png",
    )

    video_part = genai.types.Part.from_uri(
        file_uri=VIDEO_URI,
        mime_type="video/mp4",
    )

    content = genai.types.Content(
        parts=[image_part, video_part, genai.types.Part.from_text(text=CONTEXTUAL_TEXT)]
    )

    # Joint/Interleaved Multimodal Embedding (Image + Video + Text in same vector space)
    response = client.models.embed_content(model=EMBEDDING_MODEL, contents=content)

    if response.embeddings:

        vector = response.embeddings[0].values

        print(f"Embeddings ({len(vector)} dims): {vector[:3]}...")

    print(response)

    return response

```

### Go


在試用此範例之前，請先按照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Go 設定指示操作。


如要向 Agent Platform 驗證，請設定 Application Default Credentials。
如要進一步瞭解，請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"time"

	aiplatform "cloud.google.com/go/aiplatform/apiv1beta1"
	aiplatformpb "cloud.google.com/go/aiplatform/apiv1beta1/aiplatformpb"
	"google.golang.org/api/option"
	"google.golang.org/protobuf/encoding/protojson"
	"google.golang.org/protobuf/types/known/structpb"
)

// generateForImageTextAndVideo shows how to use the multimodal model to generate embeddings for
// image, text and video data.
func generateForImageTextAndVideo(w io.Writer, project, location string) error {
	// location = "us-central1"

	// The default context timeout may be not enough to process a video input.
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Second)
	defer cancel()

	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	if err != nil {
		return fmt.Errorf("failed to construct API client: %w", err)
	}
	defer client.Close()

	model := "multimodalembedding@001"
	endpoint := fmt.Sprintf("projects/%s/locations/%s/publishers/google/models/%s", project, location, model)

	// This is the input to the model's prediction call. For schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#request_body
	instance, err := structpb.NewValue(map[string]any{
		"text": "Domestic cats in natural conditions",
		"image": map[string]any{
			// Image and video inputs can be provided either as a Google Cloud Storage URI or as
			// base64-encoded bytes using the "bytesBase64Encoded" field.
			"gcsUri": "gs://cloud-samples-data/generative-ai/image/320px-Felis_catus-cat_on_snow.jpg",
		},
		"video": map[string]any{
			"gcsUri": "gs://cloud-samples-data/video/cat.mp4",
		},
	})
	if err != nil {
		return fmt.Errorf("failed to construct request payload: %w", err)
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint: endpoint,
		// The model supports only 1 instance per request.
		Instances: []*structpb.Value{instance},
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return fmt.Errorf("failed to generate embeddings: %w", err)
	}

	instanceEmbeddingsJson, err := protojson.Marshal(resp.GetPredictions()[0])
	if err != nil {
		return fmt.Errorf("failed to convert protobuf value to JSON: %w", err)
	}
	// For response schema, see:
	// https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/multimodal-embeddings-api#response-body
	var instanceEmbeddings struct {
		ImageEmbeddings []float32 `json:"imageEmbedding"`
		TextEmbeddings  []float32 `json:"textEmbedding"`
		VideoEmbeddings []struct {
			Embedding      []float32 `json:"embedding"`
			StartOffsetSec float64   `json:"startOffsetSec"`
			EndOffsetSec   float64   `json:"endOffsetSec"`
		} `json:"videoEmbeddings"`
	}
	if err := json.Unmarshal(instanceEmbeddingsJson, &instanceEmbeddings); err != nil {
		return fmt.Errorf("failed to unmarshal JSON: %w", err)
	}

	imageEmbedding := instanceEmbeddings.ImageEmbeddings
	textEmbedding := instanceEmbeddings.TextEmbeddings
	// Get the embedding for our single video segment (`.videoEmbeddings` object has one entry per
	// each processed segment).
	videoEmbedding := instanceEmbeddings.VideoEmbeddings[0].Embedding

	fmt.Fprintf(w, "Image embedding (length=%d): %v\n", len(imageEmbedding), imageEmbedding)
	fmt.Fprintf(w, "Text embedding (length=%d): %v\n", len(textEmbedding), textEmbedding)
	fmt.Fprintf(w, "Video embedding (length=%d): %v\n", len(videoEmbedding), videoEmbedding)
	// Example response:
	// Image embedding (length=1408): [-0.01558477 0.0258355 0.016342038 ... ]
	// Text embedding (length=1408): [-0.005894961 0.008349559 0.015355394 ... ]
	// Video embedding (length=1408): [-0.018867437 0.013997682 0.0012682161 ... ]

	return nil
}
```

<br />

## 後續步驟

- 閱讀部落格文章 ["What is Multimodal Search: 'LLMs with vision' change
  businesses"](https://cloud.google.com/blog/products/ai-machine-learning/multimodal-generative-ai-search)。
- 純文字用途（以文字為基礎的語意搜尋、叢集、長篇文件分析，以及其他文字擷取或問答用途）的相關資訊，請參閱 [Get text embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。
- 在 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden) 中探索更多預先訓練的模型。
- 瞭解 [Gemini Enterprise Agent Platform 中的負責任 AI 最佳做法與安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai)。