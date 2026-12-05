---
title: "圖片理解"
original_title: "Image Understanding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding"
lastmod: "2026-12-04T15:33:53+00:00"
---

> [!NOTE]
> 如需圖片理解的範例，請在下列任一環境中執行「Intro to Multimodal Use Cases with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/intro_multimodal_use_cases.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fintro_multimodal_use_cases.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/use-cases/intro_multimodal_use_cases.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/intro_multimodal_use_cases.ipynb)

您可以將圖片加入 Gemini 請求，執行涉及理解所含圖片內容的任務。本頁說明如何使用 Google Cloud 主控台與 Agent Platform API，將圖片加入您在 Gemini Enterprise Agent Platform 中向 Gemini 提出的請求。

## 支援的模型

下表列出支援圖片理解的模型：

| 模型 | 媒體詳細資訊 | MIME 類型 |
|---|---|---|
| - [Virtual Try-On](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/vto/virtual-try-on-001.md.txt) | - 每個提示詞的圖片數量上限： 2 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限： 7 MB - 每個提示詞的輸出圖片數量上限： 4 - 支援的長寬比： 與輸入圖片相同 - 支援的解析度： 與輸入圖片相同 | - `image/png` - `image/jpeg` |
| - [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview | - 每個提示詞的圖片數量上限： 10 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限： 20 GiB - 支援的長寬比： 16:9, 9:16 - 支援的解析度： 720p | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) - [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview | - 每個提示詞的圖片數量上限： 10 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限： 20 MB - 來自 Google Cloud Storage 時，每個檔案的大小上限： 30 MB | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) - [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) - [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) - [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) - [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | - 每個提示詞的圖片數量上限： 3,000 （圖片與文件合計） - 內嵌部分大小上限 (GenerateContent API)： 256 MB - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB minus 500 KiB - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） - 預設解析度 tokens： 1,120 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) - [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) - [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) - [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) - [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) - [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) - [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) - [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) - [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview - [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) - [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview | - 每個提示詞的圖片數量上限： 3,000 （圖片與 PDF 合計） - 內嵌部分大小上限 (GenerateContent API)： 256 MB - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB minus 500 KiB - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） - 預設解析度 tokens： 1,120 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | - 標準輸入解析度： 768 x 768 - 自訂虛擬頭像參考圖片的最低解析度： 704 x 1280 （直向） or 1280 x 704 （橫向） | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | - 每個提示詞的圖片數量上限： 14 - 內嵌部分大小上限： 256 MB - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB minus 500 KiB - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） - 每個提示詞的輸出圖片數量上限： 上限為 4,096 個輸出 tokens - 支援的長寬比： 1:1, 1:4, 4:1, 1:8, 8:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9 - 支援的解析度： 1K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | - 每個提示詞的圖片數量上限： 14 - 內嵌部分大小上限： 256 MB - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB minus 500 KiB - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） - 每個提示詞的輸出圖片數量上限： 上限為 32,768 個輸出 tokens - 支援的長寬比： 1:1, 3:2, 2:3, 3:4, 1:4, 4:1, 4:3, 4:5, 5:4, 1:8, 8:1, 9:16, 16:9, 21:9 - 支援的解析度： 512, 1K, 2K, 4K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) - [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | - 每個提示詞的圖片數量上限： 14 - 內嵌部分大小上限： 256 MB - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB minus 500 KiB - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） - 每個提示詞的輸出圖片數量上限： 上限為 32,768 個輸出 tokens - 支援的長寬比： 1:1, 3:2, 2:3, 3:4, 1:4, 4:1, 4:3, 4:5, 5:4, 1:8, 8:1, 9:16, 16:9, 21:9 - 支援的解析度： 1K, 2K, 4K | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) - [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) - [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | - 每個提示詞的圖片數量上限： 3,000 (images and PDFs combined；在未遷移的區域、微調或 Model Armor 端點上最多 10 個 HTTP 或 HTTPS URL） - 內嵌部分大小上限： 256 MB（未遷移端點上為 30 MiB） - 來自 Cloud Storage 時，每個檔案的大小上限： 2 GiB 減 500 KiB（未遷移端點上為 30 MiB） - 來自公開 HTTP 或 HTTPS URL 時，每個檔案的大小上限： 15 MiB - 在主控台中直接本機上傳時，每個檔案的大小上限： 7 MiB 內嵌（最多 50 MiB 暫存至 Cloud Storage） - 在主控台中匯入 Google Drive 時，每個檔案的大小上限： 7 MB（合計 10 MB） | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | - 每個提示詞的圖片數量上限： 3,000 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限： 7 MB - 來自 Google Cloud Storage 時，每個檔案的大小上限： 30 MB | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |
| - [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | - 每個提示詞的圖片數量上限： 3 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限： 7 MB - 來自 Google Cloud Storage 時，每個檔案的大小上限： 30 MB - 每個提示詞的輸出圖片數量上限： 10 - 支援的長寬比： 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, and 21:9 | - `image/png` - `image/jpeg` - `image/webp` - `image/heic` - `image/heif` |

Gemini 模型支援的語言清單，請參閱模型資訊 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。如需如何設計多模態提示詞的詳細資訊，請參閱[設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。
如果您想直接從行動與 Web 應用程式使用 Gemini，請參閱適用於 Swift、Android、Web、Flutter 與 Unity 應用程式的 [Firebase AI Logic 用戶端 SDK](https://firebase.google.com/docs/ai-logic)。

## API 端點與上下文視窗限制

標準 Gemini 3 及後續模型在 `generateContent` 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 兩者上，每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，多模態檔案合計最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 會強制執行舊版的檔案大小、PDF 頁數（1,000）與 HTTP 或 HTTPS URL 數量限制。實際的請求限制也取決於 API 端點、檔案來源與上下文視窗：

- **Interactions API 對 Cloud Storage 檔案的 URI 限制**：[Interactions API 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files)每個模型互動請求最多支援 100 個不重複的 Cloud Storage（`gs://`）URI，包括透過 `previous_interaction_id` 從先前對話回合延續而來的 URI。`generateContent` 請求支援的 `gs://` URI 數量以模型項目上限為準。
- **檔案來源、內嵌部分與請求酬載限制**：從 Cloud Storage 參照的個別檔案不得超過 2 GiB 減 500 KiB，從公開 HTTP 或 HTTPS URL 參照的檔案不得超過 15 MiB。在 `generateContent` 與 `streamGenerateContent` 上，每個內嵌附件（`inline_data`）在標準 Gemini 3 及後續模型上不得超過 256 MB，壓縮後的 HTTP 或 gRPC 請求酬載總量不得超過 500 MiB（base64 編碼會增加約 33% 的大小開銷）。在 Interactions API 上，同步或串流請求的壓縮後 HTTP 請求酬載不得超過 256 MiB；當 `service_tier` 設定為 `deferred` 時（須同時將 `background` 與 `store` 設為 `true`），未壓縮的請求不得超過 9.75 MiB。
- **上下文視窗**：請求中所有多模態輸入與文字的 token 總數，不得超過模型的輸入 token 上限（標準 Gemini 3 及後續模型為 1,048,576 tokens）。對於標準 Gemini 3 及後續模型，在預設的高解析度下（每張圖片 1,120 tokens），1,048,576-token 的上下文視窗最多可容納 936 張圖片，除非您將 `media_resolution` 設定為 `medium`（每張圖片 560 tokens）或 `low`（每張圖片 280 tokens）。

## 將圖片加入請求

您可以在向 Gemini 的請求中加入單張或多張圖片。

### 單張圖片

下列各分頁中的範例程式碼，展示了識別圖片內容的不同方式。此範例適用於所有 Gemini 多模態模型。

### Console

如要使用 Google Cloud 主控台送出多模態提示詞，請執行下列步驟：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 點按 **Open freeform**。

3. 選用：設定模型與參數：

   - **Model**：選取一個模型。
   - **Region**：選取您要使用的區域。
   - **Temperature**：使用滑桿或文字方塊輸入 temperature 的值。


     Temperature 用於回應生成期間的取樣，發生於套用 `topP` 與 `topK` 時。Temperature 控制 token 選取的隨機程度。較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，較高的 temperature 則可帶來更多樣或更具創意的結果。temperature 為 `0` 表示永遠選取機率最高的 tokens。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

     如果模型傳回的回應太過通用、太短，或模型給出備用回應，請嘗試提高 temperature。如果模型進入無限生成，將 temperature 提高至至少 `0.1` 可能會改善結果。`1.0` 是建議的 temperature 起始值。

     <br />

   - **Output token limit**：使用滑桿或文字方塊輸入輸出上限最大值。


     回應中可生成的 tokens 數量上限。一個 token 約為四個字元。100 tokens 約相當於 60-80 個單詞。

     為較短的回應指定較低的值，為可能較長的回應指定較高的值。

     <br />

   - **Add stop sequence**：選用。輸入停止序列，這是一串包含空格的字元。如果模型遇到停止序列，回應生成就會停止。停止序列不會包含在回應中，您最多可以加入五個停止序列。

4. 選用：如要設定進階參數，請點按 **Advanced** 並依下列方式設定：

   #### 點按展開進階設定

   - **Top-K**：使用滑桿或文字方塊輸入 top-K 的值。（Gemini 1.5 不支援）。

     Top-K 會改變模型選取輸出 tokens 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中所有 tokens 中機率最高的一個（也稱為貪婪解碼），而 top-K 為 `3` 表示下一個 token 會運用 temperature，從三個機率最高的 tokens 中選取。

     在每個 token 選取步驟中，會對機率最高的 top-K tokens 取樣。接著，tokens 會再依 top-P 篩選，最終的 token 則使用 temperature 取樣選取。

     為較不隨機的回應指定較低的值，為較隨機的回應指定較高的值。
   - **Top-P**：使用滑桿或文字方塊輸入 top-P 的值。tokens 會從機率最高到最低依序選取，直到其機率總和等於 top-P 的值。如需變化最少的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字方塊輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時印出。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。

   <br />

5. 點按 **Insert Media**，然後為您的檔案選取來源。

   ### 上傳

   選取您要上傳的檔案，然後點按 **Open**。

   ### 依 URL

   輸入您要使用的檔案 URL，然後點按 **Insert**。

   ### Cloud Storage

   選取值區，再從值區中選取您要匯入的檔案，然後點按 **Select**。

   ### Google Drive

   1. 選擇帳戶，並在第一次選取此選項時，同意授權 Agent Studio 存取您的帳戶。您可以上傳總大小最多 10 MB 的多個檔案。單一檔案不得超過 7 MB。
   2. 點按您要加入的檔案。
   3. 點按 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。tokens 總數也會顯示。如果您的提示詞資料超過 [token 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，tokens 會被截斷，且不會納入資料處理。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選用：如要查看 **Token ID to text** 與 **Token IDs**，請點按 **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 tokens。

8. 點按 **Submit**。

9. 選用：如要將提示詞儲存至 **My prompts**，請點按 **Save**。

10. 選用：如要取得提示詞的 Python 程式碼或 curl 指令，請點按 **Get code**。


### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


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
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            "What is shown in this image?",
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/image/scones.jpg",
                mime_type="image/jpeg",
            ),
        ],
    )
    print(response.text)
    # Example response:
    # The image shows a flat lay of blueberry scones arranged on parchment paper. There are ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需詳細資訊，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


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

    // generateWithTextImage shows how to generate text using both text and image input
    func generateWithTextImage(w io.Writer) error {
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
    			{Text: "What is shown in this image?"},
    			{FileData: &genai.FileData{
    				// Image source: https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg
    				FileURI:  "gs://cloud-samples-data/generative-ai/image/scones.jpg",
    				MIMEType: "image/jpeg",
    			}},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// The image shows an overhead shot of a rustic, artistic arrangement on a surface that ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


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

    async function generateContent(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const image = {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/image/scones.jpg',
          mimeType: 'image/jpeg',
        },
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [image, 'What is shown in this image?'],
      });

      console.log(response.text);

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需詳細資訊，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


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
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;

    public class TextGenerationWithTextAndImage {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with text and image input
      public static String generateContent(String modelId) {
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
                  Content.fromParts(
                      Part.fromText("What is shown in this image?"),
                      Part.fromUri(
                          "gs://cloud-samples-data/generative-ai/image/scones.jpg", "image/jpeg")),
                  null);

          System.out.print(response.text());
          // Example response:
          // The image shows a flat lay of blueberry scones arranged on parchment paper. There are ...
          return response.text();
        }
      }
    }

### REST


在設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例會將請求送至發布者模型端點。您可以納入儲存在 Cloud Storage 中的圖片，或使用 base64 編碼的圖片資料。

### Cloud Storage 中的圖片


在使用任何請求資料之前，請先進行下列取代：

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `FILE_URI`：要納入提示詞之檔案的 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 該物件必須可公開讀取，或位於送出請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 及後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：** YouTube 影片必須由您用來登入 Google Cloud 主控台的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型（`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案 URL。


  如果您在 Cloud Storage 中沒有圖片檔案，可以使用下列公開可用的檔案：`gs://cloud-samples-data/generative-ai/image/scones.jpg`，其 mime 類型為 `image/jpeg`。如要查看這張圖片，請[開啟範例圖片](https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg)檔案。
- `MIME_TYPE`: 在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列項目：**點按展開 MIME 類型**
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
- `TEXT`：要納入提示詞的文字指示。例如，`What is shown in this image?`

如要送出您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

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


然後執行下列指令，送出您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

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


然後執行下列指令，送出您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": " The image shows a table with a cup of coffee, a bowl of blueberries, and a plate of scones with blueberries on it. There are also pink flowers on the table."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07276838
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.026155617,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07172113
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.04304285,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.037608635
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08803312,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09203286
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 265,
    "candidatesTokenCount": 35,
    "totalTokenCount": 300
  }
}
```

### Base64 圖片資料


在使用任何請求資料之前，請先進行下列取代：

- `LOCATION`：處理請求的區域。請輸入支援的區域。支援區域的完整清單，請參閱[可用位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#available-regions)。**點按展開可用區域的部分清單**
  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
-

  ```
  B64_BASE_IMAGE
  ```
  要內嵌納入提示詞之圖片、PDF 或影片的 [base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)。內嵌納入媒體時，您也必須指定資料的媒體類型（`mimeType`）。
- `MIME_TYPE`: 在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列項目：**點按展開 MIME 類型**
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
- `TEXT`：要納入提示詞的文字指示。例如，`What is shown in this image?`。

如要送出您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "inlineData": {
          "data": "B64_BASE_IMAGE",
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


然後執行下列指令，送出您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
@'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "inlineData": {
          "data": "B64_BASE_IMAGE",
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


然後執行下列指令，送出您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": " The image shows a table with a cup of coffee, a bowl of blueberries, and a plate of scones with blueberries on it. There are also pink flowers on the table."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07276838
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.026155617,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07172113
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.04304285,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.037608635
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08803312,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09203286
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 265,
    "candidatesTokenCount": 35,
    "totalTokenCount": 300
  }
}
```
請注意此範例 URL 的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後再傳回。如要降低真人受眾感知到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應生成時即時串流傳回。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。此範例可能也支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

