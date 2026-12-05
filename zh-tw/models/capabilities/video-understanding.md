---
title: "影片理解"
original_title: "Video Understanding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding"
lastmod: "2026-12-04T06:09:26+00:00"
---

> [!NOTE]
> 如需查看影片理解的範例，
> 請在下列任一環境中執行「YouTube Video Analysis with Gemini」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/video-analysis/youtube_video_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fvideo-analysis%2Fyoutube_video_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/use-cases/video-analysis/youtube_video_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/video-analysis/youtube_video_analysis.ipynb)

您可以將影片加入 Gemini 請求，執行涉及
理解所含影片內容的工作。本頁
說明如何使用 Google Cloud 主控台與 Agent Platform API，在 Gemini Enterprise Agent Platform 中將影片加入您傳送至 Gemini 的請求。

## 支援的模型

下表列出支援影片理解的模型：

| 模型 | 媒體詳情 | MIME 類型 |
|---|---|---|
| - [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview | - 影片長度上限（含音訊）：10 秒 - 影片長度上限（不含音訊）：10 秒 - 每個提示詞的影片數量上限：3 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) | - 影片長度上限（含音訊）：15 秒 - 影片長度上限（不含音訊）：15 秒 - 輸入影片長度上限（影片理解）：10 分鐘 - 輸入影片長度上限（編輯）：15 秒 - 輸入影片長度上限（延伸）：不限長度（最多使用最後 10 秒） - 輸入影片長度上限（放大）：15 秒 - 輸出影片長度（生成與編輯）：3 至 15 秒（第一格與最後格為 3 至 10 秒） - 輸出影片長度（延伸）：3 至 10 秒（接在輸入影片最後 30 秒之後） - 每個提示詞的影片數量上限：3 - 支援的長寬比：16:9、9:16 - 支援的解析度：360p、720p、1080p、4k | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview | - 影片長度上限（含音訊）：10 秒 - 影片長度上限（不含音訊）：10 秒 - 每個提示詞的影片數量上限：3 - 支援的長寬比：16:9、9:16 - 支援的解析度：360p、720p、1080p、4k | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) - [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | - 每個提示詞的輸入影片檔案數量上限：10 - 每個提示詞的 YouTube URL 數量上限：1 - 影片長度上限（不含音訊）：以 128k token 上下文視窗支援的範圍為準（約 25 分鐘）。 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) - [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) - [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) - [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) - [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) - [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) - [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) - [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) - [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) - [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) - [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) - [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) - [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) - [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview - [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) - [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 內嵌部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 每格畫面的預設解析度 token：70 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | - 標準輸入解析度：768 x 768（1 FPS） - Live Avatar 輸出解析度下限：704 x 1280（直向）或 1280 x 704（橫向），24 FPS | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | - 每個提示詞的輸入影片檔案數量上限：10 - 每個提示詞的 YouTube URL 數量上限：1 - 影片長度上限（不含音訊）：以 65,536 token 上下文視窗支援的範圍為準（約 12 分鐘）。 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) - [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) - [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10（未遷移的端點最多 1 個 HTTP 或 HTTPS URL） - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |
| - [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | - 標準解析度：768 x 768 | - `video/x-flv` - `video/quicktime` - `video/mpeg` - `video/mpegs` - `video/mpg` - `video/mp4` - `video/webm` - `video/wmv` - `video/3gpp` |

如需 Gemini 模型支援的語言清單，請參閱模型資訊
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。如需瞭解
如何設計多模態提示詞的詳情，請參閱
[設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。
如果您想直接從行動與
網頁應用程式使用 Gemini，請參閱適用於
Swift、Android、Web、Flutter 與 Unity 應用程式的
[Firebase AI Logic 用戶端 SDK](https://firebase.google.com/docs/ai-logic)。

## API 端點與上下文視窗限制

標準 Gemini 3 與後續模型在 `generateContent` 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求合計最多接受 3,000 張圖片與 PDF、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，多模態檔案合計最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 會強制執行舊版的檔案大小、PDF 頁數（1,000）以及 HTTP 或 HTTPS URL 數量限制。實際的請求限制也取決於 API 端點、檔案來源與上下文視窗：

- **Interactions API 對 Cloud Storage 檔案的 URI 限制**：[Interactions API 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files)每個模型互動請求最多支援 100 個不同的 Cloud Storage（`gs://`）URI，包括透過 `previous_interaction_id` 從先前對話輪次延續而來的 URI。`generateContent` 請求支援的 `gs://` URI 數量以模型項目上限為準。
- **檔案來源、內嵌部分與請求酬載限制**：從 Cloud Storage 引用的個別檔案不得超過 2 GiB 減 500 KiB，從公開 HTTP 或 HTTPS URL 引用的檔案不得超過 15 MiB。在 `generateContent` 與 `streamGenerateContent` 上，標準 Gemini 3 與後續模型的每個內嵌附件（`inline_data`）不得超過 256 MB，壓縮後的 HTTP 或 gRPC 請求酬載總量不得超過 500 MiB（base64 編碼會增加約 33% 的大小開銷）。在 Interactions API 上，同步或串流請求壓縮後的 HTTP 請求酬載不得超過 256 MiB；當 `service_tier` 設為 `deferred`（要求 `background` 與 `store` 皆為 `true`）時，未壓縮的請求不得超過 9.75 MiB。
- **上下文視窗**：請求中所有多模態輸入與文字的 token 總數，不得超過模型的輸入 token 上限（標準 Gemini 3 與後續模型為 1,048,576 個 token）。

## 將影片加入請求

您可以將單部影片或多部影片加入傳送至 Gemini 的請求，
影片也可以包含音訊。

### 單部影片

下列各分頁中的範例程式碼，示範了辨識影片內容的不同方式。
這個範例適用於所有 Gemini 多模態模型。

### Console

如要使用 Google Cloud 主控台傳送多模態提示詞，請按照下列步驟操作：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 按一下 **Create prompt**。

3. 選填：設定模型與參數：

   - **Model**：選取模型。
4. 選填：如要設定進階參數，請按一下 **Advanced**，並
   依下列方式設定：

   #### Click to expand advanced configurations

   - **Top-K**：使用滑桿或文字框輸入 top-K 的值。

     Top-K 會改變模型選取輸出 token 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙表中所有 token 中機率最高者（也稱為貪婪解碼），而 top-K 為 `3` 表示下一個 token 會使用溫度，從機率最高的三個 token 中選取。

     在每個 token 選取步驟中，會對機率最高的 top-K 個 token 進行抽樣。接著，token 會再依 top-P 進一步篩選，
     最終的 token 則使用溫度抽樣選取。

     指定較低的值可獲得隨機性較低的回應，指定較高的值則可獲得隨機性較高的
     回應。
   - **Top-P**：使用滑桿或文字框輸入 top-P 的值。Token 會依機率由高至低選取，直到其機率總和等於 top-P 的值為止。如需變異最小的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字框輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時輸出。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。
   - **Region**：選取您想使用的區域。
   - **Temperature**：使用滑桿或文字框輸入溫度的值。

     <br />

     ```console
         
     The temperature is used for sampling during response generation, which occurs when `topP`
     and `topK` are applied. Temperature controls the degree of randomness in token selection.
     Lower temperatures are good for prompts that require a less open-ended or creative response, while
     higher temperatures can lead to more diverse or creative results. A temperature of `0`
     means that the highest probability tokens are always selected. In this case, responses for a given
     prompt are mostly deterministic, but a small amount of variation is still possible.


     If the model returns a response that's too generic, too short, or the model gives a fallback
     response, try increasing the temperature. If the model enters infinite generation, increasing the
     temperature to at least `0.1` may lead to improved results.
      `1.0` is the
     recommended starting value for temperature.
     </li>
       <li>**Output token limit**: Use the slider or textbox to enter a value for
         the max output limit.


         
     Maximum number of tokens that can be generated in the response. A token is
     approximately four characters. 100 tokens correspond to roughly 60-80 words.


     Specify a lower value for shorter responses and a higher value for potentially longer
     responses.

     </li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```


   <br />

5. 按一下 **Insert Media**，並選取檔案的來源。

   ### Upload

   選取要上傳的檔案，然後按一下 **Open**。

   ### By URL

   輸入要使用的檔案 URL，然後按一下 **Insert**。

   ### YouTube


   > [!WARNING]
   >
   > **Preview**
   >
   >
   > This feature is
   >
   > subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
   > [Service Specific
   > Terms](https://docs.cloud.google.com/terms/service-terms#1).
   >
   > Pre-GA features are available "as is" and might have limited support.
   >
   > For more information, see the
   > [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

   <br />

   輸入要使用的 YouTube 影片 URL，然後按一下
   **Insert**。

   您可以使用任何公開影片，或您用來登入 Google Cloud 主控台的帳號所擁有的
   影片。

   ### Cloud Storage

   選取值區，再從值區中選取
   要匯入的檔案，然後按一下 **Select**。

   ### Google Drive

   1. 選擇帳號，並在第一次選取此選項時，同意授權 Agent Studio 存取您的帳號。您可以上傳多個檔案，總大小上限為 10 MB。單一檔案不得超過 7 MB。
   2. 按一下要加入的檔案。
   3. 按一下 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。畫面也會顯示
      token 總數。如果提示詞資料超過
      [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，
      超出的 token 會遭到截斷，不會納入資料處理。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選填：如要查看 **Token ID to text** 與 **Token IDs**，請按一下
   **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 token。

8. 按一下 **Submit**。

9. 選填：如要將提示詞儲存至 **My prompts**，請按一下 **Save**。

10. 選填：如要取得提示詞的 Python 程式碼或 curl 指令，請按一下
    **Build with code \> Get code**。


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
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
                mime_type="video/mp4",
            ),
            "What is in the video?",
        ],
    )
    print(response.text)
    # Example response:
    # The video shows several people surfing in an ocean with a coastline in the background. The camera ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需瞭解詳情，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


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

    // generateWithMuteVideo shows how to generate text using a video with no sound as the input.
    func generateWithMuteVideo(w io.Writer) error {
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
    			{Text: "What is in the video?"},
    			{FileData: &genai.FileData{
    				FileURI:  "gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
    				MIMEType: "video/mp4",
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
    	// The video shows several surfers riding waves in an ocean setting. The waves are ...

    	return nil
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需瞭解詳情，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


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

    public class TextGenerationWithMuteVideo {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with mute video input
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
                      Part.fromUri(
                          "gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
                          "video/mp4"),
                      Part.fromText("What is in this video?")),
                  null);

          System.out.print(response.text());
          // Example response:
          // This video features **surfers in the ocean**.
          //
          // The main focus is on **one individual who catches and rides a wave**, executing various
          // turns and maneuvers as the wave breaks and dissipates into whitewater...
          return response.text();
        }
      }
    }

### Node.js

#### Install

```
npm install @google/genai
```


如需瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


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

    async function generateText(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [
          {
            role: 'user',
            parts: [
              {
                fileData: {
                  mimeType: 'video/mp4',
                  fileUri:
                    'gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4',
                },
              },
              {
                text: 'What is in the video?',
              },
            ],
          },
        ],
        config: {
          mediaResolution: 'MEDIA_RESOLUTION_LOW',
        },
      });

      console.log(response.text);

      // Example response:
      // The video shows several people surfing in an ocean with a coastline in the background. The camera ...

      return response.text;
    }

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- `FILE_URI`：要納入提示詞的檔案 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 與後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須是您用來登入 Google Cloud 主控台的帳號所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。


  如果您在 Cloud Storage 中沒有影片檔案，可以使用下列
  公開檔案：
  `gs://cloud-samples-data/video/animals.mp4`，mime 類型為
  `video/mp4`。如要查看這部影片，
  請[開啟範例 MP4](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4)
  檔案。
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
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。


#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "This video is a commercial for Google Photos, featuring animals taking selfies
              with the Google Photos app. The commercial plays on the popularity of media in which
              animals act like humans, especially their use of technology. The commercial also
              highlights the app's ability to automatically back up photos."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.053601142,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.053799648
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06278921,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07850098
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.090253234,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.058453236
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1647851,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09285216
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 28916,
    "candidatesTokenCount": 61,
    "totalTokenCount": 28977
  }
}
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- `FILE_URI`：要納入提示詞的檔案 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 與後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須是您用來登入 Google Cloud 主控台的帳號所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。


  如果您在 Cloud Storage 中沒有影片檔案，可以使用下列
  公開檔案：
  `gs://cloud-samples-data/video/animals.mp4`，MIME 類型為
  `video/mp4`。如要查看這部影片，
  請[開啟範例 MP4](https://storage.googleapis.com/cloud-samples-data/video/animals.mp4)
  檔案。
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
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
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
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "id": "INTERACTION_ID",
  "model": "gemini-3.8-flash",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "This video is a commercial for Google Photos, featuring animals taking selfies with the Google Photos app. The commercial plays on the popularity of media in which animals act like humans, especially their use of technology. The commercial also highlights the app's ability to automatically back up photos."
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 28977,
    "total_input_tokens": 28916,
    "input_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28910
      },
      {
        "modality": "text",
        "tokens": 6
      }
    ],
    "total_output_tokens": 61,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 61
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```
關於這個範例的 URL，請注意下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後再傳回。如要降低真人觀眾感受到的延遲，請在回應生成時使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法串流傳輸回應。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。這個範例可能也支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會遭到忽略。

### 含音訊的影片

以下示範如何摘要含音訊的影片檔案，並傳回
附時間戳記的章節。這個範例適用於所有支援含音訊影片的 Gemini 多模態
模型。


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
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/video/ad_copy_from_video.mp4",
                mime_type="video/mp4",
            ),
            "What is in the video?",
        ],
    )
    print(response.text)
    # Example response:
    # The video shows several people surfing in an ocean with a coastline in the background. The camera ...

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- `FILE_URI`：要納入提示詞的檔案 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 與後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須是您用來登入 Google Cloud 主控台的帳號所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。

  如果您在 Cloud Storage 中沒有影片檔案，可以使用下列
  公開檔案：
  `gs://cloud-samples-data/generative-ai/video/pixel8.mp4`，mime 類型為
  `video/mp4`。如要查看這部影片，
  請[開啟範例 MP4](https://storage.googleapis.com/cloud-samples-data/generative-ai/video/pixel8.mp4)
  檔案。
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
- `TEXT` 要納入提示詞的文字指示。例如 `Provide a description of the video. The description should also contain anything
  important which people say in the video.`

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
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-flash:generateContent"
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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "The video opens with a shot of a train traveling over a bridge in the night. \n
              \nThe scene changes to a woman walking in the streets of Tokyo. She says "My name is
              Saeko. I am a photographer in Tokyo. Tokyo has many faces. The city at night
              is totally different from what you see during the day. The new Pixel has a feature
              called "Video Boost". In low light, it activates "Night Sight" to make the quality
              even better." \n\nShe then uses her phone to take several photos of different parts of
              the city including a street with a lot of shops, a small alleyway, and a small
              restaurant. She says "Sancha is where I used to live when I first moved to Tokyo. I
              have a lot of great memories here. Oh, I like this." \n\nShe smiles and says
              "Beautiful".\n\nThe video ends with the woman standing in a different part of the
              city. She says "Next, I came to Shibuya." The scene shows the famous Shibuya crossing
              in the night. \n\nThe video features a woman showcasing the camera features of the
              Google Pixel phone while walking around the streets of Tokyo. She mentions "Night
              Sight" and "Video Boost" features. \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.053601142,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.053799648
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06278921,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07850098
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.090253234,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.058453236
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1647851,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.09285216
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 28916,
    "candidatesTokenCount": 61,
    "totalTokenCount": 28977
  }
}
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- `FILE_URI`：要納入提示詞的檔案 URI 或 URL。可接受的值包括下列項目：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 與後續模型每個請求最多接受 3,000 張圖片與 PDF 合計、1,000 個音訊檔案或 10 部影片（納入純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須是您用來登入 Google Cloud 主控台的帳號所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。

  如果您在 Cloud Storage 中沒有影片檔案，可以使用下列
  公開檔案：
  `gs://cloud-samples-data/generative-ai/video/pixel8.mp4`，mime 類型為
  `video/mp4`。如要查看這部影片，
  請[開啟範例 MP4](https://storage.googleapis.com/cloud-samples-data/generative-ai/video/pixel8.mp4)
  檔案。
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
- `TEXT` 要納入提示詞的文字指示。例如 `Provide a description of the video. The description should also contain anything
  important which people say in the video.`

To send your request, choose one of these options:

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
這個檔案：

```
cat > request.json << 'EOF'
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
}
EOF
```


接著執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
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
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "uri": "FILE_URI",
          "mime_type": "MIME_TYPE"
        },
        {
          "type": "text",
          "text": "TEXT"
        }
      ]
    }
  ]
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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應。


