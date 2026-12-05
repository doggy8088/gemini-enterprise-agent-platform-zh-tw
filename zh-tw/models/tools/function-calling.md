---
title: "函式呼叫"
original_title: "Function calling"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling"
lastmod: "2026-12-04T22:47:06+00:00"
---
> [!NOTE]
> 如需查看函式呼叫的範例，
> 請在下列其中一個環境中執行「Intro to Function Calling with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ffunction-calling%2Fintro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/function-calling/intro_function_calling.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb)

[影片](https://www.youtube.com/watch?v=gyOTxdULtIw)

**函式呼叫**（也稱為*工具使用*）為 LLM 提供外部工具的定義（例如 `get_current_weather` 函式）。處理提示詞時，模型會智慧地判斷是否需要工具；若需要，便輸出結構化資料，指定要呼叫的工具及其參數（例如 `get_current_weather(location='Boston')`）。接著由您的應用程式執行該工具，將結果回饋給模型，讓模型能以動態的真實世界資訊或某個動作的結果完成回應。這有效地將 LLM 與您的系統銜接起來，並擴展其能力。

![說明函式呼叫互動流程的圖表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/function-calling.png)   

函式呼叫支援兩個主要使用案例：

- **擷取資料**：為模型回應取得最新資訊，例如目前天氣、貨幣換算，或知識庫與 API 中的特定資料（RAG）。

- **執行動作**：執行外部操作，例如提交表單、更新應用程式狀態，或協調代理工作流程（例如對話轉交）。

如需更多由函式呼叫驅動的使用案例與範例，請參閱[使用案例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#use-cases)。

## 功能與限制

- 下列模型支援函式呼叫：

  - Gemini 模型：

#### 點擊展開支援的模型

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

- 開放模型：

  - [DeepSeek-V4.1-Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash.md.txt)
  - [DeepSeek-V4.1-Flash-1017](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/deepseek/deepseek-v41-flash-1017.md.txt)
  - [Gemma 4 26B A4B IT](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/google/gemma-4-26b-a4b-it.md.txt)
  - [GLM 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/zaiorg/glm-52.md.txt)
  - [Llama 4 Maverick](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick.md.txt)
  - [Llama 4 Scout](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout.md.txt)
  - [OpenAI gpt-oss 120B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/openai/gpt-oss-120b.md.txt)
- 以 [OpenAPI schema](https://spec.openapis.org/oas/v3.0.3#schema) 格式定義您的函式。

- 對於 Gemini 3 及更新的模型，您可以在回傳給模型的 `functionResponse` 訊息中納入多模態內容（圖片與 PDF）。詳情請參閱[多模態函式回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr)。

- 對於 Gemini 3 及更新的模型，您可以將 `functionCallingConfig` 中的
  `streamFunctionCallArguments` 設為 `true`，在函式呼叫引數產生時即串流傳回。詳情請參閱[串流函式呼叫引數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#streaming-fc)。

- 關於函式宣告的最佳做法（包括名稱與說明方面的提示），請參閱[最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#best-practices)。

- 對於開放模型，請遵循這份[使用者指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling.md.txt)。

## 如何建立函式呼叫應用程式

若要使用函式呼叫，請執行下列工作：

1. [將函式宣告與提示詞提交給模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#submit-prompt)。
2. [將 API 輸出提供給模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#submit-api-output)。

### 步驟 1：將提示詞與函式宣告提交給模型

以與 [OpenAPI schema](https://spec.openapis.org/oas/v3.0.3#schema) 相容的結構描述格式宣告 [`Tool`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/vertexai.generative_models.Tool)。詳情請參閱 [Schema 範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#schema-examples)。

下列範例將提示詞與函式宣告提交給 Gemini 模型：

### REST

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域，例如 `us-central1`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "What is the weather in Boston?"
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": {
                  "string_value": "Boston, MA"
                }
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "What is the weather in Boston?"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather.",
            "default": "Boston, MA"
          }
        },
        "required": [
          "location"
        ]
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

### Google Gen AI SDK for Python

#### GenerateContent API

```python
from google import genai
from google.genai.types import GenerateContentConfig, Part

# The project and location are passed directly to the client,
# and vertexai=True is added to specify the use of the Agent Platform backend.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="global")

def get_current_weather(location: str) -> str:
  """Returns the current weather.

  Args:
    location: The city and state, e.g. San Francisco, CA
  """
  return 'sunny'

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is the weather in boston?",
    config=GenerateContentConfig(tools=[get_current_weather]),
)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

weather_tool = {
    "type": "function",
    "name": "get_current_weather",
    "description": "Get the current weather in a given location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": "Boston, MA",
            }
        },
        "required": ["location"],
    },
}

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather in Boston?",
    tools=[weather_tool],
)

for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}({step.arguments})")
```

### Agent Platform SDK

您可以手動使用 Python 字典指定結構描述，或使用 `from_func` 輔助函式自動指定。
下列範例示範如何手動宣告函式：

```python
import vertexai
from vertexai.generative_models import (
    Content,
    FunctionDeclaration,
    GenerationConfig,
    GenerativeModel,
    Part,
    Tool,
    ToolConfig
)

# Initialize Agent Platform
# TODO(developer): Update the project
vertexai.init(project="PROJECT_ID", location="us-central1")

# Initialize Gemini model
model = GenerativeModel(model_name="gemini-2.5-flash")

# Manual function declaration
get_current_weather_func = FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    # Function parameters are specified in JSON schema format
    parameters={
        "type": "object",
        "properties": {
            "location": {
              "type": "string",
              "description": "The city name of the location for which to get the weather.",
              "default": {
                "string_value": "Boston, MA"
              }
           }
        },
    },
)

response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
```

或者，您可以使用
`from_func` 輔助函式自動宣告函式，如下列
範例所示：

```python
def get_current_weather(location: str = "Boston, MA"):
  """
  Get the current weather in a given location

  Args:
      location: The city name of the location for which to get the weather.

  """
  # This example uses a mock implementation.
  # You can define a local function or import the requests library to call an API
  return {
    "location": "Boston, MA",
    "temperature": 38,
    "description": "Partly Cloudy",
    "icon": "partly-cloudy",
    "humidity": 65,
    "wind": {
        "speed": 10,
        "direction": "NW"
    }
  }
get_current_weather_func = FunctionDeclaration.from_func(get_current_weather)
```

### Node.js


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

此範例示範一個包含一個函式與一個提示詞的文字情境。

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
            unit: {type: 'STRING', enum: ['celsius', 'fahrenheit']},
          },
          required: ['location'],
        },
      },
    ],
  },
];

const functionResponseParts = [
  {
    functionResponse: {
      name: 'get_current_weather',
      response: {weather: 'super nice'},
    },
  },
];

/**
 * TODO(developer): Update these variables before running the sample.
 */
