---
title: "與代理程式互動"
original_title: "Interact with Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms"
> in the General Service Terms section of the [Service Specific
> Terms](https://cloud.google.com/terms/service-terms#1), the "Agentic AI Services" terms in the [Service Specific
> Terms](https://cloud.google.com/terms/service-terms#1), and the [Additional Terms for
> Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos). Pre-GA products and features may have
> limited support, and changes to pre-GA products and features may not be
> compatible with other pre-GA versions. For more information, see the [launch stage
> descriptions](https://cloud.google.com/products/#product-launch-stages).
>
> These Pre-GA products are in various stages of internal testing and
> review. As such, **do not use proprietary, sensitive, or other
> confidential data with these products**. These products are available
> to Customers solely for limited testing and evaluation, and you may not use
> them for commercial or production purposes.

> [!NOTE]
> 如要查看與代理程式互動的範例，
> 請在下列任一環境中執行「Introduction to Managed Agents in Python」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/managed-agents/intro_managed_agents_python.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fmanaged-agents%2Fintro_managed_agents_python.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/managed-agents/intro_managed_agents_python.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/managed-agents/intro_managed_agents_python.ipynb)

本指南說明如何使用 **Interactions API**，與 Agent Platform 上 Managed Agents API 中已部署的代理程式互動。您將瞭解如何與使用 **Agents API** 建構的自訂代理程式，以及預先建構的 **Antigravity** 基礎代理程式互動，包括動態設定基礎代理程式。本指南也會說明如何使用環境 ID (`env_id`) 管理與重複使用沙箱環境，以及在互動期間動態覆寫設定，例如 Model Context Protocol (MCP) 伺服器。

如要瞭解這個 API 的詳細資訊，請參閱
[Interaction API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt) 參考
文件。

> [!NOTE]
> **注意：** 預覽期間的模型使用量按標準費率計費。詳情請參閱[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 開始之前

開始與代理程式互動之前，請先設定您的環境：

1. 如果您的代理程式使用 Google Cloud Model Context Protocol (MCP) 工具，請將 MCP Tool User (`roles/mcp.toolUser`) 角色授予您的使用者帳戶及相關服務帳戶。

<br />

## 與 Antigravity 代理程式互動

使用 Agent Platform 上 Managed Agents API 最簡單的方式，就是直接與
第一方 **Antigravity** 基礎代理程式互動。您不需要建立自訂
代理程式資源，可以即時叫用代理程式。

如要發起互動，請指定基礎代理程式目標，例如
`antigravity-preview-05-2026`（或最新的預覽版變體），並請求一個
即時建立的遠端環境：

### REST

### 請求變數

呼叫 API 之前，請替換下列變數：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的互動所在的區域位置。僅支援 `global` 區域。

### HTTP 方法與 URL

```console
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 請求 JSON 主體

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "antigravity-preview-05-2026",
  "environment": {
    "type": "remote"
  },
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Who are you, can you execute python code? Show me an example."
        }
      ]
    }
  ]
}
```

### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "antigravity-preview-05-2026",
      "environment": {"type": "remote"},
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "Who are you, can you execute python code? Show me an example."
                  }
              ]
          }
      ]
  }'
