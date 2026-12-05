---
title: "開始使用 Gemini 4"
original_title: "Get Started with Gemini 4"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4"
lastmod: "2026-12-04T21:27:48+00:00"
---

Gemini 4 模型系列包括下列模型：

- **[Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)**
  (`gemini-4-neon`)：以低延遲為代理式工作流程提供高效能程式設計、多步驟推理與多模態理解。

- **[Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)**
  (`gemini-4-hydrogen`)：專為日常程式設計與代理程式工作流程、多模態分析及工具使用中的速度與效率而打造。

- **[Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)**
  (`gemini-4-carbon`)：Google 的前沿模型，擅長在程式設計、金融、法律、網路安全與科學等領域的複雜現實任務中進行深度工作。

- **[Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)**
  (`gemini-4-argon`)：Google 的前沿模型，擅長在程式設計、金融、法律、網路安全與科學等領域的複雜現實任務中進行深度工作。

本指南說明如何發出您的第一個 Gemini 4 請求、介紹 Gemini 4 的新功能，並說明從 Gemini 3.8 Flash 或 Gemini 3.1 Pro 遷移時會有哪些變化。如需各模型的詳細資訊，請參閱 [Gemini 4 Neon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt)、[Gemini 4 Hydrogen 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt)、[Gemini 4 Carbon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt)，以及 [Gemini 4 Argon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt)。

## 快速入門

開始之前，您必須使用 API 金鑰或應用程式預設憑證 (ADC) 向 Gemini Enterprise Agent Platform 進行驗證。如需更多資訊，請參閱 [驗證方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt?usertype=adc#choose_your_authentication_method)。

### 安裝 Google Gen AI SDK

升級至最新的 `google-genai` SDK（Python 需 `>= 2.34.0`，JavaScript/TypeScript 需 `@google/genai >= 2.32.0`）：

```bash
pip install --upgrade "google-genai>=2.34.0"
```

### 設定環境變數

將 <var translate="no">GOOGLE_CLOUD_PROJECT</var> 替換為您的 Google Cloud 專案 ID。Gemini 4 Neon、Gemini 4 Hydrogen 與 Gemini 4 Carbon 可在 `global` 端點以及 `us` 和 `eu` 多區域使用（Gemini 4 Argon 另可在 `europe-west2` 和 `asia-southeast1` 使用）：

```bash
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### 發出您的第一個請求

### Python

```python
from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-hydrogen",  # Or "gemini-4-carbon"
    contents="How does AI work?",
)
print(response.text)
```

### REST

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-4-carbon:generateContent \
-d '{
  "contents": {
    "role": "USER",
    "parts": { "text": "How does AI work?" }
  }
}'
```

## Gemini 4 的新功能

Gemini 4 模型引入了下列功能與 API 變更：

### 統一的輸入與輸出 token 上限

Gemini 4 模型具有統一的 1,048,576 token 上限，同時涵蓋輸入與輸出 tokens（其中輸出包括思考、函式呼叫與最終回應）。輸出最多可使用 1,048,576 個 tokens 減去您的輸入 tokens。依預設，單一同步請求最多產生 65,536 個輸出 tokens（在 Carbon 和 4 Argon 上，非串流的直接 HTTP 請求則為 32,768 個 tokens）。

### 長解碼

當單一回合需要超過 65,536 個輸出 tokens（在 Carbon 和 4 Argon 上，非串流的前景呼叫則為超過 32,768 個 tokens）時，例如形式證明、複雜的數學或科學問題，或多檔案程式碼產生，Gemini 4 模型在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 與 `GenerateContent` (`v1beta1`) 上皆支援最長達 1,048,576 個 tokens（減去您的輸入 tokens）的長解碼。使用最新的 Google Gen AI SDK（Python 的 `google-genai >= 2.34.0`、JavaScript/TypeScript 的 `@google/genai >= 2.32.0`、Go `>= 1.77.0`、Java `>= 1.80.0`），將 `max_output_tokens` 設為大於 65,536（在 Carbon 和 4 Argon 上的非串流呼叫則為大於 32,768），便會自動跨區段跟隨 `continuation_token`，以回傳單一回應或串流。在 Interactions API 上，您也可以使用 `background=true` 執行由伺服器管理的非同步長解碼，或在已儲存（`store=true`）或無狀態（`store=false`）的迴圈中手動串連 `continuation_token`。