#### Response

```
{
  "id": "INTERACTION_ID",
  "model": "gemini-3.8-flash",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "The video opens with a shot of a train traveling over a bridge in the night.\n\nThe scene changes to a woman walking in the streets of Tokyo. She says \"My name is Saeko. I am a photographer in Tokyo. Tokyo has many faces. The city at night is totally different from what you see during the day. The new Pixel has a feature called 'Video Boost'. In low light, it activates 'Night Sight' to make the quality even better.\"\n\nShe then uses her phone to take several photos of different parts of the city including a street with a lot of shops, a small alleyway, and a small restaurant. She says \"Sancha is where I used to live when I first moved to Tokyo. I have a lot of great memories here. Oh, I like this.\"\n\nShe smiles and says \"Beautiful\".\n\nThe video ends with the woman standing in a different part of the city. She says \"Next, I came to Shibuya.\" The scene shows the famous Shibuya crossing in the night.\n\nThe video features a woman showcasing the camera features of the Google Pixel phone while walking around the streets of Tokyo. She mentions \"Night Sight\" and \"Video Boost\" features.\n"
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 28977,
    "total_input_tokens": 28916,
    "input_tokens_by_modality": [
      {
        "modality": "video",
        "tokens": 28900
      },
      {
        "modality": "text",
        "tokens": 16
      }
    ],
    "total_output_tokens": 61,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 61
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```
關於這個範例的 URL，請注意下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後再傳回。如要降低真人觀眾感受到的延遲，請在回應生成時使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法串流傳輸回應。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。這個範例可能也支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會遭到忽略。

