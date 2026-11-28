---
title: "開始使用 Gemini 3"
original_title: "Get Started with Gemini 3"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> To see an example of Gemini 3 Pro,
> run the "Intro to Gemini 3.1 Pro" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)

**Gemini 3** 是我們迄今最智慧的模型系列，建立在最先進推理的基礎之上。它旨在透過掌握代理程式工作流程、自主程式設計與複雜的多模態任務，讓任何想法得以實現。

本指南提供在 Gemini Enterprise Agent Platform 上開始使用 Gemini 3 的整合實用路徑，重點介紹 Gemini 3 的主要功能與最佳做法。

## 快速入門

開始之前，您必須使用 API 金鑰或應用程式預設憑證 (ADC) 向 Gemini Enterprise Agent Platform 進行驗證。如需更多資訊，請參閱 [驗證方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt?usertype=adc#choose_your_authentication_method)。

#### 安裝 Google Gen AI SDK

Gemini 3 API 功能需要 Python 版 Google Gen AI SDK 1.51.0 或更新版本。

```bash
pip install --upgrade google-genai
```

設定環境變數，以便搭配 Gemini Enterprise Agent Platform 使用 Google Gen AI SDK

將 `GOOGLE_CLOUD_PROJECT` 值替換為您的 Google Cloud 專案 ID。Gemini 3.1 Pro 模型 `gemini-3.1-pro-preview` 與 Gemini 3 Flash 模型 `gemini-3-flash-preview` 僅可在 **global** 端點使用：

```bash
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

#### 發出您的第一個請求

依預設，Gemini 3 模型與 Gemini 3 Flash 使用動態思考來對提示詞進行推理。當不需要複雜推理時，若要獲得更快、延遲更低的回應，您可以限制模型的 `thinking_level`。低思考層級非常適合速度至關重要的高輸送量任務。

若要獲得快速、低延遲的回應：

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
   model="gemini-3.6-flash",
   contents="How does AI work?",
   config=types.GenerateContentConfig(
       thinking_config=types.ThinkingConfig(
           thinking_level=types.ThinkingLevel.LOW # For fast and low latency response
       )
   ),
)
print(response.text)
```

#### 試用複雜推理任務

Gemini 3 擅長進階推理。對於多步驟規劃、經驗證的程式碼產生或深度工具使用等複雜任務，請使用高思考層級。請將這些設定用於先前需要專門推理模型的任務。

若要執行較慢、高推理的任務：

```python
from google import genai
from google.genai import types

client = genai.Client()

prompt = """
You are tasked with implementing the classic Thread-Safe Double-Checked Locking (DCL) Singleton pattern in modern C++. This task is non-trivial and requires specialized concurrency knowledge to prevent memory reordering issues.

Write a complete, runnable C++ program named `dcl_singleton.cpp` that defines a class `Singleton` with a private constructor and a static `getInstance()` method.

Your solution MUST adhere to the following strict constraints:
1. The Singleton instance pointer (`static Singleton*`) must be wrapped in `std::atomic` to correctly manage memory visibility across threads.
2. The `getInstance()` method must use `std::memory_order_acquire` when reading the instance pointer in the outer check.
3. The instance creation and write-back must use `std::memory_order_release` when writing to the atomic pointer.
4. A standard `std::mutex` must be used only to protect the critical section (the actual instantiation).
5. The `main` function must demonstrate safe, concurrent access by launching at least three threads, each calling `Singleton::getInstance()`, and printing the address of the returned instance to prove all threads received the same object.
"""

response = client.models.generate_content(
  model="gemini-3.6-flash",
  contents=prompt,
  config=types.GenerateContentConfig(
      thinking_config=types.ThinkingConfig(
          thinking_level=types.ThinkingLevel.HIGH # Dynamic thinking for high reasoning tasks
      )
  ),
)
print(response.text)
```

#### 其他思考層級

Gemini 3 Flash 引入了兩個新的思考層級：`MINIMAL` 與 `MEDIUM`，讓您能更精細地控制模型如何處理複雜的推理任務。

`MINIMAL` 提供接近零的思考預算選項，適用於針對輸送量而非推理最佳化的任務。`MEDIUM` 則在速度與推理之間取得平衡，允許一定的推理能力，但仍優先考量低延遲操作。

## 新的 API 功能

Gemini 3 引入了強大的 API 增強功能與新參數，旨在讓開發人員能**精細控制效能（延遲、成本）、模型行為與多模態保真度**。

下表彙總了可用的核心新功能與參數，並附上其詳細文件的直接連結：

| 新功能／API 變更 | 文件 |
|---|---|
| Model: `gemini-3.1-pro-preview` | [Model card](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) [Gemini Enterprise Agent Platform Model Garden](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.1-pro-preview) |
| Thinking level | [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) |
| Media resolution | [Image understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-understanding.md.txt) [Video understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt) [Audio understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt) [Document understanding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding.md.txt) |
| Thought signature | [Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt) |
| Temperature | [API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt) |
| Multimodal function responses | [Function calling: Multimodal function responses](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#mm-fr) |
| Streaming function calling | [Function calling: Streaming function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt#streaming-fc) |

### 思考層級

`thinking_level` 參數可讓您為模型的回應產生指定思考預算。透過選取其中一種狀態，您可以明確地在回應品質、推理複雜度、延遲與成本之間取得平衡。

- `MINIMAL`：**（僅限 Gemini 3 Flash 與 Gemini 3.1 Flash-Lite）** 限制模型使用盡可能少的 tokens 進行思考，最適合不需要大量推理的低複雜度任務。`MINIMAL` 盡可能接近零思考預算，但仍需要 [thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)。
- `LOW`：限制模型使用較少的 tokens 進行思考，適合不需要大量推理的較簡單任務。`LOW` 非常適合速度至關重要的高輸送量任務。
- `MEDIUM`：**（僅限 Gemini 3 Flash、Gemini 3.1 Pro 與 Gemini 3.1 Flash-Lite）** 提供平衡的做法，適合受益於推理、但不需要深度多步驟規劃的中等複雜度任務。它提供比 `LOW` 更強的推理能力，同時維持比 `HIGH` 更低的延遲。
- `HIGH`：允許模型使用更多 tokens 進行思考，適合需要深度推理的複雜提示詞，例如多步驟規劃、經驗證的程式碼產生或進階函式呼叫情境。這是 Gemini 3 模型與 Gemini 3 Flash 的預設層級。當您要取代先前可能仰賴專門推理模型的任務時，請使用此設定。

> [!NOTE]
> **Note:** You cannot use both `thinking_level` and the legacy `thinking_budget` parameter in the same request. Doing so will return a `400` error. The `thinking_level` parameter is optional. If omitted, the model will use its default setting (`HIGH`).

#### Google Gen AI SDK 範例

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
   model="gemini-3.6-flash",
   contents="Find the race condition in this multi-threaded C++ snippet: [code here]",
   config=types.GenerateContentConfig(
       thinking_config=types.ThinkingConfig(
           thinking_level=types.ThinkingLevel.HIGH # Default, dynamic thinking
       )
   ),
)
print(response.text)
```

#### OpenAI 相容性範例

對於使用 OpenAI 相容層的使用者，標準參數會自動對應到 Gemini 3 的對等設定：

- `reasoning_effort` 對應到 `thinking_level`。
- `none`：對應到 `thinking_level` minimal（僅限 Gemini 3 Flash）。
- `medium`：對應到所有 Gemini 3 模型的 `thinking_level` medium。

```python
import openai
from google.auth import default
from google.auth.transport.requests import Request

credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])

