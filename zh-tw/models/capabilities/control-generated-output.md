---
title: "控制生成輸出"
original_title: "Control Generated Output"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output"
lastmod: "2026-12-04T15:36:27+00:00"
---

> [!NOTE]
> 如要查看結構化輸出的範例，
> 請在下列其中一個環境中執行「Intro to structured output」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/controlled-generation/intro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontrolled-generation%2Fintro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/controlled-generation/intro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/controlled-generation/intro_controlled_generation.ipynb)

您可以保證模型生成的輸出永遠遵循特定的結構定義，讓您收到格式一致的回應。例如，您可能有一套既定的資料結構定義，用於其他工作。如果讓模型遵循同一套結構定義，您就能直接從模型的輸出中擷取資料，無需任何後續處理。

如要指定模型輸出的結構，請定義*回應結構定義*，其作用如同模型回應的藍圖。當您提交提示詞並附上[回應結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema.md.txt)時，模型的回應永遠會遵循您定義的結構定義。

您可以在使用下列模型時控制生成輸出：

- Gemini 模型：

#### 按一下以展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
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
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

- 開放模型：

  - [DeepSeek-V4.1-Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash.md.txt)
  - [DeepSeek-V4.1-Flash-1017](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017.md.txt)
  - [Gemma 4 26B A4B IT](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/google/gemma-4-26b-a4b-it.md.txt)
  - [GLM 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg/glm-52.md.txt)
  - [Llama 4 Maverick](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick.md.txt)
  - [Llama 4 Scout](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout.md.txt)
  - [OpenAI gpt-oss 120B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai/gpt-oss-120b.md.txt)

對於開放模型，請遵循此[使用者指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output.md.txt)。