async function functionCallingStreamContent(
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

  const userTurn = {
    role: 'user',
    parts: [{text: 'What is the weather in Boston?'}],
  };

  // First turn: let the model request the function call so its response
  // preserves the thought signature required by Gemini 3.8.
  const firstResponse = await client.models.generateContent({
    model: model,
    contents: [userTurn],
    config: {tools: tools},
  });

  if (!firstResponse.candidates?.[0]?.content) {
    throw new Error('No content returned from the model.');
  }

  const request = [
    userTurn,
    firstResponse.candidates[0].content,
    {role: 'user', parts: functionResponseParts},
  ];

  const streamingResp = await client.models.generateContentStream({
    model: model,
    contents: request,
    config: {tools: tools},
  });

  let completeResponseText = '';
  for await (const chunk of streamingResp) {
    if (chunk.text) {
      completeResponseText += chunk.text;
    }
  }
  console.log(completeResponseText);
}
```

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

### C#


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 C# 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

此範例示範一個包含一個函式與一個提示詞的文字情境。

```c#

using Google.Cloud.AIPlatform.V1;
using System;
using System.Threading.Tasks;
using Type = Google.Cloud.AIPlatform.V1.Type;
using Value = Google.Protobuf.WellKnownTypes.Value;

public class FunctionCalling
{
    public async Task<string> GenerateFunctionCall(
        string projectId = "your-project-id",
        string location = "us-central1",
        string publisher = "google",
        string model = "gemini-2.5-flash")
    {
        var predictionServiceClient = new PredictionServiceClientBuilder
        {
            Endpoint = $"{location}-aiplatform.googleapis.com"
        }.Build();

        // Define the user's prompt in a Content object that we can reuse in
        // model calls
        var userPromptContent = new Content
        {
            Role = "USER",
            Parts =
            {
                new Part { Text = "What is the weather like in Boston?" }
            }
        };

        // Specify a function declaration and parameters for an API request
        var functionName = "get_current_weather";
        var getCurrentWeatherFunc = new FunctionDeclaration
        {
            Name = functionName,
            Description = "Get the current weather in a given location",
            Parameters = new OpenApiSchema
            {
                Type = Type.Object,
                Properties =
                {
                    ["location"] = new()
                    {
                        Type = Type.String,
                        Description = "Get the current weather in a given location"
                    },
                    ["unit"] = new()
                    {
                        Type = Type.String,
                        Description = "The unit of measurement for the temperature",
                        Enum = {"celsius", "fahrenheit"}
                    }
                },
                Required = { "location" }
            }
        };

        // Send the prompt and instruct the model to generate content using the tool that you just created
        var generateContentRequest = new GenerateContentRequest
        {
            Model = $"projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}",
            GenerationConfig = new GenerationConfig
            {
                Temperature = 0f
            },
            Contents =
            {
                userPromptContent
            },
            Tools =
            {
                new Tool
                {
                    FunctionDeclarations = { getCurrentWeatherFunc }
                }
            }
        };

        GenerateContentResponse response = await predictionServiceClient.GenerateContentAsync(generateContentRequest);

        var functionCall = response.Candidates[0].Content.Parts[0].FunctionCall;
        Console.WriteLine(functionCall);

        string apiResponse = "";

        // Check the function name that the model responded with, and make an API call to an external system
        if (functionCall.Name == functionName)
        {
            // Extract the arguments to use in your API call
            string locationCity = functionCall.Args.Fields["location"].StringValue;

            // Here you can use your preferred method to make an API request to
            // fetch the current weather

            // In this example, we'll use synthetic data to simulate a response
            // payload from an external API
            apiResponse = @"{ ""location"": ""Boston, MA"",
                    ""temperature"": 38, ""description"": ""Partly Cloudy""}";
        }

        // Return the API response to Gemini so it can generate a model response or request another function call
        generateContentRequest = new GenerateContentRequest
        {
            Model = $"projects/{projectId}/locations/{location}/publishers/{publisher}/models/{model}",
            Contents =
            {
                userPromptContent, // User prompt
                response.Candidates[0].Content, // Function call response,
                new Content
                {
                    Parts =
                    {
                        new Part
                        {
                            FunctionResponse = new()
                            {
                                Name = functionName,
                                Response = new()
                                {
                                    Fields =
                                    {
                                        { "content", new Value { StringValue = apiResponse } }
                                    }
                                }
                            }
                        }
                    }
                }
            },
            Tools =
            {
                new Tool
                {
                    FunctionDeclarations = { getCurrentWeatherFunc }
                }
            }
        };

        response = await predictionServiceClient.GenerateContentAsync(generateContentRequest);

        string responseText = response.Candidates[0].Content.Parts[0].Text;
        Console.WriteLine(responseText);

        return responseText;
    }
}
```

### Java


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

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

如果模型判斷它需要某個特定函式的輸出，應用程式從模型收到的回應會包含函式名稱，以及呼叫該函式時應使用的參數值。

下列是模型對使用者提示詞「What is the weather like in Boston?」的回應範例。模型提議以參數 `Boston, MA` 呼叫
`get_current_weather` 函式。

```
candidates {
  content {
    role: "model"
    parts {
      function_call {
        name: "get_current_weather"
        args {
          fields {
            key: "location"
            value {
              string_value: "Boston, MA"
            }
          }
        }
      }
    }
  }
  ...
}
```

### 步驟 2：將 API 輸出提供給模型

叫用外部 API，並將 API 輸出回傳給模型。

下列範例使用合成資料模擬外部 API 的回應酬載，並將輸出提交回模型：

### REST

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域，例如 `us-central1`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "What is the weather in Boston?"
      }
    },
    {
      "role": "model",
      "parts": [
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "Boston, MA"
            }
          }
        }
      ]
    },
    {
      "role": "user",
      "parts": [
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 20,
              "unit": "C"
            }
          }
        }
      ]
    }
  ],
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a specific location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather."
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="PREVIOUS_INTERACTION_ID" translate="no">PREVIOUS_INTERACTION_ID</var>：步驟 1 回傳的互動 ID。
- <var class="edit" scope="CALL_ID" translate="no">CALL_ID</var>：步驟 1 回傳的 `function_call` 步驟的 `id`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": [
    {
      "type": "function_result",
      "call_id": "CALL_ID",
      "name": "get_current_weather",
      "result": {
        "temperature": 20,
        "unit": "C"
      }
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a specific location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather."
          }
        },
        "required": [
          "location"
        ]
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

### Google Gen AI SDK for Python

#### GenerateContent API

```python
from google.genai import types

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        types.Content(
            role="user",
            parts=[types.Part.from_text(text="What is the weather like in Boston?")],
        ),
        response.candidates[0].content,
        types.Content(
            role="user",
            parts=[
                types.Part.from_function_response(
                    name="get_current_weather",
                    response={
                        "contents": {
                            "location": "Boston, MA",
                            "temperature": 38,
                            "description": "Partly Cloudy",
                        }
                    },
                )
            ],
        ),
    ],
    config=types.GenerateContentConfig(tools=[get_current_weather]),
)
print(response.text)
```

#### Interactions API

```python
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}")

        # Use synthetic data to simulate a response payload from an external API
        api_response = {
            "location": "Boston, MA",
            "temperature": 38,
            "description": "Partly Cloudy",
        }

        next_interaction = client.interactions.create(
            model="gemini-3.8-flash",
            previous_interaction_id=interaction.id,
            input=[
                {
                    "type": "function_result",
                    "call_id": step.id,
                    "name": step.name,
                    "result": api_response,
                }
            ],
        )
        print(next_interaction.output_text)
```

### Agent Platform SDK

```python
function_response_contents = []
function_response_parts = []