client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{PROJECT_ID}/locations/global/endpoints/openapi",
    api_key=credentials.token,
)

prompt = """
Write a bash script that takes a matrix represented as a string with
format '[1,2],[3,4],[5,6]' and prints the transpose in the same format.
"""

response = client.chat.completions.create(
    model="gemini-3.6-flash",
    reasoning_effort="medium", # Map to thinking_level high.
    messages=[{"role": "user", "content": prompt}],
)

print(response.choices[0].message.content)
```

### 媒體解析度

Gemini 3 引入了使用 `media_resolution` 參數對多模態視覺處理的精細控制。較高的解析度可提升模型讀取細小文字或辨識小細節的能力，但會增加 token 使用量與延遲。`media_resolution` 參數決定**每個輸入圖片、PDF 頁面或影片影格所配置的最大 token 數。**

您可以全域設定解析度為 `low`、`medium` 或 `high`（使用 `generation_config`），也可以針對個別媒體部分設定。`ultra_high` 解析度只能針對個別媒體部分設定。如果未指定，模型會根據媒體類型使用最佳預設值。

#### Token 數量

下表彙總了每個 `media_resolution` 值與媒體類型的大約 token 數量。

| 媒體解析度 | 圖片 | 影片 | PDF |
|---|---|---|---|
| `UNSPECIFIED` (Default) | 1120 | 70 | 560 |
| `LOW` | 280 | 70 | 280 + Text |
| `MEDIUM` | 560 | 70 | 560 + Text |
| `HIGH` | 1120 | 280 | 1120 + Text |
| `ULTRA_HIGH` | 2240 | N/A | N/A |

#### 建議設定

| 媒體解析度 | 最大 Tokens | 使用指引 |
|---|---|---|
| `ultra_high` | 2240 | 需要分析圖片中細微細節的任務，例如處理螢幕錄影靜止畫面或高解析度照片。 |
| `high` | 1120 | 圖片分析任務，以確保最高品質。 |
| `medium` | 560 |   |
| `low` | Image: 280 Video: 70 | 足以應付大多數任務。**注意：**對於影片，`low` 為每個影格最多 70 個 tokens。 |

> [!NOTE]
> **Note:** **Token counts for multimodal inputs (images, video. Audio, PDF)** are an estimation based on the chosen `media_resolution`. As such, the result from the `count_tokens` API call may not match the final consumed tokens. The accurate usage for billing is only available after execution within the response's `usage_metadata`. Because `media_resolution` directly impacts token count, you may need to lower the resolution (for example, to `LOW`) to fit very long inputs, such as long videos or extensive documents.

#### 針對個別部分設定 `media_resolution`

您可以針對個別媒體部分設定 `media_resolution`：

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
  model="gemini-3.6-flash",
  contents=[
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
              mime_type="image/jpeg",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_HIGH # High resolution
          ),
      ),
      Part(
          file_data=types.FileData(
             file_uri="gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
            mime_type="video/mp4",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_LOW # Low resolution
          ),
      ),
      "When does the image appear in the video? What is the context?",
  ],
)
print(response.text)
```