### 多張圖片

下列各分頁分別展示在提示詞請求中納入多張圖片的不同方式。每個範例都接受以下兩組輸入：

- 一張熱門城市地標的圖片
- 該圖片的媒體類型
- 標示圖片中城市與地標的文字

範例還接受第三張圖片及其媒體類型，但不接受文字。範例會傳回文字回應，標示第三張圖片中的城市與地標。

這些圖片範例適用於所有 Gemini 多模態模型。

### Console

如要使用 Google Cloud 主控台送出多模態提示詞，請執行下列步驟：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 點按 **Open freeform**。

3. 選用：設定模型與參數：

   - **Model**：選取一個模型。
   - **Region**：選取您要使用的區域。
   - **Temperature**：使用滑桿或文字方塊輸入 temperature 的值。


     Temperature 用於回應生成期間的取樣，發生於套用 `topP` 與 `topK` 時。Temperature 控制 token 選取的隨機程度。較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，較高的 temperature 則可帶來更多樣或更具創意的結果。temperature 為 `0` 表示永遠選取機率最高的 tokens。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

     如果模型傳回的回應太過通用、太短，或模型給出備用回應，請嘗試提高 temperature。如果模型進入無限生成，將 temperature 提高至至少 `0.1` 可能會改善結果。`1.0` 是建議的 temperature 起始值。

     <br />

   - **Output token limit**：使用滑桿或文字方塊輸入輸出上限最大值。


     回應中可生成的 tokens 數量上限。一個 token 約為四個字元。100 tokens 約相當於 60-80 個單詞。

     為較短的回應指定較低的值，為可能較長的回應指定較高的值。

     <br />

   - **Add stop sequence**：選用。輸入停止序列，這是一串包含空格的字元。如果模型遇到停止序列，回應生成就會停止。停止序列不會包含在回應中，您最多可以加入五個停止序列。

