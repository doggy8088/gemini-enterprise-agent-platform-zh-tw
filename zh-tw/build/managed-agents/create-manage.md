---
title: "建立與管理代理程式"
original_title: "Create and Manage Agents"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms"
> in the General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> the "Agentic AI Services" terms in the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features may have limited support, and changes to pre-GA
> products and features may not be compatible with other pre-GA versions.
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> These Pre-GA products are in various stages of internal testing and review.
> As such, **do not use proprietary, sensitive, or other confidential data
> with these products**. These products are made available to Customers
> solely for limited testing and evaluation, and may not be used for commercial
> or production purposes.

> [!NOTE]
> 如要查看建立與管理代理程式的範例，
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

本指南說明如何建立、擷取、列出、更新及刪除使用 Agent Platform 上 Managed Agents API 的自訂
代理程式資源，以及如何設定
代理程式環境、Model Context Protocol (MCP) 伺服器工具與技能。

> [!NOTE]
> **注意：** 預覽期間的模型使用量按標準費率計費。詳情請參閱[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)。

## 開始之前

設定代理程式之前，請先設定您的環境：

1. 如果您打算搭配代理程式使用 Google Cloud Model Context Protocol (MCP) 工具，請將 MCP Tool User (`roles/mcp.toolUser`) 角色授予您的使用者帳戶及相關服務帳戶。

<br />

## 建立代理程式

