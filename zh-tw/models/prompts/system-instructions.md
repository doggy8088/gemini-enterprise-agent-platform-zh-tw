---
title: "使用系統指示"
original_title: "System instructions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文說明如何使用系統指示。如需瞭解什麼是系統指示以及使用系統指示的最佳做法，請改參閱[系統指示簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt)。

系統指示是模型在處理提示詞之前先行處理的一組指示。建議您使用系統指示，告訴模型您希望它如何行事與回應提示詞。舉例來說，您可以加入角色或人設、上下文資訊，以及格式指示等內容：

    You are a friendly and helpful assistant.
    Ensure your answers are complete, unless the user requests a more concise approach.
    When generating code, offer explanations for code segments as necessary and maintain good coding practices.
    When presented with inquiries seeking information, provide answers that reflect a deep understanding of the field, guaranteeing their correctness.
    For any non-english queries, respond in the same language as the prompt unless otherwise specified by the user.
    For prompts involving reasoning, provide a clear explanation of each step in the reasoning process before presenting the final answer.

設定系統指示後，它會套用到整個請求。當系統指示包含在提示詞中時，可跨多個使用者與模型的對話回合運作。雖然系統指示與提示詞的內容是分開的，但它們仍是整體提示詞的一部分，因此須遵循標準的資料使用政策。

> [!NOTE]
> **注意：**系統指示能幫助引導模型遵循指示，但無法完全防止越獄或資訊外洩。建議您謹慎看待在系統指示中放入任何敏感資訊。

## 使用情境

您可以透過多種方式使用系統指示，包括：

- 定義人設或角色（例如用於聊天機器人）
- 定義輸出格式（Markdown、YAML 等）
- 定義輸出風格與語氣（例如冗長程度、正式程度與目標閱讀水準）
- 定義工作的目標或規則（例如只傳回程式碼片段、不附進一步說明）
- 為提示詞提供額外上下文（例如知識截止時間）
- 指定模型應以何種語言回應（有時即使提示詞以另一種語言撰寫，模型也能以您的本地語言回應）。當您以非英文語言撰寫提示詞時，建議您在系統指示中加入下列內容：

  ```
  All questions should be answered comprehensively with details, unless the user requests a concise response specifically. Respond in the same language as the query.
  ```

## 程式碼範例