4. 選用：如要設定進階參數，請點按 **Advanced** 並依下列方式設定：

   #### 點按展開進階設定

   - **Top-K**：使用滑桿或文字方塊輸入 top-K 的值。（Gemini 1.5 不支援）。

     Top-K 會改變模型選取輸出 tokens 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙中所有 tokens 中機率最高的一個（也稱為貪婪解碼），而 top-K 為 `3` 表示下一個 token 會運用 temperature，從三個機率最高的 tokens 中選取。

     在每個 token 選取步驟中，會對機率最高的 top-K tokens 取樣。接著，tokens 會再依 top-P 篩選，最終的 token 則使用 temperature 取樣選取。

     為較不隨機的回應指定較低的值，為較隨機的回應指定較高的值。
   - **Top-P**：使用滑桿或文字方塊輸入 top-P 的值。tokens 會從機率最高到最低依序選取，直到其機率總和等於 top-P 的值。如需變化最少的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字方塊輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時印出。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。

   <br />

5. 點按 **Insert Media**，然後為您的檔案選取來源。

   ### 上傳

   選取您要上傳的檔案，然後點按 **Open**。

   ### 依 URL

   輸入您要使用的檔案 URL，然後點按 **Insert**。

   ### Cloud Storage

   選取值區，再從值區中選取您要匯入的檔案，然後點按 **Select**。

   ### Google Drive

   1. 選擇帳戶，並在第一次選取此選項時，同意授權 Agent Studio 存取您的帳戶。您可以上傳總大小最多 10 MB 的多個檔案。單一檔案不得超過 7 MB。
   2. 點按您要加入的檔案。
   3. 點按 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。tokens 總數也會顯示。如果您的提示詞資料超過 [token 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，tokens 會被截斷，且不會納入資料處理。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選用：如要查看 **Token ID to text** 與 **Token IDs**，請點按 **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 tokens。

8. 點按 **Submit**。

9. 選用：如要將提示詞儲存至 **My prompts**，請點按 **Save**。

10. 選用：如要取得提示詞的 Python 程式碼或 curl 指令，請點按 **Get code**。


### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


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
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Read content from GCS
    gcs_file_img_path = "gs://cloud-samples-data/generative-ai/image/scones.jpg"

    # Read content from a local file
    with open("test_data/latte.jpg", "rb") as f:
        local_file_img_bytes = f.read()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            "Generate a list of all the objects contained in both images.",
            Part.from_uri(file_uri=gcs_file_img_path, mime_type="image/jpeg"),
            Part.from_bytes(data=local_file_img_bytes, mime_type="image/jpeg"),
        ],
    )
    print(response.text)
    # Example response:
    # Okay, here's the list of objects present in both images:
    # ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需詳細資訊，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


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
    	"os"

    	genai "google.golang.org/genai"
    )

    // generateWithMultiImg shows how to generate text using multiple image inputs.
    func generateWithMultiImg(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	// TODO(Developer): Update the path to file (image source:
    	//   https://storage.googleapis.com/cloud-samples-data/generative-ai/image/latte.jpg )
    	imageBytes, err := os.ReadFile("./latte.jpg")
    	if err != nil {
    		return fmt.Errorf("failed to read image: %w", err)
    	}

    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "Write an advertising jingle based on the items in both images."},
    			{FileData: &genai.FileData{
    				// Image source: https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg
    				FileURI:  "gs://cloud-samples-data/generative-ai/image/scones.jpg",
    				MIMEType: "image/jpeg",
    			}},
    			{InlineData: &genai.Blob{
    				Data:     imageBytes,
    				MIMEType: "image/jpeg",
    			}},
    		}},
    	}
    	modelName := "gemini-3.8-flash"

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// Okay, here's an advertising jingle inspired by the blueberry scones, coffee, flowers, chocolate cake, and latte:
    	//
    	// (Upbeat, jazzy music)
    	// ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需詳細資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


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

    async function generateContent(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const image1 = {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/image/scones.jpg',
          mimeType: 'image/jpeg',
        },
      };

      const image2 = {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/image/fruit.png',
          mimeType: 'image/png',
        },
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [
          image1,
          image2,
          'Generate a list of all the objects contained in both images.',
        ],
      });

      console.log(response.text);

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需詳細資訊，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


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
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;
    import java.io.IOException;
    import java.nio.file.Files;
    import java.nio.file.Paths;

    public class TextGenerationWithMultiImage {

      public static void main(String[] args) throws IOException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        // Content from Google Cloud Storage
        String gcsFileImagePath = "gs://cloud-samples-data/generative-ai/image/scones.jpg";
        String localImageFilePath = "resources/latte.jpg";
        generateContent(modelId, gcsFileImagePath, localImageFilePath);
      }

      // Generates text with multiple images
      public static String generateContent(
          String modelId, String gcsFileImagePath, String localImageFilePath) throws IOException {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Read content from a local file.
          byte[] localFileImgBytes = Files.readAllBytes(Paths.get(localImageFilePath));

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  Content.fromParts(
                      Part.fromText("Generate a list of all the objects contained in both images"),
                      Part.fromBytes(localFileImgBytes, "image/jpeg"),
                      Part.fromUri(gcsFileImagePath, "image/jpeg")),
                  null);

          System.out.print(response.text());
          // Example response:
          // Okay, here's the list of objects present in both images:
          //
          // **Image 1 (Scones):**
          //
          // *   Scones
          // *   Plate
          // *   Jam/Preserve
          // *   Cream/Butter
          // *   Table/Surface
          // *   Napkin/Cloth (possibly)
          //
          // **Image 2 (Latte):**
          //
          // *   Latte/Coffee cup
          // *   Saucer
          // *   Spoon
          // *   Table/Surface
          // *   Foam/Latte art
          //
          // **Objects potentially in both (depending on interpretation and specific items):**
          //
          // *   Plate/Saucer (both are serving dishes)
          // *   Table/Surface
          return response.text();
        }
      }
    }