如要建立新的自訂代理程式，請使用 `CreateAgent` 方法。這是一個
[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#get-details-of-lro)。

> [!NOTE]
> **注意：** 在預覽期間，佈建專案中的第一個代理程式可能需要兩到三分鐘。後續代理程式通常在兩到三秒內即可完成佈建。

### 基礎代理程式

`base_agent` 是核心的協調調度框架，為
代理程式提供推理能力與執行環境的存取權。
它可以將技能與程式庫注入環境，並能存取
服務端工具，以進行程式碼執行、檔案系統操作，以及使用
接地進行搜尋。

建立代理程式時，`base_agent` 僅支援一個值：
`antigravity-preview-05-2026`。

### 建立基本代理程式

如要建立附有預設工具與 Cloud Storage 掛接
目標的基本代理程式，請傳送 `POST` 請求：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您的新代理程式的專屬自訂識別碼。自訂
  代理程式 ID 必須符合下列限制：

  - 長度必須介於 1 到 63 個字元之間。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
- <var translate="no">BASE_AGENT</var>：要擴充的基礎代理程式名稱。使用
  `antigravity-preview-05-2026`。

- <var translate="no">AGENT_DESCRIPTION</var>：代理程式範圍的簡短摘要。

- <var translate="no">INSTRUCTIONS</var>：要設定在代理程式上的系統指令或角色設定。

- <var translate="no">GCS_BUCKET</var>：您掛接的
  Cloud Storage 值區的資料夾路徑區段（例如 `gs://cymbal-bucket-name`）。
  注意：如要掛接來自其他專案的值區，請授予該專案的
  服務帳戶對該值區的 `read` 與 `write` 存取權。

- <var translate="no">network</var>：基於安全考量，環境中的網路存取權
  是關閉的。您必須指定 `allowlist` 才能啟用存取。
  在 `allowlist` 中使用 `*` 作為網域，可允許連線至所有網域，
  提供不受限制的網路存取權。

#### HTTP 方法與 URL

```console
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents
```

#### 請求 JSON 主體

```json
{
  "id": "AGENT_ID",
  "base_agent": "BASE_AGENT",
  "description": "AGENT_DESCRIPTION",
  "system_instruction": "INSTRUCTIONS",
  "tools": [
    {"type": "code_execution"},
    {"type": "filesystem"},
    {"type": "google_search"},
    {"type": "url_context"}
  ],
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "GCS_BUCKET",
        "target": "/.agent"
      }
    ],
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

#### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "id": "AGENT_ID",
      "base_agent": "antigravity-preview-05-2026",
      "description": "AGENT_DESCRIPTION",
      "system_instruction": "INSTRUCTIONS",
      "tools": [
          {"type": "code_execution"},
          {"type": "filesystem"},
          {"type": "google_search"},
          {"type": "url_context"}
      ],
      "base_environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "gcs",
                  "source": "GCS_BUCKET",
                  "target": "/.agent"
              }
          ],
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
  }'
```

#### 回應範例

```json
{
  "name": "projects/1234567890/locations/global/agents/my-first-agent/operations/234567890123",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.CreateAgentOperationMetadata",
    "genericMetadata": {
      "createTime": "2026-05-12T23:50:16.933752Z",
      "updateTime": "2026-05-12T23:50:16.933752Z"
    }
  }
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

agent = client.agents.create(
    id="AGENT_ID",
    base_agent="antigravity-preview-05-2026",
    description="AGENT_DESCRIPTION",
    system_instruction="INSTRUCTIONS",
    tools=[
        {"type": "code_execution"},
        {"type": "google_search"},
        {"type": "url_context"},
    ],
    base_environment={
        "type": "remote",
        "sources": [
            {
                "type": "gcs",
                "source": "GCS_BUCKET",
                "target": "/.agent",
            }
        ],
        "network": {
            "allowlist": [{"domain": "*"}]
        },
    },
)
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

const agent = await client.agents.create({
    id: "AGENT_ID",
    base_agent: "antigravity-preview-05-2026",
    description: "AGENT_DESCRIPTION",
    system_instruction: "INSTRUCTIONS",
    tools: [
        { type: "code_execution" },
        { type: "google_search" },
        { type: "url_context" },
    ],
    base_environment: {
        type: "remote",
        sources: [
            {
                type: "gcs",
                source: "GCS_BUCKET",
                target: "/.agent",
            },
        ],
        network: {
            allowlist: [{ domain: "*" }],
        },
    },
});
```

### 建立附有 Google 第一方工具的代理程式

如要建立附有 Google 第一方工具（例如以 Google 搜尋接地與 URL 情境）的代理程式，請將這些工具加入代理程式
設定中的 `tools` 清單：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您的新代理程式的專屬自訂識別碼。自訂
  代理程式 ID 必須符合下列限制：

  - 長度必須介於 1 到 63 個字元之間。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
- <var translate="no">AGENT_DESCRIPTION</var>：代理程式範圍的簡短摘要。

#### 請求 JSON 主體

```json
{
  "id": "AGENT_ID",
  "base_agent": "antigravity-preview-05-2026",
  "description": "AGENT_DESCRIPTION",
  "tools": [
    {
      "type": "google_search"
    },
    {
      "type": "url_context"
    }
  ],
  "base_environment": {
    "type": "remote",
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

#### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "id": "AGENT_ID",
      "base_agent": "antigravity-preview-05-2026",
      "description": "AGENT_DESCRIPTION",
      "tools": [
          {
              "type": "google_search"
          },
          {
              "type": "url_context"
          }
      ],
      "base_environment": {
          "type": "remote",
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
  }'
```

### 建立附有 MCP 設定的代理程式

您可以使用 Agent Platform 上的 Managed Agents API，建立附有預先設定 MCP 伺服器工具的代理程式。

#### 開始之前

建立附有預先設定 MCP 伺服器工具的代理程式之前，請先完成下列事項：

- 將 **MCP Tool User** (`roles/mcp.toolUser`) Identity and Access Management (IAM)
  角色授予您的使用者帳戶及相關服務帳戶。

- 確認設定中的 MCP 伺服器透過標準 `HTTP POST` 進行工具
  清單與執行通訊。Agent Platform 上的 Managed Agents API 要求遠端 MCP 伺服器必須是 **Streamable HTTP 伺服器**。MCP 伺服器必須實作 [MCP Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports))，其中 `tools/list` 與 `tools/call` 以 JSON-RPC 形式透過 `HTTP POST` 傳送。

  已淘汰的雙端點 HTTP+SSE 傳輸（獨立的長期 `GET /sse` 串流）不受支援。

#### 授權 Google 代管的 MCP

如果您使用 Bearer token 授權 Google 代管的 MCP 伺服器
（例如 BigQuery），請完成下列步驟：