> [!NOTE]
> **注意：** 在[微調過的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt)上使用結構化輸出，可能導致[模型品質下降](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning.md.txt#known_issues)。

## 範例使用案例

套用回應結構定義的一個使用案例，是確保模型的回應產出有效的 JSON 並符合您的結構定義。生成模型的輸出可能有一定程度的變異，因此附上回應結構定義可確保您永遠收到有效的 JSON。因此，您的下游工作可以可靠地預期從生成的回應中收到有效的 JSON 輸入。

> [!CAUTION]
>
> **注意：** 將 `response_mime_type` 設為
> `application/json`（JSON 模式）而不指定
> `response_schema`，僅能作為對模型的強烈提示，
> 並不能確保 100% 有效的 JSON。由於 JSON 模式缺乏嚴格的結構定義
> 強制執行、類型檢查與關係限制，複雜的酬載
> 偶爾可能導致尾隨字元或格式錯誤的輸出。
>
>
> 如要確保 100% 有效的 JSON 物件，請求必須**同時**包含
> `response_schema` 與 `response_mime_type:
> "application/json"`。作為最佳做法，如果您的使用案例使您
> 無法預先定義結構定義，請實作用戶端 JSON 驗證器並搭配
> 重試機制。

另一個範例是限制模型的回應方式。例如，您可以讓模型以使用者定義的標籤標註文字，而不是以模型自行產生的標籤標註。當您預期一組特定的標籤（例如 `positive` 或 `negative`），且不希望收到模型可能生成的其他標籤混合（例如 `good`、`positive`、`negative` 或 `bad`）時，這項限制就很有用。

## 注意事項

以下注意事項討論了如果您打算使用回應結構定義，可能會遇到的限制：

- 您必須使用 API 來定義及使用回應結構定義。主控台不支援此功能。
- 回應結構定義的大小會計入輸入 token 上限。
- 僅支援特定輸出格式，例如 `application/json` 或
  `text/x.enum`。關於 JSON 輸出：

  - 將 `response_mime_type` 設為 `application/json` 而不指定 `response_schema`，僅能作為強烈的提示，仍有生成格式錯誤 JSON 的小風險。
  - 如要確保 100% 有效的 JSON 物件，請求必須同時包含 `response_schema`，以及設為 `application/json` 的 `response_mime_type`。
  - 作為最佳做法，如果您的使用案例使您無法預先定義結構定義，請實作用戶端 JSON 驗證器並搭配重試機制。
  - `max_output_tokens` 值過低時，即使您指定了 `response_mime_type` 與 `response_schema`，也可能產生遭到截斷或空白的輸出，並帶有 `MAX_TOKENS` 完成原因。在思考模型上，`max_output_tokens` 同時包含思考 token 與可見輸出。請將 `max_output_tokens` 設為足夠高的值、省略它，或降低思考層級或預算，以免思考在輸出開始前就耗盡上限。詳情請參閱 [Token 限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#token-limits)。
- 結構化輸出支援 [Gemini Enterprise Agent Platform
  結構定義參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema)的一部分。詳情請參閱[支援的結構定義欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output#fields)。

- 複雜的結構定義可能導致 `InvalidArgument: 400` 錯誤。複雜度可能來自過長的屬性名稱、過長的陣列長度限制、具有眾多值的列舉、具有大量選用屬性的物件，或這些因素的組合。

  如果您以有效的結構定義收到此錯誤，請進行下列一項或多項變更來解決錯誤：
  - 縮短屬性名稱或列舉名稱。
  - 攤平巢狀陣列。
  - 減少具有限制條件的屬性數量，例如具有最小值與最大值限制的數字。
  - 減少具有複雜限制條件的屬性數量，例如具有 `date-time` 等複雜格式的屬性。
  - 減少選用屬性的數量。
  - 減少列舉的有效值數量。

## 支援的結構定義欄位

您可以指定描述輸出格式的 `response_schema`。

模型會生成符合所提供結構定義的回應。使用結構化輸出時，模型產出輸出的順序與結構定義中鍵的順序相同。

系統支援 [Agent Platform 結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema.md.txt)中的下列欄位。如果您使用不受支援的欄位，Agent Platform 仍可處理您的請求，但會忽略該欄位：

- `anyOf`
- `enum`：僅支援非空白的 `string` 元素。包含空字串（`""`）會回傳 `400 INVALID_ARGUMENT` 錯誤（`cannot be empty`）。
- `format`
- `items`
- `maximum`
- `maxItems`
- `minimum`
- `minItems`
- `nullable`
- `properties`：屬性鍵必須為非空白字串。包含空字串鍵（`""`）會回傳 `400 INVALID_ARGUMENT` 錯誤（`key cannot be
  empty`）。
- `description`
- `propertyOrdering`[^\*^](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#note)
- `required`

^\*^ `propertyOrdering` 是專門用於結構化輸出的欄位，不屬於 Agent Platform 結構定義的一部分。此欄位定義屬性生成的順序。列出的屬性必須是唯一的，且必須是 `properties` 字典中的有效鍵。

當您定義結構定義時，模型不會嚴格遵循您在 `properties` 欄位中定義的屬性順序。如要強制指定屬性生成的特定順序，請使用 `propertyOrdering` 欄位。`propertyOrdering` 中列出的屬性會先依指定順序生成，其後接著其他任何屬性。
**重要事項：** 如果提示詞中有任何說明（例如在項目符號清單中）、結構定義或範例（例如用於少樣本學習或 RAG），它們**必須**呈現與 `responseSchema` 中指定的相同屬性順序。順序不一致可能導致輸出不正確或格式錯誤。


如果您使用 Python SDK，預設的屬性順序會遵循您在結構定義中定義的順序。在所有其他情況下，屬性會依字母順序生成，必要屬性先成組排列，其後接著選用屬性。

<br />

對於 `format` 欄位，Agent Platform 支援下列值：
`date`、`date-time`、`duration` 與 `time`。每個值的說明與格式記載於 [OpenAPI Initiative Registry](https://spec.openapis.org/registry/format/)。

## 事前準備

定義回應結構定義，以指定模型輸出的結構、欄位名稱，以及每個欄位的預期資料類型。僅使用[注意事項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#considerations)一節所列的支援欄位。所有其他欄位都會被忽略。

請僅將回應結構定義包含在 `responseSchema` 欄位中。不要在輸入提示詞中重複該結構定義。若這樣做，生成的輸出品質可能會降低。

如需結構定義範例，請參閱[結構定義範例與模型回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#examples)一節。

### 模型行為與回應結構定義

當模型生成回應時，它會使用所提供結構定義中的欄位名稱與說明。使用清晰的結構與明確的欄位名稱，讓您的意圖清楚明瞭。作為最佳做法，請使用結構定義屬性內的 `description` 欄位，定義每個欄位的用途。

根據預設，欄位是選用的，意即模型可以*填入*這些欄位，也可以*略過*它們。您可以將欄位設為必要，強制模型提供值。如果相關輸入提示詞中的脈絡不足，模型主要會根據其訓練資料生成回應。

如果您沒有看到預期的結果，請先從調整結構定義中的說明開始。如果僅靠結構定義說明無法捕捉結構定義的細微差異，您可以遵循下列準則，在提示詞中討論該結構定義：

1. 僅在結構定義物件中指定結構定義。不要同時在提示詞中指定結構定義。兩者都做可能降低效能。

2. 除非必要，否則避免在提示詞中討論結構定義（除了「遵循所提供的
   結構定義」或類似說法）。這樣可讓維護更容易；如果您的結構定義日後需要變更，您只需更新結構定義，而不必同時更新提示詞與結構定義。

3. 如果您必須在提示詞中討論結構定義（為了提供範例，或提供特別詳細的指示，否則會導致結構定義中的 `description` 值過長），請遵循與所提供結構定義*完全*相同的欄位順序。所提供結構定義與提示詞之間的欄位順序不一致，可能導致輸出錯誤。

## 傳送附帶回應結構定義的提示詞

> [!NOTE]
> 如要查看回應結構定義與結構化輸出的範例，
> 請在下列其中一個環境中執行「Introduction to structured output」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/controlled-generation/intro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcontrolled-generation%2Fintro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/controlled-generation/intro_controlled_generation.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/controlled-generation/intro_controlled_generation.ipynb)

根據預設，所有欄位都是選用的，意即模型可能為某個欄位生成回應。如要強制模型永遠為某個欄位生成回應，請將該欄位設為必要。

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
    from google.genai.types import HttpOptions

    response_schema = {
        "type": "ARRAY",
        "items": {
            "type": "OBJECT",
            "properties": {
                "recipe_name": {"type": "STRING"},
                "ingredients": {"type": "ARRAY", "items": {"type": "STRING"}},
            },
            "required": ["recipe_name", "ingredients"],
        },
    }

    prompt = """
        List a few popular cookie recipes.
    """

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": response_schema,
        },
    )

    print(response.text)
    # Example output:
    # [
    #     {
    #         "ingredients": [
    #             "2 1/4 cups all-purpose flour",
    #             "1 teaspoon baking soda",
    #             "1 teaspoon salt",
    #             "1 cup (2 sticks) unsalted butter, softened",
    #             "3/4 cup granulated sugar",
    #             "3/4 cup packed brown sugar",
    #             "1 teaspoon vanilla extract",
    #             "2 large eggs",
    #             "2 cups chocolate chips",
    #         ],
    #         "recipe_name": "Chocolate Chip Cookies",
    #     }
    # ]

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

    // generateWithRespSchema shows how to use a response schema to generate output in a specific format.
    func generateWithRespSchema(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	config := &genai.GenerateContentConfig{
    		ResponseMIMEType: "application/json",
    		// See the OpenAPI specification for more details and examples:
    		//   https://spec.openapis.org/oas/v3.0.3.html#schema-object
    		ResponseSchema: &genai.Schema{
    			Type: "array",
    			Items: &genai.Schema{
    				Type: "object",
    				Properties: map[string]*genai.Schema{
    					"recipe_name": {Type: "string"},
    					"ingredients": {
    						Type:  "array",
    						Items: &genai.Schema{Type: "string"},
    					},
    				},
    				Required: []string{"recipe_name", "ingredients"},
    			},
    		},
    	}
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "List a few popular cookie recipes."},
    		},
    			Role: genai.RoleUser},
    	}
    	modelName := "gemini-3.8-flash"

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// [
    	//   {
    	//     "ingredients": [
    	//       "2 1/4 cups all-purpose flour",
    	//       "1 teaspoon baking soda",
    	//       ...
    	//     ],
    	//     "recipe_name": "Chocolate Chip Cookies"
    	//   },
    	//   {
    	//     ...
    	//   },
    	//   ...
    	// ]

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

    async function generateResponseSchema(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const prompt = 'List a few popular cookie recipes.';

      const responseSchema = {
        type: 'ARRAY',
        items: {
          type: 'OBJECT',
          properties: {
            recipeName: {type: 'STRING'},
            ingredients: {
              type: 'ARRAY',
              items: {type: 'STRING'},
            },
          },
          required: ['recipeName', 'ingredients'],
        },
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: prompt,
        config: {
          responseMimeType: 'application/json',
          responseSchema: responseSchema,
        },
      });

      console.log(response.text);

      // Example output:
      // [
      //     {
      //         "ingredients": [
      //             "2 1/4 cups all-purpose flour",
      //             "1 teaspoon baking soda",
      //             "1 teaspoon salt",
      //             "1 cup (2 sticks) unsalted butter, softened",
      //             "3/4 cup granulated sugar",
      //             "3/4 cup packed brown sugar",
      //             "1 teaspoon vanilla extract",
      //             "2 large eggs",
      //             "2 cups chocolate chips",
      //         ],
      //         "recipe_name": "Chocolate Chip Cookies",
      //     }
      // ]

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
    import com.google.genai.types.Schema;
    import com.google.genai.types.Type;
    import java.util.List;
    import java.util.Map;

    public class ControlledGenerationWithResponseSchema {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";

        String contents = "List a few popular cookie recipes.";

        generateContent(modelId, contents);
      }

      // Generates content with a response schema
      public static String generateContent(String modelId, String contents) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Schema for each item in array
          Schema recipeSchema =
              Schema.builder()
                  .type(Type.Known.OBJECT)
                  .properties(
                      Map.of(
                          "recipe_name", Schema.builder().type(Type.Known.STRING).build(),
                          "ingredients",
                              Schema.builder()
                                  .type(Type.Known.ARRAY)
                                  .items(Schema.builder().type(Type.Known.STRING).build())
                                  .build()))
                  .required(List.of("recipe_name", "ingredients"))
                  .build();

          // Full root schema (array)
          Schema responseSchema = Schema.builder().type(Type.Known.ARRAY).items(recipeSchema).build();

          GenerateContentConfig config =
              GenerateContentConfig.builder()
                  .responseMimeType("application/json")
                  .responseSchema(responseSchema)
                  .build();

          GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

          System.out.println(response.text());
          // Example response:
          // [
          //    {
          //        "ingredients": [
          //            "2 1/4 cups all-purpose flour",
          //            "1 teaspoon baking soda",
          //            "1 teaspoon salt",
          //            "1 cup (2 sticks) unsalted butter, softened",
          //            "3/4 cup granulated sugar",
          //            "3/4 cup packed brown sugar",
          //            "1 teaspoon vanilla extract",
          //            "2 large eggs",
          //            "2 cups chocolate chips",
          //        ],
          //        "recipe_name": "Chocolate Chip Cookies",
          //    }
          // ]
          return response.text();
        }
      }
    }