### REST


在設定好環境之後，您可以使用 REST 測試文字提示詞。下列範例會將請求送至發布者模型端點。


在使用任何請求資料之前，請先進行下列取代：

- `PROJECT_ID`: .
- `FILE_URI1`：要納入提示詞之檔案的 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 該物件必須可公開讀取，或位於送出請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 及後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：** YouTube 影片必須由您用來登入 Google Cloud 主控台的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型（`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案 URL。


  如果您在 Cloud Storage 中沒有圖片檔案，可以使用下列公開可用的檔案：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark1.png`，其 mime 類型為 `image/png`。如要查看這張圖片，請[開啟範例圖片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark1.png)檔案。
- `MIME_TYPE`: 在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列項目：**點按展開 MIME 類型**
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
  為求簡化，此範例對三張輸入圖片使用相同的媒體類型。
- `TEXT1`：要納入提示詞的文字指示。例如，`city: Rome, Landmark: the Colosseum`
- `FILE_URI2`：要納入提示詞之檔案的 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 該物件必須可公開讀取，或位於送出請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 及後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：** YouTube 影片必須由您用來登入 Google Cloud 主控台的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型（`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案 URL。


  如果您在 Cloud Storage 中沒有圖片檔案，可以使用下列公開可用的檔案：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark2.png`，其 mime 類型為 `image/png`。如要查看這張圖片，請[開啟範例圖片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark2.png)檔案。
