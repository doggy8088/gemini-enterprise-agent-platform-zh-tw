---
title: "思考簽章"
original_title: "Thought signatures"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures"
lastmod: "2026-12-04T22:39:40+00:00"
---
> [!NOTE]
> 如需查看如何使用思考簽章的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - "Intro to thought signatures"：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fthinking%2Fintro_thought_signatures.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
>   Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/thinking/intro_thought_signatures.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures.ipynb)
> - "Intro to thought signatures with REST API"：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures_rest.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fthinking%2Fintro_thought_signatures_rest.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
>   Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/thinking/intro_thought_signatures_rest.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/thinking/intro_thought_signatures_rest.ipynb)
> - "Using OpenAI libraries with Gemini on Gemini Enterprise Agent Platform"：
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fchat-completions%2Fintro_chat_completions_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
>   Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/chat-completions/intro_chat_completions_api.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/chat-completions/intro_chat_completions_api.ipynb)

思考簽章是模型內部思考過程的加密表示。思考簽章可在多輪與多步驟對話中保留 Gemini 的推理狀態，在使用
[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)時相當實用。回應可在任何內容部分（例如 `text`、`functionCall`）中包含
`thought_signature` 欄位。

Gemini 3 模型對思考簽章實施比先前 Gemini 版本更嚴格的驗證，因為這能提升模型在函式呼叫上的表現。為確保模型在對話的多個輪次之間維持完整上下文，您必須在後續請求中回傳先前回應的思考簽章，即使使用 `MINIMAL` 思考層級也一樣。使用
Gemini 3 模型時，若未回傳必要的思考簽章，模型將回傳 `400` 錯誤。