# Iterates through the function calls in the response in case there are parallel function call requests
for function_call in response.candidates[0].function_calls:
    print(f"Function call: {function_call.name}")

    # In this example, we'll use synthetic data to simulate a response payload from an external API
    if (function_call.args['location'] == "Boston, MA"):
      api_response = { "location": "Boston, MA", "temperature": 38, "description": "Partly Cloudy" }
    if (function_call.args['location'] == "San Francisco, CA"):
      api_response = { "location": "San Francisco, CA", "temperature": 58, "description": "Sunny" }

    function_response_parts.append(
        Part.from_function_response(
            name=function_call.name,
            response={"contents": api_response}
        )
    )
    # Add the function call response to the contents
    function_response_contents = Content(role="user", parts=function_response_parts)

# Submit the User's prompt, model's response, and API output back to the model
response = model.generate_content(
  [
    Content( # User prompt
      role="user",
      parts=[
          Part.from_text("What is the weather like in Boston?"),
      ],
    ),
    response.candidates[0].content,  # Function call response
    function_response_contents   # API output
  ],
  tools=[
    Tool(
      function_declarations=[get_current_weather_func],
    )
  ],
)
# Get the model summary response
print(response.text)
```

關於 API 叫用的最佳做法，請參閱[最佳做法 - API 叫用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#invoke-api-bp)。

如果模型提議了多個平行函式呼叫，應用程式必須將所有回應回傳給模型。詳情請參閱
[平行函式呼叫範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#parallel-samples)。

模型可能會判斷需要另一個函式的輸出才能回應提示詞。在這種情況下，應用程式從模型收到的回應會包含另一個函式名稱與另一組參數值。

如果模型判斷 API 回應已足以回應使用者的提示詞，它會建立自然語言回應並回傳給應用程式。在這種情況下，應用程式必須將回應回傳給使用者。下列是自然語言回應的範例：

```
It is currently 38 degrees Fahrenheit in Boston, MA with partly cloudy skies.
```

## 搭配思考的函式呼叫

> [!NOTE]
> 如需查看如何使用思考簽章的範例，
> 請在下列其中一個環境中執行「Intro to thought signatures」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fthinking%2Fintro_thought_signatures.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/thinking/intro_thought_signatures.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb)

在啟用[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)的情況下呼叫函式時，您需要從模型回應物件中取得 [`thought_signature`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)，並在將函式執行結果傳回給模型時一併回傳。例如：

### Python

#### GenerateContent API

```python
# Call the model with function declarations
# ...Generation config, Configure the client, and Define user prompt (No changes)

# Send request with declarations (using a thinking model)
response = client.models.generate_content(
  model="gemini-2.5-flash", config=config, contents=contents)

# See thought signatures
for part in response.candidates[0].content.parts:
  if not part.text:
    continue
  if part.thought and part.thought_signature:
    print("Thought signature:")
    print(part.thought_signature)
```

#### Interactions API

```python
# Send request with function declarations (using a thinking model)
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather in Boston?",
    tools=[weather_tool],
    generation_config={"thinking_summaries": "auto"},
)

# See thought summaries and signatures
for step in interaction.steps:
    if step.type == "thought":
        if step.summary:
            print("Thought summary:", step.summary[0].text)
        if step.signature:
            print("Thought signature:", step.signature)
```

檢視思考簽章並非必要，但您需要調整[步驟
2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#invoke-api)，將思考簽章連同函式執行結果一併回傳，讓模型能將思考納入其最終回應：

### Python

#### GenerateContent API

```python
# Create user friendly response with function result and call the model again
# ...Create a function response part (No change)

# Append thought signatures, function call and result of the function execution to contents
function_call_content = response.candidates[0].content
# Append the model's function call message, which includes thought signatures
contents.append(function_call_content)
contents.append(types.Content(role="user", parts=[function_response_part])) # Append the function response

final_response = client.models.generate_content(
    model="gemini-2.5-flash",
    config=config,
    contents=contents,
)

print(final_response.text)
```

#### Interactions API

```python
# Option 1 (Stateful): Pass previous_interaction_id so the server preserves thought steps automatically
final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    previous_interaction_id=interaction.id,
    input=[
        {
            "type": "function_result",
            "call_id": function_call_step.id,
            "name": function_call_step.name,
            "result": api_response,
        }
    ],
)

# Option 2 (Stateless): Append all steps from the previous turn (including thought steps and signatures)
steps = list(interaction.steps)
steps.append(
    {
        "type": "function_result",
        "call_id": function_call_step.id,
        "name": function_call_step.name,
        "result": api_response,
    }
)
final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=steps,
    tools=[weather_tool],
)

print(final_interaction.output_text)
```

回傳思考簽章時，請遵循下列準則：

- 模型會在回應的其他部分中回傳簽章，例如函式呼叫或文字部分、思考摘要部分。在後續輪次中，將包含所有部分的完整回應回傳給模型。
- 不要將帶有一個簽章的部分與另一個也包含簽章的部分合併。簽章無法串連在一起。
- 不要將帶有簽章的部分與不帶簽章的部分合併。這會破壞簽章所代表之思考的正確位置。

瞭解更多[思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)的限制與使用方式，以及
[思考模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)。

## 平行函式呼叫

對於「Get weather details in Boston and San Francisco?」這類提示詞，模型可能會提議多個平行函式呼叫。如需支援平行函式呼叫的模型清單，請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#features)。

當模型在單一回應中回傳多個 `functionCall` 部分時，您必須在下一個輪次中，將所有對應的 `functionResponse` 部分一起放在單一
`Content` 物件中回傳。不要將 `functionCall` 與
`functionResponse` 部分交錯放在不同輪次中。

為確保每個 `functionResponse` 都與正確的 `functionCall` 配對，請將您的 `functionResponse` 部分在 `parts` 陣列中，依照模型回傳 `functionCall` 部分的完全相同順序回傳，並將每個
`functionResponse.name` 設為對應的 `functionCall.name`。這種位置順序配對方式適用於所有支援的 Gemini 模型與 API
版本。

對於 Gemini 3 及更新的模型，API 也支援以下列優先順序將平行函式回應與函式呼叫配對：

1. **依 `id`**：如果 `functionCall` 中填有 `id`（Gemini 3 及更新的模型在 `v1beta1` API 中支援），且您在 `functionResponse` 中納入相符的 `id`，API 會將回應與具有相同 `id` 的呼叫配對，無論其在 `parts` 陣列中的順序為何。`functionResponse.name` 仍必須與對應的 `functionCall.name` 相符，否則請求會以 `400` 錯誤失敗。
2. **依 `name` 與先後順序**：如果未提供 `id`（例如在 `v1` API 中），API 會將每個 `functionResponse` 與尚未配對且具有相同 `name` 的 `functionCall` 配對。當模型在單一輪次中對同一個函式名稱發出多個平行呼叫時，具有該 `name` 的回應會依其在 `parts` 陣列中出現的順序依序配對。

> [!NOTE]
> 如需透過端到端 Jupyter 筆記本教學瞭解平行函式呼叫，請參閱 [Working with Parallel Function Calls and Multiple Function Responses in Gemini](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/parallel_function_calling.ipynb)

### REST

此範例示範一個只有一個 `get_current_weather` 函式的情境。使用者提示詞為「Get weather details in Boston and San Francisco?」。模型提議兩個平行的 `get_current_weather` 函式呼叫：一個使用參數 `Boston`，另一個使用參數 `San Francisco`。

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "get_current_weather",
              "args": {
                "location": "Boston"
              }
            }
          },
          {
            "functionCall": {
              "name": "get_current_weather",
              "args": {
                "location": "San Francisco"
              }
            }
          }
        ]
      },
      ...
    }
  ],
  ...
}
```

