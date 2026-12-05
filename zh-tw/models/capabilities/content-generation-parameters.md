---
title: "內容生成參數"
original_title: "Content Generation Parameters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters"
lastmod: "2026-12-04T15:36:56+00:00"
---

本頁說明您可以對模型發出請求時設定的選用取樣參數。每個模型可用的參數可能不同。詳情請參閱[參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#generationconfig)。

## Token 取樣參數

本節的參數會影響模型如何從其詞彙表中選取下一個 token。調整這些參數，即可控制生成文字的隨機性與多樣性。

> [!WARNING]
> **警告：** 對於 Gemini 3.6 Flash 及後續模型，token 取樣參數（`temperature`、`topP` 與 `topK`）的自訂值不受支援，設定後會被忽略；懲罰參數（`frequencyPenalty` 與 `presencePenalty`）的自訂值則會回傳錯誤。請從您的請求中移除這些參數。

### Top-K


Top-K 會改變模型選取輸出 token 的方式。Top-K 為
`1` 表示下一個選取的 token 是模型詞彙表中機率最高的 token（也稱為貪婪解碼），而 Top-K 為
`3` 則表示下一個 token 會利用 temperature，從機率最高的三個 token 中選取。

在每個 token 選取步驟中，會先取樣機率最高的 Top-K 個 token，接著再依 Top-P 進一步篩選，最終 token 則以 temperature 取樣選出。

若要回應較不隨機，請指定較低的值；若要回應較隨機，請指定較高的值。

<br />

對於 Gemini 3.5 Flash，`topK` 固定為 64，無法修改。

詳情請參閱 [`topK`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#top-k)。

### Top-P


Top-P 會改變模型選取輸出 token 的方式。系統會從機率最高到最低依序選取 token，直到其機率總和等於 Top-P 值為止。例如，若 token A、B、C 的機率分別為
0.3、0.2、0.1，而 Top-P 值為 `0.5`，模型會利用 temperature 從 A 或 B 中選出下一個 token，並將 C 排除在候選之外。

若要回應較不隨機，請指定較低的值；若要回應較隨機，請指定較高的值。
詳情請參閱 [`topP`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#top-p)。

<br />

### Temperature


Temperature 用於回應生成期間的取樣，發生在套用 `topP`
與 `topK` 時。Temperature 控制 token 選取的隨機程度。
較低的 temperature 適合需要較不開放或較不具創意回應的提示詞，
較高的 temperature 則能帶來更多樣或更具創意的結果。Temperature 為 `0`
表示永遠選取機率最高的 token。在此情況下，給定提示詞的回應大多具有確定性，但仍可能有少量變化。

如果模型回傳的回應太過通用、太短，或模型給出備援回應，請嘗試提高 temperature。如果模型進入無限生成，提高
temperature 至至少 `0.1` 可能改善結果。
`1.0` 是 temperature 的建議起始值。

<br />

較低的 temperature 會產生可預測（但並非完全[確定性](https://medium.com/google-cloud/is-a-zero-temperature-deterministic-c4a7faef4d20)）的結果。詳情請參閱 [`temperature`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#temperature)。

## 停止參數

本節的參數可讓您透過定義生成程序應停止的條件，精確控制模型生成輸出的長度與內容。

### 輸出 token 上限

設定 [`maxOutputTokens`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#maxOutputTokens) 可限制回應中生成的 token 數量。一個 token 約為四個字元，因此 100
個 token 約相當於 60 到 80 個單字。對於非思考模型，設定較低的值可限制回應的長度。

對於思考模型，`maxOutputTokens` 同時涵蓋內部思考 token 與可見輸出 token。如果思考過程耗盡整個上限，模型會以 `MAX_TOKENS` 完成原因停止，並回傳截斷或空白的輸出。如要在不截斷回應的前提下降低延遲或 token 用量，請降低思考層級或預算，而非設定較低的 `maxOutputTokens` 值。詳情請參閱[Token 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#token-limits)。

### 停止序列

在 [`stopSequences`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#stopSequences) 中定義字串，可指示模型在回應中遇到其中任一字串時停止生成文字。如果某個字串在回應中出現多次，回應會在該字串首次出現的位置截斷。這些字串區分大小寫。

## Token 懲罰參數

本節的參數可讓您根據 token 在輸出中出現的頻率與存在與否，控制其被生成的可能性。

> [!WARNING]
> **警告：** `frequencyPenalty` 與 `presencePenalty` 的自訂值不支援 Gemini 3.6 Flash 及後續模型，設定後會回傳錯誤。請從您的請求中移除這些參數。

### 頻率懲罰


正值會懲罰在生成文字中重複出現的 token，降低內容重複的機率。最小值為 `-2.0`。最大值可達
`2.0`（不含）。
詳情請參閱 [`GenerationConfig` 文件中的 `frequencyPenalty`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig)。

### 存在懲罰


正值會懲罰已在生成文字中出現的 token，提高生成更多樣內容的機率。最小值為 `-2.0`。最大值可達
`2.0`（不含）。
詳情請參閱 [`GenerationConfig` 文件中的 `presencePenalty`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#GenerationConfig)。

## 回應格式參數

本節的參數可讓您設定模型生成輸出的格式。

### 回應 MIME 類型

設定 [`responseMimeType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#responseMimeType) 可指定生成候選文字的輸出回應 MIME
類型。支援的值包括：

- `text/plain`（預設）：純文字輸出。
- `application/json`：候選結果中的 JSON 回應。
- `text/x.enum`：適用於分類工作，輸出回應結構定義中所定義的列舉值。

請指定適當的回應類型，以避免非預期的行為。例如，如果您需要 JSON 格式的回應，請指定 `application/json`，
而不是 `text/plain`。

詳情請參閱 [`responseMimeType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#responseMimeType) 與
[結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)。

## 進階參數

使用這些參數可取得回應中 token 的更多資訊，或控制回應的變異程度。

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

### 候選數量


要回傳的回應變化數量。對於每個請求，系統會向您收取所有候選結果的輸出 token 費用，但輸入 token 只收取一次。


指定多個候選結果是 Preview 功能，可搭配 `generateContent` 使用
（不支援 `streamGenerateContent`）。
詳情請參閱 [`candidateCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#candidateCount)。

<br />

### Seed


當 seed 固定為特定值時，模型會盡力為重複的請求提供相同的回應。不保證輸出具有確定性。
此外，即使使用相同的 seed 值，變更模型或參數設定（例如 temperature）也可能導致回應有所差異。根據預設，系統會使用隨機的 seed 值。
詳情請參閱 [`seed`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#seed)。

### 範例

以下範例使用參數來調整模型的回應。

### Python

#### Install

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱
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
    from google.genai.types import GenerateContentConfig, HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="Why is the sky blue?",
        # See the SDK documentation at
        # https://googleapis.github.io/python-genai/genai.html#genai.types.GenerateContentConfig
        config=GenerateContentConfig(
            temperature=0,
            candidate_count=1,
            response_mime_type="application/json",
            top_p=0.95,
            top_k=20,
            seed=5,
            max_output_tokens=500,
            stop_sequences=["STOP!"],
            presence_penalty=0.0,
            frequency_penalty=0.0,
        ),
    )
    print(response.text)
    # Example response:
    # {
    #   "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering. When ...
    # }

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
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

    // generateWithConfig shows how to generate text using a text prompt and custom configuration.
    func generateWithConfig(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := genai.Text("Why is the sky blue?")
    	// See the documentation: https://pkg.go.dev/google.golang.org/genai#GenerateContentConfig
    	config := &genai.GenerateContentConfig{
    		Temperature:      genai.Ptr(float32(0.0)),
    		CandidateCount:   int32(1),
    		ResponseMIMEType: "application/json",
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)
    	// Example response:
    	// {
    	//   "explanation": "The sky is blue due to a phenomenon called Rayleigh scattering ...
    	// }

    	return nil
    }

### Node.js

#### Install

```
npm install @google/genai
```


如要進一步瞭解，請參閱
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

    async function generateContent(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const config = {
        temperature: 0,
        candidateCount: 1,
        responseMimeType: 'application/json',
        topP: 0.95,
        topK: 20,
        seed: 5,
        maxOutputTokens: 500,
        stopSequences: ['STOP!'],
        presencePenalty: 0.0,
        frequencyPenalty: 0.0,
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: 'Why is the sky blue?',
        config: config,
      });

      console.log(response.text);

      // Example response:
      // {
      //   "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering. When ...
      // }

      return response.text;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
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
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;

    public class TextGenerationConfigWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with text input and optional configurations
      public static String generateContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Set optional configuration parameters
          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder()
                  .temperature(0.0F)
                  .candidateCount(1)
                  .responseMimeType("application/json")
                  .topP(0.95F)
                  .topK(20F)
                  .seed(5)
                  .maxOutputTokens(500)
                  .stopSequences("STOP!")
                  .presencePenalty(0.0F)
                  .frequencyPenalty(0.0F)
                  .build();

          // Generate content using optional configuration
          GenerateContentResponse response =
              client.models.generateContent(modelId, "Why is the sky blue?", contentConfig);

          System.out.print(response.text());
          // Example response:
          // {
          //  "explanation": "The sky appears blue due to a phenomenon called Rayleigh scattering.
          // Sunlight, which appears white, is actually composed of all the colors of the rainbow...
          // }
          return response.text();
        }
      }
    }

<br />

## 後續步驟

- 瞭解[負責任 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
- 瞭解[安全專用的系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions.md.txt)。
- 瞭解[濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)。
- 瞭解[負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。