雖然 Gemini 3 Pro Image 不會強制執行這項驗證，但為確保模型在對話的多個輪次之間維持完整上下文，您仍必須在後續請求中回傳先前回應的思考簽章。若未回傳思考簽章，Gemini 3 Pro Image 不會回傳 `400` 錯誤。與使用 Gemini 3 Pro Image 進行多輪圖片編輯相關的程式碼範例，請參閱
[使用思考簽章進行多輪圖片編輯的範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt#multi-turn-image-editing)。

如果您使用官方 Google Gen AI SDK（Python、Node.js、
Go 或 Java），並使用標準的聊天記錄功能，或將完整的模型回應附加到記錄中，思考簽章會自動處理。

## 為什麼思考簽章很重要？

當思考模型呼叫外部工具時，它會暫停內部推理過程。思考簽章就像一個「存檔狀態」，讓模型在您提供函式結果後能無縫接續其思維鏈。若沒有思考簽章，模型在工具執行階段會「忘記」其具體的推理步驟。回傳簽章可確保：

- **上下文連續性：** 模型保留並可檢查當初決定呼叫該工具的推理步驟。
- **複雜推理：** 支援多步驟工作，讓一個工具的輸出成為下一個工具推理的依據。

## 思考保留

對於 Gemini 3.5 Flash 及後續模型，系統預設會保留先前輪次的思考。服務會在將對話上下文傳給模型之前，保留其中的思考記錄。

傳送對話記錄時，請與先前輪次保持一致：要嘛納入完整上下文（思考、函式呼叫與回應），要嘛完全省略。提供不完整的上下文可能會降低模型表現。

### 來自其他模型的思考簽章

思考簽章僅與產生它們的模型家族與層級相容。例如，Gemini Flash-Lite 模型無法處理 Gemini Flash 或 Gemini Pro 模型產生的思考，較早的模型家族也無法處理較晚的模型家族產生的思考。如果請求包含來自不相容模型的思考簽章，請求仍會成功，但服務會從模型的上下文中省略不相容的思考，並保留可見文字與工具呼叫。

## 限制與上限

在正式環境應用程式中儲存並回傳思考簽章時，請留意下列限制：

- **無到期日或 TTL**：思考簽章不會過期，也沒有平台強制規定的存活時間（TTL）或效期。您可以保留包含思考簽章的對話記錄，並跨工作階段繼續多輪對話。

- **長度可變與承載完整性**：`thought_signature` 欄位沒有固定的位元組或字元上限。其大小會隨該輪次產生的內部推理 token 動態調整，僅受模型 token 上限與整體 API 請求承載上限限制。請將 `thought_signature` 值儲存為長度可變的不透明承載（例如無上限的文字或二進位欄位），不要截斷、分割、合併或修改它們。傳送截斷或損毀的簽章會傳回 `400`（`INVALID_ARGUMENT`）錯誤。

- **對話、模型與專案範圍**：請在同一個對話記錄、模型與 Google Cloud 專案內，原樣回傳思考簽章。修改 `contents` 中較早的輪次、在對話中途變更系統指令或工具宣告，或將簽章傳遞給[不相容的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt#signatures-from-other-models)或專案，會使服務從模型的上下文中省略不符的思考，而非讓請求失敗。不過，在 Gemini 3 及後續模型上，若在目前輪次的 `functionCall` 部分省略必要的 `thought_signature`，會傳回 `400` 錯誤。

- **Gemini 3 及後續模型一律產生**：您無法為 Gemini 3 及後續模型關閉思考或停用 `thought_signature` 的產生。即使將 `thinking_level` 設為 `MINIMAL`，模型仍會產生 `thought_signature` 值，並對函式呼叫強制執行簽章驗證。將 `include_thoughts` 設為 `False` 會從回應中省略人類可讀的[思考摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#thought-summaries)，但 `thought_signature` 欄位仍會傳回。如要在支援的較早模型（Gemini 2.5 Flash 與 Gemini 2.5 Flash-Lite）上關閉思考，請參閱[控制模型思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt#gemini-2-5-and-earlier-models)。

## 輪次與步驟

![使用函式呼叫 (FC) 與函式回應 (FR) 產生最終回應的大型語言模型 (LLM) 多輪對話流程。此過程分為兩個輪次：輪次 1 包含三個步驟。步驟 1：使用者提示詞導向模型 FC1。步驟 2：模型收到 FR1，導向模型 FC2。步驟 3：模型收到 FR2，導向輪次 1 的最終模型文字輸出。輪次 2 以新的使用者提示詞開始，利用輪次 1 的完整上下文產生輪次 2 的最終模型文字輸出。](https://docs.cloud.google.com/static/vertex-ai/images/Gemini3-Graph_16x9_RD1-V01.png) 搭配函式呼叫與回應的多輪對話流程。

在函式呼叫的情境中，務必理解**輪次**與**步驟**之間的差異：

- **輪次**代表一次完整的對話往來，從使用者的提示詞開始，到模型針對該提示詞提供最終的非函式呼叫回應為止。
- **步驟**發生在單一輪次內，當模型叫用某個函式，且需要函式回應才能繼續其推理過程時。如圖所示，如果模型需要依序呼叫多個函式來滿足使用者的請求，單一輪次可包含多個步驟。

## 如何使用思考簽章

處理思考簽章最簡單的方法，是在傳送新請求時，將對話記錄中所有先前訊息的所有
`Part` 都納入，且與模型回傳時完全一致。

如果您未使用 Google Gen AI SDK 之一，或需要修改或裁剪對話記錄，您必須確保思考簽章獲得保留並回傳給模型。

### 使用 Google Gen AI SDK 時（建議）

使用 SDK 的聊天記錄功能，或將先前回應中模型的
`content` 物件附加到下一個請求的 `contents` 時，簽章會自動處理。

下列 Python 範例示範自動處理方式：

```python
from google import genai
from google.genai.types import Content, FunctionDeclaration, GenerateContentConfig, Part, ThinkingConfig, Tool

client = genai.Client()

# 1. Define your tool
get_weather_declaration = FunctionDeclaration(
   name="get_weather",
   description="Gets the current weather temperature for a given location.",
   parameters={
       "type": "object",
       "properties": {"location": {"type": "string"}},
       "required": ["location"],
   },
)
get_weather_tool = Tool(function_declarations=[get_weather_declaration])

# 2. Send a message that triggers the tool
prompt = "What's the weather like in London?"
response = client.models.generate_content(
   model="gemini-3.5-flash",
   contents=prompt,
   config=GenerateContentConfig(
       tools=[get_weather_tool],
       thinking_config=ThinkingConfig(include_thoughts=True)
   ),
)

# 3. Handle the function call
function_call = response.function_calls[0]
location = function_call.args["location"]
print(f"Model wants to call: {function_call.name}")

# Execute your tool (for example, call an API)
# (This is a mock response for the example)
print(f"Calling external tool for: {location}")
function_response_data = {
   "location": location,
   "temperature": "30C",
}

# 4. Send the tool's result back
# Append this turn's messages to history for a final response.
# The `content` object automatically attaches the required thought_signature behind the scenes.
history = [
   Content(role="user", parts=[Part(text=prompt)]),
   response.candidates[0].content, # Signature preserved here
   Content(
     role="tool",
     parts=[
         Part.from_function_response(
             name=function_call.name,
             response=function_response_data,
         )
     ],
   )
]

response_2 = client.models.generate_content(
   model="gemini-3.5-flash",
   contents=history,
   config=GenerateContentConfig(
       tools=[get_weather_tool],
       thinking_config=ThinkingConfig(include_thoughts=True)
   ),
)

# 5. Get the final, natural-language answer
print(f"\nFinal model response: {response_2.text}")
```

### 使用 REST 或手動處理時

如果您直接與 API 互動，必須依下列 Gemini 3 Pro 規則實作簽章處理：

- **函式呼叫**：
  - 如果模型回應包含一或多個 `functionCall` 部分，就必須有 `thought_signature` 才能正確處理。
  - 若單一回應中有*平行*函式呼叫，只有*第一個* `functionCall` 部分會包含 `thought_signature`。
  - 若一個輪次中有跨多個步驟的*依序*函式呼叫，*每個* `functionCall` 部分都會包含 `thought_signature`。
  - **規則**：建構下一個請求時，您必須將包含 `functionCall` 及其 `thought_signature` 的 `part` *完全*依照模型回傳的樣子納入。對於依序（多步驟）函式呼叫，系統會驗證目前輪次中的所有步驟；若目前輪次任一步驟的第一個 `functionCall` 部分缺少必要的 `thought_signature`，將導致 `400` 錯誤。一個輪次始於最近一則非 `functionResponse` 的使用者訊息。
  - 如果模型回傳平行函式呼叫（例如 `FC1+signature`、`FC2`），您的回應必須包含所有函式呼叫，後接所有函式回應（`FC1+signature`、`FC2`、`FR1`、`FR2`）。交錯回應（`FC1+signature`、`FR1`、`FC2`、`FR2`）將導致 `400` 錯誤。`functionResponse` 部分的回傳順序必須與對應 `functionCall` 部分相同。API 會依 `id`（若在 `v1beta1` 中提供）或依 `name` 及 `parts` 陣列中的先後順序，將平行函式回應與函式呼叫配對。
  - 在少數情況下，您需要提供並非由 API 產生、因此沒有對應思考簽章的 `functionCall` 部分（例如，從不包含思考簽章的模型轉移記錄時）。您可以將 `thought_signature` 設為 `skip_thought_signature_validator`，但這應是最後手段，因為它會對模型表現造成負面影響。
- **非函式呼叫**：
  - 如果模型回應不包含 `functionCall`，它可能會在回應的*最後*一個 `part`（例如最後一個 `text` 部分）中包含 `thought_signature`。
  - **規則**：為了獲得最佳表現，*建議*在下一個請求中納入此簽章，但省略它不會造成錯誤。串流時，此簽章可能會在文字內容為空的部分中回傳，因此請務必解析所有部分，直到模型回傳 `finish_reason` 為止。

請遵循下列規則，確保模型的上下文獲得保留：

- 一律將 `thought_signature` 放在其原始的 `Part` 內回傳給模型。
- 不要將包含簽章的 `Part` 與不含簽章的 `Part` 合併。這會破壞思考的位置上下文。
- 不要合併兩個都包含簽章的 `Part`，因為簽章字串無法合併。

### 依序函式呼叫範例

下列範例示範一個多步驟函式呼叫情境：使用者要求「Check flight status for AA100 and book a taxi if delayed」，這需要完成多項工作。

### REST

下列範例示範如何使用 REST API，在依序函式呼叫工作流程的多個步驟之間處理思考簽章。

##### 輪次 1，步驟 1（使用者請求）

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "check_flight",
          "description": "Gets the current status of a flight",
          "parameters": {
            "type": "object",
            "properties": {
              "flight": {
                "type": "string",
                "description": "The flight number to check"
              }
            },
            "required": [
              "flight"
            ]
          }
        },
        {
          "name": "book_taxi",
          "description": "Book a taxi",
          "parameters": {
            "type": "object",
            "properties": {
              "time": {
                "type": "string",
                "description": "time to book the taxi"
              }
            },
            "required": [
              "time"
            ]
          }
        }
      ]
    }
  ]
}
```

##### 輪次 1，步驟 1（模型回應）

```json
{
"content": {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "check_flight",
              "args": {
                "flight": "AA100"
              }
            },
            "thoughtSignature": "<SIGNATURE_A>"
          }
        ]
  }
}
```

##### 輪次 1，步驟 2（使用者回應 - 傳送工具輸出）

由於這個使用者輪次只包含 `functionResponse`（沒有新的文字），我們仍在輪次 1 中。您必須保留 `<SIGNATURE_A>`。

```json
{
      "role": "user",
      "parts": [
        {
          "text": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
        }
      ]
    },
    {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "check_flight",
              "args": {
                "flight": "AA100"
              }
            },
            "thoughtSignature": "<SIGNATURE_A>"
          }
        ]
      },
      {
        "role": "user",
        "parts": [
          {
            "functionResponse": {
              "name": "check_flight",
              "response": {
                "status": "delayed",
                "departure_time": "12 PM"
                }
              }
            }
        ]
}
```

##### 輪次 1，步驟 2（模型回應）

模型現在根據先前的工具輸出，決定預訂計程車。

```json
{
      "content": {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "book_taxi",
              "args": {
                "time": "10 AM"
              }
            },
            "thoughtSignature": "<SIGNATURE_B>"
          }
        ]
      }
}
```

##### 輪次 1，步驟 3（使用者回應 - 傳送工具輸出）

若要傳送計程車預訂確認，您必須納入此迴圈中*所有*函式呼叫的簽章（`<SIGNATURE_A>` 與 `<SIGNATURE_B>`）。

```json
{
      "role": "user",
      "parts": [
        {
          "text": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
        }
      ]
    },
    {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "check_flight",
              "args": {
                "flight": "AA100"
              }
            },
            "thoughtSignature": "<SIGNATURE_A>"
          }
        ]
      },
      {
        "role": "user",
        "parts": [
          {
            "functionResponse": {
              "name": "check_flight",
              "response": {
                "status": "delayed",
                "departure_time": "12 PM"
              }
              }
            }
        ]
      },
      {
        "role": "model",
        "parts": [
          {
            "functionCall": {
              "name": "book_taxi",
              "args": {
                "time": "10 AM"
              }
            },
            "thoughtSignature": "<SIGNATURE_B>"
          }
        ]
      },
      {
        "role": "user",
        "parts": [
          {
            "functionResponse": {
              "name": "book_taxi",
              "response": {
                "booking_status": "success"
              }
              }
            }
        ]
    }
}
```

### Chat Completions

下列範例示範如何使用 Chat Completions API，在依序函式呼叫工作流程的多個步驟之間處理思考簽章。

##### 輪次 1，步驟 1（使用者請求）

```json
{
  "model": "google/gemini-3.1-pro-preview",
  "messages": [
    {
      "role": "user",
      "content": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "check_flight",
        "description": "Gets the current status of a flight",
        "parameters": {
          "type": "object",
          "properties": {
            "flight": {
              "type": "string",
              "description": "The flight number to check."
            }
          },
          "required": [
            "flight"
          ]
        }
      }
    },
    {
      "type": "function",
      "function": {
        "name": "book_taxi",
        "description": "Book a taxi",
        "parameters": {
          "type": "object",
          "properties": {
            "time": {
              "type": "string",
              "description": "time to book the taxi"
            }
          },
          "required": [
            "time"
          ]
        }
      }
    }
  ]
}
```

##### 輪次 1，步驟 1（模型回應）

```json
{
      "role": "model",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_A>"
              }
            },
            "function": {
              "arguments": "{\"flight\":\"AA100\"}",
              "name": "check_flight"
            },
            "id": "function-call-1",
            "type": "function"
          }
        ]
    }