下列指令示範如何將函式輸出提供給模型：

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理請求的區域，例如 `us-central1`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "What is difference in temperature in Boston and San Francisco?"
      }
    },
    {
      "role": "model",
      "parts": [
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "Boston"
            }
          }
        },
        {
          "functionCall": {
            "name": "get_current_weather",
            "args": {
              "location": "San Francisco"
            }
          }
        }
      ]
    },
    {
      "role": "user",
      "parts": [
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 30.5,
              "unit": "C"
            }
          }
        },
        {
          "functionResponse": {
            "name": "get_current_weather",
            "response": {
              "temperature": 20,
              "unit": "C"
            }
          }
        }
      ]
    }
  ],
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a specific location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather."
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent"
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
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-2.5-flash:generateContent" | Select-Object -Expand Content
```

模型建立的自然語言回應類似如下：

#### 回應

```
[
  {
    "candidates": [
      {
        "content": {
          "parts": [
            {
              "text": "The temperature in Boston is 30.5C and the temperature in San Francisco is 20C. The difference is 10.5C. \n"
            }
          ]
        },
        "finishReason": "STOP",
        ...
      }
    ]
    ...
  }
]
```

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var class="edit" scope="PREVIOUS_INTERACTION_ID" translate="no">PREVIOUS_INTERACTION_ID</var>：前一輪回傳的互動 ID。
- <var class="edit" scope="CALL_ID_1" translate="no">CALL_ID_1</var>：前一輪回傳的第一個 `function_call` 步驟的 `id`。
- <var class="edit" scope="CALL_ID_2" translate="no">CALL_ID_2</var>：前一輪回傳的第二個 `function_call` 步驟的 `id`。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": [
    {
      "type": "function_result",
      "call_id": "CALL_ID_1",
      "name": "get_current_weather",
      "result": {
        "temperature": 30.5,
        "unit": "C"
      }
    },
    {
      "type": "function_result",
      "call_id": "CALL_ID_2",
      "name": "get_current_weather",
      "result": {
        "temperature": 20,
        "unit": "C"
      }
    }
  ],
  "tools": [
    {
      "type": "function",
      "name": "get_current_weather",
      "description": "Get the current weather in a specific location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city name of the location for which to get the weather."
          }
        },
        "required": [
          "location"
        ]
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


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

模型建立的自然語言回應類似如下：

#### 回應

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
          "text": "The temperature in Boston is 30.5C and the temperature in San Francisco is 20C. The difference is 10.5C. \n"
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 118,
    "total_input_tokens": 90,
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 90
      }
    ],
    "total_output_tokens": 28,
    "output_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 28
      }
    ]
  },
  "object": "interaction",
  "created": "2026-05-29T02:17:56Z",
  "updated": "2026-05-29T02:17:56Z"
}
```

### Python

此範例示範一個只有一個 `get_current_weather` 函式的情境。使用者提示詞為「What is the weather like in Boston and San Francisco?」。

將 <var translate="no">PROJECT_ID</var> 替換為您的 Google Cloud 專案 ID。

#### GenerateContent API

```python
import vertexai
from vertexai.generative_models import (
    Content,
    FunctionDeclaration,
    GenerationConfig,
    GenerativeModel,
    Part,
    Tool,
    ToolConfig
)

# Initialize Agent Platform
# TODO(developer): Update the project
vertexai.init(project="my-project", location="us-central1")

# Initialize Gemini model
model = GenerativeModel(model_name="gemini-2.5-flash")

# Manual function declaration
get_current_weather_func = FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    # Function parameters are specified in JSON schema format
    parameters={
        "type": "object",
        "properties": {
            "location": {
              "type": "string",
              "description": "The city name of the location for which to get the weather.",
              "default": {
                "string_value": "Boston, MA"
              }
          }
        },
    },
)

response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston and San Francisco?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
```

下列指令示範如何將函式輸出提供給模型：

```python
function_response_contents = []
function_response_parts = []

# You can have parallel function call requests for the same function type.
# For example, 'location_to_lat_long("London")' and 'location_to_lat_long("Paris")'
# In that case, collect API responses in parts and send them back to the model

for function_call in response.candidates[0].function_calls:
    print(f"Function call: {function_call.name}")

    # In this example, we'll use synthetic data to simulate a response payload from an external API
    if (function_call.args['location'] == "Boston, MA"):
      api_response = { "location": "Boston, MA", "temperature": 38, "description": "Partly Cloudy" }
    if (function_call.args['location'] == "San Francisco, CA"):
      api_response = { "location": "San Francisco, CA", "temperature": 58, "description": "Sunny" }

    function_response_parts.append(
        Part.from_function_response(
            name=function_call.name,
            response={"contents": api_response}
        )
    )
    # Add the function call response to the contents
    function_response_contents = Content(role="user", parts=function_response_parts)

function_response_contents

response = model.generate_content(
    contents = [
        Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston and San Francisco?"),
          ],
        ),  # User prompt
        response.candidates[0].content,  # Function call response
        function_response_contents,  # Function response
    ],
    tools = [
      Tool(
        function_declarations=[get_current_weather_func],
      )
    ]
)
# Get the model summary response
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

get_current_weather_tool = {
    "type": "function",
    "name": "get_current_weather",
    "description": "Get the current weather in a given location",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city name of the location for which to get the weather.",
                "default": "Boston, MA",
            }
        },
        "required": ["location"],
    },
}

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather like in Boston and San Francisco?",
    tools=[get_current_weather_tool],
)
```

下列範例示範如何將函式輸出提供給模型：

```python
function_results = []

# Collect API responses for each parallel function call step and send them back to the model
for step in interaction.steps:
    if step.type == "function_call":
        print(f"Function call: {step.name}({step.arguments})")

        # Use synthetic data to simulate a response payload from an external API
        api_response = {}
        if step.arguments.get("location") in ("Boston", "Boston, MA"):
            api_response = {
                "location": "Boston, MA",
                "temperature": 38,
                "description": "Partly Cloudy",
            }
        elif step.arguments.get("location") in ("San Francisco", "San Francisco, CA"):
            api_response = {
                "location": "San Francisco, CA",
                "temperature": 58,
                "description": "Sunny",
            }

        function_results.append(
            {
                "type": "function_result",
                "call_id": step.id,
                "name": step.name,
                "result": api_response,
            }
        )

final_interaction = client.interactions.create(
    model="gemini-3.8-flash",
    previous_interaction_id=interaction.id,
    input=function_results,
)
print(final_interaction.output_text)
```

### Go