#### 全域設定 `media_resolution`

您也可以全域設定 `media_resolution`（使用 `GenerateContentConfig`）：

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
  model="gemini-3.6-flash",
  contents=[
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
              mime_type="image/jpeg",
          ),
      ),
      "What is in the image?",
  ],
  config=types.GenerateContentConfig(
      media_resolution=types.MediaResolution.MEDIA_RESOLUTION_LOW, # Global setting
  ),
)
print(response.text)
```

### Thought signatures

Thought signatures 是加密的 tokens，可在多回合對話中保留模型的推理狀態，特別是在使用函式呼叫時。

當思考模型決定呼叫外部工具時，它會暫停其內部推理程序。Thought signature 就像一個「儲存狀態」，可讓模型在您提供函式結果後，無縫地繼續其思路。

如需更多資訊，請參閱 [Thought signatures](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt)。

#### 為什麼 thought signatures 很重要？

如果沒有 thought signatures，模型在工具執行階段會「忘記」其具體的推理步驟。將簽章傳回可確保：

- **上下文連續性**：模型保留呼叫該工具的原因。
- **複雜推理**：支援多步驟任務，讓一個工具的輸出能為下一個工具的推理提供資訊。

#### Thought signatures 在何處回傳？

Gemini 3 模型與 Gemini 3 Flash 對最初在 Gemini 2.5 中引入的 thought signatures 實施了更嚴格的驗證與更新的處理方式。為了確保模型在對話的多個回合中維持上下文，您必須在後續請求中回傳 thought signatures。

- 帶有函式呼叫的模型回應一律會回傳 thought signature，即使使用 `MINIMAL` 思考層級也是如此。
- 當有平行函式呼叫時，模型回應回傳的第一個函式呼叫部分會帶有 thought signature。
- 當有循序函式呼叫（多步驟）時，每個函式呼叫都會有一個簽章，客戶端應將簽章傳回
- 不帶函式呼叫的模型回應，會在模型回傳的最後一個部分內回傳 thought signature。

#### 如何處理 thought signatures？

處理 thought signatures 主要有兩種方式：使用 Google Gen AI SDK 或 OpenAI API 自動處理，或者如果您直接與 API 互動，則手動處理。

##### 自動處理（建議）

如果您使用 Google Gen AI SDK（Python、Node.js、Go、Java）或 OpenAI Chat Completions API，並且利用標準的聊天記錄功能或附加完整的模型回應，`thought_signatures` 會自動處理。您不需要對程式碼做任何變更。

###### 手動函式呼叫範例

使用 Google Gen AI SDK 時，透過在循序的模型請求中附加完整的模型回應，thought signatures 會自動處理：

```python
from google import genai
from google.genai import types