> [!NOTE]
> **注意：** **已知問題**：Interactions API 與 `GenerateContent`（`generateContent` 與 `streamGenerateContent`）的長解碼（`continuation_token`）在 Agent Platform 上僅支援 `v1beta1` API（不支援 `v1`）。Google Gen AI SDK 預設使用 `v1beta1`，除非您明確設定 `api_version='v1'`；若直接呼叫 REST，請使用 `/v1beta1/` 端點路徑。

如需程式碼範例、SDK 版本需求與實作規則，請參閱 [Gemini 4 Neon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt#long-decodes)、[Gemini 4 Hydrogen 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt#long-decodes)、[Gemini 4 Carbon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt#long-decodes)，或 [Gemini 4 Argon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt#long-decodes)。

### 思考層級

使用 `thinking_level` 控制模型在回應前進行多少推理。Gemini 4 模型支援 `LOW`、`MEDIUM`（`gemini-4-carbon` 與 `gemini-4-argon` 的預設值），以及 `HIGH`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive`、`gemini-4-hydrogen`、`gemini-4-carbon-cyber-permissive` 與 `gemini-4-argon-cyber-permissive` 的預設值）。`gemini-4-neon`、`gemini-4-neon-cyber-permissive` 與 `gemini-4-hydrogen` 另支援 `XHIGH`，以提供更深的推理深度：

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
    model="gemini-4-carbon",
    contents="Design a lock-free ring buffer in Rust for multi-producer, single-consumer telemetry ingestion.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level=types.ThinkingLevel.HIGH,
        ),
    ),
)
print(response.text)
```

### 隱含式上下文快取

Gemini 4 模型支援針對 4,096 個 tokens 以上共用提示詞前綴的 [隱含式快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)，並預設啟用持久性快取。若要受益於此功能，請將靜態內容（例如程式碼存放區或長文件）放在提示詞的開頭。

### 代理程式影片理解

[代理程式影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#agentic-video-processing) 已正式推出。它預設為關閉：上傳的影片使用 `media_processing="static"`。若要開啟，請將 `media_processing` 設為 `"agentic"`。

### 取樣參數

與 Gemini 3 模型一樣，Gemini 4 模型會忽略 `temperature`、`top_p` 與 `top_k` 的自訂值。若要控制輸出，請使用 `thinking_level` 與結構化輸出（`response_schema`）。

## 從 Gemini 3 模型遷移

從 Gemini 3.8 Flash 遷移到 Gemini 4 Neon 或 Gemini 4 Hydrogen，或從 Gemini 3.1 Pro 遷移到 Gemini 4 Neon、Gemini 4 Carbon 或 Gemini 4 Argon 時，請留意 Gemini 4 模型的下列行為差異：

| 領域 | Gemini 3 模型 | Gemini 4 模型 | 您該怎麼做 |
|---|---|---|---|
| 輸入與輸出 token 上限 | 輸入（1,048,576）與輸出（65,536）上限分開 | 輸入與輸出統一為 1,048,576 token 上限（其中輸出包括思考、函式呼叫與最終回應）；單一請求輸出的預設上限為 65,536 個 tokens（在 Carbon 和 4 Argon 上，非串流的直接 HTTP 請求為 32,768 個 tokens），可使用長解碼擴充至 1,048,576 個 tokens | 將輸入與輸出一起編列預算。升級至最新的 Google Gen AI SDK，並在 Interactions API 或 `GenerateContent` 上，將 `max_output_tokens` 設為大於 65,536（或在自訂迴圈中使用 `background=true` 或 `continuation_token`），以處理超過單一請求上限的輸出。 |
| `thinking_budget` | 對應到思考層級 | 回傳 HTTP `400` 錯誤 | 使用 `thinking_level`。 |
| `thinking_level="MINIMAL"` | 支援 | 回傳 HTTP `400` 錯誤 | 使用 `LOW`。 |
| 明確的上下文快取 | 支援 | 不支援 | 移除 `cached_content` 參照，並將靜態內容（4,096 個 tokens 以上）放在提示詞的開頭。 |
| 多回合與平行 `thought_signature` 處理 | 重複簽章的處理較寬鬆 | 平行回合中只有第一個 `functionCall` 部分帶有 `thought_signature`（在作用中回合省略它，或將它複製到同層級的 `functionCall` 部分，都會回傳 HTTP `400`）；從先前的回合中移除 `thought_signature` 值會降低推理品質，並可能導致 `MALFORMED_FUNCTION_CALL` 完成原因 | 在所有先前的回合中保留 `thought_signature`（`functionCall` 與最終 `text` 部分皆然），並且在平行回合中只將其保留在第一個 `functionCall` 部分。 |
| Token 計費 | 僅一部分 tokens 計費 | 模型處理的每個 token 都計費，包括思考 tokens，以及使用接地時內部工具的系統指令與函式宣告。使用 Google Search 的接地仍依查詢計費。 | 重新檢視您的成本估算。 |

若要從 `gemini-3.8-flash` 或 `gemini-3.1-pro-preview` 遷移，請執行下列操作：

1. 將模型 ID 改為 `gemini-4-neon` 或 `gemini-4-hydrogen`（由 `gemini-3.8-flash` 而來），或改為 `gemini-4-neon`、`gemini-4-carbon` 或 `gemini-4-argon`（由 `gemini-3.1-pro-preview` 而來），並升級 Google Gen AI SDK（Python 的 `google-genai >= 2.34.0`、JavaScript/TypeScript 的 `@google/genai >= 2.32.0`）。

2. 留意統一的 1,048,576 token 輸入與輸出上限，以及 65,536 token 的單一請求輸出上限（在 Carbon 和 4 Argon 上，非串流的前景呼叫為 32,768 個 tokens），或在 Interactions API 或 `GenerateContent` 上為較大的輸出設定 [長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-4.md.txt#long-decodes)。

3. 將 `thinking_budget` 與 `thinking_level="MINIMAL"` 替換為設為 `LOW`、`MEDIUM`、`HIGH` 或 `XHIGH` 的 `thinking_level`（`gemini-4-neon`、`gemini-4-neon-cyber-permissive` 與 `gemini-4-hydrogen` 支援 `XHIGH`）。

4. 移除明確的 `cached_content` 參照。

5. 在所有先前的回合中保留 `thought_signature`（`functionCall` 與最終 `text` 部分皆然），並且在平行工具呼叫回合中，只將其保留在第一個 `functionCall` 部分。

6. 移除沒有效果的 `temperature`、`top_p` 與 `top_k`。

## Gemini 4 Neon for cyber、Gemini 4 Carbon for cyber 與 Gemini 4 Argon Cyber Permissive

Gemini 4 Neon for cyber、Gemini 4 Carbon for cyber 與 Gemini 4 Argon Cyber Permissive 是 Gemini 4 Neon、Gemini 4 Carbon 與 Gemini 4 Argon 針對防禦性網路安全使用情境的版本，透過許可清單提供。如需差異與存取方式，請參閱 [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)、[Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) 與 [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)。

## 後續步驟

- 閱讀 [Gemini 4 Neon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-neon.md.txt)、[Gemini 4 Hydrogen 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-hydrogen.md.txt)、[Gemini 4 Carbon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-carbon.md.txt)，以及 [Gemini 4 Argon 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon.md.txt)。

- 查看 [Gemini 4 Neon 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)、[Gemini 4 Hydrogen 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)、[Gemini 4 Carbon 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) 與 [Gemini 4 Argon 模型頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)，瞭解規格、支援的功能與可用地區。

- 試用 [Intro to Gemini 4 Hydrogen](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_4_hydrogen.ipynb)、[Intro to Gemini 4 Carbon](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_4_carbon.ipynb) 與 [Intro to Gemini 4 Argon](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_gemini_4_argon.ipynb) 筆記本教學。

- 瞭解更多關於 [thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) 的資訊。
