---
title: "音訊理解"
original_title: "Audio Understanding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding"
lastmod: "2026-12-04T15:36:47+00:00"
---

> [!NOTE]
> 如需查看音訊理解的範例，
> 請在下列任一環境中執行「Multimodal Sentiment Analysis with Gemini」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/multimodal-sentiment-analysis/intro_to_multimodal_sentiment_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fmultimodal-sentiment-analysis%2Fintro_to_multimodal_sentiment_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/use-cases/multimodal-sentiment-analysis/intro_to_multimodal_sentiment_analysis.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/multimodal-sentiment-analysis/intro_to_multimodal_sentiment_analysis.ipynb)

您可以將音訊加入 Gemini 請求，以執行涉及
理解所含音訊內容的任務。本頁說明如何使用
Google Cloud 主控台與 Agent Platform API，在 Gemini Enterprise Agent Platform 中將音訊加入您傳送給 Gemini 的請求。

## 支援的模型

下表列出支援音訊理解的模型：

| 模型 | 媒體細節 | MIME 類型 |
|---|---|---|
| - [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) - [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) - [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) - [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) - [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) - [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) - [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) - [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) - [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) - [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) - [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) - [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) - [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) - [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) 預覽版 - [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) - [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) 預覽版 | - 每個提示詞的最長音訊長度：約 8.4 小時，或最多 1 百萬個 token - 每個提示詞的音訊檔案數量上限：1,000 - 行內部分大小上限（GenerateContent API）：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |
| - [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) | - 每個提示詞的音訊檔案數量上限：1-stream - 必要的音訊輸入格式：16kHz、little-endian 的原始 16 位元 PCM 音訊 - 必要的音訊輸出格式：24kHz、little-endian 的原始 16 位元 PCM 音訊 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` - `audio/mpa` |
| - [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) - [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) - [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | - 每個提示詞的最長音訊長度：約 8.4 小時，或最多 1 百萬個 token - 每個提示詞的音訊檔案數量上限：1,000（在未遷移的端點上最多 1 個 HTTP 或 HTTPS URL） - 行內部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 語音理解用途：音訊摘要、轉錄與翻譯 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |
| - [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt) | - 對話長度上限：預設 10 分鐘，可[延長。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#session-extension) - 必要的音訊輸入格式：16kHz、little-endian 的原始 16 位元 PCM 音訊 - 必要的音訊輸出格式：24kHz、little-endian 的原始 16 位元 PCM 音訊 | - `audio/x-aac` - `audio/flac` - `audio/mp3` - `audio/m4a` - `audio/mpeg` - `audio/mpga` - `audio/mp4` - `audio/ogg` - `audio/pcm` - `audio/wav` - `audio/webm` |

如需 Gemini 模型支援的語言清單，請參閱模型資訊
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。如需
瞭解如何設計多模態提示詞，請參閱
[設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。
如果您想直接從行動與
Web 應用程式使用 Gemini，請參閱適用於
Swift、Android、Web、Flutter 與 Unity 應用程式的
[Firebase AI Logic 用戶端 SDK](https://firebase.google.com/docs/ai-logic)。

## API 端點與上下文視窗限制

標準 Gemini 3 及後續模型在 `generateContent` 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求合計最多可接受 3,000 張圖片與 PDF、1,000 個音訊檔案，或 10 部影片（包含純文字檔案時，多模態檔案合計最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 會強制執行舊版的檔案大小、PDF 頁數（1,000）與 HTTP 或 HTTPS URL 數量限制。實際的請求限制也取決於 API 端點、檔案來源與上下文視窗：

- **Interactions API 對 Cloud Storage 檔案的 URI 限制**：[Interactions API 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files)在每個模型互動請求中最多支援 100 個不同的 Cloud Storage（`gs://`）URI，包括透過 `previous_interaction_id` 從先前對話輪次延續而來的 URI。`generateContent` 請求支援的 `gs://` URI 數量以模型項目上限為準。
- **檔案來源、行內部分與請求酬載限制**：從 Cloud Storage 參照的個別檔案不可超過 2 GiB 減 500 KiB，從公開 HTTP 或 HTTPS URL 參照的檔案不可超過 15 MiB。在 `generateContent` 與 `streamGenerateContent` 上，對於標準 Gemini 3 及後續模型，每個行內附件（`inline_data`）不可超過 256 MB，壓縮後的 HTTP 或 gRPC 請求酬載總量不可超過 500 MiB（base64 編碼會增加約 33% 的大小額外負擔）。在 Interactions API 上，同步或串流請求壓縮後的 HTTP 請求酬載不可超過 256 MiB；當 `service_tier` 設為 `deferred` 時（這要求 `background` 與 `store` 皆為 `true`），未壓縮的請求不可超過 9.75 MiB。
- **上下文視窗**：請求中所有多模態輸入與文字的 token 總數不可超過模型的輸入 token 上限（標準 Gemini 3 及後續模型為 1,048,576 個 token）。