### REST

#### GenerateContent API


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="GENERATE_RESPONSE_METHOD" translate="no">GENERATE_RESPONSE_METHOD</var>：您希望模型生成的回應類型。選擇一個方法，決定模型的回應如何回傳：
  - `streamGenerateContent`：回應在生成時即時串流，以降低真人受眾感知到的延遲。
  - `generateContent`：回應在完整生成後回傳。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：您要使用的多模態模型 ID。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：對話中與內容相關聯的角色。即使是單輪使用案例，也必須指定角色。可接受的值包括下列：
  - `USER`：指定由您傳送的內容。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：要包含在提示詞中的文字指令。
- <var class="edit" scope="RESPONSE_MIME_TYPE" translate="no">RESPONSE_MIME_TYPE</var>：生成候選文字的格式類型。支援值清單請參閱 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt) 中的 `responseMimeType` 參數。
- <var class="edit" scope="RESPONSE_SCHEMA" translate="no">RESPONSE_SCHEMA</var>：模型在生成回應時要遵循的結構定義。最佳做法是使用 `description` 欄位來說明結構定義的用途及其屬性。詳情請參閱 [Schema](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Schema.md.txt) 參考。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD
```


請求 JSON 主體：

```
{
  "contents": {
    "role": "user",
    "parts": {
      "text": "List a few popular cookie recipes."
    }
  },
  "generation_config": {
    "maxOutputTokens": 2048,
    "responseMimeType": "application/json",
    "responseSchema": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "recipe_name": {
            "type": "string",
            "description": "The name of the cookie recipe."
          }
        },
        "required": ["recipe_name"]
      }
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### Response

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "[{\"recipe_name\": \"Chocolate Chip Cookies\"}, {\"recipe_name\": \"Peanut Butter Cookies\"}, {\"recipe_name\": \"Oatmeal Raisin Cookies\"}, {\"recipe_name\": \"Sugar Cookies\"}, {\"recipe_name\": \"Snickerdoodles\"}]"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.08021325,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.0921962
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.14730969,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08866235
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.13432105,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.07172113
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.12787028,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.10017223
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 7,
    "candidatesTokenCount": 55,
    "totalTokenCount": 62
  }
}
```

#### Interactions API


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>：您要使用的多模態模型 ID。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "MODEL_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "List a few popular cookie recipes."
        }
      ]
    }
  ],
  "generation_config": {
    "max_output_tokens": 2048
  },
  "response_format": {
    "type": "text",
    "mime_type": "application/json",
    "schema": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "recipe_name": {
            "type": "string",
            "description": "The name of the cookie recipe."
          }
        },
        "required": ["recipe_name"]
      }
    }
  }
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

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
          "text": "[{\"recipe_name\": \"Chocolate Chip Cookies\"}, {\"recipe_name\": \"Peanut Butter Cookies\"}, {\"recipe_name\": \"Oatmeal Raisin Cookies\"}, {\"recipe_name\": \"Sugar Cookies\"}, {\"recipe_name\": \"Snickerdoodles\"}]"
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 62,
    "total_input_tokens": 7,
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 7
      }
    ],
    "total_output_tokens": 55,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 55
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```