1. **新增 OAuth 範圍：** 將必要的 [OAuth 2.0 範圍](https://developers.google.com/identity/protocols/oauth2/scopes)附加至您的驗證 token。例如，如要使用 BigQuery MCP，請在請求中包含相關的 BigQuery 範圍。
2. **驗證存取權：** 在 [OAuth Playground](https://developers.google.com/oauthplayground/) 中測試授權流程，確認 MCP 伺服器能以您新設定的範圍存取。
3. **使用標頭：** 對於 BigQuery 等 Google MCP，您必須在 `headers` 對應中包含 `X-Goog-User-Project` 標頭，並將其設為您的專案名稱。

例如，用於建立使用 BigQuery MCP 之代理程式的請求 JSON 主體，大致如下：

```json
{
  "name": "projects/<projectname>/locations/global/agents/data-analyst",
  "id": "data-analyst",
  "system_instruction": "You are a data analyst. Use the provided tools and data to perform analysis.",
  "tools": [
    { "type": "code_execution" },
    { "type": "filesystem" },
    { "type": "google_search" },
    { "type": "url_context" },
    {
      "type": "mcp_server",
      "name": "bigquery-mcp",
      "url": "https://bigquery.googleapis.com/mcp",
      "headers": {
        "Authorization": "Bearer ya29.a0AQyyyy",
        "X-Goog-User-Project": "project-nameyyyy"
      }
    }
  ],
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "gs://agents-1",
        "target": "/.agent/agents-1"
      }
    ],
    "network": {
      "allowlist": [ { "domain": "*" } ]
    }
  },
  "base_agent": "antigravity-preview-05-2026",
  "object": "agent"
}
```

#### 建立代理程式

如要建立附有預先設定 MCP 伺服器工具的代理程式，請在
`tools` 區段下加入詳細資訊：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您的新代理程式的專屬自訂識別碼。自訂
  代理程式 ID 必須符合下列限制：

  - 長度必須介於 1 到 63 個字元之間。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
- <var translate="no">AGENT_DESCRIPTION</var>：代理程式範圍的簡短摘要。

- <var translate="no">MCP_SERVER_NAME</var>：MCP 工具的描述性名稱。

- <var translate="no">MCP_SERVER_URL</var>：MCP 伺服器的遠端 HTTP 閘道 URL。

- <var translate="no">MCP_HEADER_KEY</var>：選用。用於
  驗證的標頭名稱（例如 `Authorization`）。

- <var translate="no">MCP_HEADER_VALUE</var>：選用。驗證 Bearer token
  （例如 `Bearer <token>`）。

#### 請求 JSON 主體

```json
{
  "id": "AGENT_ID",
  "base_agent": "antigravity-preview-05-2026",
  "description": "AGENT_DESCRIPTION",
  "tools": [
    {
      "type": "mcp_server",
      "name": "MCP_SERVER_NAME",
      "url": "MCP_SERVER_URL",
      "headers": {
        "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
      }
    }
  ]
}
```

#### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "id": "AGENT_ID",
      "base_agent": "antigravity-preview-05-2026",
      "description": "AGENT_DESCRIPTION",
      "tools": [
          {
              "type": "mcp_server",
              "name": "MCP_SERVER_NAME",
              "url": "MCP_SERVER_URL",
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

agent = client.agents.create(
    id="AGENT_ID",
    base_agent="antigravity-preview-05-2026",
    description="AGENT_DESCRIPTION",
    tools=[
        {
            "type": "mcp_server",
            "name": "MCP_SERVER_NAME",
            "url": "MCP_SERVER_URL",
            "headers": {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE"
            },
        }
    ],
)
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

const agent = await client.agents.create({
    id: "AGENT_ID",
    base_agent: "antigravity-preview-05-2026",
    description: "AGENT_DESCRIPTION",
    tools: [
        {
            type: "mcp_server",
            name: "MCP_SERVER_NAME",
            url: "MCP_SERVER_URL",
            headers: {
                "MCP_HEADER_KEY": "MCP_HEADER_VALUE",
            },
        },
    ],
});
```

### 為代理程式附加技能

如要在建立代理程式時直接載入可重複使用的技能，
請將其掛接在 `base_environment.sources` 內。

您可以使用下列任一方法附加技能：

- **Skill Registry：** 附加已在
  您的專案中於 [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt) 註冊的技能。

- **Cloud Storage：** 直接從 Cloud Storage
  值區附加自訂技能。

  作為最佳做法，建議將技能掛接在環境的 `/.agent/skills`
  資料夾下，讓代理程式更容易探索到它們。

#### CLI 技能

開發人員也可以在慣用的 CLI 中安裝專門技能，以
透過程式管理代理程式與互動：

- [Agents API 技能](https://github.com/google/skills/blob/main/skills/cloud/gemini-agents-api/SKILL.md)
- [Interaction API 技能](https://github.com/google/skills/blob/main/skills/cloud/gemini-interactions-api/SKILL.md)

#### 從 Skill Registry 附加技能

如要在建立代理程式時，直接從 Skill Registry 載入可重複使用的技能：

### REST

##### 請求變數

呼叫 API 之前，請進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的代理程式所在的區域位置。僅支援 `global` 區域。
- `AGENT_ID`：您的新代理程式的專屬自訂識別碼。自訂代理程式 ID 必須符合下列限制：
  - 長度必須介於 1 到 63 個字元之間。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
- `SKILL_RESOURCE_NAME`：要掛接的技能或技能清單的資源路徑。您可以指定下列其中一種格式：
  - **技能（預設版本）：** `projects/{projectID}/locations/{location}/skills/{skillName}`
  - **特定版本：** `projects/{projectID}/locations/{location}/skills/{skillName}/skill_versions/{skill_version}`
  - **技能清單：** `projects/{projectID}/locations/{location}/skills`。這會將指定 `project/location` 中最多 100 個技能掛接至沙箱環境。

  詳情請參閱[列出技能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#list-skills)。

##### 請求 JSON 主體

```json
{
  "id": "AGENT_ID",
  "base_agent": "antigravity-preview-05-2026",
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "skill_registry",
        "source": "SKILL_RESOURCE_NAME",
        "target": "/.agent/skills"
      }
    ],
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

##### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "id": "AGENT_ID",
      "base_agent": "antigravity-preview-05-2026",
      "base_environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "skill_registry",
                  "source": "SKILL_RESOURCE_NAME",
                  "target": "/.agent/skills"
              }
          ],
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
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

agent = client.agents.create(
    id="AGENT_ID",
    base_agent="antigravity-preview-05-2026",
    base_environment={
        "type": "remote",
        "sources": [
            {
                "type": "skill_registry",
                "source": "SKILL_RESOURCE_NAME",
                "target": "./skills",
            }
        ],
        "network": {
            "allowlist": [{"domain": "*"}]
        },
    },
)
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

const agent = await client.agents.create({
    id: "AGENT_ID",
    base_agent: "antigravity-preview-05-2026",
    base_environment: {
        type: "remote",
        sources: [
            {
                type: "skill_registry",
                source: "SKILL_RESOURCE_NAME",
                target: "./skills",
            },
        ],
        network: {
            allowlist: [{ domain: "*" }],
        },
    },
});
```

#### 從 Cloud Storage 附加技能

或者，您可以在建立代理程式時，直接從
Cloud Storage 值區附加自訂技能。


從 Cloud Storage 掛接技能時，請注意下列要求：

- **上傳要求：** 您必須將整個技能資料夾上傳至值區。
- **不驗證內容：** 後端在掛接前不會驗證資料夾內容；其行為與標準資料夾上傳相同。
- **大小限制：** 所有附加檔案都受沙箱環境記憶體限制約束（總計最多 4 GiB 的 RAM）。
- **最佳做法：** 為獲得最佳的技能品質，請依照 [agentskills.io/home](https://agentskills.io/home) 所述的慣例，組織並準備技能資料夾中的檔案。

如要在建立代理程式時從 Cloud Storage 附加技能：

### REST

##### 請求變數

呼叫 API 之前，請進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：您的代理程式所在的區域位置。僅支援 `global` 區域。
- `AGENT_ID`：您的新代理程式的專屬自訂識別碼。自訂代理程式 ID 必須符合下列限制：
  - 長度必須介於 1 到 63 個字元之間。
  - 只能包含小寫字母、數字與連字號。
  - 必須以字母開頭，並以字母或數字結尾。
- `GCS_SOURCE_PATH`：包含您的技能資料夾的 Cloud Storage 值區路徑（例如 `gs://cymbal-bucket-name/my-skill-folder`）。

##### 請求 JSON 主體

```json
{
  "id": "AGENT_ID",
  "base_agent": "antigravity-preview-05-2026",
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "GCS_SOURCE_PATH",
        "target": "/.agent/skills"
      }
    ],
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

##### `curl` 指令

```bash
curl -X POST "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "id": "AGENT_ID",
      "base_agent": "antigravity-preview-05-2026",
      "base_environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "gcs",
                  "source": "GCS_SOURCE_PATH",
                  "target": "./skills"
              }
          ],
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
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