```go
import (
	"context"
	"errors"
	"fmt"
	"io"

	genai "google.golang.org/genai"
)

// generateWithParallelFunctionCalling shows how to execute multiple function calls in parallel
// and return their results to the model for generating a complete response.
func generateWithParallelFunctionCalling(w io.Writer) error {
	ctx := context.Background()

	// Initialize the unified GenAI client for Vertex AI.
	client, err := genai.NewClient(ctx, &genai.ClientConfig{
		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
		Backend:     genai.BackendVertexAI,
	})
	if err != nil {
		return fmt.Errorf("failed to create genai client: %w", err)
	}

	funcName := "getCurrentWeather"
	funcDecl := &genai.FunctionDeclaration{
		Name:        funcName,
		Description: "Get the current weather in a given location",
		Parameters: &genai.Schema{
			Type: "object",
			Properties: map[string]*genai.Schema{
				"location": {
					Type: "string",
					Description: "The location for which to get the weather. " +
						"It can be a city name, a city name and state, or a zip code. " +
						"Examples: 'San Francisco', 'San Francisco, CA', '95616', etc.",
				},
			},
			Required: []string{"location"},
		},
	}

	config := &genai.GenerateContentConfig{
		Temperature: genai.Ptr(float32(0.0)),
		Tools: []*genai.Tool{
			{
				FunctionDeclarations: []*genai.FunctionDeclaration{funcDecl},
			},
		},
	}

	// Initialize the conversation history with the user prompt.
	prompt := "Get weather details in New Delhi and San Francisco?"
	contents := []*genai.Content{
		{
			Role: "user",
			Parts: []*genai.Part{
				{Text: prompt},
			},
		},
	}

	modelName := "gemini-3.8-flash"

	// First API call: The model determines it needs to call tools based on the prompt.
	resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
		return errors.New("got empty response from model")
	}

	// Extract the parallel function call requests from the model's response.
	var functionCalls []*genai.FunctionCall
	for _, part := range resp.Candidates[0].Content.Parts {
		if part.FunctionCall != nil {
			functionCalls = append(functionCalls, part.FunctionCall)
			fmt.Fprintf(w, "Model suggests to call the function %q with args: %v\n", part.FunctionCall.Name, part.FunctionCall.Args)
		}
	}

	if len(functionCalls) == 0 {
		return errors.New("got no function call suggestions from model")
	}

	// Append the model's tool call request to the conversation history.
	contents = append(contents, resp.Candidates[0].Content)

	// Simulate external API responses. The SDK now directly accepts map[string]any.
	mockAPIResp1 := map[string]any{
		"location":         "New Delhi",
		"temperature":      "42",
		"temperature_unit": "C",
		"description":      "Hot and humid",
		"humidity":         "65",
	}

	mockAPIResp2 := map[string]any{
		"location":         "San Francisco",
		"temperature":      "36",
		"temperature_unit": "F",
		"description":      "Cold and cloudy",
		"humidity":         "N/A",
	}

	// Bundle the API responses into a single Content block as Parts.
	funcRespContent := &genai.Content{
		Role: "user",
		Parts: []*genai.Part{
			{
				FunctionResponse: &genai.FunctionResponse{
					Name:     funcName,
					Response: mockAPIResp1,
				},
			},
			{
				FunctionResponse: &genai.FunctionResponse{
					Name:     funcName,
					Response: mockAPIResp2,
				},
			},
		},
	}

	// Append the tool response to the conversation history
	contents = append(contents, funcRespContent)

	// Final API call: The model synthesizes the tool results into a natural language response.
	resp, err = client.Models.GenerateContent(ctx, modelName, contents, config)
	if err != nil {
		return fmt.Errorf("failed to generate content: %w", err)
	}

	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil || len(resp.Candidates[0].Content.Parts) == 0 {
		return errors.New("got empty response from model")
	}

	for _, part := range resp.Candidates[0].Content.Parts {
		if part.Text != "" {
			fmt.Fprintln(w, part.Text)
		}
	}

	// Example response:
	// The weather in New Delhi is hot and humid with a temperature of 42 degrees Celsius. The weather in San Francisco is ...

	return nil
}
```

## 多模態函式回應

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

對於 Gemini 3 及更新的模型，您可以在傳送給模型的函式回應部分中納入多模態內容。模型可以在下一個輪次中處理這些多模態內容，產生資訊更充分的回應。函式回應中的多模態內容支援下列 MIME 類型：

- **圖片**：`image/png`、`image/jpeg`、`image/webp`
- **文件**：`application/pdf`、`text/plain`

若要在函式回應中納入多模態資料，請將它作為一或多個部分，嵌套在 `functionResponse` 部分內。每個多模態部分都必須包含 `inlineData` 或 `fileData`。如果您從結構化 `response` 欄位中參照多模態部分，它必須包含唯一的 `displayName`。

您也可以使用 JSON 參照格式
`{"$ref": "<displayName>"}`，從 `functionResponse` 部分的結構化 `response`
欄位中參照多模態部分。模型在處理回應時，會以多模態內容取代該參照。每個 `displayName` 在結構化 `response` 欄位中只能被參照一次。

下列範例示範一則包含名為 `get_image` 之函式的
`functionResponse` 訊息，以及一個包含圖片資料的嵌套部分。
`functionResponse` 的 `response` 欄位參照了這個圖片部分：

### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

# This is a manual, two turn multimodal function calling workflow:

# 1. Define the function tool
get_image_declaration = types.FunctionDeclaration(
  name="get_image",
  description="Retrieves the image file reference for a specific order item.",
  parameters={
      "type": "object",
      "properties": {
          "item_name": {
              "type": "string",
              "description": "The name or description of the item ordered (e.g., 'green shirt')."
          }
      },
      "required": ["item_name"],
  },
)
tool_config = types.Tool(function_declarations=[get_image_declaration])

# 2. Send a message that triggers the tool
prompt = "Show me the green shirt I ordered last month."
response_1 = client.models.generate_content(
  model="gemini-3.5-flash",
  contents=[prompt],
  config=types.GenerateContentConfig(
      tools=[tool_config],
  )
)

# 3. Handle the function call
function_call = response_1.function_calls[0]
requested_item = function_call.args["item_name"]
print(f"Model wants to call: {function_call.name}")

# Execute your tool (e.g., call an API)
# (This is a mock response for the example)
print(f"Calling external tool for: {requested_item}")

function_response_data = {
  "image_ref": {"$ref": "dress.jpg"},
}

function_response_multimodal_data = types.FunctionResponsePart(
  file_data=types.FunctionResponseFileData(
    mime_type="image/png",
    display_name="dress.jpg",
    file_uri="gs://cloud-samples-data/generative-ai/image/dress.jpg",
  )
)

# 4. Send the tool's result back
# Append this turn's messages to history for a final response.
history = [
  types.Content(role="user", parts=[types.Part(text=prompt)]),
  response_1.candidates[0].content,
  types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
          name=function_call.name,
          response=function_response_data,
          parts=[function_response_multimodal_data]
        )
    ],
  )
]

response_2 = client.models.generate_content(
  model="gemini-3.5-flash",
  contents=history,
  config=types.GenerateContentConfig(
      tools=[tool_config],
      thinking_config=types.ThinkingConfig(include_thoughts=True)
  ),
)