### Console

如要使用 Google Cloud 主控台傳送多模態提示詞，請按照下列步驟操作：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 按一下 **Create prompt**。

3. 選填：設定模型與參數：

   - **Model**：選取模型。
4. 選填：如要設定進階參數，請按一下 **Advanced**，並
   依下列方式設定：

   #### Click to expand advanced configurations

   - **Top-K**：使用滑桿或文字框輸入 top-K 的值。

     Top-K changes how the model selects tokens for output. A top-K of `1` means the next selected token is the most probable among all tokens in the model's vocabulary (also called greedy decoding), while a top-K of `3` means that the next token is selected from among the three most probable tokens by using temperature.

     For each token selection step, the top-K tokens with the highest
     probabilities are sampled. Then tokens are further filtered based on top-P with
     the final token selected using temperature sampling.

     Specify a lower value for less random responses and a higher value for more
     random responses.
   - **Top-P**：使用滑桿或文字框輸入 top-P 的值。Token 會依機率由高至低選取，直到其機率總和等於 top-P 的值為止。如需變異最小的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字框輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時輸出。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。
   - **Region**：選取您想使用的區域。
   - **Temperature**：使用滑桿或文字框輸入溫度的值。

     <br />

     ```console
         
     The temperature is used for sampling during response generation, which occurs when `topP`
     and `topK` are applied. Temperature controls the degree of randomness in token selection.
     Lower temperatures are good for prompts that require a less open-ended or creative response, while
     higher temperatures can lead to more diverse or creative results. A temperature of `0`
     means that the highest probability tokens are always selected. In this case, responses for a given
     prompt are mostly deterministic, but a small amount of variation is still possible.


     If the model returns a response that's too generic, too short, or the model gives a fallback
     response, try increasing the temperature. If the model enters infinite generation, increasing the
     temperature to at least `0.1` may lead to improved results.
      `1.0` is the
     recommended starting value for temperature.
     </li>
       <li>**Output token limit**: Use the slider or textbox to enter a value for
         the max output limit.

         
     Maximum number of tokens that can be generated in the response. A token is
     approximately four characters. 100 tokens correspond to roughly 60-80 words.


     Specify a lower value for shorter responses and a higher value for potentially longer
     responses.

     </li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```


   <br />