agent = client.agents.create(
    id="AGENT_ID",
    base_agent="antigravity-preview-05-2026",
    base_environment={
        "type": "remote",
        "sources": [
            {
                "type": "gcs",
                "source": "GCS_SOURCE_PATH",
                "target": "./skills",
            }
        ],
        "network": {
            "allowlist": [{"domain": "*"}]
        },
    },
)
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

const agent = await client.agents.create({
    id: "AGENT_ID",
    base_agent: "antigravity-preview-05-2026",
    base_environment: {
        type: "remote",
        sources: [
            {
                type: "gcs",
                source: "GCS_SOURCE_PATH",
                target: "./skills",
            },
        ],
        network: {
            allowlist: [{ domain: "*" }],
        },
    },
});
```

## 列出代理程式

如要列出專案中所有已儲存的代理程式，請傳送 `GET` 請求。您可以使用
選用的分頁參數，控制每頁的結果數量。

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：列出代理程式的區域位置。僅支援 `global` 區域。
- <var translate="no">PAGE_SIZE</var>：選用。每頁傳回的代理程式數量上限。預設值為 10，最大值為 100。
- <var translate="no">PAGE_TOKEN</var>：選用。從先前的 `ListAgents` 回應收到的分頁 token。提供這個 token 即可擷取下一頁結果。

當要傳回的代理程式數量大於 `PAGE_SIZE` 時，`ListAgents` 回應會包含 `nextPageToken` 欄位。如要擷取下一頁代理程式，請在下一個 `ListAgents` 請求中，將這個 `nextPageToken` 的值傳入 `PAGE_TOKEN` 參數。重複這個流程，直到回應不再傳回 `nextPageToken` 欄位為止。

#### HTTP 方法與 URL

```console
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents?page_size=PAGE_SIZE&page_token=PAGE_TOKEN
```

#### `curl` 指令

```bash
curl -X GET "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents?page_size=PAGE_SIZE&page_token=PAGE_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### 回應範例