```

### 回應範例

初次互動後，服務會傳回串流回應。
`interaction.complete` 資料中包含的 `interaction.id` 與 `environment_id`，可用於後續呼叫以維持工作階段狀態。
`interaction.id` 用於延續對話記錄，而
`environment_id` 則可重複使用同一個沙箱環境。詳情請參閱[管理工作階段狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt#manage-session-state)。

```json
event: interaction.complete
data: {
  "interaction": {
    "id": "1234567890",
    "status": "completed",
    "usage": {
      "total_tokens": 51132,
      "total_input_tokens": 48984,
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 48984
        }
      ],
      "total_output_tokens": 769,
      "output_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 769
        }
      ],
      "total_thought_tokens": 1379
    },
    "created": "2026-05-15T22:26:05Z",
    "updated": "2026-05-15T22:26:05Z",
    "environment_id": "env_CAE1234567890",
    "object": "interaction"
  },
  "event_type": "interaction.complete"
}
```

### Python

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="antigravity-preview-05-2026",
    input="Who are you, can you execute python code? Show me an example.",
    environment={"type": "remote"},
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

串流回應會產生 `InteractionSSEEvent` 物件。最終的
`interaction.complete` 事件包含 `environment_id` 與互動
`id`，您可以在後續呼叫中重複使用，以維持工作階段狀態
與對話記錄。詳情請參閱
[管理工作階段狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt#manage-session-state)。

### JavaScript

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "antigravity-preview-05-2026",
    input: "Who are you, can you execute python code? Show me an example.",
    environment: { type: "remote" },
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

串流回應會產生事件物件。最終的
`interaction.complete` 事件包含 `environment_id` 與互動
`id`，您可以在後續呼叫中重複使用，以維持工作階段狀態
與對話記錄。詳情請參閱
[管理工作階段狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt#manage-session-state)。

## 與使用 Agents API 建立的自訂代理程式互動

如要與依
[建立與管理代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt)所述方式建立的自訂代理程式互動，您必須使用其代理程式 ID 來指定它。

如要瞭解如何擷取或列出自訂代理程式以找出其
ID，請參閱[列出代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#list-agents)。

> [!NOTE]
> **注意：** 建立自訂代理程式設定時，服務不會預先佈建運算資源。設定本身是作為藍圖使用。服務會在您首次呼叫 Interactions API 時，視需求佈建實際的容器。

### 環境設定與初始化

與自訂代理程式互動時：

- **預設行為**：如果您以預設環境
  [建立代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#create-an-agent)，
  請在請求中指定 `AGENT_ID`。

- **明確定義環境**：如果您在建立代理程式時未定義環境
  設定，就需要在初始互動
  請求的 `environment` 區塊中明確定義
  環境。

  例如：

      "environment": {"type": "remote"}

您可以在初始互動 API 呼叫期間，動態設定沙箱環境中的功能，以符合特定任務需求。例如：

- **使用 Cloud Storage 附加技能**：附加 Cloud Storage 值區，將
  大量資料或持久性檔案目錄載入容器
  檔案系統。

- **使用 Skill Registry 附加技能**：提供自訂工具、
  指令碼或預先封裝的代理程式技能清單，以提供特定功能
  或您的執行階段工作流程。請參閱
  [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt)。

如需環境設定結構清單，以及如何
維持多輪對話狀態的範例，請參閱[使用
環境 ID 管理工作階段狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents#manage-session-state)。

### 將互動傳送至自訂代理程式

指定代理程式 ID，將互動傳送至您的自訂代理程式：

### REST

### 請求變數

呼叫 API 之前，請替換下列變數：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您已註冊代理程式資源的自訂識別碼。如要瞭解如何擷取或列出自訂代理程式以找出其 ID，請參閱[列出代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#list-agents)。

### HTTP 方法與 URL

```console
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 請求 JSON 主體

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "AGENT_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Tell me the name of python packages used for data analysis."
        }
      ]
    }
  ]
}
```

### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "AGENT_ID",
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "Tell me the name of python packages used for data analysis."
                  }
              ]
          }
      ]
  }'
```

### 回應範例