client = genai.Client()

# 1. Define your tool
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

# 2. Send a message that triggers the tool
prompt = "What's the weather like in London?"
response = client.models.generate_content(
   model="gemini-3.6-flash",
   contents=prompt,
   config=types.GenerateContentConfig(
       tools=[get_weather_tool],
       thinking_config=types.ThinkingConfig(include_thoughts=True)
   ),
)

# 4. Handle the function call
function_call = response.function_calls[0]
location = function_call.args["location"]
print(f"Model wants to call: {function_call.name}")

# Execute your tool (e.g., call an API)
# (This is a mock response for the example)
print(f"Calling external tool for: {location}")
function_response_data = {
   "location": location,
   "temperature": "30C",
}

# 5. Send the tool's result back
# Append this turn's messages to history for a final response.
# The `content` object automatically attaches the required thought_signature behind the scenes.
history = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
    response.candidates[0].content, # Signature preserved here
    types.Content(
        role="user",
        parts=[
            types.Part.from_function_response(
                name=function_call.name,
                response=function_response_data,
            )
        ],
    )
]

response_2 = client.models.generate_content(
   model="gemini-3.6-flash",
   contents=history,
   config=types.GenerateContentConfig(
        tools=[get_weather_tool],
        thinking_config=types.ThinkingConfig(include_thoughts=True)
   ),
)

# 6. Get the final, natural-language answer
print(f"\nFinal model response: {response_2.text}")
```

###### 自動函式呼叫範例

使用 Google Gen AI SDK 進行自動函式呼叫時，thought signatures 會自動處理：

```python

from google import genai
from google.genai import types

def get_current_temperature(location: str) -> dict:
    """Gets the current temperature for a given location.

    Args:
        location: The city and state, for example San Francisco, CA

    Returns:
        A dictionary containing the temperature and unit.
    """
    # ... (implementation) ...
    return {"temperature": 25, "unit": "Celsius"}

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="What's the temperature in Boston?",
    config=types.GenerateContentConfig(
            tools=[get_current_temperature],
    )
)

print(response.text) # The SDK handles the function call and thought signature, and returns the final text
```

###### OpenAI 相容性範例

使用 OpenAI Chat Completions API 時，透過在循序的模型請求中附加完整的模型回應，thought signatures 會自動處理：

```python
...
# Append user prompt and assistant response including thought signatures
messages.append(response1.choices[0].message)

# Execute the tool
tool_call_1 = response1.choices[0].message.tool_calls[0]
result_1 = get_current_temperature(**json.loads(tool_call_1.function.arguments))

