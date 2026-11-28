---
title: "Gemini 3.5 Flash"
original_title: "Gemini 3.5 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash"
lastmod: "2026-11-24T18:06:12+00:00"
---

**Gemini 3.5 Flash** 是 Gemini 3 系列中高速且具成本效益的強大模型。此模型旨在提供接近 Pro 等級的代理能力，同時不犧牲效能與價值，現已正式推出（GA），供使用 [Gemini API](https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash) 的開發人員，以及使用 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) 的企業使用。

本文件說明 3.5 Flash 的新功能、適用時機、如何遷移至 3.5 Flash，並提供使用 3.5 Flash 的快速入門。

## 它在 Gemini 系列中的定位為何？

下表比較 3.5 Flash、3.1 Pro 與 3.1 Flash-Lite 的部分規格：

|   | [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) | [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) |
|---|---|---|---|
| Model ID | `gemini-3.5-flash` | `gemini-3.1-pro-preview` | `gemini-3.1-flash-lite` |
| 推出階段 | GA | Preview | GA |
| 輸入類型 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 |
| 輸出類型 | 文字 | 文字 | 文字 |
| 上下文視窗 | 1,048,576 | 1,048,576 | 1,048,576 |
| 最大輸出 token 長度 | 65,536 | 65,536 | 65,536 |
| 支援區域 | 全球、多區域、美洲、歐洲、亞太地區 | 全球 | 全球、多區域 |
| 支援的思考層級 | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH`（預設：`MEDIUM`） | `LOW`、`MEDIUM`、`HIGH`（預設：`HIGH`） | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH`（預設：`MINIMAL`） |
| 主要重點 | 平衡型任務、工具呼叫與中階推理 | 深度推理、高複雜度任務 | 高流量、成本敏感與延遲敏感的任務 |

如需支援功能、工具與使用選項的完整清單，請參閱 [3.5 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash)。

### 使用案例分類

代理工作流程的建議策略是採用分層方式，以最佳化品質、速度與成本：

- **Gemini Pro**：保留給需要深度推理的高複雜度認知任務，例如初期根源規劃、複雜問題解決、困難的程式設計與關鍵決策。
- **Gemini Flash**：作為執行任務、工具呼叫與中階推理步驟的主要「主力」模型，在效能與效率之間取得最佳平衡。
- **Gemini Flash-Lite**：部署於速度與成本至關重要的高流量、低延遲前處理與結構性任務，例如意圖路由、資料擷取、標記與分類。

## Gemini 3.5 Flash 有哪些新功能？

Gemini 3.5 Flash 為 Gemini 模型陣容帶來以下變更與改進：

- **持續的前沿效能**：我們最聰明的 Gemini Flash 模型，針對大規模代理與程式設計任務最佳化。
- **代理執行**：大規模的子代理部署、問題解決與快速代理迴圈。
- **改進的程式設計**：反覆的程式設計循環、快速探索與原型製作，可測試替代路徑並動態探索解決方案。
- **長時程**：大規模的多步驟工作流程與工具使用。
- **思考保留**：模型會自動在多輪對話中保留中間推理，無需變更 API。
- **新的預設思考層級**：預設思考層級已從 `HIGH` 改為 `MEDIUM`。
- **改進的 `LOW` 思考**：低思考層級現在針對步驟較少的程式設計與代理任務大幅改進，以較低的延遲與成本提供強大品質。