5. 按一下 **Insert Media**，並選取檔案的來源。

   ### Upload

   選取要上傳的檔案，然後按一下 **Open**。

   ### By URL

   輸入要使用的檔案 URL，然後按一下 **Insert**。

   ### YouTube


   > [!WARNING]
   >
   > **Preview**
   >
   >
   > This feature is
   >
   > subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
   > [Service Specific
   > Terms](https://docs.cloud.google.com/terms/service-terms#1).
   >
   > Pre-GA features are available "as is" and might have limited support.
   >
   > For more information, see the
   > [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

   <br />

   輸入要使用的 YouTube 影片 URL，然後按一下
   **Insert**。

   您可以使用任何公開影片，或您用來登入 Google Cloud 主控台的帳號所擁有的
   影片。

   ### Cloud Storage

   選取值區，再從值區中選取
   要匯入的檔案，然後按一下 **Select**。

   ### Google Drive

   1. 選擇帳號，並在第一次選取此選項時，同意授權 Agent Studio 存取您的帳號。您可以上傳多個檔案，總大小上限為 10 MB。單一檔案不得超過 7 MB。
   2. 按一下要加入的檔案。
   3. 按一下 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。畫面也會顯示
      token 總數。如果提示詞資料超過
      [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，
      超出的 token 會遭到截斷，不會納入資料處理。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選填：如要查看 **Token ID to text** 與 **Token IDs**，請按一下
   **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 token。

8. 按一下 **Submit**。

9. 選填：如要將提示詞儲存至 **My prompts**，請按一下 **Save**。

10. 選填：如要取得提示詞的 Python 程式碼或 curl 指令，請按一下
    **Build with code \> Get code**。



## 自訂影片處理

您可以透過設定裁剪區間或提供自訂畫面播放速率取樣，
在 Gemini for Google Cloud API 中自訂影片處理。

> [!TIP]
> **提示：** 所有模型都支援影片裁剪與每秒畫面數 (FPS)，但 2.5 系列模型的品質明顯更高。

### 設定裁剪區間

您可以指定
[`videoMetadata`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content.md.txt#VideoMetadata)
的開始與結束偏移量來裁剪影片。

### 設定自訂畫面播放速率

您可以將 `fps` 引數傳遞至
`videoMetadata`，來設定自訂畫面播放速率取樣。

系統預設會以每秒 1 格畫面 (FPS) 從影片中取樣。對於長影片，您可能會想
設定低 FPS（\< 1）。這對大多為靜態畫面的影片（例如演講）特別有用。如果您想在
快速變化的畫面中捕捉更多細節，請考慮設定較高的 FPS 值。

## 代理式影片理解

**代理式影片理解**讓模型可以動態瀏覽
影片內容，而不必靜態處理每一格畫面。
代理式影片理解使用的 token 比靜態處理更少，
並能提升回應品質。這能為長篇影片工作負載帶來更低的成本與
更快的回應速度。

您可以在同一個請求中，對不同的影片分別使用代理式影片理解與靜態處理。
例如，如果您有長篇影片
（例如長達一小時的演講）與短篇影片內容（例如 YouTube
Shorts），您可以對長篇
影片使用代理式影片理解，鎖定與脈絡相關的資訊，並對
短篇影片內容使用靜態處理，以獲得畫面格層級的精確度。

影片脈絡必須在對話的各個輪次之間保留：

- **Interactions API**：預設情況下，使用 `previous_interaction_id` 時，有狀態的互動會自動保留影片脈絡。對於無狀態請求（未使用 `previous_interaction_id` 時），回應會包含編碼了影片脈絡的 `steps`；您必須將這些 steps 傳入下一個輪次，才能保留脈絡。
- **GenerateContent API**：您必須在後續的每個請求中傳入完整的對話歷史紀錄（所有先前的 `contents` 輪次），才能保留脈絡。

如果在後續輪次中省略影片脈絡，模型就必須重新處理影片，否則無法回答與影片相關的問題。

### 支援的模型與檔案類型

下列
模型支援代理式影片理解：

#### Click to expand supported models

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

使用代理式影片理解時，您可以使用下列來源：

- YouTube URL
- Cloud Storage URI
- 內嵌 Base64 編碼的影片檔案

### 何時使用代理式影片理解

下列工作負載適合使用代理式影片理解（`media_processing = "AGENTIC"`）：

- **長篇影片問答與搜尋**：在長達一小時的演講、會議、錄影或影片教學中提出針對性問題或定位特定事件，無須以完整解析度將每一格畫面 token 化。
- **精細的視覺檢查**：在較長的影片中放大檢視特定時間戳記或視覺細節（例如讀取螢幕上的小字、投影片或計分板變化）。
- **多影片比較**：在單一請求中比較多部影片。您可以在同一個請求中對每部影片使用不同的處理模式。
- **以影片驅動的代理程式**：建構能對影片內容進行推理、且支援多輪對話的代理程式。影片脈絡會在各輪次之間保留，無須重新處理。
- **長篇影片工作負載的成本最佳化**：對於只有部分片段與提示詞相關的長篇影片應用程式，可減少 token 消耗。

下列情況請保留預設的靜態處理（`media_processing = "STATIC"`）：

- **處理短片**：對於短影片，靜態處理可避免多步驟工具瀏覽的額外開銷，通常使用較少的 token 且延遲較低。
- **全片均勻處理**：您的工作負載需要在整部影片中進行均勻的逐格分析，而不是針對特定片段進行鎖定檢查。

### 使用代理式影片理解

您可以在 Interactions API 中設定 `"processing": "agentic"`，或在 GenerateContent API 中設定 [`media_processing =
"AGENTIC"`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference#parts)，來啟用代理式影片理解：


### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

# Example: Controlling media_processing explicitly
video_part = types.Part(
  file_data=types.FileData(
      file_uri="gs://my-bucket-name/sports_clip.mp4",
      mime_type="video/mp4",
  ),
  media_processing="agentic" # Options: "agentic", "static"
)

response = client.models.generate_content(
  model="gemini-3.7-flash",
  contents=[
      video_part,
      "Analyze the player's footwork right before the shot."
  ]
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

# Example: Controlling video processing explicitly
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "video",
            "uri": "gs://my-bucket-name/sports_clip.mp4",
            "mime_type": "video/mp4",
            "processing": "agentic",  # Options: "agentic", "static"
        },
        {
            "type": "text",
            "text": "Analyze the player's footwork right before the shot.",
        },
    ],
    generation_config={
        "thinking_level": "medium",
    },
)
print(interaction.output_text)
```

### REST

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。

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
  "contents": [
    {
      "role": "USER",
      "parts": [
        {
          "fileData": {
            "mimeType": "video/mp4",
            "fileUri": "gs://my-bucket/lecture.mp4"
          },
          "mediaProcessing": "AGENTIC"
        },
        {
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingLevel": "MEDIUM"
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
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.7-flash:generateContent"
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
  "contents": [
    {
      "role": "USER",
      "parts": [
        {
          "fileData": {
            "mimeType": "video/mp4",
            "fileUri": "gs://my-bucket/lecture.mp4"
          },
          "mediaProcessing": "AGENTIC"
        },
        {
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generationConfig": {
    "thinkingLevel": "MEDIUM"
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
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.7-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。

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
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "mime_type": "video/mp4",
          "uri": "gs://my-bucket/lecture.mp4",
          "processing": "agentic"
        },
        {
          "type": "text",
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generation_config": {
    "thinking_level": "medium"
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
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions"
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
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "video",
          "mime_type": "video/mp4",
          "uri": "gs://my-bucket/lecture.mp4",
          "processing": "agentic"
        },
        {
          "type": "text",
          "text": "Summarize the key takeaways."
        }
      ]
    }
  ],
  "generation_config": {
    "thinking_level": "medium"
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
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```
代理式影片理解僅適用於 `v1beta1`，不適用於 `v1`。

對於所有支援的模型，代理式影片理解預設設為 `STATIC` 或停用。

## 調整媒體解析度

您可以調整
[`MediaResolution`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MediaResolution.md.txt)，
以較少的 token 處理您的影片。

## 設定選用的模型參數

每個模型都有一組可設定的選用參數。如需瞭解
詳情，請參閱[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt)。

## 影片 token 化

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

在 Gemini 3 中，影片 token 化使用可變序列長度，
取代了先前模型使用的 Pan and Scan 方法，以獲得更好的
品質與更低的延遲。

您可以為影片輸入指定媒體解析度，這會影響
影片的 token 化方式，以及每部影片使用的 token 數量。
您可以在 `generationConfig` 中設定 `media_resolution`，套用至請求中的所有媒體，
或針對個別媒體部分設定，這會覆寫
頂層設定。影片的預設解析度為每格畫面 70 個 token。

Gemini 3 模型可使用下列解析度：

- `MEDIA_RESOLUTION_HIGH`：每格畫面 280 個 token
- `MEDIA_RESOLUTION_MEDIUM`：每格畫面 70 個 token
- `MEDIA_RESOLUTION_LOW`：每格畫面 70 個 token
- `MEDIA_RESOLUTION_UNSPECIFIED`：每格畫面 70 個 token（預設）

對於 Gemini 3 之前的模型，每格畫面在預設解析度下以 258
個 token 進行 token 化，在低解析度下則為每格畫面 66 個 token。

下列程式碼範例示範如何調整 `media_resolution`：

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

## 最佳做法


使用影片時，請採用下列最佳做法與資訊，以獲得
最佳結果：

- 如果提示詞包含單部影片，請將影片放在文字提示詞之前。
- 如果您需要在含音訊的影片中進行時間戳記定位，請要求模型生成遵循「Timestamp format」所述格式的時間戳記。

<br />

對於 Gemini 3 模型，還請考慮下列事項：

- 對於需要精細時間分析的影片，例如快速動作理解或高速動作追蹤，請使用較高的每秒畫面數 (FPS) 取樣率。

## 限制


雖然 Gemini 多模態模型在許多多模態使用
案例中都很強大，但瞭解模型的限制也很重要：

- **內容審核**：對於違反我們安全政策的影片，模型會拒絕提供回答。
- **非語音聲音辨識**：支援音訊的模型在辨識非語音的聲音時可能會出錯。

<br />

## 影片的技術詳情

- **File API 處理**：使用 File API 時，影片會以每秒 1
  格畫面 (FPS) 取樣，音訊以 1Kbps（單聲道）處理。
  系統會每秒加入時間戳記。

  - 這些速率未來可能會為了改善推論而變更。
- **時間戳記格式**：在提示詞中提及影片的特定時刻時，
  時間戳記格式取決於您影片的每秒畫面數
  (FPS) 取樣率：

  - **取樣率為 1 FPS 或以下時**：使用 `MM:SS` 格式，其中
    前兩位數字代表分鐘，最後兩位數字代表
    秒。如果您的偏移量大於 1 小時，請使用
    `H:MM:SS` 格式。

  - **取樣率高於 1 FPS 時**：使用 `MM:SS.sss` 格式；或者，如果
    您的偏移量大於 1 小時，請使用
    `H:MM:SS.sss` 格式，說明如下：

    - 第一位數字代表小時。
    - 第二組兩位數字代表分鐘。
    - 第三組兩位數字代表秒。
    - 最後三位數字代表次秒。
- **最佳做法**：

  - 每個提示詞請求僅使用一部影片，以獲得最佳結果。

  - 如果要結合文字與單部影片，請將文字提示詞放在
    `contents` 陣列中影片部分*之後*。

  - 請注意，快速動作序列可能會因 1 FPS
    取樣率而遺失細節。如有必要，請考慮放慢這類片段的速度。

## 後續步驟

- 瞭解如何[傳送聊天提示詞請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 瞭解[負責任的 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。

