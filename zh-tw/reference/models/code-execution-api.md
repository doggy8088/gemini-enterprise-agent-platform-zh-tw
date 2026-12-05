---
title: "程式碼執行 API"
original_title: "Code execution API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/code-execution-api"
lastmod: "2026-12-04T00:47:42+00:00"
---

Gemini API 的程式碼執行功能可讓模型產生並執行 Python 程式碼，並從結果中反覆學習，直到得出最終輸出。您可以使用這項程式碼執行功能建構應用程式，從以程式碼為基礎的推理中受益並產生文字輸出。舉例來說，您可以在解方程式或處理文字的應用程式中使用程式碼執行。

Gemini API 將程式碼執行做為工具提供，類似於[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。將程式碼執行新增為工具後，模型會自行決定何時使用。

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

### 限制

- 這項功能不支援檔案 I/O。
- 程式碼執行最多可執行 30 秒，之後會逾時。

## 範例語法

### curl

```bash
PROJECT_ID = myproject
REGION = us-central1
MODEL_ID = gemini-2.0-flash-001

https://${REGION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${REGION}/publishers/google/models/${MODEL_ID}:generateContent \
  -d '{
    "contents": [{
      ...
    }],
    "tools": [{
      "code_execution":  {}
    }]
  }'
```

## 參數清單

實作詳情請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/code-execution-api.md.txt#examples)。

### Python

如要啟用程式碼執行，請在請求中指定程式碼執行 `tool`。

#### `CodeExecution`

執行模型產生的程式碼，並自動將結果傳回模型的工具。另請參閱 [ExecutableCode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/code-execution-api.md.txt#executablecode) 與 [CodeExecutionResult](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/code-execution-api.md.txt#codeexecutionresult)，兩者分別是此工具的輸入與輸出。

#### `Part`

|---|---|
| `executable_code` | Optional: `ExecutableCode` 模型產生且預定執行的程式碼。請參閱程式碼執行 [API]。 |
| `code_execution_result` | Optional: `CodeExecutionResult` 執行 [ExecutableCode] 的結果。請參閱程式碼執行 [API]。 |

#### `ExecutableCode`

|---|---|
| `language` | Required: `string (enum)` 產生的 `code` 支援的程式設計語言。<br />支援的語言：- `PYTHON` |
| `code` | Required: `string` 要執行的程式碼。請參閱程式碼執行 [API]。 |

#### `CodeExecutionResult`

|---|---|
| `outcome` | Required: `string (enum)` 程式碼執行的結果。<br />可能的結果：- 程式碼執行順利完成。(`OUTCOME_OK`) - 程式碼執行已結束，但發生失敗。`stderr` 應包含原因。(`OUTCOME_FAILED`) - 程式碼執行時間過長，已遭取消。可能有或沒有部分輸出。(`OUTCOME_DEADLINE_EXCEEDED`) |
| `output` | Required: `string` 程式碼執行成功時包含 `stdout`，否則包含 `stderr` 或其他說明。請參閱程式碼執行 [API]。 |

## 範例

以下說明如何向模型提交查詢與函式宣告。

### 基本使用案例

### curl

```bash
PROJECT_ID = myproject
REGION = us-central1
MODEL_ID = gemini-2.0-flash-001

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${REGION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${REGION}/publishers/google/models/${MODEL_ID}:generateContent \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Calculate 20th fibonacci number. Then find the nearest palindrome to it."
      }]
    }],
    "tools": [{'codeExecution': {}}],
  }'
```

### Python

```python
from google import genai
from google.genai.types import Tool, ToolCodeExecution, GenerateContentConfig

client = genai.Client()
model_id = "gemini-2.0-flash-001"

code_execution_tool = Tool(
    code_execution=ToolCodeExecution()
)
response = client.models.generate_content(
    model=model_id,
    contents="Calculate 20th fibonacci number. Then find the nearest palindrome to it.",
    config=GenerateContentConfig(
        tools=[code_execution_tool],
        temperature=0,
    ),
)
for part in response.candidates[0].content.parts:
    if part.executable_code:
        print(part.executable_code)
    if part.code_execution_result:
        print(part.code_execution_result)
# Example response:
# code='...' language='PYTHON'
# outcome='OUTCOME_OK' output='The 20th Fibonacci number is: 6765\n'
# code='...' language='PYTHON'
# outcome='OUTCOME_OK' output='Lower Palindrome: 6666\nHigher Palindrome: 6776\nNearest Palindrome to 6765: 6776\n'
```

### 在模型上啟用程式碼執行

如要啟用基本程式碼執行，請參閱[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt#enable_code_execution_on_the_model)。

## 後續步驟

- 進一步瞭解如何[使用 Gemini API 生成內容](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference)。
- 進一步瞭解[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。