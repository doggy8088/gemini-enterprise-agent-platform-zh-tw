---
title: "Gemini 3.6 Flash"
original_title: "Gemini 3.6 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-6-flash"
lastmod: "2026-11-24T18:06:26+00:00"
---

**Gemini 3.6 Flash** 是 Gemini 3 系列中高速且具成本效益的強大模型。此模型旨在提供接近 Pro 等級的代理能力，同時不犧牲效能與價值，現已正式推出（GA），供使用 [Gemini API](https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash) 的開發人員，以及使用 [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) 的企業使用。

本文件說明 3.6 Flash 的新功能、它在 Gemini 模型系列中的定位、如何遷移至 3.6 Flash，並提供使用 3.6 Flash 的快速入門。

## 它在 Gemini 系列中的定位為何？

Gemini 3.6 Flash 是 Gemini 3 系列中主要的代理主力模型。它彌補了深度推理的 Gemini Pro 模型與高流量的 Gemini Flash-Lite 模型之間的差距。與 Gemini 3.5 Flash 相比，3.6 Flash 在多步驟工具編排、全端程式碼重構與視覺推理方面提供顯著更高的品質，同時使用更少的 token 與推理輪次。它以 Flash 的速度與定價，提供接近 Pro 等級的能力。

### 模型規格與比較

下表比較 3.6 Flash、3.5 Flash 與 3.1 Pro 的部分規格：

|   | [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) | [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) | [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) |
|---|---|---|---|
| Model ID | `gemini-3.6-flash` | `gemini-3.5-flash` | `gemini-3.1-pro-preview` |
| 推出階段 | GA | GA | Preview |
| 輸入類型 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 |
| 輸出類型 | 文字 | 文字 | 文字 |
| 上下文視窗 | 1,048,576 | 1,048,576 | 1,048,576 |
| 最大輸出 token 長度 | 65,536 | 65,536 | 65,536 |
| 支援區域 | 全球、多區域 | 全球、多區域、美洲、歐洲、亞太地區 | 全球 |
| 支援的思考層級 | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH`（預設：`MEDIUM`） | `MINIMAL`、`LOW`、`MEDIUM`、`HIGH`（預設：`MEDIUM`） | `LOW`、`MEDIUM`、`HIGH`（預設：`HIGH`） |
| 主要重點 | 高效率的代理工作流程、多步驟編排與全端程式設計 | 平衡型任務、工具呼叫與中階推理 | 深度推理、高複雜度任務 |

如需支援功能、工具與使用選項的完整清單，請參閱 [3.6 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash)。

## Gemini 3.6 Flash 有哪些新功能？

3.6 Flash 針對多步驟編排、全端程式碼重構與一般推理最佳化，其 token 效率顯著優於前代模型。

### 功能與效能更新

以下是 3.6 Flash 相較於前代模型在功能與效能方面的變更清單：

- **token 與輪次減少**：相較於 3.5 Flash，消耗更少的 token，並以更少的推理步驟與對話輪次完成多步驟工作流程。
- **改進的程式碼產生**：在應用程式建置、原型製作與 IDE 代理環境中，產生更乾淨的程式碼，編譯失敗率與修訂率更低。
- **減少行動偏向**：在不主動修改工作區或過早變更狀態的情況下，解決唯讀診斷任務。
- **多模態與空間推理**：在圖表解讀、視覺藍圖轉換與多元素網頁版面產生方面提供更佳效能。
- **電腦使用支援**：支援作為代理 UI 自動化的內建工具。
- **UI 樣式偏好**：更擅長建立功能性程式碼，不過人類評估人員指出，在前端呈現與視覺版面方面偏好先前的模型。提供明確的設計指南可以緩解此情況。

### 行為與 API 參數變更

以下是 3.6 Flash 相較於前代模型在行為與 API 參數方面的變更清單：

- **步驟簡潔性**：使用的推理步驟比 3.5 Flash 更少。雖然這能降低程式碼重構與工具工作流程的延遲與成本，但對於需要較長迭代鏈的延伸多輪對話後續追蹤，可能會造成過早結束。
- **預先進行程式化檢查**：比 3.5 Flash 更常偏好在變更狀態之前，先執行診斷程式碼指令碼（`execute_code`）來檢查問題。雖然這能提升複雜後端重構的診斷準確度，但對於先前版本會直接產生程式碼的簡單前端網頁與指令碼任務，偶爾可能會導致執行額外的探索性檢查步驟。
- **預設投入程度**：延續 3.5 Flash 引入的中等預設投入層級。
- **不支援取樣覆寫**：不再支援 `temperature`、`top-k` 或 `top-p` 參數的自訂值。設定自訂值將在 API 介面中被忽略。請改用 `thinking_level` 或結構化 JSON 結構定義來控制輸出確定性。
- **頻率與存在懲罰限制**：不再支援這些參數的自訂值。設定它們現在將引發主動 API 錯誤。
- 不支援最後一個輸入輪次角色為「Model」的 API 請求。
- 對話記錄中的空白輪次會被捨棄。
- 無效的思考簽章現在將產生錯誤。
- 嚴格函式呼叫：`FunctionResponse` 必須嚴格符合前一個 `FunctionCall` 的 `id`、`name` 與執行次數。請將行內指令直接附加在函式回應文字中，並以兩個換行字元（`\n\n`）分隔。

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
  model="gemini-3.6-flash",
  contents="How does AI work?",
)
print(response.text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.6-flash:generateContent \
-d '{
  "contents": {
    "role": "USER",
    "parts": { "text": "Why is the sky blue?" },
  },
}'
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

- （建議）指示模型將其工具前筆記放在專用的 `update()` 函式呼叫中，而不是原始文字。詳細實作說明請參閱[下一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-6-flash#wrap-working-notes)。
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

- [Gemini 3.6 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_6_flash.ipynb)