```json
{
  "agents": [
    {
      "name": "projects/1234567890/locations/global/agents/my-first-agent",
      "id": "my-first-agent",
      "created": "2026-05-12T23:50:16.933Z",
      "updated": "2026-05-12T23:50:21.159Z",
      "systemInstruction": "You are a helpful assistant to user."
    }
  ],
  "nextPageToken": "ABCDEFGHIJKLMNOPQRSTUVWXYZ=="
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

response = client.agents.list()

for agent in response.agents:
    print(agent)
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

const response = await client.agents.list();

if (response.agents) {
    for (const agent of response.agents) {
        console.log(agent);
    }
}
```

## 取得代理程式

如要擷取指定代理程式的完整設定，請使用 `GET` 請求。

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：您的代理程式所在的區域位置。僅支援
  `global` 區域。

- <var translate="no">AGENT_ID</var>：您要
  請求的自訂代理程式設定的專屬 ID。

#### HTTP 方法與 URL

```console
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID
```

#### `curl` 指令

```bash
curl -X GET "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### 回應範例

```json
{
  "name": "projects/vertex-agent-fishfood/locations/global/agents/my-first-agent",
  "id": "my-first-agent",
  "created": "2026-05-12T23:50:16.933Z",
  "updated": "2026-05-12T23:50:21.159Z",
  "systemInstruction": "You are a helpful assistant to user.",
  "tools": [
    {"type": "code_execution"},
    {"type": "filesystem"},
    {"type": "google_search"},
    {"type": "url_context"}
  ],
  "description": "A demo agent showcasing Environment and Skills use case.",
  "baseEnvironment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "gs://agents-api-sample-skills",
        "target": "/.agent"
      }
    ],
    "network": {
      "allowlist": [
        {"domain": "*"}
      ]
    }
  },
  "baseAgent": "antigravity-preview-05-2026",
  "object": "agent"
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