更多詳情請參閱[主要變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#key-changes)一節。

> [!NOTE]
> **注意：**您可能會注意到回報的 token 數量增加。升級後的基礎架構能準確計算所有請求元件，包括回應結構定義與函式呼叫等複雜中繼資料，這些在先前版本中曾被低估。

## 快速入門

開始之前，您必須使用應用程式預設憑證（ADC）或 API 金鑰向 Agent Platform 進行驗證。詳情請參閱[開始使用 Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start)。

在下列程式碼區塊中，請將 <var label="project ID" translate="no">PROJECT_ID</var> 替換為您的專案 ID。

### 安裝

請確保您使用最新版的 `google-genai` SDK：

```bash
pip install --upgrade google-genai
```

### 基本請求

### Python

```python
from google import genai

client = genai.Client(enterprise=True, project="PROJECT_ID", location="global")

response = client.models.generate_content(
  model="gemini-3.5-flash",
  contents="How does AI work?",
)
print(response.text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent \
-d '{
  "contents": {
    "role": "USER",
    "parts": { "text": "Why is the sky blue?" },
  },
}'
```

## 主要變更

本節進一步說明 Gemini 3.5 Flash 引入的下列變更：

- [新的預設思考層級（`MEDIUM`）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#default-thinking-level)
- [思考保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#thought-preservation)
- [已淘汰：取樣參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#deprecated-sampling-parameters)
- [已淘汰：`thinking_budget`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#deprecated-thinking-budget)

### 新的預設思考層級

Gemini 3 模型的預設思考層級現在是 `MEDIUM`，已從 Gemini 3 Flash 預覽版的 `HIGH` 變更。思考層級 `MEDIUM` 能在各種任務中產生強大成果，同時速度更快、成本效益更高。

支援的思考層級如下：

- **`MINIMAL`**：對大多數查詢而言，相當於「不思考」設定。模型可能會針對程式設計等複雜任務進行極少量的思考。可將聊天或高流量應用程式的延遲降到最低。
- **`LOW`**：以高速與較低成本，為大多數任務提供輕量推理。
- **`MEDIUM`**：（預設）適合大多數需要推理之任務的平衡設定。
- **`HIGH`**：最大化推理以最佳化任務效能。模型產生第一個 token 的時間可能比 `MEDIUM` 設定更長，但輸出會更完整。

例如，在邏輯謎題、數學文字題，或模型需要多步驟推理的棘手情境中使用 `HIGH`：

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
   model="gemini-3.5-flash",
   contents="A farmer has chickens and rabbits. There are 35 heads and 94 legs. How many chickens and how many rabbits does he have? Show your step-by-step logic.",
   config=types.GenerateContentConfig(
       thinking_config=types.ThinkingConfig(
           thinking_level=types.ThinkingLevel.HIGH
       )
   ),
)
print(response.text)
```

`thinking_level` 參數為選用項目。若省略，3.5 Flash 將使用其預設設定（`MEDIUM`）。

> [!NOTE]
> **注意：**`thinking_level` 參數與舊版 `thinking_budget` 參數互斥。在同一個請求中同時使用兩者將傳回 `400` 錯誤。

### 思考保留

模型會自動在多輪對話中保留中間推理。當對話記錄中存在推理上下文時，它會自動延續，進而提升反覆偵錯與程式碼重構等複雜多步驟任務的效能。無需變更 API。

先前輪次的思考現在預設會保留。服務不再於將對話上下文傳遞給模型之前清除思考記錄。

傳送對話記錄時，請與先前輪次保持一致：要嘛包含完整上下文（思考、函式呼叫、回應），要嘛完全省略。部分上下文可能會降低模型效能。

> [!NOTE]
> **注意：**思考保留可能會增加 token 使用量與回應時間。對於簡單、獨立的查詢，在輪次之間清除思考可能會有所幫助。

### 已淘汰：取樣參數

下列取樣參數已不再建議用於 Gemini 3 模型：

- `temperature`
- `top_p`
- `top_k`

模型會自行管理取樣以獲得最佳結果。請從所有請求中移除這些參數。若要確保確定性，請以系統指令為您的特定使用案例定義明確規則。

### 已淘汰：`thinking_budget`

所有 Gemini 3 模型已不再支援原始數值 `thinking_budget` 參數。請改用 `thinking_level` 字串列舉。

```python
# ⚠️ Before (not recommended)
config = types.GenerateContentConfig(
    thinking_config=types.ThinkingConfig(thinking_budget=7500)
)

# ✅ After
config = types.GenerateContentConfig(
    thinking_config=types.ThinkingConfig(thinking_level="MEDIUM")
)
```

## 最佳做法

本節說明使用 3.5 Flash 的下列最佳做法：

- [函式呼叫使用嚴格回應比對](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#strict-response-matching)
- [在函式回應 `parts` 中包含多模態內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#multimodal-content)
- [在函式回應中使用行內指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#inline-instructions)
- [減少不必要的工具呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash.md.txt#reduce-unnecessary-tool-calls)

### 函式呼叫使用嚴格回應比對

回應不符在大多數情況下會導致模型傳回空回應，且 `finish_reason: STOP`。請務必遵循以下慣例：

- **包含 `id`**：每個 `FunctionResponse` 都必須包含對應 `FunctionCall` 的 `id`。
- **比對 `name`**：回應中的 `name` 必須與呼叫中的 `name` 相符。
- **比對數量**：針對收到的每個 `FunctionCall`，恰好傳回一個 `FunctionResponse`。

下列程式碼是正確函式呼叫的範例：

```python
# ✅ Include matching id and name in the function response
final_response = client.models.generate_content(
    model="gemini-3.5-flash",
    config=config,
    contents=[
        *previous_contents,
        response.candidates[0].content,
        types.Content(role="user", parts=[
            types.Part.from_function_response(
                name=tool_call.name,
                response={"result": result},
                id=tool_call.id,
            )
        ]),
    ],
)
```

### 在函式回應 `parts` 中包含多模態內容

在函式回應之外提供圖片，可能會導致思考外洩等非預期模型行為，並造成品質降低。請遵循[函式呼叫簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#mm-fr)中的建議，將多模態內容包含在您傳送給模型的函式回應 parts 中。模型可以在下一輪處理這些多模態內容，產生資訊更充分的回應。

例如：

```python
# ✅ Include multimodal content in the function response
final_response = client.models.generate_content(
    model="gemini-3.5-flash",
    config=config,
    contents=[
        *previous_contents,
        response.candidates[0].content,
        types.Content(role="user", parts=[
            types.Part.from_function_response(
                name=tool_call.name,
                response={
                    "result": "instrument.jpg",
                    "image": base64_image_data,
                },
                id=tool_call.id,
            )
        ]),
    ],
)
```

## 在函式回應中使用行內指令

將平台指令連同函式回應一起作為後續 `parts` 提供，可能會導致思考外洩等非預期模型行為，並造成品質降低。請改為將其附加在函式回應文字的末尾，並以兩個換行字元分隔。

例如：

```python
# ✅ Append inline instructions to the end of the function response separated by two newlines
result_text = f"{json.dumps(result)}\n\n<your inline instructions>"

final_response = client.models.generate_content(
    model="gemini-3.5-flash",
    config=config,
    contents=[
        *previous_contents,
        response.candidates[0].content,
        types.Content(role="user", parts=[
            types.Part.from_function_response(
                name=tool_call.name,
                response={"result": result_text},
                id=tool_call.id,
            )
        ]),
    ],
)
```

### 減少不必要的工具呼叫

如果您遇到工具呼叫過度使用的情況，以下兩種技巧有助於將其降到最低：

1. **降低思考層級**：較高的思考層級會促使模型使用更多工具進行探索與驗證，因此降低層級可以減少工具呼叫。
2. **加入系統指令**：如果調整思考層級後過度使用仍持續，請考慮使用限制工具使用的提示詞。例如：

   ```markdown
   You have a limited action budget of <n> tool calls. Use them efficiently.
   ```

## 從 3.5 Flash 或 3.1 Pro 遷移至 3.6 Flash

若要從 3.5 Flash 或 3.1 Pro 遷移至 3.6 Flash，請執行下列步驟：

1. **更新模型 ID**：將 API 呼叫中的模型字串改為 `gemini-3.6-flash`。
2. **讓程式碼適應新的 Gemini 3 系列 API 規則**：Gemini 3.6 Flash 嚴格執行 Gemini 3 系列所建立的參數規則與 API 慣例：
   - **移除 temperature、top-K 與 top-P**：從您的酬載中移除這些自訂參數。雖然它們不會引發錯誤，但模型會完全忽略它們。請改用 `thinking_level` 參數或 `json_schema` 結構化輸出來控制輸出確定性。
   - **移除頻率與存在懲罰**：移除頻率或存在懲罰的任何自訂設定，以避免您的 API 呼叫引發執行階段錯誤。
   - **確保您的聊天整合不會嘗試模型預填**：檢查您的訊息記錄陣列，確保您的 API 酬載不會以空的使用者輪次或模型輪次結尾。如果記錄陣列中的最後一個物件是「`model`」角色（GenerateContent API）或「`model_output`」類型（Interactions API），請重新組織順序，以避免觸發嚴格的驗證錯誤。
   - **使用 `thinking_level`**：移除已淘汰的 `thinking_budget` 參數實例，改用 `thinking_level`。
   - **執行嚴格的函式呼叫慣例**：`FunctionResponse` 必須嚴格符合前一個 `FunctionCall` 的 `id`、`name` 與執行次數。如果您需要附加行內指令，請將其直接放在函式回應文字中，並以兩個換行字元（`\n\n`）分隔。
3. **考量工作流程的變化**：
   - 如果您的應用程式依賴多輪對話迴圈，請測試您的工作流程，確保模型新的步驟簡潔性不會觸發過早結束。
   - 如果您正在建置前端或基本指令碼代理，請留意由於模型新偏向預先進行程式化檢查，可能出現不必要的探索性 `execute_code` 呼叫。

## 工具前文字需求的因應措施

如果您的提示詞要求模型在進行工具呼叫之前，立即輸出結構化文字（XLM、YAML、Json 等）（例如 `<UPDATE>...</UPDATE>`），工具呼叫偶爾可能會以 `Malformed_Function_Call` 錯誤失敗。您可以使用下列其中一種因應措施來解決此問題：

- （建議）指示模型將其工具前筆記放在專用的 `update()` 函式呼叫中，而不是原始文字。詳細實作說明請參閱[下一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-5-flash#wrap-working-notes)。
- 指示模型將筆記寫成 Markdown 標題（例如 `# UPDATE`、`## PLAN`），而不是結構化文字。
- 不要要求模型在工具呼叫之前輸出文字。

### 建議解決方案：將工作筆記包裝在專用函式呼叫中

不要使用原始指令：

```markdown
Before calling a tool, in every response you MUST first output a single
`<UPDATE>` part as specified, don't skip this part or any of required sub-tags
within `<UPDATE>`.
```

請改用此更新後的指令：

```markdown
Before calling any other tool, in every response you MUST first call `update`
with all required parameters (previous_step, plan, next_step, external).
```

更新客戶請求中所有對舊 `<UPDATE>` XML 格式的參照。然後為 update 函式加入對應的函式宣告：

```json
{
  "name": "update",
  "description": "Update working notes (previous step analysis, plan, next step, external note).",
  "parameters": {
    "type": "OBJECT",
    "properties": {
      "previous_step": {
        "type": "STRING",
        "description": "Key findings and outcomes since the previous step."
      },
      "plan": {
        "type": "STRING",
        "description": "The current status of the plan."
      },
      "next_step": {
        "type": "STRING",
        "description": "Brief explanation of the immediate next action according to the plan."
      },
      "external": {
        "type": "STRING",
        "description": "A short, plain-language note shown to the User about what you are ABOUT TO DO next."
      }
    },
    "required": [
      "previous_step",
      "plan",
      "next_step",
      "external"
    ]
  }
}
```

模型會在同一個步驟中進行兩次呼叫：取代結構化 XML 的 `update()` 呼叫，以及其想要進行的實際函式呼叫。

## 其他資源

- [Gemini 3.5 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_5_flash.ipynb)