```

##### 輪次 1，步驟 2（使用者回應 - 傳送工具輸出）

由於這個使用者輪次只包含 `functionResponse`（沒有新的文字），我們仍在輪次 1 中。您必須保留 `<SIGNATURE_A>`。

```json
"messages": [
    {
      "role": "user",
      "content": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
    },
    {
      "role": "model",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_A>"
              }
            },
            "function": {
              "arguments": "{\"flight\":\"AA100\"}",
              "name": "check_flight"
            },
            "id": "function-call-1",
            "type": "function"
          }
        ]
    },
    {
      "role": "tool",
      "name": "check_flight",
      "tool_call_id": "function-call-1",
      "content": "{\"status\":\"delayed\",\"departure_time\":\"12 PM\"}"
    }
  ]
```

##### 輪次 1，步驟 2（模型回應）

模型現在根據先前的工具輸出，決定預訂計程車。

```json
{
"role": "model",
"tool_calls": [
{
"extra_content": {
"google": {
"thought_signature": "<SIGNATURE_B>"
}
            },
            "function": {
              "arguments": "{\"time\":\"10 AM\"}",
              "name": "book_taxi"
            },
            "id": "function-call-2",
            "type": "function"
          }
       ]
}
```

##### 輪次 1，步驟 3（使用者回應 - 傳送工具輸出）

若要傳送計程車預訂確認，您必須納入此迴圈中*所有*函式呼叫的簽章（`<SIGNATURE_A>` 與 `<SIGNATURE_B>`）。

```json
"messages": [
    {
      "role": "user",
      "content": "Check flight status for AA100 and book a taxi 2 hours before if delayed."
    },
    {
      "role": "model",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_A>"
              }
            },
            "function": {
              "arguments": "{\"flight\":\"AA100\"}",
              "name": "check_flight"
            },
            "id": "function-call-1d6a1a61-6f4f-4029-80ce-61586bd86da5",
            "type": "function"
          }
        ]
    },
    {
      "role": "tool",
      "name": "check_flight",
      "tool_call_id": "function-call-1d6a1a61-6f4f-4029-80ce-61586bd86da5",
      "content": "{\"status\":\"delayed\",\"departure_time\":\"12 PM\"}"
    },
    {
      "role": "model",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_B>"
              }
            },
            "function": {
              "arguments": "{\"time\":\"10 AM\"}",
              "name": "book_taxi"
            },
            "id": "function-call-65b325ba-9b40-4003-9535-8c7137b35634",
            "type": "function"
          }
        ]
    },
    {
      "role": "tool",
      "name": "book_taxi",
      "tool_call_id": "function-call-65b325ba-9b40-4003-9535-8c7137b35634",
      "content": "{\"booking_status\":\"success\"}"
    }
  ]