初次互動後，服務會傳回串流回應。
`interaction.complete` 資料中包含的 `interaction.id` 與 `environment_id`，可用於後續呼叫以維持工作階段狀態。
`interaction.id` 用於延續對話記錄，而
`environment_id` 則可重複使用同一個沙箱環境。詳情請參閱[管理工作階段狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt#manage-session-state)。

```json
data: {
  "interaction": {
    "id": "1234567890",
    "status": "completed",
    "usage": {
      "total_tokens": 7558,
      "total_input_tokens": 6822,
      "input_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 6822
        }
      ],
      "total_output_tokens": 278,
      "output_tokens_by_modality": [
        {
          "modality": "text",
          "tokens": 278
        }
      ],
      "total_thought_tokens": 458
    },
    "created": "2026-05-15T22:38:56Z",
    "updated": "2026-05-15T22:38:56Z",
    "environment_id": "env_CAE1234567890",
    "object": "interaction"
  },
  "event_type": "interaction.complete"
}
```

### Python

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="Tell me the name of python packages used for data analysis.",
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

### JavaScript

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "Tell me the name of python packages used for data analysis.",
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

## 管理工作階段狀態與多輪互動

依預設，互動是無狀態的，除非您指定特定的環境
容器或對話記錄。在多輪助理流程中，您可以跨對話保留本機檔案、程式碼執行
情境、系統修改、執行階段安裝的開源軟體
程式庫，以及對話記錄：

- **如要延續對話**：將前一次互動的 ID 傳入 `previous_interaction_id` 參數。
- **如要繼續使用已建立的環境**：將前一次互動傳回的環境 ID 傳入 `environment` 參數。

> [!NOTE]
> **注意：** 強烈建議使用環境 ID (`environment`) 重複使用環境，以降低佈建延遲。自訂環境的標準存留時間 (TTL) 為 7 天，任何參照該環境的新互動都會自動重設這個計時器，確保使用中的沙箱持續運作。如要瞭解沙箱設定與預先安裝程式庫的詳細資訊，請參閱[沙箱環境參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)。

您可以使用 `environment` 欄位中的下列參數，選取關鍵的環境設定：

| JSON 結構 | 說明 |
|---|---|
| `"environment": {"type": "remote"}` | 佈建一個全新的標準沙箱環境。在初次互動時使用這個選項。 |
| `"environment": "env_CAEQ..."` | 重複使用既有的持久性沙箱容器，保留與此環境 ID 相關的所有程式庫、指令碼、檔案與狀態。 |
| `"environment": {"type": "remote", "sources": [{"type": "gcs", "source": "gs://YOUR_BUCKET/YOUR_FILE", "target": "YOUR_TARGET_PATH"}]}` | 佈建新的遠端沙箱，並以指定 `sources` 中的自訂技能或檔案（例如存放在 Cloud Storage 中的檔案）預先載入。 |

如要傳送重複使用同一個沙箱容器
並延續對話的後續互動請求，請在 `environment` 欄位中傳入傳回的 `environment_id`，
並指定 `previous_interaction_id`。下列範例
示範如何與代理程式互動時，延續有狀態的工作階段。

### REST

### 請求變數

呼叫 API 之前，請替換下列變數：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您已註冊代理程式資源的自訂識別碼（或 `antigravity-preview-05-2026`）。
- <var translate="no">PREVIOUS_INTERACTION_ID</var>：前一次互動傳回的互動 ID。
- <var translate="no">ENV_ID</var>：前一次互動傳回的環境 ID。

### HTTP 方法與 URL

```console
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 請求 JSON 主體

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "AGENT_ID",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "environment": "ENV_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "What did I ask you before and what did you do?"
        }
      ]
    }
  ]
}
```

### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
      "stream": true,
      "background": true,
      "store": true,
      "agent": "AGENT_ID",
      "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
      "environment": "ENV_ID",
      "input": [
          {
              "type": "user_input",
              "content": [
                  {
                      "type": "text",
                      "text": "What did I ask you before and what did you do?"
                  }
              ]
          }
      ]
  }'