- `TEXT2`：要納入提示詞的文字指示。例如，`city: Beijing, Landmark: Forbidden City`
- `FILE_URI3`：要納入提示詞之檔案的 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 該物件必須可公開讀取，或位於送出請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 及後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：** YouTube 影片必須由您用來登入 Google Cloud 主控台的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型（`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案 URL。


  如果您在 Cloud Storage 中沒有圖片檔案，可以使用下列公開可用的檔案：`gs://cloud-samples-data/vertex-ai/llm/prompts/landmark3.png`，其 mime 類型為 `image/png`。如要查看這張圖片，請[開啟範例圖片](https://storage.googleapis.com/cloud-samples-data/vertex-ai/llm/prompts/landmark3.png)檔案。

如要送出您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI1",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT1"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI2",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT2"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI3",
          "mimeType": "MIME_TYPE"
        }
      }
    ]
  }
}
EOF
```


然後執行下列指令，送出您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```
@'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI1",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT1"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI2",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT2"
      },
      {
        "fileData": {
          "fileUri": "FILE_URI3",
          "mimeType": "MIME_TYPE"
        }
      }
    ]
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令，送出您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "city: Rio de Janeiro, Landmark: Christ the Redeemer statue \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05340333,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08740791
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.13050689,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.10338596
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05399884,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09947021
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10576342,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.066934206
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 791,
    "candidatesTokenCount": 14,
    "totalTokenCount": 805
  }
}
```
請注意此範例 URL 的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後再傳回。如要降低真人受眾感知到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應生成時即時串流傳回。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。此範例可能也支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

## 設定選用的模型參數

每個模型都有一組可設定的選用參數。如需詳細資訊，請參閱[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt)。

## 圖片 token 化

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

使用 Gemini 3 模型時，圖片 token 化採用可變序列長度，取代先前模型使用的 Pan and Scan 方法，以獲得更好的品質與延遲表現。

您可以為圖片與 PDF 輸入指定媒體解析度，這會影響圖片的 token 化方式，以及每張圖片使用的 tokens 數量。您可以在 `generationConfig` 中設定 `media_resolution`，將 `low`、`medium` 或 `high` 解析度套用到請求中的所有媒體，或為個別媒體部分設定解析度，這會覆寫頂層設定。`ultra_high` 解析度只能為個別媒體部分設定。

Gemini 3 模型可用的解析度如下：

- `MEDIA_RESOLUTION_ULTRA_HIGH`：圖片為 2240 tokens
- `MEDIA_RESOLUTION_HIGH`：圖片與 PDF 為 1120 tokens
- `MEDIA_RESOLUTION_MEDIUM`：圖片與 PDF 為 560 tokens
- `MEDIA_RESOLUTION_LOW`：圖片與 PDF 為 280 tokens
- `MEDIA_RESOLUTION_UNSPECIFIED`：圖片為 1120 tokens，PDF 為 560 tokens（預設）

下列 token 計數適用於 Gemini 3 Pro Image：

- 輸入圖片：每張圖片 560 tokens
- 輸出圖片：
  - 1K 解析度：每張圖片 1120 tokens（預設）
  - 2K 解析度：每張圖片 1120 tokens
  - 4K 解析度：每張圖片 2000 tokens

對於 Gemini 3 之前的模型，每張圖片都使用 Pan and Scan 處理，成本為 258 tokens。

此程式碼範例示範如何調整 `media_resolution`：

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
  model="gemini-3.1-pro-preview",
  contents=[
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
              mime_type="image/jpeg",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_HIGH
          ),
      ),
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
              mime_type="video/mp4",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_LOW
          ),
      ),
      "When does the image appear in the video? What is the context?",
  ],
)
print(response.text)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "image",
            "uri": "gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
            "mime_type": "image/png",
            "resolution": "high",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "video",
            "uri": "gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
            "mime_type": "video/mp4",
            "resolution": "low",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "text",
            "text": "When does the image appear in the video? What is the context?",
        },
    ],
)
print(interaction.output_text)
```