agent = client.agents.get(id="AGENT_ID")
print(agent)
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

const agent = await client.agents.get("AGENT_ID");
console.log(agent);
```

## 更新代理程式

如要更新既有代理程式的設定，請傳送 `PATCH` 請求。雖然
代理程式的 ID 無法變更，但您可以修改指令、工具
與環境變數等參數。使用 `update_mask` 查詢參數，
精確指定要更新的欄位。這能確保只有
您打算變更的欄位受到影響，其餘設定得以保留。

### 更新基本代理程式

如要更新代理程式的系統指令，請傳送附有
`update_mask=system_instruction` 的 `PATCH` 請求：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：要進行修補更新的目標代理程式設定。
- <var translate="no">NEW_INSTRUCTIONS</var>：要替換的更新後指令結構或說明。

#### HTTP 方法與 URL

```console
PATCH https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=system_instruction
```

#### 請求 JSON 主體

```json
{
  "name": "AGENT_ID",
  "system_instruction": "NEW_INSTRUCTIONS"
}
```

#### `curl` 指令

```bash
curl -X PATCH "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=system_instruction" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "name": "AGENT_ID",
      "system_instruction": "NEW_INSTRUCTIONS"
  }'
```

### Python

> [!NOTE]
> **注意：** Python SDK 尚不提供 `update` 方法。請使用 REST API 更新代理程式。

### JavaScript

> [!NOTE]
> **注意：** JavaScript SDK 尚不提供 `update` 方法。請使用 REST API 更新代理程式。

### 以 Google 第一方工具更新代理程式

如要更新代理程式以啟用 Google 第一方 (1P) 工具（例如以 Google 搜尋接地與 URL 情境），請傳送附有 `update_mask=tools` 的 `PATCH` 請求：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：目標代理程式 ID。

#### 請求 JSON 主體

```json
{
  "name": "AGENT_ID",
  "tools": [
    {
      "type": "google_search"
    },
    {
      "type": "url_context"
    }
  ]
}
```

#### `curl` 指令

```bash
curl -X PATCH "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=tools" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "name": "AGENT_ID",
      "tools": [
          {
              "type": "google_search"
          },
          {
              "type": "url_context"
          }
      ]
  }'
```

### 以 MCP 設定更新代理程式

如要修改附加至代理程式的 MCP 工具，請傳送附有
`update_mask=tools` 的 `PATCH` 請求：

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：代理程式所在的區域位置。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：目標代理程式 ID。
- <var translate="no">NEW_MCP_SERVER_NAME</var>：您的 MCP 工具更新後的標籤。
- <var translate="no">NEW_MCP_SERVER_URL</var>：伺服器的新 URL 端點參數。
- <var translate="no">NEW_MCP_HEADER_KEY</var>：選用。用於驗證的標頭名稱（例如 `Authorization`）。
- <var translate="no">NEW_MCP_HEADER_VALUE</var>：選用。驗證 Bearer token（例如 `Bearer <token>`）。

#### 請求 JSON 主體

```json
{
  "name": "AGENT_ID",
  "tools": [
    {
      "type": "mcp_server",
      "name": "NEW_MCP_SERVER_NAME",
      "url": "NEW_MCP_SERVER_URL",
      "headers": {
        "NEW_MCP_HEADER_KEY": "NEW_MCP_HEADER_VALUE"
      }
    }
  ]
}
```

#### `curl` 指令

```bash
curl -X PATCH "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=tools" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "name": "AGENT_ID",
      "tools": [
          {
              "type": "mcp_server",
              "name": "NEW_MCP_SERVER_NAME",
              "url": "NEW_MCP_SERVER_URL",
              "headers": {
                  "NEW_MCP_HEADER_KEY": "NEW_MCP_HEADER_VALUE"
              }
          }
      ]
  }'