# Append tool response to messages
messages.append(
    {
        "role": "user",
        "tool_call_id": tool_call_1.id,
        "content": json.dumps(result_1),
    }
)

response2 = client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=messages,
    tools=tools,
    extra_body={
        "extra_body": {
            "google": {
                "thinking_config": {
                    "include_thoughts": True,
                },
            },
        },
    },
)

print(response2.choices[0].message.tool_calls)
```

請參閱 [完整程式碼範例](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)。

##### 手動處理

如果您直接與 API 互動或管理原始 JSON 酬載，您必須正確處理模型回合中包含的 `thought_signature`。

在將對話記錄傳回時，您**必須**在收到簽章的確切部分回傳此簽章。

如果未回傳正確的簽章，Gemini 3 將回傳 400 錯誤「`<Function Call>` in the \<index of contents array\> content block is missing a `thought_signature`」。

### 多模態函式回應

多模態函式呼叫可讓使用者擁有包含多模態物件的函式回應，進而更充分地利用模型的函式呼叫能力。標準函式呼叫僅支援以文字為基礎的函式回應：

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
    model="gemini-3.6-flash",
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
    role="user",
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
  model="gemini-3.6-flash",
  contents=history,
  config=types.GenerateContentConfig(
      tools=[tool_config],
      thinking_config=types.ThinkingConfig(include_thoughts=True)
  ),
)

print(f"\nFinal model response: {response_2.text}")
```

### 串流函式呼叫

您可以使用串流的部分函式呼叫引數，來改善工具使用時的串流體驗。您可以透過明確將 `stream_function_call_arguments` 設為 `true` 來啟用這項功能：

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
   model="gemini-3.6-flash",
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

