---
title: "函式呼叫"
original_title: "Function calling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling"
lastmod: "2026-12-04T06:09:51+00:00"
---

函式呼叫可提升 LLM 提供相關且具上下文的答案的能力。

您可以透過 Function Calling API 為生成式 AI 模型提供自訂函式。模型不會直接叫用這些函式，而是產生結構化資料輸出，指定函式名稱與建議的引數。

此輸出可叫用外部 API 或資訊系統，例如資料庫、客戶關係管理系統和文件存放庫。LLM 可以使用產生的 API 輸出改善回應品質。

如需函式呼叫的概念性文件，請參閱[函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。

## 支援的模型

#### 點按展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt)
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
- [Gemini 2.5 Flash with Gemini Live API native audio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-live-api.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

**限制**：

- 請求可提供的函式宣告數量上限為 128。

## 範例語法

傳送函式呼叫 API 請求的語法。

### curl

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \

https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent \
-d '{
  "contents": [{
    ...
  }],
  "tools": [{
    "function_declarations": [
      {
        ...
      }
    ]
  }]
}'
```

## 參數清單

實作詳情請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt#examples)。

#### `FunctionDeclaration`

定義模型可根據 [OpenAPI 3.0](https://spec.openapis.org/oas/v3.0.3) 規格產生 JSON 輸入的函式。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。必須以字母或底線開頭。必須為 a-z、A-Z、0-9，或包含底線、點或破折號，長度上限為 64。 |
| `description` | Optional: `string` 函式的說明與用途。模型會據此決定如何呼叫函式以及是否呼叫函式。為獲得最佳結果，建議您提供說明。 |
| `parameters` | Optional: `Schema` 以 OpenAPI JSON Schema Object 格式說明函式的參數：[OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)。 |
| `response` | Optional: `Schema` 以 OpenAPI JSON Schema Object 格式說明函式的輸出：[OpenAPI 3.0 規格](https://spec.openapis.org/oas/v3.0.3)。 |

詳情請參閱[函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。

#### `Schema`

依據 [OpenAPI 3.0 Schema](https://spec.openapis.org/oas/v3.0.3#schema) 規格，定義函式呼叫中輸入與輸出資料的格式。

| 參數 ||
|---|---|
| type | `string` 列舉。資料的類型。必須為下列其中之一：- `STRING` - `INTEGER` - `BOOLEAN` - `NUMBER` - `ARRAY` - `OBJECT` |
| `description` | Optional: `string` 資料的說明。 |
| `enum` | Optional: `string[]` 具有列舉格式的原始類型元素的可能值。 |
| `items` | Optional: `Schema[]` `Type.ARRAY` 元素的結構定義。 |
| `properties` | Optional: `Schema` `Type.OBJECT` 屬性的結構定義。 |
| `required` | Optional: `string[]` `Type.OBJECT` 的必要屬性。 |
| `nullable` | Optional: `bool` 表示值是否可為 `null`。 |

#### `FunctionCallingConfig`

`FunctionCallingConfig` 會控制模型的行為，並決定要呼叫哪種類型的函式。

| 參數 ||
|---|---|
| `mode` | Optional: `enum/string[]` - `AUTO`：預設模型行為。模型可以函式呼叫形式或自然語言回應形式進行預測。模型會根據上下文決定使用哪種形式。- `NONE`：模型不會以函式呼叫形式進行任何預測。- `ANY`：模型一律只能預測函式呼叫。如果未提供 `allowed_function_names`，模型會從所有可用的函式宣告中挑選。如果提供了 `allowed_function_names`，模型會從允許的函式集合中挑選。 |
| `allowed_function_names` | Optional: `string[]` 要呼叫的函式名稱。僅在 `mode` 為 `ANY` 時設定。函式名稱應與 `[FunctionDeclaration.name]` 相符。當模式設為 `ANY` 時，模型會從提供的函式名稱集合中預測函式呼叫。 |
| `stream_function_call_arguments` | Optional: `boolean` 如果為 `true`，函式呼叫引數會以區塊為單位逐步串流回傳。預設值為 `false`。 |

#### `functionCall`

模型傳回的預測 `functionCall`，其中包含代表 `functionDeclaration.name` 的字串，以及包含參數及其值的結構化 JSON 物件。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。 |
| `args` | `Struct` JSON 物件格式的函式參數與值。 |
| `id` | Optional: `string` 函式呼叫的專屬 ID。Gemini 3 以上模型支援於 `v1beta1` API 中。如果已填入，請執行 `functionCall` 並傳回具有相符 `id` 的回應。 |
| `thought_signature` | Optional: `string` 封裝模型內部推理狀態的不透明 token。如果存在，必須將其包含在對話的下一輪中，以維持多步驟工具使用的上下文。 |

#### `functionResponse`

由 `FunctionCall` 產生的輸出，其中包含代表 `FunctionDeclaration.name` 的字串。此外還包含結構化 JSON 物件，其中有函式的輸出（並將其用作模型的上下文）。其中應包含根據模型預測進行的 `FunctionCall` 的結果。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。 |
| `response` | `Struct` JSON 物件格式的函式回應。 |
| `id` | Optional: `string` 此回應所對應的函式呼叫 ID。Gemini 3 以上模型支援於 `v1beta1` API 中。請填入此欄位以對應相關的 `functionCall.id`。 |
| `parts` | Optional: `FunctionResponsePart[]` 函式回應的選用多模態部分。可用於隨結構化 JSON 回應一併傳回圖片、音訊或影片。 |

#### `FunctionResponsePart`

`FunctionResponsePart` 包含函式呼叫的多模態資料。

| 參數 ||
|---|---|
| `inline_data` | Optional: `FunctionResponseBlob` 函式回應部分的內嵌資料。 |
| `file_data` | Optional: `FunctionResponseFileData` 函式回應部分以 URI 為基礎的資料。 |

#### `FunctionResponseBlob`

`FunctionResponseBlob` 包含 `FunctionResponsePart` 的內嵌資料。

| 參數 ||
|---|---|
| `mime_type` | `string` 內嵌資料的 IANA MIME 類型。 |
| `data` | `bytes` 原始二進位資料。 |
| `display_name` | Optional: `string` 內嵌資料的顯示名稱。 |

#### `FunctionResponseFileData`

`FunctionResponseFileData` 包含 `FunctionResponsePart` 以 URI 為基礎的資料。

| 參數 ||
|---|---|
| `mime_type` | `string` 檔案資料的 IANA MIME 類型。 |
| `file_uri` | `string` 檔案資料的 URI。 |
| `display_name` | Optional: `string` 檔案資料的顯示名稱。 |

## 範例

### 傳送函式宣告

下列範例是向模型傳送查詢與函式宣告的基本範例：

### REST


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 正在處理的模型的 ID。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>: 建立訊息的[實體身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent)。
- <var class="edit" scope="TEXT" translate="no">TEXT</var>: 要傳送給模型的提示詞。
- <var class="edit" scope="NAME" translate="no">NAME</var>: 要呼叫的函式名稱。
- <var class="edit" scope="DESCRIPTION" translate="no">DESCRIPTION</var>: 函式的說明與用途。
- 其他欄位請參閱[參數清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt#parameter-list)表格。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent
```


請求 JSON 主體：

```
{
  "contents": [{
    "role": "ROLE",
    "parts": [{
      "text": "TEXT"
    }]
  }],
  "tools": [{
    "function_declarations": [
      {
        "name": "NAME",
        "description": "DESCRIPTION",
        "parameters": {
          "type": "TYPE",
          "properties": {
            "location": {
              "type": "TYPE",
              "description": "DESCRIPTION"
            }
          },
          "required": [
            "location"
          ]
        }
      }
    ]
  }]
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent" | Select-Object -Expand Content
```

<br />

#### curl 範例指令

```bash
PROJECT_ID=myproject
LOCATION=us-central1
MODEL_ID=gemini-3.5-flash

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "What is the weather in Boston?"
      }]
    }],
    "tools": [{
      "functionDeclarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city and state, for example San Francisco, CA or a zip code such as 95616"
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }]
  }'
```

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import GenerateContentConfig, HttpOptions

    def get_current_weather(location: str) -> str:
        """Example method. Returns the current weather.

        Args:
            location: The city and state, e.g. San Francisco, CA
        """
        weather_map: dict[str, str] = {
            "Boston, MA": "snowing",
            "San Francisco, CA": "foggy",
            "Seattle, WA": "raining",
            "Austin, TX": "hot",
            "Chicago, IL": "windy",
        }
        return weather_map.get(location, "unknown")

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    model_id = "gemini-3.8-flash"

    response = client.models.generate_content(
        model=model_id,
        contents="What is the weather like in Boston?",
        config=GenerateContentConfig(
            tools=[get_current_weather],
        ),
    )

    print(response.text)
    # Example response:
    # The weather in Boston is sunny.

### Node.js

```javascript
const {GoogleGenAI} = require('@google/genai');

const tools = [
  {
    functionDeclarations: [
      {
        name: 'get_current_weather',
        description: 'get weather in a given location',
        parameters: {
          type: 'OBJECT',
          properties: {
            location: {type: 'STRING'},
            unit: {
              type: 'STRING',
              enum: ['celsius', 'fahrenheit'],
            },
          },
          required: ['location'],
        },
      },
    ],
  },
];

/**
 * TODO(developer): Update these variables before running the sample.
 */
async function functionCallingBasic(
  projectId = 'PROJECT_ID',
  location = 'global',
  model = 'gemini-3.8-flash'
) {
  // Initialize client with your Cloud project and location
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const result = await client.models.generateContent({
    model: model,
    contents: 'What is the weather in Boston?',
    config: {
      tools: tools,
    },
  });
  console.log(JSON.stringify(result.functionCalls));
}
```

### Java

```java

import com.google.genai.Client;
import com.google.genai.types.FunctionCall;
import com.google.genai.types.FunctionDeclaration;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Schema;
import com.google.genai.types.Tool;
import com.google.genai.types.Type;
import java.util.List;
import java.util.Map;

public class ToolFunctionDescriptionWithText {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";
    String contents = "What is the weather like in Boston?";

    generateContent(modelId, contents);
  }

  // Generates content with text input and function declaration that
  // the model may use to retrieve external data for the response
  public static String generateContent(String modelId, String contents) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      FunctionDeclaration getCurrentWeather =
          FunctionDeclaration.builder()
              .name("get_current_weather")
              .description("Get the current weather in a given location")
              // Function parameters are specified in schema format
              .parameters(
                  Schema.builder()
                      .type(Type.Known.OBJECT)
                      .properties(
                          Map.of(
                              "location",
                              Schema.builder()
                                  .type(Type.Known.STRING)
                                  .description(
                                      "The city name of the location for which to get the weather.")
                                  .build()))
                      .required(List.of("location"))
                      .build()) // End parameters schema
              .build(); // End function declaration

      Tool weatherTool = Tool.builder().functionDeclarations(getCurrentWeather).build();

      GenerateContentConfig config =
          GenerateContentConfig.builder().tools(weatherTool).temperature(0.0f).build();

      GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

      // response.functionCalls() returns an ImmutableList<FunctionCall>.
      List<FunctionCall> functionCalls = response.functionCalls();
      if (functionCalls != null && !functionCalls.isEmpty()) {
        System.out.println(functionCalls.get(0));
        return functionCalls.toString();
      }
      System.out.println("No function calls found in response.");
      return "";
      // Example response:
      // [FunctionCall{args=Optional[{location=Boston, MA}], name=Optional[get_current_weather]}]
    }
  }
}
```

### Go

    import (
    	"context"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // generateWithFuncCall shows how to submit a prompt and a function declaration to the model,
    // allowing it to suggest a call to the function to fetch external data. Returning this data
    // enables the model to generate a text response that incorporates the data.
    func generateWithFuncCall(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	weatherFunc := &genai.FunctionDeclaration{
    		Description: "Returns the current weather in a location.",
    		Name:        "getCurrentWeather",
    		Parameters: &genai.Schema{
    			Type: "object",
    			Properties: map[string]*genai.Schema{
    				"location": {Type: "string"},
    			},
    			Required: []string{"location"},
    		},
    	}
    	config := &genai.GenerateContentConfig{
    		Tools: []*genai.Tool{
    			{FunctionDeclarations: []*genai.FunctionDeclaration{weatherFunc}},
    		},
    		Temperature: genai.Ptr(float32(0.0)),
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "What is the weather like in Boston?"},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	var funcCall *genai.FunctionCall
    	for _, p := range resp.Candidates[0].Content.Parts {
    		if p.FunctionCall != nil {
    			funcCall = p.FunctionCall
    			fmt.Fprint(w, "The model suggests to call the function ")
    			fmt.Fprintf(w, "%q with args: %v\n", funcCall.Name, funcCall.Args)
    			// Example response:
    			// The model suggests to call the function "getCurrentWeather" with args: map[location:Boston]
    		}
    	}
    	if funcCall == nil {
    		return fmt.Errorf("model did not suggest a function call")
    	}

    	// Use synthetic data to simulate a response from the external API.
    	// In a real application, this would come from an actual weather API.
    	funcResp := &genai.FunctionResponse{
    		Name: "getCurrentWeather",
    		Response: map[string]any{
    			"location":         "Boston",
    			"temperature":      "38",
    			"temperature_unit": "F",
    			"description":      "Cold and cloudy",
    			"humidity":         "65",
    			"wind":             `{"speed": "10", "direction": "NW"}`,
    		},
    	}

    	// Return conversation turns and API response to complete the model's response.
    	// Preserve resp.Candidates[0].Content so thought signatures from Gemini 3.8 are retained.
    	contents = []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "What is the weather like in Boston?"},
    		},
    			Role: genai.RoleUser},
    		resp.Candidates[0].Content,
    		{Parts: []*genai.Part{
    			{FunctionResponse: funcResp},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err = client.Models.GenerateContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// The weather in Boston is cold and cloudy with a temperature of 38 degrees Fahrenheit. The humidity is ...

    	return nil
    }

### REST (OpenAI)

您可以使用 OpenAI 程式庫呼叫 Function Calling API。詳情請參閱[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 正在處理的模型的 ID。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```


請求 JSON 主體：

```
{
  "model": "google/MODEL_ID",
  "messages": [
    {
      "role": "user",
      "content": "What is the weather in Boston?"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "OBJECT",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. San Francisco, CA or a zip code e.g. 95616"
            }
           },
          "required": ["location"]
        }
      }
    }
  ]
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