## 將音訊加入請求

您可以將音訊檔案加入傳送給 Gemini 的請求中。

### 單一音訊

以下示範如何使用音訊檔案來摘要 podcast：

### 主控台

若要使用 Google Cloud 主控台傳送多模態提示詞，請進行下列操作：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 點按 **Create prompt**。

3. 選用：設定模型與參數：

   - **Model**：選取模型。
4. 選用：若要設定進階參數，請點按 **Advanced** 並
   依下列方式設定：

   #### 點按以展開進階設定

   - **Top-K**：使用滑桿或文字框輸入 top-K 的值。

     Top-K changes how the model selects tokens for output. A top-K of
     `1` means the next selected token is the most probable among all
     tokens in the model's vocabulary (also called greedy decoding), while a top-K of
     `3` means that the next token is selected from among the three most
     probable tokens by using temperature.

     For each token selection step, the top-K tokens with the highest
     probabilities are sampled. Then tokens are further filtered based on top-P with
     the final token selected using temperature sampling.

     Specify a lower value for less random responses and a higher value for more
     random responses.
   - **Top-P**：使用滑桿或文字框輸入 top-P 的值。token 會依機率由高至低選取，直到其機率總和等於 top-P 的值為止。若要得到變異最小的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字框輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時顯示。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。
   - **Region**：選取您要使用的區域。
   - **Temperature**：使用滑桿或文字框輸入 temperature 的值。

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

         <p>Maximum number of tokens that can be generated in the response. A token is
         approximately four characters. 100 tokens correspond to roughly 60-80 words.</p>

         <p>Specify a lower value for shorter responses and a higher value for potentially longer
         responses.</p></li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```


   <br />

5. 點按 **Insert Media**，並為您的檔案選取來源。

   ### 上傳

   選取您要上傳的檔案，然後點按 **Open**。

   ### 依 URL

   輸入您要使用的檔案 URL，然後點按 **Insert**。

   ### Cloud Storage

   選取值區，再從值區中選取
   您要匯入的檔案，然後點按 **Select**。

   ### Google Drive

   1. 選擇帳戶，並在第一次選取此選項時，同意 Agent Studio 存取您的帳戶。您可以上傳多個檔案，總大小上限為 10 MB。單一檔案不可超過 7 MB。
   2. 點按您要加入的檔案。
   3. 點按 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。token
      總數也會一併顯示。如果您的提示詞資料超過
      [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#gemini-models)，
      token 會被截斷，且不會包含在資料處理中。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選用：若要查看 **Token ID to text** 與 **Token IDs**，請點按
   **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 token。

8. 點按 **Submit**。

9. 選用：若要將提示詞儲存至 **My prompts**，請點按 **Save**。

10. 選用：若要取得提示詞的 Python 程式碼或 curl 指令，請點按
    **Build with code \> Get code**。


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

    from google import genai
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    prompt = """
    Provide a concise summary of the main points in the audio file.
    """
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            prompt,
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
                mime_type="audio/mpeg",
            ),
        ],
    )
    print(response.text)
    # Example response:
    # Here's a summary of the main points from the audio file:

    # The Made by Google podcast discusses the Pixel feature drops with product managers Aisha Sheriff and De Carlos Love.  The key idea is that devices should improve over time, with a connected experience across phones, watches, earbuds, and tablets.

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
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

    // generateWithAudio shows how to generate text using an audio input.
    func generateWithAudio(w io.Writer) error {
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
    			{Text: `Provide the summary of the audio file.
    Summarize the main points of the audio concisely.
    Create a chapter breakdown with timestamps for key sections or topics discussed.`},
    			{FileData: &genai.FileData{
    				FileURI:  "gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
    				MIMEType: "audio/mpeg",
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
    	// Here is a summary and chapter breakdown of the audio file:
    	//
    	// **Summary:**
    	//
    	// The audio file is a "Made by Google" podcast episode discussing the Pixel Feature Drops, ...
    	//
    	// **Chapter Breakdown:**
    	//
    	// *   **0:00 - 0:54:** Introduction to the podcast and guests, Aisha Sharif and DeCarlos Love.
    	// ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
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

      const prompt =
        'Provide a concise summary of the main points in the audio file.';

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [
          {
            fileData: {
              fileUri: 'gs://cloud-samples-data/generative-ai/audio/pixel.mp3',
              mimeType: 'audio/mpeg',
            },
          },
          {text: prompt},
        ],
      });

      console.log(response.text);

      // Example response:
      //  Here's a summary of the main points from the audio file:
      //  The Made by Google podcast discusses the Pixel feature drops with product managers Aisha Sheriff and De Carlos Love.  The key idea is that devices should improve over time, with a connected experience across phones, watches, earbuds, and tablets.

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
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

    public class TextGenerationWithGcsAudio {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with audio input
      public static String generateContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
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
                          "gs://cloud-samples-data/generative-ai/audio/pixel.mp3", "audio/mpeg"),
                      Part.fromText("Provide a concise summary of the main points in the audio file.")),
                  null);

          System.out.print(response.text());
          // Example response:
          // The audio features Google product managers Aisha Sharif and D. Carlos Love discussing Pixel
          // Feature Drops, emphasizing their role in continually enhancing devices across the entire
          // Pixel ecosystem...
          return response.text();
        }
      }
    }

### REST


設定好環境後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。


在使用任何請求資料之前，
請進行下列替換：

- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- `FILE_URI`：要包含在提示詞中的檔案 URI 或 URL。可接受的值包括下列：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不可超過 15 MiB。標準 Gemini 3 及後續模型每個請求合計最多可接受 3,000 張圖片與 PDF、1,000 個音訊檔案，或 10 部影片（包含純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須由您登入 Google Cloud 主控台所用的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體
  檔案 URL。


  如果您在 Cloud Storage 中沒有音訊檔案，可以使用下列
  公開可用的檔案：
  `gs://cloud-samples-data/generative-ai/audio/pixel.mp3`，其 mime 類型為
  `audio/mp3`。若要聆聽這段音訊，
  請[開啟範例 MP3](https://storage.googleapis.com/cloud-samples-data/generative-ai/audio/pixel.mp3)
  檔案。
- `MIME_TYPE`：在 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列：**點按以展開 MIME 類型**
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
-

  ```
  TEXT
  ```
  要包含在提示詞中的文字指示。例如 `Please provide a summary for the audio. Provide chapter titles, be concise and short, no
  need to provide chapter summaries. Do not make up any information that is not part of the
  audio and do not be verbose.`

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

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


然後執行下列指令以傳送您的 REST 請求：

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
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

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


然後執行下列指令以傳送您的 REST 請求：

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
            "text": "## Made By Google Podcast - Pixel Feature Drops \n\n**Chapter 1: Transformative Pixel Features**\n\n**Chapter 2: Importance of Feature Drops**\n\n**Chapter 3: January's Feature Drop Highlights**\n\n**Chapter 4: March's Feature Drop Highlights for Pixel Watch**\n\n**Chapter 5: March's Feature Drop Highlights for Pixel Phones**\n\n**Chapter 6: Feature Drop Expansion to Other Devices**\n\n**Chapter 7: Deciding Which Features to Include in Feature Drops**\n\n**Chapter 8: Importance of User Feedback**\n\n**Chapter 9: When to Expect March's Feature Drop**\n\n**Chapter 10: Stand-Out Features from Past Feature Drops** \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.05470151,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07864238
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.027742893,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.050051305
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08678674,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.06108711
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.11899801,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.14706452
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 18883,
    "candidatesTokenCount": 150,
    "totalTokenCount": 19033
  }
}
```
請留意此範例 URL 中的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後才回傳。若要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應生成時即時串流。
- 多模態模型 ID 位於 URL 末端、方法之前（例如 `gemini-3.5-flash`）。此範例可能也支援其他模型。
- 當您使用區域 API 端點時（例如 `us-central1`），端點 URL 中的區域決定請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

<br />

### 音訊轉錄

以下示範如何使用音訊檔案來轉錄訪談。若要
為純音訊檔案啟用時間戳記理解，請在 `GenerationConfig` 中啟用 `audioTimestamp`
參數：

### 主控台

若要使用 Google Cloud 主控台傳送多模態提示詞，請進行下列操作：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 點按 **Create prompt**。

3. 選用：設定模型與參數：

   - **Model**：選取模型。
4. 選用：若要設定進階參數，請點按 **Advanced** 並
   依下列方式設定：

   #### 點按以展開進階設定

   - **Top-K**：使用滑桿或文字框輸入 top-K 的值。

     Top-K changes how the model selects tokens for output. A top-K of
     `1` means the next selected token is the most probable among all
     tokens in the model's vocabulary (also called greedy decoding), while a top-K of
     `3` means that the next token is selected from among the three most
     probable tokens by using temperature.

     For each token selection step, the top-K tokens with the highest
     probabilities are sampled. Then tokens are further filtered based on top-P with
     the final token selected using temperature sampling.

     Specify a lower value for less random responses and a higher value for more
     random responses.
   - **Top-P**：使用滑桿或文字框輸入 top-P 的值。token 會依機率由高至低選取，直到其機率總和等於 top-P 的值為止。若要得到變異最小的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字框輸入要生成的回應數量。
   - **Streaming responses**：啟用後可在回應生成時即時顯示。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。
   - **Region**：選取您要使用的區域。
   - **Temperature**：使用滑桿或文字框輸入 temperature 的值。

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

         <p>Maximum number of tokens that can be generated in the response. A token is
         approximately four characters. 100 tokens correspond to roughly 60-80 words.</p>

         <p>Specify a lower value for shorter responses and a higher value for potentially longer
         responses.</p></li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```


   <br />

