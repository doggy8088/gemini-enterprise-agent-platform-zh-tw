---
title: "Gemini 3.8 Flash"
original_title: "Gemini 3.8 Flash"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-flash"
lastmod: "2026-11-24T18:03:39+00:00"
---

**Gemini 3.8 Flash** 是我們至今最聰明的主力模型，相較於 3.7 Flash，在軟體工程、代理任務，以及專業領域中關鍵的多步驟推理方面都有顯著改進。3.8 Flash 相較於 3.7 Flash 有大幅提升，效能往往接近成本更高的前沿模型。

本文件說明 3.8 Flash 的新功能、它在 Gemini 模型系列中的定位、如何遷移至 3.8 Flash，並提供使用 3.8 Flash 的快速入門。

## 它在 Gemini 系列中的定位為何？

Gemini Flash 系列是 Gemini 3 系列中主要的代理主力模型，彌補了深度推理的 Gemini Pro 模型與高流量的 Gemini Flash-Lite 模型之間的差距，同時提供高 token 效率與多步驟多模態處理能力。

相較於 3.7 Flash，3.8 Flash 提供更好的準確度與更可靠的效能，代價是更高的 token 消耗。不過，3.8 Flash 也透過思考層級提供投入程度控制，讓您可以調節此消耗。在中等思考層級下，您仍可解決複雜的代理任務，同時減少 token 消耗。您也可以針對延遲敏感的任務使用較低的思考層級，完全避免運算額外負擔。

### 模型規格與比較

下表比較 3.8 Flash、3.7 Flash 與 3.1 Pro 的部分規格：

|   | [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) | [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) | [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) |
|---|---|---|---|
| Model ID | `gemini-3.8-flash` | `gemini-3.7-flash` | `gemini-3.1-pro-preview` |
| 推出階段 | GA | GA | Preview |
| 輸入類型 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 | 文字、圖片、音訊、影片 |
| 輸出類型 | 文字 | 文字 | 文字 |
| 上下文視窗 | 1,048,576 | 1,048,576 | 1,048,576 |
| 最大輸出 token 長度 | 65,536 | 65,536 | 65,536 |
| 支援區域 | 全球、多區域、美洲、亞太地區 | 全球、多區域 | 全球 |
| 支援的思考層級 | `LOW`、`MEDIUM`、`HIGH`（預設：`MEDIUM`） | `LOW`、`MEDIUM`、`HIGH`（預設：`MEDIUM`） | `LOW`、`MEDIUM`、`HIGH`（預設：`HIGH`） |
| 主要重點 | 代理工作流程、程式設計、互動式影片理解 | 一般代理工作流程、多步驟編排、程式設計 | 深度推理、高複雜度任務 |

如需支援功能、工具與使用選項的完整清單，請參閱 [3.8 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash)。

## Gemini 3.8 Flash 有哪些新功能？

下表比較 Gemini 3.8 Flash 與 3.7 Flash 之間的標準開發人員評估基準：