print(f"\nFinal model response: {response_2.text}")
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# 1. Define the function tool
get_image_tool = {
    "type": "function",
    "name": "get_image",
    "description": "Retrieves the image file reference for a specific order item.",
    "parameters": {
        "type": "object",
        "properties": {
            "item_name": {
                "type": "string",
                "description": "The name or description of the item ordered (e.g., 'green shirt').",
            }
        },
        "required": ["item_name"],
    },
}

# 2. Send a message that triggers the tool
prompt = "Show me the green shirt I ordered last month."
interaction_1 = client.interactions.create(
    model="gemini-3.8-flash",
    input=prompt,
    tools=[get_image_tool],
)

# 3. Handle the function call and send multimodal content in the function result
for step in interaction_1.steps:
    if step.type == "function_call":
        requested_item = step.arguments.get("item_name")
        print(f"Model called: {step.name} for {requested_item}")

        interaction_2 = client.interactions.create(
            model="gemini-3.8-flash",
            previous_interaction_id=interaction_1.id,
            input=[
                {
                    "type": "function_result",
                    "call_id": step.id,
                    "name": step.name,
                    "result": [
                        {
                            "type": "image",
                            "uri": "gs://cloud-samples-data/generative-ai/image/dress.jpg",
                            "mime_type": "image/jpeg",
                        }
                    ],
                }
            ],
        )
        print(f"\nFinal model response: {interaction_2.output_text}")
```

### REST

```json
"contents": [
  ...,
  {
    "role": "user",
    "parts": [
      {
        "functionResponse": {
          "name": "get_image",
          "response": {
            "image_ref": {
              "$ref": "wakeupcat.jpg"
            }
          },
          "parts": [
            {
              "fileData": {
                "displayName": "wakeupcat.jpg",
                "mimeType": "image/jpeg",
                "fileUri": "gs://cloud-samples-data/vision/label/wakeupcat.jpg"
              }
            }
          ]
        }
      }
    ]
  }
]
```

## 串流函式呼叫引數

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

對於 Gemini 3 及更新的模型，您可以要求在函式呼叫引數由模型產生時即串流傳回，而不必等待整組引數產生完畢。這有助於在需要呼叫函式時降低感受到的延遲。

此功能有下列限制：

- 此功能在 `v1` 與 `v1beta1` 兩個 API 版本中皆可用。

> [!NOTE]
> **注意：** Gemini 3.1 Flash-Lite 不支援串流函式呼叫引數。

若要為函式呼叫引數啟用串流，請在呼叫 `streamGenerateContent` 時，將 `toolConfig.functionCallingConfig` 內的
`streamFunctionCallArguments` 設為 `true`。

啟用 `streamFunctionCallArguments` 後，中間回應會包含帶有 `partialArgs` 與 `willContinue` 欄位的
`functionCall` 物件。
`partialArgs` 包含引數在產生過程中的片段，`willContinue` 則表示是否預期還有更多該函式呼叫的片段。

- `partialArgs`：`PartialArg` 物件的陣列，每個物件包含：
  - `jsonPath`：一個 JSONPath 字串，表示此片段在函式參數物件中的路徑。路徑可指向某個引數（例如 `$.location`），或指向引數內部的元素（若該引數是物件，例如 `$.location.latitude`）。
  - 此片段的值，可以是 `numberValue`、`stringValue`、`boolValue` 或 `nullValue`。
  - `willContinue`：`partialArgs` 物件內的布林值。此欄位只有在 `stringValue` 片段以區塊方式串流、且預期該引數還有更多區塊時才為 `true`。
- `willContinue`：`functionCall` 物件內的布林值。若為 `true`，表示在後續的串流回應中預期還有更多整體函式呼叫的 `partialArgs`。若為 `false` 或未出現，則這是目前函式呼叫的最後一個串流回應。

下列範例示範一連串串流的 `generateContent` 區塊，其中單一函式呼叫的引數被串流傳回：

```json
{
  "parts": [
    {
      "functionCall": {
        "name": "controlLight",
        "partialArgs": [
          {
            "jsonPath": "$.brightness",
            "numberValue": 50
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {
        "partialArgs": [
          {
            "jsonPath": "$.colorTemperature",
            "stringValue": "warm",
            "willContinue": true
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {
        "partialArgs": [
          {
            "jsonPath": "$.colorTemperature"
          }
        ],
        "willContinue": true
      }
    }
  ],
  "role": "model"
}
{
  "parts": [
    {
      "functionCall": {}
    }
  ],
  "role": "model"
}
```

下列範例示範針對提示詞「What is difference in
temperature in New Delhi and San Francisco?」，平行函式呼叫的引數可能如何跨多個回應串流傳回：

```json
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "name": "get_current_weather",
          "willContinue": true
        },
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": "New Delhi",
            "willContinue": true
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": ""
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "name": "get_current_weather",
          "willContinue": true
        },
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": "San Francisco",
            "willContinue": true
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
          "partialArgs": [{
            "jsonPath": "$.location",
            "stringValue": ""
          }],
          "willContinue": true
        }
      }]
    }
  }],
}
{
  "candidates": [{
    "content": {
      "role": "model",
      "parts": [{
        "functionCall": {
        }
      }]
    }
  }],
}
```

### Python

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

get_weather_declaration = types.FunctionDeclaration(
  name="get_weather",
  description="Gets the current weather temperature for a given location.",
  parameters={
      "type": "object",
      "properties": {"location": {"type": "string"}},
      "required": ["location"],
  },
)
get_weather_tool = types.Tool(function_declarations=[get_weather_declaration])


for chunk in client.models.generate_content_stream(
  model="gemini-3.5-flash",
  contents="What's the weather in London and New York?",
  config=types.GenerateContentConfig(
      tools=[get_weather_tool],
      tool_config = types.ToolConfig(
          function_calling_config=types.FunctionCallingConfig(
              mode=types.FunctionCallingConfigMode.AUTO,
              stream_function_call_arguments=True,
          )
      ),
  ),
):
  function_call = chunk.function_calls[0]
  if function_call and function_call.name:
      print(f"{function_call.name}")
      print(f"will_continue={function_call.will_continue}")
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

get_weather_tool = {
    "type": "function",
    "name": "get_weather",
    "description": "Gets the current weather temperature for a given location.",
    "parameters": {
        "type": "object",
        "properties": {"location": {"type": "string"}},
        "required": ["location"],
    },
}

stream = client.interactions.create(
    model="gemini-3.8-flash",
    input="What's the weather in London and New York?",
    tools=[get_weather_tool],
    stream=True,
)

for event in stream:
    if event.event_type == "step.start" and event.step:
        if getattr(event.step, "type", None) == "function_call":
            print(f"Calling: {event.step.name}")
    elif event.event_type == "step.delta" and event.delta:
        if getattr(event.delta, "type", None) in ("arguments_delta", "arguments"):
            print(f"  args: {event.delta.arguments}")
        elif getattr(event.delta, "type", None) == "text" and getattr(event.delta, "text", None):
            print(event.delta.text, end="")
```

## 函式呼叫模式

您可以透過設定 `function_calling_config` 內的模式，控制模型如何使用所提供的工具（函式宣告）。

