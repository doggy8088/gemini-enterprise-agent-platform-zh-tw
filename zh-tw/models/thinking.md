---
title: "思考"
original_title: "Thinking"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking"
lastmod: "2026-12-04T22:41:38+00:00"
---

思考模型會在傳回回應之前，先在內部生成一段「思考」過程。這項能力有助於
模型進行複雜的多步驟規劃、解出數學問題，並生成準確的程式碼。

本頁說明如何：

- [設定思考層級與 token 預算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#configure-thinking)
- [查看思考摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#thought-summaries)
- [使用思考簽章在多輪對話中保留推理狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking#signatures)

## 支援的模型

下列模型支援思考功能：

#### 點擊展開支援的模型清單

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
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
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 控制模型思考

在支援的 Gemini 模型中，思考功能預設為開啟。在 Agent Studio 中，你可以
連同生成的回應一起檢視完整的思考過程。

由於模型行為並非確定性的，思考功能不保證每次請求都會執行。即使已啟用
思考，並設定了思考層級、思考預算或 `include_thoughts`，模型仍可能在未
思考的情況下回應某些請求，且不傳回任何思考部分。你的應用程式必須能處理
不含思考部分的回應。

思考的設定方式取決於模型版本：

- [Gemini 3 及後續模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#gemini-3-and-later-models)
- [Gemini 2.5 及更早模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#gemini-2-5-and-earlier-models)

### Gemini 3 及後續模型

Gemini 3 模型使用 `thinking_level` 參數。這個參數以離散的推理層級，
讓你在延遲與推理深度之間取得最佳平衡。

### 主控台

1. 前往 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal)，選取 **New \> Chat** 並展開模型面板。

   [開啟 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal)
2. 在 **Model settings** 面板中，從 **Model** 選單選取支援的模型。
3. 從 **Thinking level** 下拉式選單中選取一個值。

### Python

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="How does AI work?",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            # Options: MINIMAL, LOW, MEDIUM, HIGH, XHIGH
            thinking_level=types.ThinkingLevel.THINKING_LEVEL_VALUE
        )
    ),
)

print(response.text)
```

> [!WARNING]
>
> **警告：** `thinking_budget` 參數已在 Gemini 3 及後續模型中淘汰。
> 在 Gemini 4 模型上設定 `thinking_budget` 會傳回
> `400: INVALID_ARGUMENT` 錯誤；搭配 Gemini 3 模型使用時，則可能間歇性
> 發生 `400: INVALID_ARGUMENT` 錯誤。
>
>
> 在同一個請求中同時指定 `thinking_level` 和 `thinking_budget`
> 會傳回錯誤。使用 Gemini 3 及後續模型時，請從請求中移除
> `thinking_budget`，以避免這些錯誤。

#### 思考層級值

你可以將 `thinking_level` 設為下列其中一個值：

- **`MINIMAL`**：以最少的 token 進行思考。最適合不需要大量推理的簡單任務。在多輪對話中，`MINIMAL` 需要 [思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)；若省略，模型會傳回 `400:
  INVALID_ARGUMENT` 錯誤。Gemini 4 模型不支援。
- **`LOW`**：使用較少的思考 token，回應速度更快。最適合任務複雜度低的高輸送量應用程式。
- **`MEDIUM`**：在推理品質與延遲之間取得平衡。適合複雜度中等、可受益於中間推理步驟的任務。
- **`HIGH`**：使用較高的思考預算，適合需要深度推理、多步驟解題、形式化程式碼驗證或多輪工具執行的複雜提示詞。
- **`XHIGH`**：配置最大的思考容量，用於最困難的數學、科學、形式化驗證和長程軟體工程任務。[Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)、[Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) 與 [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) 支援此值。

#### 各模型支援的思考層級

下表依模型列出支援的 `thinking_level` 值與預設設定：

| 模型 | 支援的 `thinking_level` 值 | 預設值 |
|---|---|---|
| [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) | `MINIMAL`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) | `LOW`, `MEDIUM`, `HIGH`, `XHIGH` | `HIGH` |
| [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MINIMAL` |
| [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MEDIUM` |
| [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview | `LOW`, `MEDIUM`, `HIGH` | `HIGH` |
| [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) | `MINIMAL`, `HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `MINIMAL` |
| [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | `MINIMAL`, `HIGH` | `MINIMAL` |
| [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | `HIGH` | `HIGH` |
| [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview | `MINIMAL`, `LOW`, `MEDIUM`, `HIGH` | `HIGH` |

#### 圖片生成模型

以下說明圖片生成模型如何處理 `thinking_level`：

- **Gemini 3 Pro Image（Nano Banana Pro）**：一律以 `HIGH` 思考層級進行思考。您無法在此模型上關閉思考或降低 `thinking_level`。
- **Gemini 3.1 Flash Image、Gemini 3.1 Flash-Lite Image 與 Gemini Nano Banana 2.1**：支援如前表所列的可設定 `thinking_level` 值。

在思考過程中，這些圖片生成模型可能會產生中間文字與圖片思考內容。回應預設會以標示為 `thought: true` 的 `Part` 物件包含思考內容。對於 Gemini 3.1 Flash Image 與 Gemini 3.1 Flash-Lite Image，在 `MINIMAL` 層級（其預設值）的回應不包含中間圖片思考內容。如要在不關閉思考的情況下，從回應中省略中間思考部分，請在 `ThinkingConfig` 中將 `include_thoughts` 設為 `false`（REST 中為 `includeThoughts` 設為 `false`）。如要在多輪圖片編輯請求之間保留推理脈絡，請將先前回應中的 `thought_signature` 值傳回後續輪次。詳情請參閱[多輪圖片編輯的思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures#multi-turn-image-editing)。

### Gemini 2.5 及更早模型

> [!CAUTION]
> **注意：** 不要在 Gemini 2.5 及更早模型上使用 `thinking_level` 參數。只要請求中含有這個參數，就會傳回錯誤。

對於 Gemini 2.5 及更早模型，請使用 `thinking_budget` 參數設定思考。
這個參數為模型在內部推理期間可使用的 token 數量設定一個軟性上限。

### 主控台

1. 前往 [Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal)，選取 **New \> Chat**。

   [開啟 Agent Studio](https://console.cloud.google.com/agent-platform/studio/multimodal)
2. 在 **Model settings** 面板中，從 **Model** 選單選取支援的模型。
3. 在 **Thinking budget** 選取器中選取 **Manual**，並使用滑桿調整 token 上限。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import GenerateContentConfig, ThinkingConfig

    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="solve x^2 + 4x + 4 = 0",
        config=GenerateContentConfig(
            thinking_config=ThinkingConfig(
                thinking_budget=1024,  # Use `0` to turn off thinking
            )
        ),
    )

    print(response.text)
    # Example response:
    #     To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
    #     **Method 1: Factoring**
    #     1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
    #     2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
    #     ...
    #     ...
    #     All three methods yield the same solution. This quadratic equation has exactly one distinct solution (a repeated root).
    #     The solution is **x = -2**.

    # Token count for `Thinking`
    print(response.usage_metadata.thoughts_token_count)
    # Example response:
    #     886

    # Total token count
    print(response.usage_metadata.total_token_count)
    # Example response:
    #     1525

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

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

    async function generateWithThoughts(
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
        contents: 'solve x^2 + 4x + 4 = 0',
        config: {
          thinkingConfig: {
            thinkingBudget: 1024,
          },
        },
      });

      console.log(response.text);
      // Example response:
      //  To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
      //  **Method 1: Factoring**
      //  1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
      //  2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
      //  ...
      //  ...
      //  All three methods yield the same solution. This quadratic equation has exactly one distinct solution (a repeated root).
      //  The solution is **x = -2**.

      // Token count for `Thinking`
      console.log(response.usageMetadata.thoughtsTokenCount);
      // Example response:
      //  886

      // Total token count
      console.log(response.usageMetadata.totalTokenCount);
      // Example response:
      //  1525
      return response.text;
    }

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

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

    // generateThinkingBudgetContentWithText demonstrates how to generate text including the model's thought process.
    func generateThinkingBudgetContentWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	thinkingBudget := int32(1024) //Use `0` to turn off thinking
    	contents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{Text: "solve x^2 + 4x + 4 = 0"},
    			},
    			Role: "user",
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		modelName,
    		contents,
    		&genai.GenerateContentConfig{
    			ThinkingConfig: &genai.ThinkingConfig{
    				ThinkingBudget: &thinkingBudget,
    			},
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("generate content failed: %w", err)
    	}

    	if resp.UsageMetadata != nil {
    		fmt.Fprintf(w, "Thoughts token count: %d\n", resp.UsageMetadata.ThoughtsTokenCount)
    		//Example response:
    		//  908
    		fmt.Fprintf(w, "Total token count: %d\n", resp.UsageMetadata.TotalTokenCount)
    		//Example response:
    		//  1364
    	}

    	fmt.Fprintln(w, resp.Text())

    	// Example response:
    	//    To solve the equation $x^2 + 4x + 4 = 0$, you can use several methods:
    	//    **Method 1: Factoring**
    	//    1.  Look for two numbers that multiply to the constant term (4) and add up to the coefficient of the $x$ term (4).
    	//    2.  The numbers are 2 and 2 ($2 \times 2 = 4$ and $2 + 2 = 4$).
    	//    ...
    	//    ...
    	//    Both methods yield the same result.
    	//    The solution to the equation $x^2 + 4x + 4 = 0$ is **$x = -2$**.

    	return nil
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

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
    import com.google.genai.types.ThinkingConfig;

    public class ThinkingBudgetWithTxt {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text controlling the thinking budget
      public static String generateContent(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder()
                  .thinkingConfig(ThinkingConfig.builder().thinkingBudget(1024).build())
                  .build();

          GenerateContentResponse response =
              client.models.generateContent(modelId, "solve x^2 + 4x + 4 = 0", contentConfig);

          System.out.println(response.text());
          // Example response:
          // To solve the equation $x^2 + 4x + 4 = 0$, we can use several methods:
          //
          // **Method 1: Factoring (Recognizing a Perfect Square Trinomial)**
          //
          // Notice that the left side of the equation is a perfect square trinomial. It fits the form
          // $a^2 + 2ab + b^2 = (a+b)^2$...
          // ...
          // The solution is $x = -2$.

          response
              .usageMetadata()
              .ifPresent(
                  metadata -> {
                    System.out.println("Token count for thinking: " + metadata.thoughtsTokenCount());
                    System.out.println("Total token count: " + metadata.totalTokenCount());
                  });
          // Example response:
          // Token count for thinking: Optional[885]
          // Total token count: Optional[1468]
          return response.text();
        }
      }
    }

<br />

如果你未指定預算，模型會動態設定 token 預算，上限為 8,192 個 token。
如要在 API 中明確啟用動態預算，請將 `thinking_budget` 設為 `-1`。

> [!NOTE]
> **注意：** 思考預算是一個*軟性上限*。實際生成的思考 token 數量可能略有差異。如果你的應用程式需要較低的延遲，請設定較低的預算，或將預算設為 `0`。

#### 各模型支援的思考預算

下表列出各模型的 token 上限下限與預設值：

| 模型 | 最少 token 數 | 最多 token 數 | 預設值 |
|---|---|---|---|
| Gemini 2.5 Flash | 1 | 24,576 | 自動（最多 8,192 個 token） |
| Gemini 2.5 Pro | 128 | 32,768 | 自動（最多 8,192 個 token） |
| Gemini 2.5 Flash-Lite | 512 | 24,576 | 自動（最多 8,192 個 token） |

#### 關閉思考

將 `thinking_budget` 設為 `0`，即可關閉 Gemini 2.5 Flash 和
Gemini 2.5 Flash-Lite 的思考功能。雖然回應中不會傳回思考內容，生成的
文字仍可能呈現推理風格的輸出。

Gemini 2.5 Pro 無法關閉思考功能。

### token 上限

`max_output_tokens` 參數會限制模型在回應中可生成的 token 總數，包括思考 token 與最終輸出 token。設定 `max_output_tokens` 會強制執行硬性截斷，但不會改變模型分配推理工作量（`thinking_level`）或預算（`thinking_budget`）的方式。

如果模型在思考期間達到 `max_output_tokens`，生成會以 `finish_reason: MAX_TOKENS` 停止，並傳回截斷或空白的輸出。截斷前生成的思考 token 仍會計費。如要降低延遲或 token 用量而不截斷回應，請降低 `thinking_level`（Gemini 2.5 則為 `thinking_budget`），而不是降低 `max_output_tokens`。詳情請參閱[輸出 token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#max-output-tokens)。

## 查看思考摘要

*思考摘要*會在模型的最終回應旁，顯示中間的推理步驟。Gemini 2.5 及後續
模型支援思考摘要。圖片生成模型（例如 Gemini 3 Pro Image）預設會傳回中間文字與圖片思考內容（每個 `Part` 上的 `thought: true`）。將 `include_thoughts` 設為 `false` 即可省略這些內容。詳情請參閱[圖片生成模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#image-generation-models)。

### 主控台


Agent Studio 預設啟用思考摘要。如要查看摘要後的推理步驟，請展開
**Thoughts** 面板。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import GenerateContentConfig, ThinkingConfig

    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-3.1-pro-preview",
        contents="solve x^2 + 4x + 4 = 0",
        config=GenerateContentConfig(
            thinking_config=ThinkingConfig(include_thoughts=True)
        ),
    )

    print(response.text)
    # Example Response:
    #     Okay, let's solve the quadratic equation x² + 4x + 4 = 0.
    #     ...
    #     **Answer:**
    #     The solution to the equation x² + 4x + 4 = 0 is x = -2. This is a repeated root (or a root with multiplicity 2).

    for part in response.candidates[0].content.parts:
        if part and part.thought:  # show thoughts
            print(part.text)
    # Example Response:
    #     **My Thought Process for Solving the Quadratic Equation**
    #
    #     Alright, let's break down this quadratic, x² + 4x + 4 = 0. First things first:
    #     it's a quadratic; the x² term gives it away, and we know the general form is
    #     ax² + bx + c = 0.
    #
    #     So, let's identify the coefficients: a = 1, b = 4, and c = 4. Now, what's the
    #     most efficient path to the solution? My gut tells me to try factoring; it's
    #     often the fastest route if it works. If that fails, I'll default to the quadratic
    #     formula, which is foolproof. Completing the square? It's good for deriving the
    #     formula or when factoring is difficult, but not usually my first choice for
    #     direct solving, but it can't hurt to keep it as an option.
    #
    #     Factoring, then. I need to find two numbers that multiply to 'c' (4) and add
    #     up to 'b' (4). Let's see... 1 and 4 don't work (add up to 5). 2 and 2? Bingo!
    #     They multiply to 4 and add up to 4. This means I can rewrite the equation as
    #     (x + 2)(x + 2) = 0, or more concisely, (x + 2)² = 0. Solving for x is now
    #     trivial: x + 2 = 0, thus x = -2.
    #
    #     Okay, just to be absolutely certain, I'll run the quadratic formula just to
    #     double-check. x = [-b ± √(b² - 4ac)] / 2a. Plugging in the values, x = [-4 ±
    #     √(4² - 4 * 1 * 4)] / (2 * 1). That simplifies to x = [-4 ± √0] / 2. So, x =
    #     -2 again -- a repeated root. Nice.
    #
    #     Now, let's check via completing the square. Starting from the same equation,
    #     (x² + 4x) = -4. Take half of the b-value (4/2 = 2), square it (2² = 4), and
    #     add it to both sides, so x² + 4x + 4 = -4 + 4. Which simplifies into (x + 2)²
    #     = 0. The square root on both sides gives us x + 2 = 0, therefore x = -2, as
    #      expected.
    #
    #     Always, *always* confirm! Let's substitute x = -2 back into the original
    #     equation: (-2)² + 4(-2) + 4 = 0. That's 4 - 8 + 4 = 0. It checks out.
    #
    #     Conclusion: the solution is x = -2. Confirmed.

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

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

    async function generateWithThoughts(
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
        contents: 'solve x^2 + 4x + 4 = 0',
        config: {
          thinkingConfig: {
            includeThoughts: true,
          },
        },
      });

      console.log(response.text);
      // Example Response:
      //  Okay, let's solve the quadratic equation x² + 4x + 4 = 0.
      //  ...
      //  **Answer:**
      //  The solution to the equation x² + 4x + 4 = 0 is x = -2. This is a repeated root (or a root with multiplicity 2).

      for (const part of response.candidates[0].content.parts) {
        if (part && part.thought) {
          console.log(part.text);
        }
      }

      // Example Response:
      // **My Thought Process for Solving the Quadratic Equation**
      //
      // Alright, let's break down this quadratic, x² + 4x + 4 = 0. First things first:
      // it's a quadratic; the x² term gives it away, and we know the general form is
      // ax² + bx + c = 0.
      //
      // So, let's identify the coefficients: a = 1, b = 4, and c = 4. Now, what's the
      // most efficient path to the solution? My gut tells me to try factoring; it's
      // often the fastest route if it works. If that fails, I'll default to the quadratic
      // formula, which is foolproof. Completing the square? It's good for deriving the
      // formula or when factoring is difficult, but not usually my first choice for
      // direct solving, but it can't hurt to keep it as an option.
      //
      // Factoring, then. I need to find two numbers that multiply to 'c' (4) and add
      // up to 'b' (4). Let's see... 1 and 4 don't work (add up to 5). 2 and 2? Bingo!
      // They multiply to 4 and add up to 4. This means I can rewrite the equation as
      // (x + 2)(x + 2) = 0, or more concisely, (x + 2)² = 0. Solving for x is now
      // trivial: x + 2 = 0, thus x = -2.
      //
      // Okay, just to be absolutely certain, I'll run the quadratic formula just to
      // double-check. x = [-b ± √(b² - 4ac)] / 2a. Plugging in the values, x = [-4 ±
      // √(4² - 4 * 1 * 4)] / (2 * 1). That simplifies to x = [-4 ± √0] / 2. So, x =
      // -2 again -- a repeated root. Nice.
      //
      // Now, let's check via completing the square. Starting from the same equation,
      // (x² + 4x) = -4. Take half of the b-value (4/2 = 2), square it (2² = 4), and
      // add it to both sides, so x² + 4x + 4 = -4 + 4. Which simplifies into (x + 2)²
      // = 0. The square root on both sides gives us x + 2 = 0, therefore x = -2, as
      //  expected.
      //
      // Always, *always* confirm! Let's substitute x = -2 back into the original
      // equation: (-2)² + 4(-2) + 4 = 0. That's 4 - 8 + 4 = 0. It checks out.
      //
      // Conclusion: the solution is x = -2. Confirmed.

      return response.text;
    }

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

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

    // generateContentWithThoughts demonstrates how to generate text including the model's thought process.
    func generateContentWithThoughts(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{Text: "solve x^2 + 4x + 4 = 0"},
    			},
    			Role: "user",
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		modelName,
    		contents,
    		&genai.GenerateContentConfig{
    			ThinkingConfig: &genai.ThinkingConfig{
    				IncludeThoughts: true,
    			},
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
    		return fmt.Errorf("no content was generated")
    	}

    	// The response may contain both the final answer and the model's thoughts.
    	// Iterate through the parts to print them separately.
    	fmt.Fprintln(w, "Answer:")
    	for _, part := range resp.Candidates[0].Content.Parts {
    		if part.Text != "" && !part.Thought {
    			fmt.Fprintln(w, part.Text)
    		}
    	}
    	fmt.Fprintln(w, "\nThoughts:")
    	for _, part := range resp.Candidates[0].Content.Parts {
    		if part.Thought {
    			fmt.Fprintln(w, part.Text)
    		}
    	}

    	// Example response:
    	//  Answer:
    	//	Of course! We can solve this quadratic equation in a couple of ways.
    	//
    	//### Method 1: Factoring (the easiest method for this problem)
    	//
    	//1.  **Recognize the pattern.** The expression `x² + 4x + 4` is a perfect square trinomial. It fits the pattern `a² + 2ab + b² = (a + b)²`. In this case, `a = x` and `b = 2`.
    	//
    	//2.  **Factor the equation.**
    	//    `x² + 4x + 4 = (x + 2)(x + 2) = (x + 2)²`
    	//
    	//3.  **Solve for x.** Now set the factored expression to zero:
    	//    `(x + 2)² = 0`
    	//
    	//    Take the square root of both sides:
    	//    `x + 2 = 0`
    	//
    	//    Subtract 2 from both sides:
    	//    `x = -2`
    	//
    	//This type of solution is called a "repeated root" or a "double root" because the factor `(x+2)` appears twice.
    	//
    	//---
    	//
    	//### Method 2: Using the Quadratic Formula
    	//
    	//You can use the quadratic formula for any equation in the form `ax² + bx + c = 0`.
    	//
    	//The formula is: `x = [-b ± sqrt(b² - 4ac)] / 2a`
    	//
    	//1.  **Identify a, b, and c.**
    	//    *   a = 1
    	//    *   b = 4
    	//    *   c = 4
    	//
    	//2.  **Plug the values into the formula.**
    	//    `x = [-4 ± sqrt(4² - 4 * 1 * 4)] / (2 * 1)`
    	//
    	//3.  **Simplify.**
    	//    `x = [-4 ± sqrt(16 - 16)] / 2`
    	//    `x = [-4 ± sqrt(0)] / 2`
    	//    `x = -4 / 2`
    	//
    	//4.  **Solve for x.**
    	//    `x = -2`
    	//Alright, the user wants to solve the quadratic equation `x² + 4x + 4 = 0`. My first instinct is to see if I can factor it; that's often the fastest approach if it works.  Looking at the coefficients, I see `a = 1`, `b = 4`, and `c = 4`.  Factoring is clearly the most direct path here. I need to find two numbers that multiply to 4 (c) and add up to 4 (b). Hmm, let's see... 1 and 4? Nope, that adds to 5.  2 and 2? Perfect!  2 times 2 is 4, and 2 plus 2 is also 4.
    	//
    	//So, `x² + 4x + 4` factors nicely into `(x + 2)(x + 2)`.  Ah, a perfect square trinomial! That's useful to note. Now, I can write the equation as `(x + 2)² = 0`.  Taking the square root of both sides gives me `x + 2 = 0`.  And finally, subtracting 2 from both sides, I get `x = -2`.  That's the solution.
    	//
    	//Just to be thorough, and maybe to offer an alternative explanation, let's verify this using the quadratic formula. It's `x = [-b ± √(b² - 4ac)] / 2a`. Plugging in my values:  `x = [-4 ± √(4² - 4 * 1 * 4)] / (2 * 1)`.  That simplifies to `x = [-4 ± √(16 - 16)] / 2`, or `x = [-4 ± 0] / 2`.  Therefore, `x = -2`. The discriminant being zero tells me I have exactly one real, repeated root.  Great. So, whether I factor or use the quadratic formula, the answer is the same.
    	return nil
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便將 Google Gen AI SDK 搭配 Vertex AI 使用：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.Candidate;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.ThinkingConfig;

    public class ThinkingIncludeThoughtsWithTxt {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-pro";
        generateContent(modelId);
      }

      // Generates text including thoughts in the response
      public static String generateContent(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder()
                  .thinkingConfig(ThinkingConfig.builder().includeThoughts(true).build())
                  .build();

          GenerateContentResponse response =
              client.models.generateContent(modelId, "solve x^2 + 4x + 4 = 0", contentConfig);

          System.out.println(response.text());
          // Example response:
          // We can solve the equation x² + 4x + 4 = 0 using a couple of common methods.
          //
          // ### Method 1: Factoring (The Easiest Method for this Problem)
          // **Recognize the pattern:** The pattern for a perfect square trinomial
          // is a² + 2ab + b² = (a + b)².
          // ...
          // ### Final Answer:
          // The solution is **x = -2**.

          // Get parts of the response and print thoughts
          response
              .candidates()
              .flatMap(candidates -> candidates.stream().findFirst())
              .flatMap(Candidate::content)
              .flatMap(Content::parts)
              .ifPresent(
                  parts -> {
                    parts.forEach(
                        part -> {
                          if (part.thought().orElse(false)) {
                            part.text().ifPresent(System.out::println);
                          }
                        });
                  });
          // Example response:
          // Alright, let's break down this quadratic equation, x² + 4x + 4 = 0. My initial thought is,
          // "classic quadratic."  I'll need to find the values of 'x' that make this equation true. The
          // equation is in standard form, and since the coefficients are relatively small, I
          // immediately suspect that factoring might be the easiest route.  It's worth checking.
          //
          // First, I assessed what I had. *a* is 1, *b* is 4, and *c* is 4. I consider my toolkit.
          // Factoring is the likely first choice, then I can use the quadratic formula as a backup,
          // because that ALWAYS works, and I could use graphing. However, for this, factoring seems the
          // cleanest approach.
          //
          // Okay, factoring. I need two numbers that multiply to *c* (which is 4) and add up to *b*
          // (also 4).  I quickly run through the factor pairs of 4: (1, 4), (-1, -4), (2, 2), (-2, -2).
          //  Aha! 2 and 2 fit the bill. They multiply to 4 *and* add up to 4.  Therefore, I can rewrite
          // the equation as (x + 2)(x + 2) = 0.  That simplifies to (x + 2)² = 0. Perfect square
          // trinomial -- nice and tidy. Seeing that pattern from the outset can save a step or two. Now,
          // to solve for *x*:  if (x + 2)² = 0, then x + 2 must equal 0.  Therefore, x = -2. Done.
          //
          // But, for the sake of a full explanation, let's use the quadratic formula as a second
          // method. It's a reliable way to double-check the answer, plus it's good practice.  I plug my
          // *a*, *b*, and *c* values into the formula: x = [-b ± √(b² - 4ac)] / (2a). That gives me  x
          // = [-4 ± √(4² - 4 * 1 * 4)] / (2 * 1). Simplifying under the radical, I get x = [-4 ± √(16 -
          // 16)] / 2. So, x = [-4 ± √0] / 2. The square root of 0 is zero, which is very telling!  When
          // the discriminant (b² - 4ac) is zero, you get one real solution, a repeated root. This means
          // x = -4 / 2, which simplifies to x = -2.  Exactly the same as before.
          //
          // Therefore, the answer is x = -2.  Factoring was the most straightforward route.  For
          // completeness, I showed the solution via the quadratic formula, too. Both approaches lead to
          // the same single solution.  This is a repeated root -- a double root, if you will.
          //
          // And to be absolutely sure...let's check our answer! Substitute -2 back into the original
          // equation. (-2)² + 4(-2) + 4 = 4 - 8 + 4 = 0.  Yep, 0 = 0. The solution is correct.
          return response.text();
        }
      }
    }