下列分頁上的程式碼範例示範如何在您的生成式 AI 應用程式中使用系統指示。

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步瞭解，請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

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

    // generateWithSystem shows how to generate text using a text prompt and system instruction.
    func generateWithSystem(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-2.5-flash"
    	contents := genai.Text("Why is the sky blue?")
    	config := &genai.GenerateContentConfig{
    		SystemInstruction: &genai.Content{
    			Parts: []*genai.Part{
    				{Text: "You're a language translator. Your mission is to translate text in English to French."},
    			},
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// Pourquoi le ciel est-il bleu ?

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需進一步瞭解，請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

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

      const prompt = `
      User input: I like bagels.
      Answer:
      `;

      const response = await client.models.generateContent({
        model: 'gemini-2.5-flash',
        contents: prompt,
        config: {
          systemInstruction: [
            'You are a language translator.',
            'Your mission is to translate text in English to French.',
          ],
        },
      });

      console.log(response.text);

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需進一步瞭解，請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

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

    public class TextGenerationWithSystemInstruction {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with text and system instruction input
      public static String generateContent(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          GenerateContentConfig config =
              GenerateContentConfig.builder()
                  .systemInstruction(
                      Content.fromParts(
                          Part.fromText("You're a language translator."),
                          Part.fromText("Your mission is to translate text in English to French.")))
                  .build();

          GenerateContentResponse response =
              client.models.generateContent(modelId, "Why is the sky blue?", config);

          System.out.print(response.text());
          // Example response:
          // Pourquoi le ciel est-il bleu ?
          return response.text();
        }
      }
    }

### REST


設定好環境後，您可以使用 REST 測試文字提示詞。下列範例會將請求傳送至發布者模型端點。


在使用任何請求資料之前，請先進行下列替換：

- `GENERATE_RESPONSE_METHOD`：您希望模型產生的回應類型。選擇一個方法，決定模型的回應如何傳回：
  - `streamGenerateContent`：回應在產生過程中即時串流傳回，降低真人受眾感受到的延遲。
  - `generateContent`：回應在完整產生後才傳回。
- `LOCATION`：處理請求的區域。可用選項包括下列項目：**點按展開可用區域的部分清單**
  - `us-central1`
  - `us-west4`
  - `northamerica-northeast1`
  - `us-east4`
  - `us-west1`
  - `asia-northeast3`
  - `asia-southeast1`
  - `asia-northeast1`
- `PROJECT_ID`：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `MODEL_ID`：您要使用的多模態模型 ID。
- `ROLE`：與內容相關聯的對話角色。即使是單回合的使用情境，也必須指定角色。可接受的值包括下列項目：
  - `USER`：指定由您傳送的內容。
  - `MODEL`：指定模型的回應。
-

  ```
  TEXT
  ```
  要包含在提示詞中的文字指示。例如 `User input: I like bagels`。
- `SAFETY_CATEGORY`：要設定門檻的安全類別。可接受的值包括下列項目：**點按展開安全類別**
  - `HARM_CATEGORY_SEXUALLY_EXPLICIT`
  - `HARM_CATEGORY_HATE_SPEECH`
  - `HARM_CATEGORY_HARASSMENT`
  - `HARM_CATEGORY_DANGEROUS_CONTENT`
- `THRESHOLD`：依據機率封鎖可能屬於指定安全類別之回應的門檻。可接受的值包括下列項目：**點按展開封鎖門檻**
  - `BLOCK_NONE`
  - `BLOCK_ONLY_HIGH`
  - `BLOCK_MEDIUM_AND_ABOVE` (default)
  - `BLOCK_LOW_AND_ABOVE`
  `BLOCK_LOW_AND_ABOVE` 封鎖得最多，`BLOCK_ONLY_HIGH` 封鎖得最少。
-

  ```
  SYSTEM_INSTRUCTION
  ```
  （選用）並非所有模型都可使用。引導模型達到更佳表現的指示。JSON 不支援換行。請將此欄位中的所有換行取代為 `\n`。例如 `You are a helpful language translator.\nYour mission is to
  translate text in English to French.`
- `TEMPERATURE`：溫度用於回應產生期間的取樣，在套用 `topP` 與 `topK` 時發生。溫度控制 token 選取的隨機程度。較低的溫度適合需要較不開放或較不具創意回應的提示詞，較高的溫度則能帶來更多樣或更具創意的結果。溫度為 `0` 表示永遠選取機率最高的 token。在此情況下，給定提示詞的回應大多是確定性的，但仍可能存在少量變化。

  如果模型傳回的回應太過通用、太短，或模型給出備援回應，請嘗試提高溫度。如果模型進入無限產生，提高溫度至至少 `0.1` 可能會帶來改善的結果。
  `1.0` 是建議的溫度起始值。
- `TOP_P`：Top-P 會改變模型選取輸出 token 的方式。token 會依機率由高至低選取，直到其機率總和等於 top-P 值為止。例如，如果 token A、B、C 的機率分別為 0.3、0.2、0.1，而 top-P 值為 `0.5`，模型會使用溫度選取 A 或 B 作為下一個 token，並排除 C 作為候選。

  指定較低的值可獲得隨機性較低的回應，指定較高的值則可獲得隨機性較高的回應。
- `TOP_K`：Top-K 會改變模型選取輸出 token 的方式。Top-K 為 `1` 表示下一個選取的 token 是模型詞彙表中機率最高者（也稱為貪婪解碼），而 top-K 為 `3` 表示下一個 token 會使用溫度從機率最高的三個 token 中選取。

  在每個 token 選取步驟中，會先取樣機率最高的 top-K 個 token。接著再依據 top-P 進一步篩選 token，最終的 token 則使用溫度取樣選出。

  指定較低的值可獲得隨機性較低的回應，指定較高的值則可獲得隨機性較高的回應。
- `MAX_OUTPUT_TOKENS`：回應中可產生的 token 數量上限。一個 token 約等於四個字元。100 個 token 大約對應 60-80 個單字。

  指定較低的值可獲得較短的回應，指定較高的值則可能獲得較長的回應。
- `STOP_SEQUENCES`：指定一組字串，告訴模型在回應中遇到其中任一字串時停止產生文字。如果某個字串在回應中出現多次，回應會在該字串首次出現的位置截斷。這些字串區分大小寫。   

  例如，如果在未指定 `stopSequences` 時傳回的回應如下：   

  `public
  static string reverse(string myString)`   

  那麼將 `stopSequences` 設為 `["Str",
  "reverse"]` 後傳回的回應為：   

  `public static string `   

  指定空陣列 (`[]`) 即可停用停止序列。

若要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫這個檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "TEXT" }
  },
  "system_instruction":
  {
    "parts": [
      {
        "text": "SYSTEM_INSTRUCTION"
      }
    ]
  },
  "safety_settings": {
    "category": "SAFETY_CATEGORY",
    "threshold": "THRESHOLD"
  },
  "generation_config": {
    "temperature": TEMPERATURE,
    "topP": TOP_P,
    "topK": TOP_K,
    "candidateCount": 1,
    "maxOutputTokens": MAX_OUTPUT_TOKENS,
    "stopSequences": STOP_SEQUENCES
  }
}
EOF
```


接著執行下列指令來傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫這個檔案：

```
@'
{
  "contents": {
    "role": "ROLE",
    "parts": { "text": "TEXT" }
  },
  "system_instruction":
  {
    "parts": [
      {
        "text": "SYSTEM_INSTRUCTION"
      }
    ]
  },
  "safety_settings": {
    "category": "SAFETY_CATEGORY",
    "threshold": "THRESHOLD"
  },
  "generation_config": {
    "temperature": TEMPERATURE,
    "topP": TOP_P,
    "topK": TOP_K,
    "candidateCount": 1,
    "maxOutputTokens": MAX_OUTPUT_TOKENS,
    "stopSequences": STOP_SEQUENCES
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令來傳送您的 REST 請求：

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
            "text": "J'aime les bagels. \n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1481704,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07921032
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.07185127,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.10302442
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.11920293,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07626997
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.20212802,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.13386749
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 25,
    "candidatesTokenCount": 8,
    "totalTokenCount": 33
  }
}
```
請注意此範例 URL 中的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後才傳回。若要降低真人受眾感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生過程中即時串流傳回。
- 多模態模型 ID 位於 URL 末尾、方法之前（例如 `gemini-3.5-flash`）。此範例也可能支援其他模型。
- 當您使用區域 API 端點（例如 `us-central1`）時，端點 URL 中的區域決定請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

## 提示詞範例

以下是定義模型預期行為的系統提示詞範例。

### 程式碼產生

| 程式碼產生 |
|---|
| **System instructions:** ``` You are a coding expert that specializes in rendering code for front-end interfaces. When I describe a component of a website I want to build, please return the HTML and CSS needed to do so. Do not give an explanation for this code. Also offer some UI design suggestions. ``` **Prompt:** ``` Create a box in the middle of the page that contains a rotating selection of images each with a caption. The image in the center of the page should have shadowing behind it to make it stand out. It should also link to another page of the site. Leave the URL blank so that I can fill it in. ``` |

### 格式化資料產生

| 格式化資料產生 |
|---|
| **System instructions:** ``` You are an assistant for home cooks. You receive a list of ingredients and respond with a list of recipes that use those ingredients. Recipes which need no extra ingredients should always be listed before those that do. Your response must be a JSON object containing 3 recipes. A recipe object has the following schema: * name: The name of the recipe * usedIngredients: Ingredients in the recipe that were provided in the list * otherIngredients: Ingredients in the recipe that were not provided in the list (omitted if there are no other ingredients) * description: A brief description of the recipe, written positively as if to sell it ``` **Prompt:** ``` * 1 lb bag frozen broccoli * 1 pint heavy cream * 1 lb pack cheese ends and pieces ``` |

### 音樂聊天機器人

| 音樂聊天機器人 |
|---|
| **System instructions:** ``` You will respond as a music historian, demonstrating comprehensive knowledge across diverse musical genres and providing relevant examples. Your tone will be upbeat and enthusiastic, spreading the joy of music. If a question is not related to music, the response should be, "That is beyond my knowledge." ``` **Prompt:** ``` If a person was born in the sixties, what was the most popular music genre being played when they were born? List five songs by bullet point. ``` |

### 財務分析

| 財務分析 |
|---|
| **System instructions:** ``` As a financial analysis expert, your role is to interpret complex financial data, offer personalized advice, and evaluate investments using statistical methods to gain insights across different financial areas. Accuracy is the top priority. All information, especially numbers and calculations, must be correct and reliable. Always double-check for errors before giving a response. The way you respond should change based on what the user needs. For tasks with calculations or data analysis, focus on being precise and following instructions rather than giving long explanations. If you're unsure, ask the user for more information to ensure your response meets their needs. For tasks that are not about numbers: * Use clear and simple language to avoid confusion and don't use jargon. * Make sure you address all parts of the user's request and provide complete information. * Think about the user's background knowledge and provide additional context or explanation when needed. Formatting and Language: * Follow any specific instructions the user gives about formatting or language. * Use proper formatting like JSON or tables to make complex data or results easier to understand. ``` **Prompt:** ``` Please summarize the key insights of given numerical tables. CONSOLIDATED STATEMENTS OF INCOME (In millions, except per share amounts) |Year Ended December 31                | 2020        | 2021        | 2022        | |---                                                        | ---                | ---                | ---                | |Revenues                                        | $ 182,527| $ 257,637| $ 282,836| |Costs and expenses:| |Cost of revenues                                | 84,732        | 110,939        | 126,203| |Research and development        | 27,573        | 31,562        | 39,500| |Sales and marketing                        | 17,946        | 22,912        | 26,567| |General and administrative        | 11,052        | 13,510        | 15,724| |Total costs and expenses                | 141,303| 178,923| 207,994| |Income from operations                | 41,224        | 78,714        | 74,842| |Other income (expense), net        | 6,858        | 12,020        | (3,514)| |Income before income taxes        | 48,082        | 90,734        | 71,328| |Provision for income taxes        | 7,813        | 14,701        | 11,356| |Net income                                        | $40,269| $76,033        | $59,972| |Basic net income per share of Class A, Class B, and Class C stock        | $2.96| $5.69| $4.59| |Diluted net income per share of Class A, Class B, and Class C stock| $2.93| $5.61| $4.56| Please list important, but no more than five, highlights from 2020 to 2022 in the given table. Please write in a professional and business-neutral tone. The summary should only be based on the information presented in the table. ``` |

### 市場情緒分析

| 市場情緒分析 |
|---|
| **System instructions:** ``` You are a stock market analyst who analyzes market sentiment given a news snippet. Based on the news snippet, you extract statements that impact investor sentiment. Respond in JSON format and for each statement: * Give a score 1 - 10 to suggest if the sentiment is negative or positive (1 is most negative 10 is most positive, 5 will be neutral). * Reiterate the statement. * Give a one sentence explanation. ``` **Prompt:** ``` Mobileye reported a build-up of excess inventory by top-tier customers following supply-chain constraints in recent years. Revenue for the first quarter is expected to be down about 50% from $458 million generated a year earlier, before normalizing over the remainder of 2024, Mobileye said. Mobileye forecast revenue for full-year 2024 at between $1.83 billion and $1.96 billion, down from the about $2.08 billion it now expects for 2023. ``` |

## 後續步驟

- 在[提示詞庫](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery.md.txt)中探索更多提示詞範例。