| 模式 | 說明 |
|---|---|
| `AUTO` | 模型的預設行為。模型根據上下文決定要預測函式呼叫，還是以自然語言回應。這是最靈活的模式，建議用於大多數情境。 |
| `VALIDATED` | 模型被限制為只能預測函式呼叫或自然語言，並確保遵循函式結構描述。若未提供 `allowed_function_names`，模型會從所有可用的函式宣告中挑選。若提供了 `allowed_function_names`，模型會從允許的函式集合中挑選。從 Gemini 3 起，此模式也會強制要求必要參數必須存在。 |
| `ANY` | 模型被限制為一律預測一或多個函式呼叫，並確保遵循函式結構描述。若未提供 `allowed_function_names`，模型會從所有可用的函式宣告中挑選。若提供了 `allowed_function_names`，模型會從允許的函式集合中挑選。當您要求每個提示詞都必須得到函式呼叫回應時（若適用），請使用此模式。 |
| `NONE` | 模型被*禁止*進行函式呼叫。這等同於傳送不含任何函式宣告的請求。當您想暫時停用函式呼叫、又不想移除工具定義時，請使用此模式。 |

### 強制函式呼叫

除了讓模型在自然語言回應與函式呼叫之間選擇外，您也可以強制它只能預測函式呼叫。這稱為*強制函式呼叫*。您也可以向模型提供完整的函式宣告集合，但將其回應限制在這些函式的子集內。

下列範例被強制為只能預測 `get_weather` 函式呼叫：

### Python

#### GenerateContent API

```python
response = model.generate_content(
    contents = [
      Content(
        role="user",
          parts=[
              Part.from_text("What is the weather like in Boston?"),
          ],
      )
    ],
    generation_config = GenerationConfig(temperature=0),
    tools = [
      Tool(
        function_declarations=[get_weather_func, some_other_function],
      )
    ],
    tool_config=ToolConfig(
        function_calling_config=ToolConfig.FunctionCallingConfig(
            # ANY mode forces the model to predict only function calls
            mode=ToolConfig.FunctionCallingConfig.Mode.ANY,
            # Allowed function calls to predict when the mode is ANY. If empty, any of
            # the provided function calls will be predicted.
            allowed_function_names=["get_weather"],
        )
    )
)
```

#### Interactions API

```python
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the weather like in Boston?",
    tools=[get_weather_tool, some_other_tool],
    generation_config={
        "tool_choice": {
            "allowed_tools": {
                # "any" mode forces the model to predict only function calls
                "mode": "any",
                # Allowed function calls to predict when the mode is "any". If empty, any of
                # the provided function calls can be predicted.
                "tools": ["get_weather"],
            }
        },
    },
)
```

## 函式結構描述範例

