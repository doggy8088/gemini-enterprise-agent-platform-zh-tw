---
title: "結構化輸出"
original_title: "Structured Outputs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs"
lastmod: "2026-11-20T00:25:24+00:00"
---

結構化輸出可讓您限制 Claude 模型產生的輸出，使其完全符合特定的 JSON schema。這有助於確保 Claude 模型的回應，始終採用下游應用程式、資料庫與處理管線所需的精確格式。

結構化輸出提供兩項互補的功能，您可以個別使用，也可以在同一個請求中一起使用：

- **JSON 輸出**（`output_config.format`）：將模型的文字回應限制為符合您所提供 schema 的 JSON 物件。當您需要從文字中擷取結構化資料、產生結構化報告或格式化 API 回應時，請使用此功能。
- **嚴格工具使用**（`tools[].strict`）：保證模型傳遞給工具的引數符合工具的 `input_schema`。當您在代理程式工作流程中需要類型安全的函式呼叫時，請使用此功能。

如需更多資訊，請參閱 Anthropic 的 [Building with Claude: Structured Outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) 與 [Strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) 文件。

## 支援的 Anthropic Claude 模型

Gemini Enterprise Agent Platform 支援所有 Anthropic Claude 4.5 及更新版本模型的結構化輸出。

## 控制結構化輸出的存取權

依預設，結構化輸出會被機構政策限制 `constraints/vertexai.allowedPartnerModelFeatures` 停用。若要啟用結構化輸出，您必須將此限制設定為明確允許 `structured_outputs` 功能。

此外，您也可以設定機構政策限制 `constraints/vertexai.allowedModels`，限制對 Claude 模型的存取。

如需設定機構政策限制的詳細說明，請參閱[控制 Model Garden 模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access.md.txt)。

## 傳送結構化輸出請求

若要請求 JSON 輸出，請向發布者模型端點傳送 POST 請求，並在請求主體中加入 `output_config` 參數。`output_config` 參數會指定模型回應必須符合的 JSON schema。

### REST

以下範例示範如何向 Agent Platform API 傳送請求，從非結構化的電子郵件中擷取結構化的聯絡資訊。回應會被限制為一個包含 `name`、`email`、`plan_interest` 與 `demo_requested` 欄位的 JSON 物件。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Anthropic Claude 模型的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs.md.txt#regions)。若要使用全球端點，請參閱[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#global)。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：[支援的 Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs#models)，例如 `claude-opus-4-7`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。您可以指定 `user` 或 `assistant`。第一則訊息必須使用 `user` 角色。Claude 模型以交替的 `user` 與 `assistant` 輪次運作。如果最後一則訊息使用 `assistant` 角色，回應內容會直接從該訊息的內容接續。您可以用這個方式限制模型回應的一部分。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。例如：`Extract the key information from this email: John Smith
  (john@example.com) is interested in our Enterprise plan and wants to
  schedule a demo for next Tuesday at 2pm.`
- <var class="edit" scope="MAX_TOKENS" translate="no">MAX_TOKENS</var>：回應中最多可產生的 token 數量。一個 token 約為 3.5 個字元。100 個 token 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。設為 `true` 可串流回應，設為 `false` 可一次回傳完整回應。結構化輸出通常以 `false` 回傳。

此範例使用下列結構化輸出欄位。各欄位的詳細資訊，請參閱[請求欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs.md.txt#request-fields)一節。

- `output_config`：控制模型回應結構的頂層設定區塊。
- `output_config.format.type`：設為 `json_schema`，可將回應限制為符合所提供 schema 的 JSON 物件。
- `output_config.format.schema`：定義模型回應所需結構的 JSON schema。此 schema 必須符合[支援的 JSON Schema 子集](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```


請求 JSON 主體：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "output_config": {
    "format": {
      "type": "json_schema",
      "schema": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "email": {"type": "string"},
          "plan_interest": {"type": "string"},
          "demo_requested": {"type": "boolean"}
        },
        "required": ["name", "email", "plan_interest", "demo_requested"],
        "additionalProperties": false
      }
    }
  }
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。`content` 區塊的 `text` 欄位包含一個 JSON 字串，符合您在 `output_config` 中指定的 schema。

#### Response

```
{
  "id": "msg_vrtx_01ABcdEFghIJklMNopQRstUV",
  "type": "message",
  "role": "assistant",
  "model": "claude-opus-4-7",
  "content": [
    {
      "type": "text",
      "text": "{\"name\": \"John Smith\", \"email\": \"john@example.com\", \"plan_interest\": \"Enterprise\", \"demo_requested\": true}"
    }
  ],
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 78,
    "output_tokens": 42
  }
}
```

### 請求欄位