## 最佳實務


使用圖片時，請運用下列最佳實務與資訊，以獲得最佳結果：

- 如果您想偵測圖片中的文字，使用單張圖片的提示詞會比使用多張圖片的提示詞產生更好的結果。
- 如果您的提示詞包含單張圖片，請在請求中將圖片放在文字提示詞之前。
- 如果您的提示詞包含多張圖片，且您想在提示詞後段參照它們，或讓模型在回應中參照它們，在每張圖片之前為其加上索引會有所幫助。索引可使用 `a` `b` `c` 或 `image 1` `image 2` `image 3`。以下是在提示詞中使用已索引圖片的範例：

  ```
  image 1 
  image 2 
  image 3 

  Write a blogpost about my day using image 1 and image 2. Then, give me ideas
  for tomorrow based on image 3.
  ```
- 使用解析度較高的圖片；它們會產生更好的結果。
- 在提示詞中納入幾個範例。
- 在將圖片加入提示詞之前，先將其旋轉至正確的方向。
- 避免使用模糊的圖片。

<br />

## 限制


雖然 Gemini 多模態模型在許多多模態使用案例中都很強大，但瞭解這些模型的限制非常重要：

- **內容審核**：對於違反我們安全政策的圖片，模型會拒絕提供答案。
- **空間推理**：模型在定位圖片中的文字或物件方面並不精確。它們可能只會傳回物件的近似數量。
- **醫療用途**：模型不適合解讀醫療影像（例如 X 光與 CT 掃描）或提供醫療建議。
- **人物辨識**：模型並非用於辨識圖片中非名人的個人。
- **準確性**：模型在解讀低品質、旋轉過或解析度極低的圖片時，可能會產生幻覺或出錯。模型在解讀圖片文件中的手寫文字時，也可能會產生幻覺。

<br />

## 後續步驟

- 瞭解如何[傳送聊天提示詞請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 瞭解[負責任的 AI 最佳實務與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。