| 評估基準 | 3.8 Flash | 3.7 Flash |
|---|---|---|
| Terminal-bench 2.1 | 90.8% | 81.6% |
| SWE-Bench Pro | 61.6% | 60.4% |
| SWE-Atlas | 51.9% | 48.0% |
| τ³-bench Banking | 38.1% | 30.9% |
| CharXiv (Multimodal) | 86.2% | 84.5% |
| GDP.pdf | 35.0% | 34.0% |
| Humanity's Last Exam (HLE) | 45.4% | 45.7% |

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
  model="gemini-3.8-flash",
  contents="How does AI work?",
)
print(response.text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash:generateContent \
-d '{
  "contents": {
    "role": "USER",
    "parts": { "text": "Why is the sky blue?" },
  },
}'
```

## 強制 API 規則與行為慣例

> [!IMPORTANT]
> **重要：**`thinking_level="MINIMAL"` 不適用於 3.8 Flash。明確將 `thinking_level` 設為 `MINIMAL` 將傳回 API 驗證錯誤。有效的設定為 `LOW`、`MEDIUM`（預設）與 `HIGH`。

Gemini 3.8 Flash 嚴格執行下列標準 Gemini 3 系列 API 慣例：

- **已淘汰的取樣參數（`temperature`、`top_k`、`top_p`）**：這些參數會被後端忽略。您可以改用 `thinking_level`（`LOW`、`MEDIUM`、`HIGH`）與 `response_schema` 或 `json_schema` 來控制確定性。
- **不支援的參數（`frequency_penalty`、`presence_penalty`、`candidate_count`）**：傳入 `frequency_penalty`、`presence_penalty` 或 `candidate_count` 將引發主動 API 錯誤。請從舊版用戶端程式碼中移除它們。
- **嚴格函式呼叫規則**：`FunctionResponse` 輪次必須嚴格符合前一個 `FunctionCall` 的 `id`、`name` 與執行次數。

  - **多模態資產**：請務必將多模態資產放在回應酬載中。
  - **格式與工具前文字**：使用 `\n\n` 來格式化行內指令。如果您遇到與工具前文字相關的 `Malformed_Function_Call` 錯誤，請在工具呼叫之前清除前導註解。
  - 若要在工具呼叫之前傳遞中間工作筆記或狀態更新，請將它們包裝在專用的 `update()` 函式呼叫中，而不是發出原始 XML 或文字：

    ```json
    {
      "name": "update",
      "description": "Update working notes before tool execution",
      "parameters": {
        "type": "OBJECT",
        "properties": {
          "previous_step": {"type": "STRING"},
          "plan": {"type": "STRING"},
          "next_step": {"type": "STRING"}
        },
        "required": ["previous_step", "plan", "next_step"]
      }
    }
    ```
- **聊天順序驗證**：

  - 記錄酬載不能以「`model`」角色輪次結尾。
  - 不支援預填的模型輪次，升級時必須移除。
  - 對話記錄中的空白輪次會自動被捨棄，或將產生驗證錯誤。

從 3.7 Flash 或 3.6 Flash 遷移至 3.8 Flash

若要從 3.7 Flash 或 3.6 Flash 遷移至 3.8 Flash，請執行下列步驟：

1. **更新模型 ID**：將 API 呼叫中的模型字串改為 `gemini-3.8-flash`。
2. **替換推理預算參數**：將整數 `thinking_budget` 設定替換為字串列舉 `thinking_level`，並設為下列其中一個值：
   - `HIGH`：建議用於密集的視覺 QA、瞬間動作偵測（運動、剪輯），或跨越 60 分鐘以上影片的多步驟推理。
   - `MEDIUM`：預設思考層級。此層級為一般影片問答、講座摘要與片段擷取提供最佳平衡。
   - `LOW`：建議用於快速且以逐字稿為重點的搜尋，或基本中繼資料擷取等任務。
3. **移除已淘汰與不支援的參數**：
   - 移除 `temperature`、`top_p` 與 `top_k`。
   - 移除 `candidate_count`、`frequency_penalty` 與 `presence_penalty`。
   - 從對話記錄中移除任何預填的模型輪次。

## 開發人員摘要檢查清單

目標模型 ID：`gemini-3.8-flash` 使用 `thinking_level`（預設為 `MEDIUM`；有效值：`LOW`、`MEDIUM`、`HIGH`），而不是已淘汰的 `thinking_budget` 或 `temperature` 欄位。此模型不支援 `MINIMAL`。請移除下列不支援的參數：`frequency_penalty`、`presence_penalty`、`candidate_count`、`temperature`、`top_p` 與 `top_k`。從多輪聊天請求記錄中移除任何預填的模型輪次。確保嚴格的 `FunctionResponse` 比對（`id` 或 `call_id` 與 `name`），並以 `\n\n` 格式化工具前指令。

## 其他資源

- [Gemini 3.8 Flash 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [入門筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_3_8_flash.ipynb)