<br />

在下列情況下，回應可能只傳回思考簽章，而沒有思考摘要文字：

- **低複雜度請求**：該請求所需的推理步驟很少。
- **摘要已停用**：未要求提供思考摘要，或思考摘要已關閉。
- **非文字模態**：對某些模態（例如圖片分析）的推理可能不會產生文字摘要。

你的應用程式必須能妥善處理空白或缺失的思考摘要欄位，同時保留隨附的
任何思考簽章。

## 思考簽章

*思考簽章*是模型內部推理狀態的加密表示。它們能在多輪對話中維持上下文，
在使用 [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) 時尤其重要。

如要在多輪互動中保留推理上下文，請將先前回應傳回的思考簽章傳回後續
請求，無論所設定的思考層級為何。

如果你使用官方 Google Gen AI SDK（Python、Node.js、Go 或 Java），
在使用標準聊天工作階段，或將完整的回應物件附加到訊息記錄時，思考簽章
會自動受到管理。

實作模式、要求與範例請參閱 [思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures)。

## 定價

思考過程中生成的 token 會向你收費。對於預設啟用思考功能的模型（例如
Gemini 3 Pro 和 Gemini 2.5 Pro），這些思考 token 會包含在你的計費用量中。

完整的費率詳情請參閱
[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 後續步驟

Guide

### [Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)


瞭解如何使用思考簽章，在多輪與多步驟對話中保留 Gemini 的推理狀態。

Guide

### [Thinking prompting guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/prompting-guide.md.txt)


探索專為 Gemini 思考模型設計的提示詞工程技巧與最佳做法。

Console

### [Google Cloud console](https://console.cloud.google.com/agent-platform/studio/multimodal)


在 Google Cloud 主控台中親自試著向 Gemini 下提示詞。

<br />