5. 點按 **Insert Media**，並為您的檔案選取來源。

   ### 上傳

   選取您要上傳的檔案，然後點按 **Open**。

   ### 依 URL

   輸入您要使用的檔案 URL，然後點按 **Insert**。

   ### Cloud Storage

   選取值區，再從值區中選取
   您要匯入的檔案，然後點按 **Select**。

   ### Google Drive

   1. 選擇帳戶，並在第一次選取此選項時，同意 Agent Studio 存取您的帳戶。您可以上傳多個檔案，總大小上限為 10 MB。單一檔案不可超過 7 MB。
   2. 點按您要加入的檔案。
   3. 點按 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。token
      總數也會一併顯示。如果您的提示詞資料超過
      [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#gemini-models)，
      token 會被截斷，且不會包含在資料處理中。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選用：若要查看 **Token ID to text** 與 **Token IDs**，請點按
   **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 token。

8. 點按 **Submit**。

9. 選用：若要將提示詞儲存至 **My prompts**，請點按 **Save**。

10. 選用：若要取得提示詞的 Python 程式碼或 curl 指令，請點按
    **Build with code \> Get code**。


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

    from google import genai
    from google.genai.types import GenerateContentConfig, HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    prompt = """
    Transcribe the interview, in the format of timecode, speaker, caption.
    Use speaker A, speaker B, etc. to identify speakers.
    """
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            prompt,
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
                mime_type="audio/mpeg",
            ),
        ],
        # Required to enable timestamp understanding for audio-only files
        config=GenerateContentConfig(audio_timestamp=True),
    )
    print(response.text)
    # Example response:
    # [00:00:00] **Speaker A:** your devices are getting better over time. And so ...
    # [00:00:14] **Speaker B:** Welcome to the Made by Google podcast where we meet ...
    # [00:00:20] **Speaker B:** Here's your host, Rasheed Finch.
    # [00:00:23] **Speaker C:** Today we're talking to Aisha Sharif and DeCarlos Love. ...
    # ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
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

    // generateAudioTranscript shows how to generate an audio transcript.
    func generateAudioTranscript(w io.Writer) error {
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
    			{Text: `Transcribe the interview, in the format of timecode, speaker, caption.
    Use speaker A, speaker B, etc. to identify speakers.`},
    			{FileData: &genai.FileData{
    				FileURI:  "gs://cloud-samples-data/generative-ai/audio/pixel.mp3",
    				MIMEType: "audio/mpeg",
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
    	// 00:00:00, A: your devices are getting better over time.
    	// 00:01:13, A: And so we think about it across the entire portfolio from phones to watch, ...
    	// ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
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

      const prompt = `Transcribe the interview, in the format of timecode, speaker, caption.
        Use speaker A, speaker B, etc. to identify speakers.`;

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [
          {text: prompt},
          {
            fileData: {
              fileUri: 'gs://cloud-samples-data/generative-ai/audio/pixel.mp3',
              mimeType: 'audio/mpeg',
            },
          },
        ],
        // Required to enable timestamp understanding for audio-only files
        config: {
          audioTimestamp: true,
        },
      });

      console.log(response.text);

      // Example response:
      // [00:00:00] **Speaker A:** your devices are getting better over time. And so ...
      // [00:00:14] **Speaker B:** Welcome to the Made by Google podcast where we meet ...
      // [00:00:20] **Speaker B:** Here's your host, Rasheed Finch.
      // [00:00:23] **Speaker C:** Today we're talking to Aisha Sharif and DeCarlos Love. ...
      // ...

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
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
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;

    public class TextGenerationTranscriptWithGcsAudio {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates transcript with audio input
      public static String generateContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          String prompt =
              "Transcribe the interview, in the format of timecode, speaker, caption.\n"
                  + "Use speaker A, speaker B, etc. to identify speakers.";

          // Enable audioTimestamp to generate timestamps for audio-only files.
          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder().audioTimestamp(true).build();

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  Content.fromParts(
                      Part.fromUri(
                          "gs://cloud-samples-data/generative-ai/audio/pixel.mp3", "audio/mpeg"),
                      Part.fromText(prompt)),
                  contentConfig);

          System.out.print(response.text());
          // Example response:
          // 00:00 - Speaker A: your devices are getting better over time. And so we think about it...
          // 00:14 - Speaker B: Welcome to the Made by Google Podcast, where we meet the people who...
          // 00:41 - Speaker A: So many features. I am a singer, so I actually think recorder...
          return response.text();
        }
      }
    }