```

### 平行函式呼叫範例

下列範例示範一個平行函式呼叫情境：使用者要求「Check weather in Paris and London」。

### REST

下列範例示範如何使用 REST API，在平行函式呼叫工作流程中處理思考簽章。

##### 輪次 1，步驟 1（使用者請求）

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Check the weather in Paris and London."
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "get_current_temperature",
          "description": "Gets the current temperature for a given location.",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name, e.g. San Francisco"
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

##### 輪次 1，步驟 1（模型回應）

```json
{
  "content": {
    "parts": [
      {
        "functionCall": {
          "name": "get_current_temperature",
          "args": {
            "location": "Paris"
          }
        },
        "thoughtSignature": "<SIGNATURE_A>"
      },
      {
        "functionCall": {
          "name": "get_current_temperature",
          "args": {
            "location": "London"
          }
        }
      }
    ]
  }
}
```

##### 輪次 1，步驟 2（使用者回應 - 傳送工具輸出）

您必須在第一個部分上完全依照收到的樣子保留 `<SIGNATURE_A>`。

```json
[
  {
    "role": "user",
    "parts": [
      {
        "text": "Check the weather in Paris and London."
      }
    ]
  },
  {
    "role": "model",
    "parts": [
      {
        "functionCall": {
          "name": "get_current_temperature",
          "args": {
            "city": "Paris"
          }
        },
        "thought_signature": "<SIGNATURE_A>"
      },
      {
        "functionCall": {
          "name": "get_current_temperature",
          "args": {
            "city": "London"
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
          "name": "get_current_temperature",
          "response": {
            "temp": "15C"
          }
        }
      },
      {
        "functionResponse": {
          "name": "get_current_temperature",
          "response": {
            "temp": "12C"
          }
        }
      }
    ]
  }
]
```

### Chat Completions

下列範例示範如何使用 Chat Completions API，在平行函式呼叫工作流程中處理思考簽章。

##### 輪次 1，步驟 1（使用者請求）

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Check the weather in Paris and London."
        }
      ]
    }
  ],
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": "get_current_temperature",
          "description": "Gets the current temperature for a given location.",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city name, e.g. San Francisco"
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

##### 輪次 1，步驟 1（模型回應）

```json
{
"role": "assistant",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_A>"
              }
            },
            "function": {
              "arguments": "{\"location\":\"Paris\"}",
              "name": "get_current_temperature"
            },
            "id": "function-call-f3b9ecb3-d55f-4076-98c8-b13e9d1c0e01",
            "type": "function"
          },
          {
            "function": {
              "arguments": "{\"location\":\"London\"}",
              "name": "get_current_temperature"
            },
            "id": "function-call-335673ad-913e-42d1-bbf5-387c8ab80f44",
            "type": "function"
          }
        ]
}
```

##### 輪次 1，步驟 2（使用者回應 - 傳送工具輸出）

您必須在第一個部分上完全依照收到的樣子保留 `<SIGNATURE_A>`。

```json
"messages": [
    {
      "role": "user",
      "content": "Check the weather in Paris and London."
    },
    {
      "role": "assistant",
        "tool_calls": [
          {
            "extra_content": {
              "google": {
                "thought_signature": "<SIGNATURE_A>"
              }
            },
            "function": {
              "arguments": "{\"location\":\"Paris\"}",
              "name": "get_current_temperature"
            },
            "id": "function-call-f3b9ecb3-d55f-4076-98c8-b13e9d1c0e01",
            "type": "function"
          },
          {
            "function": {
              "arguments": "{\"location\":\"London\"}",
              "name": "get_current_temperature"
            },
            "id": "function-call-335673ad-913e-42d1-bbf5-387c8ab80f44",
            "type": "function"
          }
        ]
    },
    {
      "role":"tool",
      "name": "get_current_temperature",
      "tool_call_id": "function-call-f3b9ecb3-d55f-4076-98c8-b13e9d1c0e01",
      "content": "{\"temp\":\"15C\"}"
    },
    {
      "role":"tool",
      "name": "get_current_temperature",
      "tool_call_id": "function-call-335673ad-913e-42d1-bbf5-387c8ab80f44",
      "content": "{\"temp\":\"12C\"}"
    }
  ]