<br />

### JSON 輸出的結構定義範例

下列各節示範各種範例提示詞與回應結構定義。每個程式碼範例之後也附上範例模型回應。

- [以陣列形式預測一週中每天的天氣](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#forecast)
- [以定義完善的列舉分類產品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt#classify)

<br />

#### 預測一週中每天的天氣

下列範例為一週中的每一天輸出一個 `forecast` 物件，其中包含一組屬性，例如當天的預期溫度與濕度。有些屬性被設為可為空值（nullable），讓模型在沒有足夠脈絡可生成有意義的回應時，可以回傳空值。這種策略有助於減少幻覺。

<br />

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

    response_schema = {
        "type": "OBJECT",
        "properties": {
            "forecast": {
                "type": "ARRAY",
                "items": {
                    "type": "OBJECT",
                    "properties": {
                        "Day": {"type": "STRING", "nullable": True},
                        "Forecast": {"type": "STRING", "nullable": True},
                        "Temperature": {"type": "INTEGER", "nullable": True},
                        "Humidity": {"type": "STRING", "nullable": True},
                        "Wind Speed": {"type": "INTEGER", "nullable": True},
                    },
                    "required": ["Day", "Temperature", "Forecast", "Wind Speed"],
                },
            }
        },
    }

    prompt = """
        The week ahead brings a mix of weather conditions.
        Sunday is expected to be sunny with a temperature of 77°F and a humidity level of 50%. Winds will be light at around 10 km/h.
        Monday will see partly cloudy skies with a slightly cooler temperature of 72°F and the winds will pick up slightly to around 15 km/h.
        Tuesday brings rain showers, with temperatures dropping to 64°F and humidity rising to 70%.
        Wednesday may see thunderstorms, with a temperature of 68°F.
        Thursday will be cloudy with a temperature of 66°F and moderate humidity at 60%.
        Friday returns to partly cloudy conditions, with a temperature of 73°F and the Winds will be light at 12 km/h.
        Finally, Saturday rounds off the week with sunny skies, a temperature of 80°F, and a humidity level of 40%. Winds will be gentle at 8 km/h.
    """

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt,
        config=GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=response_schema,
        ),
    )

    print(response.text)
    # Example output:
    # {"forecast": [{"Day": "Sunday", "Forecast": "sunny", "Temperature": 77, "Wind Speed": 10, "Humidity": "50%"},
    #   {"Day": "Monday", "Forecast": "partly cloudy", "Temperature": 72, "Wind Speed": 15},
    #   {"Day": "Tuesday", "Forecast": "rain showers", "Temperature": 64, "Wind Speed": null, "Humidity": "70%"},
    #   {"Day": "Wednesday", "Forecast": "thunderstorms", "Temperature": 68, "Wind Speed": null},
    #   {"Day": "Thursday", "Forecast": "cloudy", "Temperature": 66, "Wind Speed": null, "Humidity": "60%"},
    #   {"Day": "Friday", "Forecast": "partly cloudy", "Temperature": 73, "Wind Speed": 12},
    #   {"Day": "Saturday", "Forecast": "sunny", "Temperature": 80, "Wind Speed": 8, "Humidity": "40%"}]}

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

    // generateWithNullables shows how to use the response schema with nullable values.
    func generateWithNullables(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	prompt := `
    The week ahead brings a mix of weather conditions.
    Sunday is expected to be sunny with a temperature of 77°F and a humidity level of 50%. Winds will be light at around 10 km/h.
    Monday will see partly cloudy skies with a slightly cooler temperature of 72°F and the winds will pick up slightly to around 15 km/h.
    Tuesday brings rain showers, with temperatures dropping to 64°F and humidity rising to 70%.
    Wednesday may see thunderstorms, with a temperature of 68°F.
    Thursday will be cloudy with a temperature of 66°F and moderate humidity at 60%.
    Friday returns to partly cloudy conditions, with a temperature of 73°F and the Winds will be light at 12 km/h.
    Finally, Saturday rounds off the week with sunny skies, a temperature of 80°F, and a humidity level of 40%. Winds will be gentle at 8 km/h.
    `
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: prompt},
    		},
    			Role: genai.RoleUser},
    	}
    	config := &genai.GenerateContentConfig{
    		ResponseMIMEType: "application/json",
    		// See the OpenAPI specification for more details and examples:
    		//   https://spec.openapis.org/oas/v3.0.3.html#schema-object
    		ResponseSchema: &genai.Schema{
    			Type: "object",
    			Properties: map[string]*genai.Schema{
    				"forecast": {
    					Type: "array",
    					Items: &genai.Schema{
    						Type: "object",
    						Properties: map[string]*genai.Schema{
    							"Day":         {Type: "string", Nullable: genai.Ptr(true)},
    							"Forecast":    {Type: "string", Nullable: genai.Ptr(true)},
    							"Temperature": {Type: "integer", Nullable: genai.Ptr(true)},
    							"Humidity":    {Type: "string", Nullable: genai.Ptr(true)},
    							"Wind Speed":  {Type: "integer", Nullable: genai.Ptr(true)},
    						},
    						Required: []string{"Day", "Temperature", "Forecast", "Wind Speed"},
    					},
    				},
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
    	// {
    	// 	"forecast": [
    	// 		{"Day": "Sunday", "Forecast": "Sunny", "Temperature": 77, "Wind Speed": 10, "Humidity": "50%"},
    	// 		{"Day": "Monday", "Forecast": "Partly Cloudy", "Temperature": 72, "Wind Speed": 15},
    	// 		{"Day": "Tuesday", "Forecast": "Rain Showers", "Temperature": 64, "Wind Speed": null, "Humidity": "70%"},
    	// 		{"Day": "Wednesday", "Forecast": "Thunderstorms", "Temperature": 68, "Wind Speed": null},
    	// 		{"Day": "Thursday", "Forecast": "Cloudy", "Temperature": 66, "Wind Speed": null, "Humidity": "60%"},
    	// 		{"Day": "Friday", "Forecast": "Partly Cloudy", "Temperature": 73, "Wind Speed": 12},
    	// 		{"Day": "Saturday", "Forecast": "Sunny", "Temperature": 80, "Wind Speed": 8, "Humidity": "40%"}
    	// 	]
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

    async function generateNullableSchema(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const prompt = `
      The week ahead brings a mix of weather conditions.
      Sunday is expected to be sunny with a temperature of 77°F and a humidity level of 50%. Winds will be light at around 10 km/h.
      Monday will see partly cloudy skies with a slightly cooler temperature of 72°F and the winds will pick up slightly to around 15 km/h.
      Tuesday brings rain showers, with temperatures dropping to 64°F and humidity rising to 70%.
      Wednesday may see thunderstorms, with a temperature of 68°F.
      Thursday will be cloudy with a temperature of 66°F and moderate humidity at 60%.
      Friday returns to partly cloudy conditions, with a temperature of 73°F and the Winds will be light at 12 km/h.
      Finally, Saturday rounds off the week with sunny skies, a temperature of 80°F, and a humidity level of 40%. Winds will be gentle at 8 km/h.
    `;

      const responseSchema = {
        type: 'object',
        properties: {
          forecast: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                Day: {type: 'string', nullable: true},
                Forecast: {type: 'string', nullable: true},
                Temperature: {type: 'integer', nullable: true},
                Humidity: {type: 'string', nullable: true},
                WindSpeed: {type: 'integer', nullable: true},
              },
              required: ['Day', 'Temperature', 'Forecast', 'WindSpeed'],
            },
          },
        },
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: prompt,
        config: {
          responseMimeType: 'application/json',
          responseSchema: responseSchema,
        },
      });
      console.log(response.text);

      // Example output:
      //  {"forecast": [{"Day": "Sunday", "Forecast": "sunny", "Temperature": 77, "Wind Speed": 10, "Humidity": "50%"},
      //   {"Day": "Monday", "Forecast": "partly cloudy", "Temperature": 72, "Wind Speed": 15},
      //   {"Day": "Tuesday", "Forecast": "rain showers", "Temperature": 64, "Wind Speed": null, "Humidity": "70%"},
      //   {"Day": "Wednesday", "Forecast": "thunderstorms", "Temperature": 68, "Wind Speed": null},
      //   {"Day": "Thursday", "Forecast": "cloudy", "Temperature": 66, "Wind Speed": null, "Humidity": "60%"},
      //   {"Day": "Friday", "Forecast": "partly cloudy", "Temperature": 73, "Wind Speed": 12},
      //   {"Day": "Saturday", "Forecast": "sunny", "Temperature": 80, "Wind Speed": 8, "Humidity": "40%"}]}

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
    import com.google.genai.types.Schema;
    import com.google.genai.types.Type;
    import java.util.List;
    import java.util.Map;

    public class ControlledGenerationWithNullableSchema {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";

        String prompt =
            "The week ahead brings a mix of weather conditions.\n"
                + "Sunday is expected to be sunny with a temperature "
                + "of 77°F and a humidity level of 50%. "
                + "Winds will be light at around 10 km/h.\n"
                + "Monday will see partly cloudy skies with "
                + "a slightly cooler temperature of 72°F and the winds "
                + "will pick up slightly to around 15 km/h.\n"
                + "Tuesday brings rain showers, with temperatures dropping "
                + "to 64°F and humidity rising to 70%.\n"
                + "Wednesday may see thunderstorms, with a temperature of 68°F.\n"
                + "Thursday will be cloudy with a temperature of 66°F and moderate humidity at 60%.\n"
                + "Friday returns to partly cloudy conditions, with "
                + "a temperature of 73°F and the Winds will be "
                + "light at 12 km/h.\n"
                + "Finally, Saturday rounds off the week with sunny skies, a "
                + "temperature of 80°F, and a humidity "
                + "level of 40%. Winds will be gentle at 8 km/h.\n";

        generateContent(modelId, prompt);
      }

      // Generates content with a nullable response schema
      public static String generateContent(String modelId, String contents) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Define schema for array items (each weather entry object)
          Schema dayForecastSchema =
              Schema.builder()
                  .type(Type.Known.OBJECT)
                  .properties(
                      Map.of(
                          "Day", Schema.builder().type(Type.Known.STRING).nullable(true).build(),
                          "Forecast", Schema.builder().type(Type.Known.STRING).nullable(true).build(),
                          "Temperature",
                              Schema.builder().type(Type.Known.INTEGER).nullable(true).build(),
                          "Humidity", Schema.builder().type(Type.Known.STRING).nullable(true).build(),
                          "Wind Speed",
                              Schema.builder().type(Type.Known.INTEGER).nullable(true).build()))
                  .required(List.of("Day", "Temperature", "Forecast", "Wind Speed"))
                  .build();

          // Full response schema
          Schema responseSchema =
              Schema.builder()
                  .type(Type.Known.OBJECT)
                  .properties(
                      Map.of(
                          "forecast",
                          Schema.builder().type(Type.Known.ARRAY).items(dayForecastSchema).build()))
                  .build();

          GenerateContentConfig config =
              GenerateContentConfig.builder()
                  .responseMimeType("application/json")
                  .responseSchema(responseSchema)
                  .build();

          GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

          System.out.println(response.text());
          // Example response:
          // {"forecast": [{"Day": "Sunday", "Forecast": "sunny", "Temperature": 77, "Wind Speed": 10,
          // "Humidity": "50%"},
          //  {"Day": "Monday", "Forecast": "partly cloudy", "Temperature": 72, "Wind Speed": 15},
          //  {"Day": "Tuesday", "Forecast": "rain showers", "Temperature": 64, "Wind Speed": null,
          // "Humidity": "70%"},
          //  {"Day": "Wednesday", "Forecast": "thunderstorms", "Temperature": 68, "Wind Speed": null},
          //  {"Day": "Thursday", "Forecast": "cloudy", "Temperature": 66, "Wind Speed": null,
          // "Humidity": "60%"},
          //  {"Day": "Friday", "Forecast": "partly cloudy", "Temperature": 73, "Wind Speed": 12},
          //  {"Day": "Saturday", "Forecast": "sunny", "Temperature": 80, "Wind Speed": 8, "Humidity":
          // "40%"}]}
          return response.text();
        }
      }
    }