```

### Python

> [!NOTE]
> **注意：** Python SDK 尚不提供 `update` 方法。請使用 REST API 更新代理程式。

### JavaScript

> [!NOTE]
> **注意：** JavaScript SDK 尚不提供 `update` 方法。請使用 REST API 更新代理程式。

### 為代理程式附加技能

如要在更新代理程式時，於 `base_environment.sources` 內附加或修改技能，
請傳送使用 `update_mask=base_environment` 的 `PATCH` 請求。

您可以使用下列任一方法附加技能：

- **Skill Registry：** 附加已在
  您的專案中於 [Skill Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry.md.txt) 註冊的技能。

- **Cloud Storage：** 直接從 Cloud Storage
  值區附加自訂技能。

#### 從 Skill Registry 附加技能

如要附加已在 Skill Registry 中註冊的技能：

### REST

##### 請求變數

呼叫 API 之前，請進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：代理程式所在的區域位置。僅支援 `global` 區域。
- `AGENT_ID`：目標代理程式 ID。
- `NEW_SKILL_RESOURCE_NAME`：要掛接的技能或技能清單的資源路徑。您可以指定下列其中一種格式：
  - **技能（預設版本）：** `projects/{projectID}/locations/{location}/skills/{skillName}`
  - **技能版本（釘選至特定版本）：** `projects/{projectID}/locations/{location}/skills/{skillName}/skill_versions/{skill_version}`
  - **ListSkills（掛接所有技能）：** `projects/{projectID}/locations/{location}/skills`。這會將 project/location 中最多 100 個技能掛接至沙箱環境。

  如要瞭解如何找出 `NEW_SKILL_RESOURCE_NAME` 的 `name` 值，請參閱[列出技能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry/create-manage.md.txt#list-skills)。

##### 請求 JSON 主體

```json
{
  "name": "AGENT_ID",
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "skill_registry",
        "source": "NEW_SKILL_RESOURCE_NAME",
        "target": "/.agent/skills"
      }
    ],
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

##### `curl` 指令

```bash
curl -X PATCH "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=base_environment" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "name": "AGENT_ID",
      "base_environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "skill_registry",
                  "source": "NEW_SKILL_RESOURCE_NAME",
                  "target": "/.agent/skills"
              }
          ],
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
  }'
```

### Python

> [!NOTE]
> **注意：** Python SDK 尚不提供
> `update` 方法。請使用 REST API 更新代理程式技能。

### JavaScript

> [!NOTE]
> **注意：** JavaScript SDK 尚不提供
> `update` 方法。請使用 REST API 更新代理程式技能。

#### 從 Cloud Storage 附加技能

或者，您可以在建立代理程式時，直接從
Cloud Storage 值區附加自訂技能。


從 Cloud Storage 掛接技能時，請注意下列要求：