```

### 非 `functionCall` `Part` 中的簽章

即使沒有函式呼叫，Gemini 也可能在回應的最後一個 `Part` 中回傳 `thought_signature`。

- **行為：** 模型回傳的最後一個內容 `Part`（`text`、`inlineData` 等）可能包含 `thought_signature`。
- **要求：** *建議*回傳此簽章，以確保模型維持高品質推理，對於複雜的指令遵循或模擬的代理工作流程尤其如此。
- **驗證：** API **不會**對非 `functionCall` 部分中的簽章嚴格執行驗證。省略它們不會收到阻擋性錯誤，但表現可能會下降。

#### 模型回應範例：簽章位於文字部分：

下列範例示範一個在非 `functionCall` `Part` 中包含
`thought_signature` 的模型回應，以及如何在後續請求中處理它。

##### 輪次 1，步驟 1（模型回應）

```json
{
  "role": "model",
  "parts": [
    {
      "text": "I need to calculate the risk. Let me think step-by-step...",
      "thought_signature": "<SIGNATURE_C>" // OPTIONAL (Recommended)
    }
  ]
}
```

##### 輪次 2，步驟 1（使用者）

```json
[
  { "role": "user", "parts": [{ "text": "What is the risk?" }] },
  {
    "role": "model",
    "parts": [
      {
        "text": "I need to calculate the risk. Let me think step-by-step...",
        // If you omit <SIGNATURE_C> here, no error will occur.
      }
    ]
  },
  { "role": "user", "parts": [{ "text": "Summarize it." }] }
]
```

### 使用思考簽章進行多輪圖片編輯的範例

下列範例說明如何在使用 Gemini 3 Pro Image 進行多輪圖片建立與編輯時，擷取並傳遞思考簽章。

#### 輪次 1：取得回應並儲存包含思考簽章的資料

```python
chat = client.chats.create(
   model="gemini-3-pro-image-preview",
   config=types.GenerateContentConfig(
       response_modalities=['TEXT', 'IMAGE']
   )
)
message = "Create an image of a clear perfume bottle sitting on a vanity."
response = chat.send_message(message)
data = b''
for part in response.candidates[0].content.parts:
   if part.text:
       display(Markdown(part.text))
   if part.inline_data:
       data = part.inline_data.data
       display(Image(data=data, width=500))
```

#### 輪次 2：傳遞包含思考簽章的資料

```python
response = chat.send_message(
   message=[
       types.Part.from_bytes(
           data=data,
           mime_type="image/png",
       ),
       "Make the perfume bottle purple and add a vase of hydrangeas next to the bottle.",
   ],
)
for part in response.candidates[0].content.parts:
   if part.text:
       display(Markdown(part.text))
   if part.inline_data:
       display(Image(data=part.inline_data.data, width=500))
```

## 後續步驟

總覽

### [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)


瞭解 Gemini 的思考功能，以及如何設定思考層級。

指南

### [思考提示詞指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/prompting-guide.md.txt)


探索專為 Gemini 思考模型量身打造的提示詞工程技巧與最佳做法。

指南

### [函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)


瞭解如何透過函式呼叫，讓 Gemini 模型在產生回應時使用外部工具。

<br />