<br />

<br />

#### 分類產品

下列範例包含列舉，模型必須從一組給定值中，分類物件的類型與狀況。

<br />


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
        contents="What type of instrument is an oboe?",
        config=GenerateContentConfig(
            response_mime_type="text/x.enum",
            response_schema={
                "type": "STRING",
                "enum": ["Percussion", "String", "Woodwind", "Brass", "Keyboard"],
            },
        ),
    )

    print(response.text)
    # Example output:
    # Woodwind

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

    // generateWithEnumSchema shows how to use enum schema to generate output.
    func generateWithEnumSchema(w io.Writer) error {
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
    			{Text: "What type of instrument is an oboe?"},
    		}, Role: genai.RoleUser},
    	}
    	config := &genai.GenerateContentConfig{
    		ResponseMIMEType: "text/x.enum",
    		ResponseSchema: &genai.Schema{
    			Type: "STRING",
    			Enum: []string{"Percussion", "String", "Woodwind", "Brass", "Keyboard"},
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// Woodwind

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

    const {GoogleGenAI, Type} = require('@google/genai');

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

      const responseSchema = {
        type: Type.STRING,
        enum: ['Percussion', 'String', 'Woodwind', 'Brass', 'Keyboard'],
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: 'What type of instrument is an oboe?',
        config: {
          responseMimeType: 'text/x.enum',
          responseSchema: responseSchema,
        },
      });

      console.log(response.text);
      // Example output:
      //  Woodwind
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
    import com.google.genai.types.Schema;
    import com.google.genai.types.Type;
    import java.util.List;

    public class ControlledGenerationWithEnumSchema {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String contents = "What type of instrument is an oboe?";
        String modelId = "gemini-2.5-flash";
        generateContent(modelId, contents);
      }

      // Generates content with an enum response schema
      public static String generateContent(String modelId, String contents) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Define the response schema with an enum.
          Schema responseSchema =
              Schema.builder()
                  .type(Type.Known.STRING)
                  .enum_(List.of("Percussion", "String", "Woodwind", "Brass", "Keyboard"))
                  .build();

          GenerateContentConfig config =
              GenerateContentConfig.builder()
                  .responseMimeType("text/x.enum")
                  .responseSchema(responseSchema)
                  .build();

          GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

          System.out.print(response.text());
          // Example response:
          // Woodwind
          return response.text();
        }
      }
    }

<br />