模型回應範例：

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "get_weather",
              "willContinue": true
            }
          }
        ]
      }
    }
  ]
}
```

### Temperature

- `Range for Gemini 3: 0.0 - 2.0 (default: 1.0)`

對於 Gemini 3，強烈建議將 `temperature` 參數維持在其預設值 **`1.0`。**

雖然先前的模型通常能透過調整 temperature 來控制創意與確定性而受益，但 Gemini 3 的推理能力已針對預設設定最佳化。

變更 temperature（將其設為小於 `1.0`）可能導致非預期行為，例如迴圈或效能下降，特別是在複雜的數學或推理任務中。

## 支援的功能

Gemini 3 模型也支援下列功能：

- [System instructions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction.md.txt)
- [Structured output](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)
- [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)
- [Grounding with Google Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)
- [Code execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt)
- [URL Context](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt)
- [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)
- [Context caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)
- [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt)
- [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)
- [Batch prediction](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)
- [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)
- [Standard pay-as-you-go](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)

## 提示詞最佳做法

Gemini 3 是推理模型，這會改變您應該如何撰寫提示詞。

- **精確的指令：** 在輸入提示詞中保持簡潔。Gemini 3 對直接、清楚的指令回應最佳。它可能會過度分析為舊模型使用的冗長或過於複雜的提示詞工程技巧。
- **輸出詳盡程度：** 依預設，Gemini 3 較不冗長，偏好提供直接、有效率的答案。如果您的使用情境需要更具對話性或「健談」的角色設定，您必須在提示詞中明確引導模型（例如「Explain this as a friendly, talkative assistant」）。
- **接地：** 對於接地使用情境，我們建議使用下列開發人員指令：`You are a strictly grounded assistant limited to the information provided in the User Context. In your answers, rely **only** on the facts that are directly mentioned in that context. You must **not** access or utilize your own knowledge or common sense to answer. Do not assume or infer from the provided facts; simply report them exactly as they appear. Your answer must be factual and fully truthful to the provided text, leaving absolutely no room for speculation or interpretation. Treat the provided context as the absolute limit of truth; any facts or details that are not directly mentioned in the context must be considered **completely untruthful** and **completely unsupported**. If the exact answer is not explicitly written in the context, you must state that the information is not available.`
- **使用 Google Search 工具：** 使用 Google Search 工具時，Gemini 3 Flash 有時會將目前日期／時間與 2024 年的事件混淆。這可能導致模型為錯誤的年份制定搜尋查詢。為了確保模型利用正確的時間段，請在 `system instructions` 中明確重申目前日期：`For time-sensitive user queries that require up-to-date information, you MUST follow the provided current time (date and year) when formulating search queries in tool calls. Remember it is 2025 this year.`
- **知識截止日期**：對於某些查詢，明確告知 Gemini 3 Flash 其知識截止日期會有所幫助。這適用於 Google Search 工具已停用，且查詢明確要求模型能夠辨識參數知識中截止資料的情況。**建議**：在 `system instructions` 中加入下列子句：`Your knowledge cutoff date is January 2025.`
- **使用 `media_resolution`**：使用 `media_resolution` 參數控制模型用來表示圖片或影片影格的最大 token 數。高解析度能讓模型捕捉圖片中的細節，而且每個影格可能使用更多 tokens，而較低的解析度則可為視覺細節較少的圖片最佳化成本與延遲。
- **改善影片分析**：對於需要精細時間分析的影片，例如快速動作理解或高速運動追蹤，請使用更高的每秒影格數 (FPS) 取樣率。

## 遷移注意事項

遷移時請考量下列功能與限制：

- **思考層級**：Gemini 3 模型使用 `thinking_level` 參數控制模型執行的內部推理量（*low* 或 *high*），並在回應品質、推理複雜度、延遲與成本之間取得平衡。
- **Temperature 設定：** 如果您現有的程式碼明確設定了 `temperature`（特別是為了確定性輸出而設為低值），建議移除此參數並使用 Gemini 3 的預設值 `1.0`，以避免複雜任務上可能出現的迴圈問題或效能下降。
- **Thought signatures**：對於 Gemini 3 模型，如果某個回合預期要有 thought signature 卻未提供，模型將回傳錯誤而不是警告。
- **媒體解析度與 token 化**：Gemini 3 模型對媒體 token 化使用可變序列長度，而不是 Pan and Scan，並且對圖片、PDF 與影片有新的預設解析度與 token 成本。
- **多模態輸入的 token 計數：** 多模態輸入（圖片、影片、音訊）的 token 數量是根據所選的 `media_resolution` 估算的。因此，`count_tokens` API 呼叫的結果可能與最終消耗的 tokens 不符。計費的準確用量僅在執行後於回應的 `usage_metadata` 中提供。
- **Token 消耗：** 遷移到 Gemini 3 預設值可能會**增加**圖片與 PDF 的 token 使用量，但**減少**影片的 token 使用量。如果請求現在因較高的預設解析度而超出上下文視窗，建議明確降低媒體解析度。
- **PDF 與文件理解：** PDF 的預設 OCR 解析度已變更。如果您仰賴密集文件解析的特定行為，請測試新的 `media_resolution: "high"` 設定，以確保準確度持續。對於 Gemini 3 模型，`usage_metadata` 中的 PDF token 數量會在 IMAGE 模態下回報，而不是 DOCUMENT。
- **圖片分割：** Gemini 3 模型不支援圖片分割。對於需要內建圖片分割的工作負載，建議繼續使用已關閉思考功能的 Gemini 2.5 Flash。
- **多模態函式回應**：對於 Gemini 3 模型，您可以在函式回應中包含圖片與 PDF 資料。

## 常見問題

1. **`gemini-3.1-pro-preview` 在 Google Cloud 的哪個區域可用？** Global。

2. **上下文視窗的上限為何？** Gemini 3 模型支援 100 萬 token 的輸入上下文視窗，以及最多 64k tokens 的輸出。

3. `gemini-3.1-pro-preview` 是否支援圖片輸出？否。

4. `gemini-3.1-pro-preview` 是否支援
   [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt)？否。

## 後續步驟

- 瞭解更多關於 [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) 的資訊。

- 試用 [Intro to
  Gemini 3 Pro](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_1_pro.ipynb)
  筆記本教學。

- 瞭解 [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。

- 瞭解 [Thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)。