```

### Python

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="What did I ask you before and what did you do?",
    previous_interaction_id="PREVIOUS_INTERACTION_ID",
    environment="ENV_ID",
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

在 Python SDK 中，將 `environment_id` 字串直接傳入
`environment` 參數，即可重複使用既有的沙箱容器。使用
`previous_interaction_id` 延續對話記錄。

### JavaScript

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "What did I ask you before and what did you do?",
    previous_interaction_id: "PREVIOUS_INTERACTION_ID",
    environment: "ENV_ID",
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

在 JavaScript SDK 中，將 `environment_id` 字串直接傳入
`environment` 參數，即可重複使用既有的沙箱容器。使用
`previous_interaction_id` 延續對話記錄。

## 在互動期間覆寫設定

自訂代理程式定義通常包含工具、技能與第三方連線的預設設定，但您可以依每次互動動態調整這些
定義，無須修改底層的代理程式
資源設定。

常見的用途是在執行階段動態覆寫與
**Model Context Protocol (MCP)** 伺服器的連線。在互動請求主體中指定的任何工具或 MCP 伺服器，
都會在該互動回合期間完全覆寫代理程式
預先設定的工具。

如要在互動時覆寫或定義 MCP 伺服器，請在互動請求的 `tools` 清單中加入一個 `mcp_server`
類型的工具：

### REST

### 請求變數

呼叫 API 之前，請替換下列變數：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的互動所在位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您的代理程式資源自訂識別碼。
- <var translate="no">MCP_SERVER_URL</var>：新 MCP 伺服器的遠端 HTTP 閘道 URL。
- <var translate="no">MCP_SERVER_NAME</var>：目標 MCP 主機網域的描述性標籤。
- <var translate="no">MCP_HEADER_KEY</var>：選用。標頭金鑰名稱（例如 `Authorization`）。
- <var translate="no">MCP_HEADER_VALUE</var>：選用。憑證值（例如 `Bearer <token>`）。

### HTTP 方法與 URL

```console
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions
```

### 請求 JSON 主體

```json
{
  "stream": true,
  "background": true,
  "store": true,
  "agent": "agents/AGENT_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "Analyze our database and summarize recent purchase events."
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "mcp_server",
      "url": "MCP_SERVER_URL",
      "name": "MCP_SERVER_NAME",
      "headers": {
        "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
      }
    }
  ]
}
```

### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/interactions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Api-Revision: 2026-05-20" \
  -d '{
     "stream": true,
     "background": true,
     "store": true,
     "agent": "agents/AGENT_ID",
     "input": [
         {
             "type": "user_input",
             "content": [
                 {
                     "type": "text",
                     "text": "Analyze our database and summarize recent purchase events."
                 }
             ]
         }
     ],
     "tools": [
         {
             "type": "mcp_server",
             "url": "MCP_SERVER_URL",
             "name": "MCP_SERVER_NAME",
             "headers": {
                 "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
             }
         }
     ]
  }'
```

### Python

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```python
from google import genai

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

stream = client.interactions.create(
    agent="AGENT_ID",
    input="Analyze our database and summarize recent purchase events.",
    tools=[
        {
            "type": "mcp_server",
            "url": "MCP_SERVER_URL",
            "name": "MCP_SERVER_NAME",
            "headers": {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
            },
        }
    ],
    stream=True,
    background=True,
    store=True,
)

for event in stream:
    print(event)
```

### JavaScript

執行這段程式碼之前，請先設定 REST 分頁中說明的變數。

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({
    vertexai: true,
    project: "PROJECT_ID",
    location: "global",
});

const stream = await client.interactions.create({
    agent: "AGENT_ID",
    input: "Analyze our database and summarize recent purchase events.",
    tools: [
        {
            type: "mcp_server",
            url: "MCP_SERVER_URL",
            name: "MCP_SERVER_NAME",
            headers: {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE",
            },
        },
    ],
    stream: true,
    background: true,
    store: true,
});

for await (const event of stream) {
    console.log(event);
}
```

## 後續步驟

總覽

### [Managed Agents API on Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents.md.txt)


瞭解 Agent Platform 上的 Managed Agents API，這是一個以設定為導向、REST 優先的環境，用於建構自主代理程式。

參考資料

### [Managed Agents API on Agent Platform 沙箱環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/sandbox-environment.md.txt)


瞭解隔離的沙箱容器、權限，以及預先安裝的套件／工具。