<br />

### Python (OpenAI)

您可以使用 OpenAI 程式庫呼叫 Function Calling API。詳情請參閱[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


```python
import vertexai
import openai

from google.auth import default, transport

# TODO(developer): Update & uncomment below line
# PROJECT_ID = "your-project-id"
location = "us-central1"

vertexai.init(project=PROJECT_ID, location=location)

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
auth_request = transport.requests.Request()
credentials.refresh(auth_request)

# # OpenAI Client
client = openai.OpenAI(
    base_url=f"https://{location}-aiplatform.googleapis.com/v1beta1/projects/{PROJECT_ID}/locations/{location}/endpoints/openapi",
    api_key=credentials.token,
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "Get the current weather in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA or a zip code e.g. 95616",
                    },
                },
                "required": ["location"],
            },
        },
    }
]

messages = []
messages.append(
    {
        "role": "system",
        "content": "Don't make assumptions about what values to plug into functions. Ask for clarification if a user request is ambiguous.",
    }
)
messages.append({"role": "user", "content": "What is the weather in Boston?"})

response = client.chat.completions.create(
    model="google/gemini-2.0-flash-001",
    messages=messages,
    tools=tools,
)

print("Function:", response.choices[0].message.tool_calls[0].id)
print("Arguments:", response.choices[0].message.tool_calls[0].function.arguments)
# Example response:
# Function: get_current_weather
# Arguments: {"location":"Boston"}
```

<br />

### 使用 `FunctionCallingConfig` 傳送函式宣告

下列範例示範如何將 `FunctionCallingConfig` 傳遞給模型：

`functionCallingConfig` 可確保模型輸出永遠是特定的函式呼叫。如要設定，請：

- 將函式呼叫 `mode` 設為 `ANY`。
- 在 `allowed_function_names` 中指定您要使用的函式名稱。如果 `allowed_function_names` 為空，則可傳回任何提供的函式。

### REST

```bash
PROJECT_ID=myproject
LOCATION=us-central1
MODEL_ID=gemini-3.5-flash

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Do you have the White Pixel 8 Pro 128GB in stock in the US?"
      }]
    }],
    "tools": [{
      "functionDeclarations": [
        {
          "name": "get_product_sku",
          "description": "Get the available inventory for a Google products, for example: Pixel phones, Pixel Watches, Google Home etc",
          "parameters": {
            "type": "object",
            "properties": {
              "product_name": {"type": "string", "description": "Product name"}
            }
          }
        },
        {
          "name": "get_store_location",
          "description": "Get the location of the closest store",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {"type": "string", "description": "Location"}
            },
          }
        }
      ]
    }],
    "toolConfig": {
        "functionCallingConfig": {
            "mode":"ANY",
            "allowedFunctionNames": ["get_product_sku"]
      }
    },
    "generationConfig": {
      "temperature": 0.95,
      "topP": 1.0,
      "maxOutputTokens": 8192
    }
  }'
```

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import (
        FunctionDeclaration,
        GenerateContentConfig,
        HttpOptions,
        Tool,
    )

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    model_id = "gemini-3.8-flash"

    get_album_sales = FunctionDeclaration(
        name="get_album_sales",
        description="Gets the number of albums sold",
        # Function parameters are specified in JSON schema format
        parameters={
            "type": "OBJECT",
            "properties": {
                "albums": {
                    "type": "ARRAY",
                    "description": "List of albums",
                    "items": {
                        "description": "Album and its sales",
                        "type": "OBJECT",
                        "properties": {
                            "album_name": {
                                "type": "STRING",
                                "description": "Name of the music album",
                            },
                            "copies_sold": {
                                "type": "INTEGER",
                                "description": "Number of copies sold",
                            },
                        },
                    },
                },
            },
        },
    )

    sales_tool = Tool(
        function_declarations=[get_album_sales],
    )

    response = client.models.generate_content(
        model=model_id,
        contents='At Stellar Sounds, a music label, 2024 was a rollercoaster. "Echoes of the Night," a debut synth-pop album, '
        'surprisingly sold 350,000 copies, while veteran rock band "Crimson Tide\'s" latest, "Reckless Hearts," '
        'lagged at 120,000. Their up-and-coming indie artist, "Luna Bloom\'s" EP, "Whispers of Dawn," '
        'secured 75,000 sales. The biggest disappointment was the highly-anticipated rap album "Street Symphony" '
        "only reaching 100,000 units. Overall, Stellar Sounds moved over 645,000 units this year, revealing unexpected "
        "trends in music consumption.",
        config=GenerateContentConfig(
            tools=[sales_tool],
            temperature=0,
        ),
    )

    print(response.function_calls)
    # Example response:
    # [FunctionCall(
    #     id=None,
    #     name="get_album_sales",
    #     args={
    #         "albums": [
    #             {"album_name": "Echoes of the Night", "copies_sold": 350000},
    #             {"copies_sold": 120000, "album_name": "Reckless Hearts"},
    #             {"copies_sold": 75000, "album_name": "Whispers of Dawn"},
    #             {"copies_sold": 100000, "album_name": "Street Symphony"},
    #         ]
    #     },
    # )]

### Node.js

```javascript
const {GoogleGenAI, Type} = require('@google/genai');

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';
async function generateFunctionDesc(
  projectId = GOOGLE_CLOUD_PROJECT,
  location = GOOGLE_CLOUD_LOCATION
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
    location: location,
  });

  const get_album_sales = {
    name: 'get_album_sales',
    description: 'Gets the number of albums sold',
    parameters: {
      type: Type.OBJECT,
      properties: {
        albums: {
          type: Type.ARRAY,
          description: 'List of albums',
          items: {
            description: 'Album and its sales',
            type: Type.OBJECT,
            properties: {
              album_name: {
                type: Type.STRING,
                description: 'Name of the music album',
              },
              copies_sold: {
                type: Type.INTEGER,
                description: 'Number of copies sold',
              },
            },
          },
        },
      },
    },
  };

  const sales_tool = {
    functionDeclarations: [get_album_sales],
  };

  const prompt = `
    At Stellar Sounds, a music label, 2024 was a rollercoaster. "Echoes of the Night", a debut synth-pop album, 
    surprisingly sold 350,000 copies, while veteran rock band "Crimson Tide's" latest, "Reckless Hearts",
    lagged at 120,000. Their up-and-coming indie artist, "Luna Bloom's" EP, "Whispers of Dawn",
    secured 75,000 sales. The biggest disappointment was the highly-anticipated rap album "Street Symphony" 
    only reaching 100,000 units. Overall, Stellar Sounds moved over 645,000 units this year, revealing unexpected
    trends in music consumption.
  `;

  const response = await client.models.generateContent({
    model: 'gemini-3.8-flash',
    contents: prompt,
    config: {
      tools: [sales_tool],
      temperature: 0,
    },
  });
  const output = JSON.stringify(response.functionCalls, null, 2);
  console.log(output);

  // Example response:
  //    [FunctionCall(
  //     id=None,
  //     name="get_album_sales",
  //     args={
  //         "albums": [
  //             {"album_name": "Echoes of the Night", "copies_sold": 350000},
  //             {"copies_sold": 120000, "album_name": "Reckless Hearts"},
  //             {"copies_sold": 75000, "album_name": "Whispers of Dawn"},
  //             {"copies_sold": 100000, "album_name": "Street Symphony"},
  //          ]
  //      },
  //     )]

  return output;
}
```

### Java

```java

import com.google.genai.Client;
import com.google.genai.types.FunctionCall;
import com.google.genai.types.FunctionCallingConfig;
import com.google.genai.types.FunctionCallingConfigMode;
import com.google.genai.types.FunctionDeclaration;
import com.google.genai.types.GenerateContentConfig;
import com.google.genai.types.GenerateContentResponse;
import com.google.genai.types.HttpOptions;
import com.google.genai.types.Schema;
import com.google.genai.types.Tool;
import com.google.genai.types.ToolConfig;
import com.google.genai.types.Type;
import java.util.List;
import java.util.Map;

public class ToolFunctionCallingConfigWithText {

  public static void main(String[] args) {
    // TODO(developer): Replace these variables before running the sample.
    String modelId = "gemini-2.5-flash";

    generateContent(modelId);
  }

  // Generates content using function calling config to force a specific function call
  public static String generateContent(String modelId) {
    String contents =
        "At Stellar Sounds, a music label, 2024 was a rollercoaster. \"Echoes of the Night,\""
            + " a debut synth-pop album, \n surprisingly sold 350,000 copies, while veteran"
            + " rock band \"Crimson Tide's\" latest, \"Reckless Hearts,\" \n lagged at"
            + " 120,000. Their up-and-coming indie artist, \"Luna Bloom's\" EP, \"Whispers "
            + "of Dawn,\" \n secured 75,000 sales. The biggest disappointment was the "
            + "highly-anticipated rap album \"Street Symphony\" \n only reaching 100,000"
            + " units. Overall, Stellar Sounds moved over 645,000 units this year, revealing"
            + " unexpected \n trends in music consumption.";

    return generateContent(modelId, contents);
  }

  // Generates content using function calling config to force a specific function call
  public static String generateContent(String modelId, String contents) {
    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (Client client =
        Client.builder()
            .location("global")
            .vertexAI(true)
            .httpOptions(HttpOptions.builder().apiVersion("v1").build())
            .build()) {

      FunctionDeclaration getAlbumSales =
          FunctionDeclaration.builder()
              .name("get_album_sales")
              .description("Gets the number of albums sold")
              // Function parameters are specified in schema format
              .parameters(
                  Schema.builder()
                      .type(Type.Known.OBJECT)
                      .properties(
                          Map.of(
                              "albums",
                              Schema.builder()
                                  .type(Type.Known.ARRAY)
                                  .description("List of albums")
                                  .items(
                                      Schema.builder()
                                          .description("Album and its sales")
                                          .type(Type.Known.OBJECT)
                                          .properties(
                                              Map.of(
                                                  "album_name",
                                                      Schema.builder()
                                                          .type(Type.Known.STRING)
                                                          .description("Name of the music album")
                                                          .build(),
                                                  "copies_sold",
                                                      Schema.builder()
                                                          .type(Type.Known.INTEGER)
                                                          .description("Number of copies sold")
                                                          .build()))
                                          .build()) // End items schema for albums
                                  .build() // End "albums" property schema
                              ))
                      .build()) // End parameters schema
              .build(); // End function declaration

      Tool salesTool = Tool.builder().functionDeclarations(getAlbumSales).build();

      ToolConfig toolConfig =
          ToolConfig.builder()
              .functionCallingConfig(
                  FunctionCallingConfig.builder()
                      .mode(FunctionCallingConfigMode.Known.ANY)
                      .allowedFunctionNames(List.of("get_album_sales"))
                      .build())
              .build();

      GenerateContentConfig config =
          GenerateContentConfig.builder()
              .tools(salesTool)
              .toolConfig(toolConfig)
              .temperature(0.0f)
              .build();

      GenerateContentResponse response = client.models.generateContent(modelId, contents, config);

      // response.functionCalls() returns an ImmutableList<FunctionCall>.
      List<FunctionCall> functionCalls = response.functionCalls();
      if (functionCalls != null && !functionCalls.isEmpty()) {
        System.out.println(functionCalls.get(0));
        return functionCalls.toString();
      }
      System.out.println("No function calls found in response.");
      return "";
      // Example response:
      // [FunctionCall{args=Optional[{albums=[{album_name=Echoes of the Night,
      // copies_sold=350000}, {album_name=Reckless Hearts, copies_sold=120000},
      // {album_name=Whispers of Dawn, copies_sold=75000},
      // {album_name=Street Symphony, copies_sold=100000}]}],
      // name=Optional[get_album_sales]}]
    }
  }
}
```

### Go

```go
import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"

	genai "google.golang.org/genai"
)

func generateWithFuncCallConfig(w io.Writer) error {
	ctx := context.Background()

	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	getAlbumSalesFunc := &genai.FunctionDeclaration{
		Name:        "get_album_sales",
		Description: "Gets the number of albums sold",
		Parameters: &genai.Schema{
			Type: genai.TypeObject,
			Properties: map[string]*genai.Schema{
				"albums": {
					Type:        genai.TypeArray,
					Description: "List of albums",
					Items: &genai.Schema{
						Type:        genai.TypeObject,
						Description: "Album and its sales",
						Properties: map[string]*genai.Schema{
							"album_name": {
								Type:        genai.TypeString,
								Description: "Name of the music album",
							},
							"copies_sold": {
								Type:        genai.TypeInteger,
								Description: "Number of copies sold",
							},
						},
					},
				},
			},
		},
	}

	config := &genai.GenerateContentConfig{
		Tools: []*genai.Tool{
			{
				FunctionDeclarations: []*genai.FunctionDeclaration{getAlbumSalesFunc},
			},
		},
		ToolConfig: &genai.ToolConfig{
			FunctionCallingConfig: &genai.FunctionCallingConfig{
				Mode: genai.FunctionCallingConfigModeAuto,
			},
		},
		Temperature: genai.Ptr(float32(0.0)),
	}

	promptText := `At Stellar Sounds, a music label, 2024 was a rollercoaster. 
				"Echoes of the Night," a debut synth-pop album, surprisingly sold 350,000 copies, 
				while veteran rock band "Crimson Tide's" latest, "Reckless Hearts," lagged at 120,000. 

				Their up-and-coming indie artist, "Luna Bloom's" EP, "Whispers of Dawn," secured 75,000 sales. 
				The biggest disappointment was the highly-anticipated rap album "Street Symphony" 
				only reaching 100,000 units. 

				Overall, Stellar Sounds moved over 645,000 units this year, revealing unexpected 
				trends in music consumption.`

	modelName := "gemini-3.8-flash"

	resp, err := client.Models.GenerateContent(ctx, modelName, genai.Text(promptText), config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	funcCalls := resp.FunctionCalls()
	if len(funcCalls) == 0 {
		return errors.New("no function calls were generated")
	}

	for _, fc := range funcCalls {
		fmt.Fprintf(w, "Function Call Detected: %s\n", fc.Name)

		jsondata, err := json.MarshalIndent(fc.Args, "", " ")
		if err != nil {
			return fmt.Errorf("failed to marshal function call args: %w", err)
		}

		fmt.Fprintln(w, jsondata)
		// Example response
		// {
		//  "albums": [
		//   {
		//    "album_name": "Echoes of the Night",
		//    "copies_sold": 350000
		//   },
		//   {
		//    "album_name": "Reckless Hearts",
		//    "copies_sold": 120000
		//   },
		//   {
		//    "album_name": "Whispers of Dawn",
		//    "copies_sold": 75000
		//   },
		//   {
		//    "album_name": "Street Symphony",
		//    "copies_sold": 100000
		//   }
		//  ]
		// }

	}

	return nil
}
```

### REST (OpenAI)

您可以使用 OpenAI 程式庫呼叫 Function Calling API。詳情請參閱[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 正在處理的模型的 ID。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```


請求 JSON 主體：

```
{
  "model": "google/MODEL_ID",
  "messages": [
  {
    "role": "user",
    "content": "What is the weather in Boston?"
  }
],
"tools": [
  {
    "type": "function",
    "function": {
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "OBJECT",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA or a zip code e.g. 95616"
          }
         },
        "required": ["location"]
      }
    }
  }
],
"tool_choice": "auto"
}
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions" | Select-Object -Expand Content
```

<br />

### Python (OpenAI)

您可以使用 OpenAI 程式庫呼叫 Function Calling API。詳情請參閱[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


```python
import vertexai
import openai

from google.auth import default, transport

# TODO(developer): Update & uncomment below line
# PROJECT_ID = "your-project-id"
location = "us-central1"

vertexai.init(project=PROJECT_ID, location=location)

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
auth_request = transport.requests.Request()
credentials.refresh(auth_request)

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://{location}-aiplatform.googleapis.com/v1beta1/projects/{PROJECT_ID}/locations/{location}/endpoints/openapi",
    api_key=credentials.token,
)

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "Get the current weather in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA or a zip code e.g. 95616",
                    },
                },
                "required": ["location"],
            },
        },
    }
]

messages = []
messages.append(
    {
        "role": "system",
        "content": "Don't make assumptions about what values to plug into functions. Ask for clarification if a user request is ambiguous.",
    }
)
messages.append({"role": "user", "content": "What is the weather in Boston, MA?"})

response = client.chat.completions.create(
    model="google/gemini-2.0-flash-001",
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

print("Function:", response.choices[0].message.tool_calls[0].id)
print("Arguments:", response.choices[0].message.tool_calls[0].function.arguments)
# Example response:
# Function: get_current_weather
# Arguments: {"location":"Boston"}
```

<br />

## 後續步驟

如需詳細文件，請參閱下列內容：

- [函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)