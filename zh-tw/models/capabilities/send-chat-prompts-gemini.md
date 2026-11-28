---
title: "向 Gemini 傳送聊天提示詞"
original_title: "Send Chat Prompts to Gemini"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看如何開始使用 Gemini Pro 模型聊天的範例，
> 請在下列其中一個環境中執行「Getting Started with Chat with the Gemini Pro model」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_chat.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_gemini_chat.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_gemini_chat.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_chat.ipynb)

本頁說明如何使用 Google Cloud 主控台、REST API 與支援的 SDK，向 Gemini 模型傳送聊天提示詞。

如要瞭解如何將圖片與其他媒體加入您的請求，請參閱
[圖片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)。

如需 Gemini 支援的語言清單，請參閱
[語言支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#languages-gemini)。

*** ** * ** ***

如要探索 Gemini Enterprise Agent Platform 上提供的生成式 AI 模型與 API，請前往 Google Cloud 主控台中的 Model Garden。

[前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)

*** ** * ** ***

如果您想直接從行動與 web 應用程式使用 Gemini，請參閱適用於 Swift、Android、Web、Flutter 與 Unity 應用程式的
[Firebase AI Logic 用戶端 SDK](https://firebase.google.com/docs/ai-logic)。

## 產生文字

測試與反覆調整聊天提示詞時，建議使用 Google Cloud 主控台。若要以程式方式向模型傳送提示詞，您可以使用 REST API、Google Gen AI SDK、Agent Platform SDK，或其他受支援的程式庫與 SDK。

您可以運用系統指令，根據特定需求或用途引導模型的行為。舉例來說，您可以為回應客服請求的聊天機器人定義人設或角色。如需更多資訊，請參閱
[系統指令程式碼範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt#code_samples)。

如果您使用的是 [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，可以使用 [Google Gen AI SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt) 傳送請求。

以下是一個文字產生範例。

### Console

若要在 Google Cloud 主控台中使用 Agent Studio 傳送聊天提示詞，請按照下列步驟操作：

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Agent Studio** 頁面。

   [前往
   Agent Studio](https://console.cloud.google.com/agent-platform/generative/language)
2. 在 **Start a conversation** 中，按一下 **Text chat**。
3. 選用：設定模型與參數：

   - **Model**：選取 **Gemini Pro**。
   - **Region**：選取您要使用的區域。
   - **Temperature**：使用滑桿或文字方塊輸入溫度值。

     溫度用於回應產生時的取樣，取樣發生在套用 `topP` 與 `topK` 之時。溫度控制 token 選取的隨機程度。較低的溫度適合需要較不開放、較不具創意回應的提示詞，較高的溫度則能帶來更多樣或更具創意的結果。溫度為 `0` 表示永遠選取機率最高的 tokens。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

     如果模型傳回的回應太過籠統、太短，或模型給出備援回應，請嘗試提高溫度。如果模型陷入無限產生，將溫度提高到至少 `0.1` 可能會改善結果。
     `1.0` 是建議的溫度起始值。
   - **Output token limit**：使用滑桿或文字方塊輸入輸出上限值。

     回應中可產生的 tokens 數量上限。一個 token 約為四個字元。100 個 tokens 約相當於 60-80 個單字。

     若要較短的回應請指定較低的值，若要可能較長的回應請指定較高的值。
   - **Add stop sequence**：選用。輸入停止序列，這是一串可包含空格的字元。如果模型遇到停止序列，回應產生就會停止。停止序列不會包含在回應中，您最多可以加入五個停止序列。
4. 選用：若要設定進階參數，請按一下 **Advanced**，並依下列方式設定：**點按以展開進階設定**
   - **Top-K**：使用滑桿或文字方塊輸入 top-K 值。

     Top-K 會改變模型選取輸出 tokens 的方式。Top-K 為 `1` 表示下一個選取的 token 是模型詞彙表中機率最高者（也稱為貪婪解碼），Top-K 為 `3` 則表示下一個 token 會運用溫度，從三個機率最高的 tokens 中選取。

     在每個 token 選取步驟中，會先對機率最高的 top-K 個 tokens 取樣，接著再依 top-P 進一步篩選 tokens，最後以溫度取樣選出最終的 token。

     若要隨機性較低的回應請指定較低的值，若要隨機性較高的回應請指定較高的值。
   - **Top-P**：使用滑桿或文字方塊輸入 top-P 值。Tokens 會依機率由高至低選取，直到其機率總和等於 top-P 的值為止。若要變化最小的結果，請將 top-P 設為 \`0\`。
   - **Enable Grounding**：加入**接地來源**與**路徑**，自訂這項功能。
5. 在 **Prompt** 窗格中輸入您的文字提示詞。模型會將先前的訊息作為新回應的上下文。
6. 選用：若要顯示文字 tokens 的數量，請按一下 **View tokens**。您可以查看文字提示詞的 tokens 或 token ID。
   - 若要查看文字提示詞中以不同顏色標示各 token ID 邊界的 tokens，請按一下 **Token ID to text**。不支援媒體 tokens。
   - 若要查看 token ID，請按一下 **Token ID**。

     若要關閉 tokenizer 工具窗格，請按一下 **X**，或按一下窗格外的任意位置。
7. 按一下 **Submit**。
8. 選用：若要將提示詞儲存到 **My prompts**，請按一下 **Save**。
9. 選用：若要取得提示詞的 Python 程式碼或 curl 指令，請按一下 **Get code**。
10. 選用：若要清除所有先前的訊息，請按一下 **Clear conversation**

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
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
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="How does AI work?",
    )
    print(response.text)
    # Example response:
    # Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
    #
    # Here's a simplified overview:
    # ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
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

    	"google.golang.org/genai"
    )

    // generateWithText shows how to generate text using a text prompt.
    func generateWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		"gemini-2.5-flash",
    		genai.Text("How does AI work?"),
    		nil,
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)
    	// Example response:
    	// That's a great question! Understanding how AI works can feel like ...
    	// ...
    	// **1. The Foundation: Data and Algorithms**
    	// ...

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要瞭解詳情，請參閱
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

      const response = await client.models.generateContent({
        model: 'gemini-3-flash-preview',
        contents: 'How does AI work?',
      });

      console.log(response.text);

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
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
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;

    public class TextGenerationWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with text input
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
              client.models.generateContent(modelId, "How does AI work?", null);

          System.out.print(response.text());
          // Example response:
          // Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
          //
          // Here's a simplified overview:
          // ...
          return response.text();
        }
      }
    }

### C#

瞭解如何安裝或更新 [C#](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
[SDK 參考文件](https://github.com/googleapis/dotnet-genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    using Google.GenAI;
    using Google.GenAI.Types;
    using System;
    using System.Threading.Tasks;

    public class TextGenWithTxt
    {
        public async Task<string> GenerateContent(
            string projectId = "your-project-id",
            string location = "global",
            string model = "gemini-2.5-flash")
        {
            await using var client = new Client(
                project: projectId,
                location: location,
                vertexAI: true,
                httpOptions: new HttpOptions { ApiVersion = "v1" });

            GenerateContentResponse response = await client.Models.GenerateContentAsync(model: model, contents: "How does AI work?");

            string responseText = response.Candidates[0].Content.Parts[0].Text;
            Console.WriteLine(responseText);
            // Example response:
            // AI, or Artificial Intelligence, at its core, is about creating machines that can perform...
            // Here's a breakdown of how it generally works...
            return responseText;
        }
    }

### REST


使用任何請求資料之前，請先進行以下替換：

- `GENERATE_RESPONSE_METHOD`：您希望模型產生的回應類型。請選擇一種方法，決定模型回應的傳回方式：
  - `streamGenerateContent`：回應在產生過程中即時串流傳回，降低真人使用者感受到的延遲。
  - `generateContent`：回應在完整產生後才傳回。
- `LOCATION`：處理請求的區域。
- `PROJECT_ID`：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- `MODEL_ID`：您要使用的多模態模型的模型 ID。
-

  ```
  TEXT1
  ```
  要包含在多輪對話第一個提示詞中的文字指令。例如 `What are all the colors in a
  rainbow?`
-

  ```
  TEXT2
  ```
  要包含在第二個提示詞中的文字指令。例如 `Why does it appear when it rains?`
- `TEMPERATURE`：溫度用於回應產生時的取樣，取樣發生在套用 `topP` 與 `topK` 之時。溫度控制 token 選取的隨機程度。較低的溫度適合需要較不開放、較不具創意回應的提示詞，較高的溫度則能帶來更多樣或更具創意的結果。溫度為 `0` 表示永遠選取機率最高的 tokens。在這種情況下，給定提示詞的回應大多是確定性的，但仍可能有少量變化。

  如果模型傳回的回應太過籠統、太短，或模型給出備援回應，請嘗試提高溫度。如果模型陷入無限產生，將溫度提高到至少 `0.1` 可能會改善結果。
  `1.0` 是建議的溫度起始值。

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "contents": [
    {
      "role": "user",
      "parts": { "text": "TEXT1" }
    },
    {
      "role": "model",
      "parts": { "text": "What a great question!" }
    },
    {
      "role": "user",
      "parts": { "text": "TEXT2" }
    }
  ],
  "generation_config": {
    "temperature": TEMPERATURE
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
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "contents": [
    {
      "role": "user",
      "parts": { "text": "TEXT1" }
    },
    {
      "role": "model",
      "parts": { "text": "What a great question!" }
    },
    {
      "role": "user",
      "parts": { "text": "TEXT2" }
    }
  ],
  "generation_config": {
    "temperature": TEMPERATURE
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "You're right to ask that! Rainbows are a beautiful and fascinating phenomenon. Here's the breakdown:\n\n**1. Sunlight and Water Droplets:**\n\n* Rainbows are created when sunlight interacts with water droplets suspended in the air, typically after rain.\n\n**2. Refraction and Reflection:**\n\n* **Refraction:** When sunlight enters a water droplet, it bends or refracts. This bending is different for each color of light (red bends the least, violet the most).\n* **Reflection:** Inside the droplet, the light bounces off the back surface and then refracts again as it exits the droplet.\n\n**3. Dispersion:**\n\n* The refraction and reflection process separates the white sunlight into its component colors, just like a prism. This separation of colors is called dispersion.\n\n**4. Our Perspective:**\n\n* You only see a rainbow when you're standing with the sun behind you and the rain in front of you. The colors appear in an arc because the angle at which the light refracts and reflects is specific for each color.\n\n**In short:**\n\nRainbows are created when sunlight hits water droplets in the air, causing the light to be refracted, reflected, and dispersed into its individual colors.  \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.06255973,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.039937314
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.096705794,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08404062
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.10818896,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.036631368
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.116764,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.05023736
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 22,
    "candidatesTokenCount": 256,
    "totalTokenCount": 278
  }
}
```

<br />

### 串流與非串流回應

您可以選擇模型產生*串流*回應或*非串流*回應。串流回應會在每個輸出 token 產生後立即傳回；非串流回應則會在所有輸出 tokens 都產生完畢後，才一次傳回全部回應。

以下是一個串流文字產生範例。

### Python


試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


若要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
chat_session = client.chats.create(model="gemini-3.5-flash")

for chunk in chat_session.send_message_stream("Why is the sky blue?"):
    print(chunk.text, end="")
# Example response:
# The
#  sky appears blue due to a phenomenon called **Rayleigh scattering**. Here's
#  a breakdown of why:
# ...
```

<br />

## Gemini 多輪聊天行為

使用多輪聊天時，Gemini Enterprise Agent Platform 會在本機儲存您傳送給模型的初始內容與提示詞，並在後續每個傳送給模型的請求中一併送出全部資料。因此，您傳送每則訊息的輸入成本，是已傳送給模型的全部資料的累計總額。如果您的初始內容相當龐大，建議在建立初始模型物件時使用[上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)，以便更好地控制輸入成本。

## 後續步驟

- 瞭解如何傳送多模態提示詞請求：
  - [圖片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt)
  - [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt)
  - [音訊理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt)
  - [文件理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt)
- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。