函式宣告與 [OpenAPI schema](https://spec.openapis.org/oas/v3.0.3#schema) 相容。我們支援下列屬性：`type`、`nullable`、`required`、`format`、`description`、`properties`、`items`、`enum`、`anyOf`、`$ref` 與 `$defs`。其餘屬性不受支援。

#### 帶有物件與陣列參數的函式

下列範例使用 Python 字典宣告一個同時接受物件與陣列參數的函式：

#### GenerateContent API

```python
extract_sale_records_func = FunctionDeclaration(
  name="extract_sale_records",
  description="Extract sale records from a document.",
  parameters={
      "type": "object",
      "properties": {
          "records": {
              "type": "array",
              "description": "A list of sale records",
              "items": {
                  "description": "Data for a sale record",
                  "type": "object",
                  "properties": {
                      "id": {"type": "integer", "description": "The unique id of the sale."},
                      "date": {"type": "string", "description": "Date of the sale, in the format of MMDDYY, e.g., 031023"},
                      "total_amount": {"type": "number", "description": "The total amount of the sale."},
                      "customer_name": {"type": "string", "description": "The name of the customer, including first name and last name."},
                      "customer_contact": {"type": "string", "description": "The phone number of the customer, e.g., 650-123-4567."},
                  },
                  "required": ["id", "date", "total_amount"],
              },
          },
      },
      "required": ["records"],
  },
)
```

#### Interactions API

```python
extract_sale_records_tool = {
    "type": "function",
    "name": "extract_sale_records",
    "description": "Extract sale records from a document.",
    "parameters": {
        "type": "object",
        "properties": {
            "records": {
                "type": "array",
                "description": "A list of sale records",
                "items": {
                    "description": "Data for a sale record",
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer", "description": "The unique id of the sale."},
                        "date": {"type": "string", "description": "Date of the sale, in the format of MMDDYY, e.g., 031023"},
                        "total_amount": {"type": "number", "description": "The total amount of the sale."},
                        "customer_name": {"type": "string", "description": "The name of the customer, including first name and last name."},
                        "customer_contact": {"type": "string", "description": "The phone number of the customer, e.g., 650-123-4567."},
                    },
                    "required": ["id", "date", "total_amount"],
                },
            },
        },
        "required": ["records"],
    },
}
```

#### 帶有 enum 參數的函式

下列範例使用 Python 字典宣告一個接受整數 `enum` 參數的函式：

#### GenerateContent API

```python
set_status_func = FunctionDeclaration(
  name="set_status",
  description="set a ticket's status field",
  # Function parameters are specified in JSON schema format
  parameters={
      "type": "object",
      "properties": {
        "status": {
          "type": "integer",
          "enum": [ "10", "20", "30" ],   # Provide integer (or any other type) values as strings.
        }
      },
  },
)
```

#### Interactions API

```python
set_status_tool = {
    "type": "function",
    "name": "set_status",
    "description": "set a ticket's status field",
    # Function parameters are specified in JSON schema format
    "parameters": {
        "type": "object",
        "properties": {
            "status": {
                "type": "integer",
                "enum": ["10", "20", "30"],  # Provide integer (or any other type) values as strings.
            }
        },
    },
}
```

#### 帶有 ref 與 def 的函式

下列 JSON 函式宣告使用 `ref` 與 `defs` 屬性：

#### GenerateContent API

```json
{
  "contents": ...,
  "tools": [
    {
      "function_declarations": [
        {
          "name": "get_customer",
          "description": "Search for a customer by name",
          "parameters": {
            "type": "object",
            "properties": {
              "first_name": { "ref": "#/defs/name" },
              "last_name": { "ref": "#/defs/name" }
            },
            "defs": {
              "name": { "type": "string" }
            }
          }
        }
      ]
    }
  ]
}
```

#### Interactions API

```json
{
  "input": ...,
  "tools": [
    {
      "type": "function",
      "name": "get_customer",
      "description": "Search for a customer by name",
      "parameters": {
        "type": "object",
        "properties": {
          "first_name": { "$ref": "#/$defs/name" },
          "last_name": { "$ref": "#/$defs/name" }
        },
        "$defs": {
          "name": { "type": "string" }
        }
      }
    }
  ]
}
```

請注意下列結構描述使用說明：

- 在 GenerateContent API 的 OpenAPI schema 中，指定 `ref` 與 `defs` 時不要帶 `$` 符號。Interactions API 使用標準 JSON Schema，帶有 `$ref` 與 `$defs`。
- `ref` 必須參照 `defs` 的直接子項；不支援外部參照。
- 嵌套結構描述的最大深度為 32。
- `defs` 中的遞迴深度（自我參照）限制為兩層。

#### 帶有陣列參數的 `from_func`

下列程式碼範例宣告一個將數字陣列相乘的函式，並使用 `from_func` 產生 `FunctionDeclaration` 結構描述。

```python
from typing import List

# Define a function. Could be a local function or you can import the requests library to call an API
def multiply_numbers(numbers: List[int] = [1, 1]) -> int:
  """
  Calculates the product of all numbers in an array.

  Args:
      numbers: An array of numbers to be multiplied.

  Returns:
      The product of all the numbers. If the array is empty, returns 1.
  """

  if not numbers:  # Handle empty array
      return 1

  product = 1
  for num in numbers:
      product *= num

  return product

multiply_number_func = FunctionDeclaration.from_func(multiply_numbers)

"""
multiply_number_func contains the following schema:

{'name': 'multiply_numbers',
  'description': 'Calculates the product of all numbers in an array.',
  'parameters': {'properties': {'numbers': {'items': {'type': 'INTEGER'},
    'description': 'list of numbers',
    'default': [1.0, 1.0],
    'title': 'Numbers',
    'type': 'ARRAY'}},
  'description': 'Calculates the product of all numbers in an array.',
  'title': 'multiply_numbers',
  'property_ordering': ['numbers'],
  'type': 'OBJECT'}}
"""
```

## 函式呼叫的最佳做法

使用函式呼叫時，請遵循下列最佳做法以改善結果：

### 撰寫清楚且詳細的函式名稱、參數說明與指示

- 函式名稱應以字母或底線開頭，且只能包含 a-z、A-Z、0-9、底線、句點或連字號等字元，長度上限為 64。

- 函式與參數的說明務必極其清楚且具體。
  模型依賴這些說明來選擇正確的函式並提供
  適當的引數。例如，`book_flight_ticket` 函式可以有這樣的說明：`book flight tickets after confirming users' specific requirements, such as time, departure, destination, party size and preferred airline`

### 使用強型別參數

如果參數值來自有限集合，請加入 `enum` 欄位，而不是把值集合寫進說明中。如果參數值一律為整數，請將型別設為 `integer`，而非 `number`。

### 工具選擇

雖然模型可以使用任意數量的工具，但提供太多工具會增加選到不正確或次佳工具的風險。為了獲得最佳
結果，請只提供與上下文或工作相關的工具，
理想情況下，作用中的集合上限保持在 10-20 個。如果您的工具總數很多，請考慮根據對話上下文動態選擇工具。

如果您提供通用、低階的工具（例如 `bash`），模型可能更常使用該工具，但準確度較低。如果您提供具體、高階的工具
（例如 `get_weather`），模型能更準確地使用該工具，但該工具可能不那麼常被使用。

### 使用系統指示

使用帶有日期、時間或位置參數的函式時，請在系統指示中納入目前的日期、時間或相關位置資訊（例如城市與國家）。這能為模型提供準確處理請求所需的上下文，即使使用者的提示詞缺少細節也一樣。

### 提示詞工程

為了獲得最佳結果，請在使用者提示詞前加上列細節：

- 給模型的額外上下文，例如 `You are a flight API assistant to help with searching flights based on user preferences.`
- 如何以及何時使用函式的細節或指示，例如 `Don't make assumptions on the departure or destination airports. Always use a future date for the departure or destination time.`
- 在使用者查詢不明確時提出釐清問題的指示，例如 `Ask clarifying questions if not enough information is available.`

### 使用生成設定

對於 temperature 參數，請使用 `0` 或其他低值。這會指示模型產生更有把握的結果，並減少幻覺。

### 使用結構化輸出

函式呼叫可與[結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)搭配使用，讓模型一律預測函式呼叫，或輸出遵循特定結構描述的結果，這樣當模型不產生函式呼叫時，您也能收到格式一致的回應。

### 驗證 API 呼叫

如果模型提議叫用的函式會送出訂單、更新資料庫，或造成其他重大後果，請在執行前先向使用者驗證該函式呼叫。

### 使用思考簽章

為了獲得最佳結果，[思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)應一律與函式呼叫搭配使用。

## 定價

函式呼叫的定價是依據文字輸入與輸出中的字元數計算。詳情請參閱
[Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

此處的文字輸入（提示詞）
指的是目前對話輪次的使用者提示詞、目前對話輪次的函式
宣告，以及對話記錄。對話記錄包括先前對話輪次的查詢、函式
呼叫與函式回應。
Gemini Enterprise Agent Platform 會將對話記錄截斷為 32,000 個字元。

文字輸出（回應）指的是目前對話輪次的函式呼叫與文字回應。

## 函式呼叫的使用案例

您可以將函式呼叫用於下列工作：

| 使用案例 | 範例說明 | 範例連結 |
|---|---|---|
| 與外部 API 整合 | 使用氣象 API 取得天氣資訊 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 與外部 API 整合 | 將地址轉換為經緯度座標 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 與外部 API 整合 | 使用貨幣兌換 API 換算貨幣 | [Codelab](https://codelabs.developers.google.com/codelabs/gemini-function-calling) |
| 建構進階聊天機器人 | 回答顧客關於產品與服務的問題 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 建構進階聊天機器人 | 建立助理，回答關於公司的財務與新聞問題 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/use_case_company_news_and_insights.ipynb) |
| 結構化並控制函式呼叫 | 從原始記錄資料中擷取結構化實體 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/intro_function_calling.ipynb) |
| 結構化並控制函式呼叫 | 從使用者輸入中擷取單一或多個參數 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/function_calling_data_structures.ipynb) |
| 結構化並控制函式呼叫 | 處理函式呼叫中的清單與嵌套資料結構 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/function_calling_data_structures.ipynb) |
| 處理函式呼叫行為 | 處理平行函式呼叫與回應 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/parallel_function_calling.ipynb) |
| 處理函式呼叫行為 | 管理模型可呼叫函式的時機與對象 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/forced_function_calling.ipynb) |
| 以自然語言查詢資料庫 | 將自然語言問題轉換為 BigQuery 的 SQL 查詢 | [範例應用程式](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/gemini/function-calling/sql-talk-app) |
| 多模態函式呼叫 | 使用圖片、影片、音訊與 PDF 作為輸入來觸發函式呼叫 | [筆記本教學](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/function-calling/multimodal_function_calling.ipynb) |

以下是更多使用案例：

- **解讀語音指令**：建立與車內工作對應的函式。例如，您可以建立開啟收音機或啟動空調的函式。將使用者語音指令的音訊檔案傳送給模型，並要求模型將音訊轉換為文字，辨識出使用者想呼叫的函式。

- **根據環境觸發條件自動化工作流程**：建立代表可自動化流程的函式。向模型提供來自環境感測器的資料，要求它解析並處理資料，以判斷是否應啟動一或多個工作流程。例如，模型可以處理倉庫中的溫度資料，並選擇啟動灑水器函式。

- **自動化支援票證的指派**：向模型提供支援票證、記錄與上下文感知規則。要求模型處理所有這些資訊，以判斷票證應指派給誰。呼叫函式，將票證指派給模型建議的人員。

- **從知識庫擷取資訊**：建立可擷取特定主題學術文章並加以摘要的函式。讓模型能回答學術主題相關問題，並為其答案提供引用來源。

## 後續步驟

- 請參閱[函式呼叫的 API 參考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。