- **上傳要求：** 您必須將整個技能資料夾上傳至值區。
- **不驗證內容：** 後端在掛接前不會驗證資料夾內容；其行為與標準資料夾上傳相同。
- **大小限制：** 所有附加檔案都受沙箱環境記憶體限制約束（總計最多 4 GiB 的 RAM）。
- **最佳做法：** 為獲得最佳的技能品質，請依照 [agentskills.io/home](https://agentskills.io/home) 所述的慣例，組織並準備技能資料夾中的檔案。

如要從 Cloud Storage 附加技能：

### REST

##### 請求變數

呼叫 API 之前，請進行下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `LOCATION`：代理程式所在的區域位置。僅支援 `global` 區域。
- `AGENT_ID`：目標代理程式 ID。
- `NEW_GCS_SOURCE_PATH`：包含您的技能資料夾的 Cloud Storage 值區路徑（例如 `gs://cymbal-bucket-name/my-skill-folder`）。

##### 請求 JSON 主體

```json
{
  "name": "AGENT_ID",
  "base_environment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "NEW_GCS_SOURCE_PATH",
        "target": "/.agent/skills"
      }
    ],
    "network": {
      "allowlist": [
        { "domain": "*" }
      ]
    }
  }
}
```

##### `curl` 指令

```bash
curl -X PATCH "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID?update_mask=base_environment" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -d '{
      "name": "AGENT_ID",
      "base_environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "gcs",
                  "source": "NEW_GCS_SOURCE_PATH",
                  "target": "/.agent/skills"
              }
          ],
          "network": {
              "allowlist": [
                  { "domain": "*" }
              ]
          }
      }
  }'
```

### Python

> [!NOTE]
> **注意：** Python SDK 尚不提供
> `update` 方法。請使用 REST API 更新代理程式技能。

### JavaScript

> [!NOTE]
> **注意：** JavaScript SDK 尚不提供
> `update` 方法。請使用 REST API 更新代理程式技能。

## 刪除代理程式

如要刪除特定的自訂代理程式設定，請傳送 `DELETE` 請求。這是一個
[長時間執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/create-manage.md.txt#get-details-of-lro)，會永久刪除該設定。刪除代理程式執行階段會使其代理程式身分失效。任何
授予該主體權限的 IAM Unified Access Policy (UAP)，
都會在其規則中保留該已失效的主體。此外，
政策綁定仍維持有效。如要移除已失效的主體，請更新
UAP，將該主體從其規則中移除。如果
政策不再包含任何有效主體，請刪除該政策綁定。

刪除代理程式時，請在 URL 中提供所有必要資訊，且不要
包含 JSON 請求主體。

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：代理程式所在的區域。僅支援 `global` 區域。
- <var translate="no">AGENT_ID</var>：您要刪除的代理程式 ID。

#### HTTP 方法與 URL

```console
DELETE https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID
```

#### `curl` 指令

```bash
curl -X DELETE "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/agents/AGENT_ID" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### 回應範例

```json
{
  "name": "projects/1234567890/locations/global/operations/234567890123",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2026-05-13T02:15:45.936287Z",
      "updateTime": "2026-05-13T02:15:45.936287Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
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

response = client.agents.delete(id="AGENT_ID")
print(response)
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

const response = await client.agents.delete("AGENT_ID");
console.log(response);
```

## 取得長時間執行作業的詳細資訊

`CreateAgent`、`UpdateAgent` 與 `DeleteAgent` 等作業是非同步的。初始 API 回應會傳回包含作業 ID 的 `name` 欄位。使用這個 ID 呼叫 `GetOperation`，即可輪詢進度。

### REST

#### 請求變數

呼叫 API 之前，請進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：作業所在的區域位置。僅支援 `global` 區域。
- <var translate="no">OPERATION_ID</var>：從初始 LRO 回應的 `name` 欄位中擷取的作業 ID。

#### HTTP 方法與 URL

```console
GET https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID
```

#### `curl` 指令

```bash
curl -X GET "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

### Python

> [!NOTE]
> **注意：** 使用 Python SDK 時，`agents.create()` 與 `agents.delete()` 等作業會直接傳回最終結果。使用 `client.agents.get(id="AGENT_ID")` 驗證佈建狀態。

### JavaScript

> [!NOTE]
> **注意：** 使用 JavaScript SDK 時，`agents.create()` 與 `agents.delete()` 等作業會直接傳回最終結果。使用 `client.agents.get("AGENT_ID")` 驗證佈建狀態。

## 設定網路存取權

依預設，當您使用
Agents API 建立代理程式時，沙箱會停用網路存取權。如要允許不受限制的存取，請使用 `*`。

例如，如下列程式碼所示，在 `allowlist` 中使用 `*`，
即可存取所有網域：

```json
"base_environment": {
    "type": "remote",
    "sources": [
        {
            "type": "skill_registry",
            "source": "SKILL_RESOURCE_NAME",
            "target": "./skills"
        }
    ],
    "network": {
        "allowlist": [{"domain": "*"}]
    }
}
```

## 後續步驟

指南

### [與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)


瞭解如何在執行階段與代理程式互動、管理工作階段狀態，以及動態覆寫設定。