### REST


設定好環境後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。


在使用任何請求資料之前，
請進行下列替換：

- `PROJECT_ID`：。
- `FILE_URI`：要包含在提示詞中的檔案 URI 或 URL。可接受的值包括下列：
  - **Cloud Storage 值區 URI：** 物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不可超過 15 MiB。標準 Gemini 3 及後續模型每個請求合計最多可接受 3,000 張圖片與 PDF、1,000 個音訊檔案，或 10 部影片（包含純文字檔案時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 部影片。
  - **YouTube 影片 URL：**YouTube 影片必須由您登入 Google Cloud 主控台所用的帳戶擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  當 `audioTimestamp` 設為 `true` 時，每個 `Content` 輪次最多可
  包含 1 個音訊或影片檔案。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  （`mimeType`）。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。


  如果您在 Cloud Storage 中沒有音訊檔案，可以使用下列
  公開可用的檔案：
  `gs://cloud-samples-data/generative-ai/audio/pixel.mp3`，其 mime 類型為
  `audio/mp3`。若要聆聽這段音訊，
  請[開啟範例 MP3](https://storage.googleapis.com/cloud-samples-data/generative-ai/audio/pixel.mp3)
  檔案。
- `MIME_TYPE`：在 `data` 或 `fileUri` 欄位中指定的檔案媒體類型。可接受的值包括下列：**點按以展開 MIME 類型**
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
-

  ```
  TEXT
  ```
  要包含在提示詞中的文字指示。例如 `Can you transcribe this interview, in the format of timecode, speaker, caption.
  Use speaker A, speaker B, etc. to identify speakers.`

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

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
  },
  "generationConfig": {
    "audioTimestamp": true
  }
}
EOF
```


然後執行下列指令以傳送您的 REST 請求：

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
在終端機中執行下列指令，以在目前目錄中建立或覆寫
此檔案：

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
  },
  "generationConfig": {
    "audioTimestamp": true
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令以傳送您的 REST 請求：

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
            "text": "0:00 Speaker A: Your devices are getting better over time, and so we think
              about it across the entire portfolio from phones to watch to buds to tablet. We get
              really excited about how we can tell a joint narrative across everything.
              0:18 Speaker B: Welcome to the Made By Google Podcast, where we meet the people who
              work on the Google products you love. Here's your host, Rasheed.
              0:33 Speaker B: Today we're talking to Aisha and DeCarlos. They're both
              Product Managers for various Pixel devices and work on something that all the Pixel
              owners love. The Pixel feature drops. This is the Made By Google Podcast. Aisha, which
              feature on your Pixel phone has been most transformative in your own life?
              0:56 Speaker A: So many features. I am a singer, so I actually think recorder
              transcription has been incredible because before I would record songs I'd just like,
              freestyle them, record them, type them up. But now with transcription it works so well
              even deciphering lyrics that are jumbled. I think that's huge.
              ...
              Subscribe now wherever you get your podcasts to be the first to listen."
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.043609526,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.06255973
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.022328783,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.04426588
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07107367,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.049405243
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10484337,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.13128456
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 18871,
    "candidatesTokenCount": 2921,
    "totalTokenCount": 21792
  }
}
```
請留意此範例 URL 中的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整生成後才回傳。若要降低人類受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應生成時即時串流。
- 多模態模型 ID 位於 URL 末端、方法之前（例如 `gemini-3.5-flash`）。此範例可能也支援其他模型。
- 當您使用區域 API 端點時（例如 `us-central1`），端點 URL 中的區域決定請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

<br />

## 設定選用的模型參數

每個模型都有一組可設定的選用參數。詳情
請參閱[內容生成
參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent)。

## 限制


Gemini 多模態模型在許多多模態使用
案例中都很強大，但瞭解模型的限制也很重要：

- **非語音聲音辨識**：支援音訊的模型在辨識非語音的聲音時可能會出錯。
- **純音訊時間戳記**：若要為純音訊檔案準確生成時間戳記，您必須在 `generation_config` 中設定 `audio_timestamp` 參數。

<br />

## 後續步驟

- 瞭解如何[傳送聊天提示詞請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。