下列欄位是 JSON 輸出專屬的。如需其他請求欄位的資訊，請參閱 [Claude messages API 參考文件](https://docs.anthropic.com/claude/reference/messages_post)。

- `output_config`：控制模型回應結構的頂層設定區塊。
- `output_config.format`：輸出的格式定義。僅支援 `json_schema` 類型。
- `output_config.format.type`：要強制採用的輸出格式類型。將此欄位設為 `json_schema`，可將回應限制為 JSON 物件。
- `output_config.format.schema`：定義模型回應所需結構的 JSON schema。結構化輸出支援標準 JSON Schema，但有一些限制，例如要求物件的 `additionalProperties` 必須設為 `false`，且不支援數值或字串長度限制。支援與不支援功能的完整清單，請參閱 Anthropic 的 [JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) 文件。在 schema 中，您通常會指定：

  - `type`：此層級值的 JSON 類型（根 schema 最常用 `object`）。
  - `properties`：欄位名稱對應其類型定義的對照，描述模型必須回傳的每個欄位。
  - `required`：模型必須在回應中包含的屬性名稱清單。
  - `additionalProperties`：布林值，設為 `false` 時，可防止模型加入未在 `properties` 中宣告的任何欄位。

## 使用嚴格工具使用

嚴格工具使用可確保模型傳遞給工具的引數符合工具的 `input_schema`。若未啟用嚴格模式，模型可能會以類型錯誤的引數呼叫工具（例如以 `"2"` 而非 `2`），或遺漏必要欄位，導致您的下游函式中斷，並需要重試邏輯。啟用嚴格模式後，API 會使用文法限制取樣，確保：

- 工具 `name` 始終是您提供的工具之一。
- 工具 `input` 始終符合工具的 `input_schema`。

當您需要驗證工具參數、建置代理程式工作流程、確保類型安全的函式呼叫，或處理具有巢狀屬性的複雜工具時，請使用嚴格工具使用。

若要啟用嚴格工具使用，請在工具定義中將 `"strict": true` 設為頂層欄位，與 `name`、`description` 和 `input_schema` 並列。

### REST

以下範例示範如何向 Agent Platform API 傳送請求，定義一個嚴格的 `get_weather` 工具。模型保證會以 `location` 字串，以及值為 `celsius` 或 `fahrenheit` 的選用 `unit` 來呼叫該工具。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：支援 Anthropic Claude 模型的[區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs.md.txt#regions)。若要使用全球端點，請參閱[指定全球端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#global)。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>：[支援的 Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs#models)，例如 `claude-opus-4-7`。
- <var class="edit" scope="ROLE" translate="no">ROLE</var>：與訊息相關聯的角色。第一則訊息必須使用 `user` 角色。
- <var class="edit" scope="CONTENT" translate="no">CONTENT</var>：`user` 或 `assistant` 訊息的內容，例如文字。例如：`What is the weather in San Francisco?`
- <var class="edit" scope="MAX_TOKENS" translate="no">MAX_TOKENS</var>：回應中最多可產生的 token 數量。一個 token 約為 3.5 個字元。100 個 token 大約相當於 60 到 80 個單字。

  若要較短的回應請指定較低的值，若可能需要較長的回應請指定較高的值。
- <var class="edit" scope="STREAM" translate="no">STREAM</var>：指定是否串流回應的布林值。設為 `true` 可串流回應，設為 `false` 可一次回傳完整回應。

此範例使用下列嚴格工具使用欄位。各欄位的詳細資訊，請參閱[嚴格工具使用欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/structured-outputs.md.txt#strict-tool-use-fields)一節。

- `tools[].strict`：布林值，設為 `true` 時，會為該工具啟用文法限制取樣。模型保證會以符合 `input_schema` 的引數呼叫該工具。
- `tools[].input_schema`：定義模型可傳遞給工具之引數的 JSON schema。當 `strict` 為 `true` 時，此 schema 必須符合與 JSON 輸出的 `output_config` schema 相同的[支援的 JSON Schema 子集](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations)。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict
```


請求 JSON 主體：

```
{
  "anthropic_version": "vertex-2023-10-16",
  "messages": [
    {
      "role": "ROLE",
      "content": "CONTENT"
    }
  ],
  "max_tokens": MAX_TOKENS,
  "stream": STREAM,
  "tools": [
    {
      "name": "get_weather",
      "description": "Get the current weather in a given location",
      "strict": true,
      "input_schema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, for example San Francisco, CA"
          },
          "unit": {
            "type": "string",
            "enum": ["celsius", "fahrenheit"]
          }
        },
        "required": ["location"],
        "additionalProperties": false
      }
    }
  ]
}
```

若要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/anthropic/models/MODEL:rawPredict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。`tool_use` 內容區塊包含一個 `input` 欄位，其鍵與值類型保證符合工具的 `input_schema`。

#### Response

```
{
  "id": "msg_vrtx_01ABcdEFghIJklMNopQRstUV",
  "type": "message",
  "role": "assistant",
  "model": "claude-opus-4-7",
  "content": [
    {
      "type": "tool_use",
      "id": "toolu_vrtx_01TAJCTkxe8HhRoaQ69N4ouP",
      "name": "get_weather",
      "input": {
        "location": "San Francisco, CA",
        "unit": "fahrenheit"
      }
    }
  ],
  "stop_reason": "tool_use",
  "stop_sequence": null,
  "usage": {
    "input_tokens": 412,
    "output_tokens": 64
  }
}
```

### 嚴格工具使用欄位

下列欄位是嚴格工具使用專屬的。如需其他工具定義欄位的資訊，請參閱 Anthropic 的 [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) 文件。

- `tools[].strict`：布林值，設為 `true` 時，會為該工具啟用文法限制取樣。當 `strict` 為 `true` 時，模型的工具輸入會被限制為符合 `input_schema` 中的 schema。預設值為 `false`。
- `tools[].input_schema`：定義模型可傳遞給工具之引數的 JSON schema。當 `strict` 為 `true` 時，此 schema 必須符合與 JSON 輸出相同的 JSON Schema 子集。具體而言，您必須：

  - 在 schema 中的每個物件上，將 `additionalProperties` 設為 `false`。
  - 在 `required` 陣列中列出每個屬性。

  支援與不支援功能的完整清單，請參閱 Anthropic 的 [JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) 文件。
