---
title: "Deferred 層級"
original_title: "Deferred tier"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier"
lastmod: "2026-12-04T00:47:13+00:00"
---

使用 Deferred 層級，為自訂 agent 執行非同步、多輪的 Gemini 模型呼叫，並在 Gemini Enterprise Agent Platform 上享有[優惠費率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。在 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，Agent Platform 會將每個延遲輪次排入佇列，在 24 小時目標內於背景執行，並將狀態保留 7 天。

Deferred 層級適合需要逐輪控制、且可容忍延遲的 agent 工作負載，例如下列各項：

- **多步驟程式碼撰寫與安全 agent**：存放區弱點掃描、自動化程式碼遷移與迴歸分類。
- **文件與研究管線**：技術設計審查、財務回測，以及含工具呼叫的多文件綜合。
- **離線 agent 評估**：大規模品質基準測試，可串連 `previous_interaction_id` 輪次，不受即時延遲限制。

若要比較所有運算模式，請參閱[用量選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt)。若要排程 Agent Development Kit (ADK) agent 或 Gemini Deep Research Agent 的受管理執行，請參閱[自主 agent 排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)。

## 支援的模型與位置

Deferred 層級僅支援 `global` 端點（`aiplatform.googleapis.com` 上的 `locations/global`）。將帶有 `service_tier="deferred"` 的請求傳送至區域端點，或傳送至 `us` 或 `eu` 多區域端點，會傳回 HTTP `400`（`"code": "invalid_request"`）。

下列主流 Gemini 模型在 `global` 端點上支援 Deferred 層級：

- [Gemini 4 Neon (`gemini-4-neon`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen (`gemini-4-hydrogen`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon (`gemini-4-carbon`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon (`gemini-4-argon`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash (`gemini-3.8-flash`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash (`gemini-3.7-flash`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash (`gemini-3.6-flash`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash (`gemini-3.5-flash`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Pro (`gemini-3.1-pro-preview`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt)

如果您的專案已透過 Google Cloud 客戶團隊取得許可清單存取權，您也可以使用下列 Cyber 模型：

- [Gemini 4 Carbon for cyber (`gemini-4-carbon-cyber-permissive`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)

## 開始之前

在已啟用計費的現有 Google Cloud 專案中，完成下列必要設定步驟：

### 必要角色


若要取得建立、監控及取消延遲模型呼叫所需的權限，請管理員在您的 Google Cloud 專案上授予您下列 IAM 角色：

- 建立、輪詢、取消及刪除延遲互動：[Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user) (`roles/aiplatform.user`)
- 監控延遲互動（唯讀）：[Agent Platform Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.viewer) (`roles/aiplatform.viewer`)
- 從 Cloud Storage 讀取多模態輸入檔案（選用）：[Storage Object Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectViewer) (`roles/storage.objectViewer`)


如需授予角色的詳細資訊，請參閱[管理專案、資料夾和組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

### 安裝 Google Gen AI SDK

如果您使用用戶端程式庫，請在開發環境中安裝或升級 Google Gen AI SDK（`@google/genai >= 2.32.0` 或 `google-genai >= 2.34.0`）：

### Node.js

```bash
npm install @google/genai@latest
```

### Python

```bash
pip install --upgrade "google-genai>=2.34.0"
```

## 建立及管理延遲模型呼叫

請在[開始之前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#before-you-begin)一節中設定的環境中執行下列程序。REST 範例會使用您的 gcloud CLI 憑證進行驗證，Google Gen AI SDK 範例則使用應用程式預設憑證 (ADC)。如果呼叫傳回錯誤，請參閱[疑難排解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#troubleshoot)。

### 建立延遲模型呼叫

呼叫 `interactions.create` 並設定 `service_tier="deferred"`、`background=true` 與 `store=true`，即可提交非同步輪次。請省略 `stream`，或將其設為 `false`。執行範例前，請將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID，例如 `my-agent-project`。

### REST


在使用任何請求資料之前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
EOF
```


然後執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "model": "gemini-4-argon",
  "input": "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回應會傳回類似下列內容的 JSON 酬載：

```
{
  "id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "status": "queued",
  "service_tier": "deferred",
  "steps": []
}
```

<br />

### Node.js

```javascript
import { GoogleGenAI } from "@google/genai";

async function createDeferredInteraction(projectId) {
  const ai = new GoogleGenAI({
    enterprise: true,
    project: projectId,
    location: "global",
  });

  const interaction = await ai.interactions.create({
    model: "gemini-4-argon",
    input:
      "In two sentences, explain how a circuit breaker differs from exponential backoff in a distributed microservice architecture.",
    service_tier: "deferred",
    background: true,
    store: true,
  });

  console.log(`Interaction ID: ${interaction.id}`);
  console.log(`Status: ${interaction.status}`);
  console.log(`Service tier: ${interaction.service_tier}`);
  return interaction.id ?? "";
}

await createDeferredInteraction("PROJECT_ID");
```

輸出內容與下列內容類似：

    Interaction ID: v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0
    Status: queued
    Service tier: deferred

### Python

```python
from google import genai

def create_deferred_interaction(project_id: str) -> str:
    client = genai.Client(
        enterprise=True,
        project=project_id,
        location="global",
    )

    interaction = client.interactions.create(
        model="gemini-4-argon",
        input=(
            "In two sentences, explain how a circuit breaker differs from "
            "exponential backoff in a distributed microservice architecture."
        ),
        service_tier="deferred",
        background=True,
        store=True,
    )

    print(f"Interaction ID: {interaction.id}")
    print(f"Status: {interaction.status}")
    print(f"Service tier: {interaction.service_tier}")
    return interaction.id or ""

create_deferred_interaction("PROJECT_ID")
```

輸出內容與下列內容類似：

    Interaction ID: v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0
    Status: queued
    Service tier: deferred

### 輪詢狀態並擷取 token 用量

在 `status` 為 `queued` 或 `in_progress` 時，請以退避方式輪詢 `interactions.get`。當輪次達到最終狀態時，請讀取 `output_text` 與 `usage`。

Deferred 層級的目標是在 24 小時內完成 95% 的輪次，且不提供以信用額度擔保的延遲 SLA。下表說明 `Interaction` 資源的 `status` 值：

| 狀態 | 最終狀態 | 意義與後續步驟 |
|---|---|---|
| `queued` | 否 | 已接受，等待容量。請以退避方式輪詢 `interactions.get`。請勿先要求 `stream=true`。 |
| `in_progress` | 否 | 執行中。請繼續輪詢 `interactions.get`，或以 `stream=true` 附加 SSE 串流。 |
| `requires_action` | 是 | 此輪次因模型發出的 `function_call` 步驟而結束。請執行工具，然後以 `previous_interaction_id` 建立新輪次。 |
| `requires_continuation` | 是 | 長解碼輪次因部分輸出與 `continuation_token` 而停止。請以 `previous_interaction_id` 與 `continuation_token` 繼續，省略 `input`，並提高 `max_output_tokens`。 |
| `completed` | 是 | 此輪次已完成。請讀取 `output_text` 與 `usage`，或在下一輪次將 `id` 作為 `previous_interaction_id` 傳遞。 |
| `incomplete` | 是 | 此輪次提早停止，例如達到 `max_output_tokens`。請檢查部分 `steps` 與 `usage`。 |
| `failed` | 是 | 此輪次發生執行階段錯誤，或超過 24 小時完成期限。API 不使用 `expired` 狀態。請檢查 `error`，然後提交新請求。 |
| `cancelled` | 是 | 呼叫 `interactions.cancel` 已在輪次完成前將其停止。 |

如果長解碼輪次以 `requires_continuation` 結束，請呼叫 `interactions.create` 並傳入 `previous_interaction_id`、`continuation_token`、`background=true`、`store=true` 與 `service_tier="deferred"` 來繼續。請省略 `input`，並將 `max_output_tokens` 設為高於目前為止已產生的 token 數量。如需瞭解每個最終狀態的計費方式，請參閱[定價與計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。

執行範例前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `INTERACTION_ID`：建立延遲模型呼叫時傳回的互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

### REST


在使用任何請求資料之前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `INTERACTION_ID`：建立延遲模型呼叫時傳回的互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。


HTTP 方法與網址：

```
GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" | Select-Object -Expand Content
```

回應會傳回類似下列內容的 JSON 酬載：

```
{
  "id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "status": "completed",
  "service_tier": "deferred",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again."
        }
      ]
    }
  ],
  "usage": {
    "total_input_tokens": 27,
    "total_output_tokens": 41,
    "total_tokens": 68
  }
}
```

<br />

### Node.js

```javascript
import { GoogleGenAI } from "@google/genai";

const PENDING_STATES = new Set(["queued", "in_progress"]);
const MAX_DELAY_MS = 30000;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function waitForDeferredInteraction(projectId, interactionId) {
  const ai = new GoogleGenAI({
    enterprise: true,
    project: projectId,
    location: "global",
  });

  let delayMs = 5000;
  let current = await ai.interactions.get(interactionId);

  while (PENDING_STATES.has(current.status)) {
    await sleep(delayMs);
    delayMs = Math.min(delayMs * 2, MAX_DELAY_MS);
    current = await ai.interactions.get(interactionId);
  }

  console.log(`Status: ${current.status}`);
  if (current.status === "failed") {
    throw new Error(`Deferred turn failed: ${JSON.stringify(current.error)}`);
  }
  if (current.output_text) {
    console.log(current.output_text);
  }
  if (current.usage) {
    console.log(`Input tokens: ${current.usage.total_input_tokens}`);
    console.log(`Output tokens: ${current.usage.total_output_tokens}`);
    console.log(`Total tokens: ${current.usage.total_tokens}`);
  }
  return current.output_text ?? "";
}

await waitForDeferredInteraction(
  "PROJECT_ID",
  "INTERACTION_ID",
);
```

輸出內容與下列內容類似：

    Status: completed
    Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again.
    Input tokens: 27
    Output tokens: 41
    Total tokens: 68

### Python

```python
import time
from google import genai

PENDING_STATES = frozenset({"queued", "in_progress"})
MAX_DELAY_SECONDS = 30.0

def wait_for_deferred_interaction(
    project_id: str,
    interaction_id: str,
) -> str:
    client = genai.Client(
        enterprise=True,
        project=project_id,
        location="global",
    )

    delay_seconds = 5.0
    current = client.interactions.get(interaction_id)

    while current.status in PENDING_STATES:
        time.sleep(delay_seconds)
        delay_seconds = min(delay_seconds * 2.0, MAX_DELAY_SECONDS)
        current = client.interactions.get(interaction_id)

    print(f"Status: {current.status}")
    if current.status == "failed":
        raise RuntimeError(f"Deferred turn failed: {current.error}")
    if current.output_text:
        print(current.output_text)
    if current.usage:
        print(f"Input tokens: {current.usage.total_input_tokens}")
        print(f"Output tokens: {current.usage.total_output_tokens}")
        print(f"Total tokens: {current.usage.total_tokens}")
    return current.output_text or ""

wait_for_deferred_interaction(
    "PROJECT_ID",
    "INTERACTION_ID",
)
```

輸出內容與下列內容類似：

    Status: completed
    Exponential backoff increases the wait time between retries to give a struggling service time to recover. A circuit breaker stops sending requests once failures pass a threshold, failing fast until the downstream service is healthy again.
    Input tokens: 27
    Output tokens: 41
    Total tokens: 68

### 選用：在呼叫執行期間串流輸出

在 `interactions.get` 回報 `status="in_progress"` 後，您可以附加 `stream=true` 的伺服器傳送事件 (SSE) 串流，並以 `last_event_id` 繼續已中斷的連線：

### REST

請在 `interactions.get` 網址後方附加 `?stream=true`。重新連線時，也請附加 `&last_event_id=EVENT_ID`，並將 `EVENT_ID` 替換為最後收到的事件 ID。

### Node.js

請逐一處理 `await ai.interactions.get(interactionId, { stream: true, last_event_id: lastEventId })`，記錄 `event.event_id`，並在 `step.delta` 事件上讀取 `event.delta?.text`。

### Python

請逐一處理 `client.interactions.get(interaction_id, stream=True, last_event_id=last_event_id)`，記錄 `event.event_id`，並在 `step.delta` 事件上讀取 `event.delta.text`。

如需 SSE 串流與重新連線的詳細資訊，請參閱 [Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)。

### 串聯多輪延遲工作流程

傳入 `completed` 或 `requires_action` 互動的 `id` 作為 `previous_interaction_id`，即可繼續多輪對話或傳回工具執行結果。`tools`、`system_instruction` 與 `generation_config` 等輪次範圍欄位不會自動沿用，因此請在需要這些欄位的每個輪次中傳入。串聯的輪次仍符合[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)的資格，不過快取的前置內容可能會在多小時的佇列等待期間過期。如需工具結果步驟結構描述，請參閱 [Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)。

執行範例前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `PREVIOUS_INTERACTION_ID`：前一輪次的 `completed` 或 `requires_action` 互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。

### REST


在使用任何請求資料之前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `PREVIOUS_INTERACTION_ID`：前一輪次已完成或需要採取動作的互動 ID，例如 `v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0`。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
cat > request.json << 'EOF'
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
EOF
```


然後執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。在終端機中執行下列指令，在目前目錄中建立或覆寫此檔案：

```
@'
{
  "model": "gemini-4-argon",
  "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
  "input": "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  "service_tier": "deferred",
  "background": true,
  "store": true
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

回應會傳回類似下列內容的 JSON 酬載：

```
{
  "id": "v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "model": "gemini-4-argon",
  "previous_interaction_id": "v1_ChpJd25XUXhPNlJqS1lBMk56UjdVOGdnPT0",
  "status": "queued",
  "service_tier": "deferred",
  "steps": []
}
```

<br />

### Node.js

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: "PROJECT_ID",
  location: "global",
});

const followUp = await ai.interactions.create({
  model: "gemini-4-argon",
  previous_interaction_id: "PREVIOUS_INTERACTION_ID",
  input:
    "Draft a one-paragraph rollout checklist for adding a circuit breaker to a payment gateway client without causing false trips.",
  service_tier: "deferred",
  background: true,
  store: true,
});

console.log(`Follow-up ID: ${followUp.id} (${followUp.status})`);
```

輸出內容與下列內容類似：

    Follow-up ID: v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0 (queued)

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

follow_up = client.interactions.create(
    model="gemini-4-argon",
    previous_interaction_id="PREVIOUS_INTERACTION_ID",
    input=(
        "Draft a one-paragraph rollout checklist for adding a circuit "
        "breaker to a payment gateway client without causing false trips."
    ),
    service_tier="deferred",
    background=True,
    store=True,
)

print(f"Follow-up ID: {follow_up.id} ({follow_up.status})")
```

輸出內容與下列內容類似：

    Follow-up ID: v1_Ch1Lm9RUXhPNlJqS1lBMk56UjdVOGdnPT0 (queued)

### 取消延遲模型呼叫

若要停止 `status` 為 `queued` 或 `in_progress` 的延遲互動，請呼叫 `interactions.cancel`。對處於任何其他狀態的互動呼叫 `interactions.cancel`，會傳回 HTTP `409`（`"code": "aborted"`）。如需瞭解取消對計費的影響，請參閱[定價與計費](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#pricing)。

執行範例前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `INTERACTION_ID`：`queued` 或 `in_progress` 互動的 ID，例如 `v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ`。

### REST


在使用任何請求資料之前，請先完成下列替換：

- `PROJECT_ID`：您的 Google Cloud 專案 ID，例如 `my-agent-project`。
- `INTERACTION_ID`：要取消的已排入佇列或進行中互動的 ID，例如 `v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ`。


HTTP 方法與網址：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel
```

若要傳送請求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel" | Select-Object -Expand Content
```

回應會傳回類似下列內容的 JSON 酬載：

```
{
  "id": "v1_ChpQcTNuWkVrN0xmUjJ4Yk1oVzhkSmc9PQ",
  "model": "gemini-4-argon",
  "status": "cancelled",
  "service_tier": "deferred"
}
```

<br />

### Node.js

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  enterprise: true,
  project: "PROJECT_ID",
  location: "global",
});

const cancelled = await ai.interactions.cancel("INTERACTION_ID");
console.log(`Status: ${cancelled.status}`);
```

輸出內容如下：

    Status: cancelled

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

cancelled = client.interactions.cancel("INTERACTION_ID")
print(f"Status: {cancelled.status}")
```

輸出內容如下：

    Status: cancelled

## 定價、配額與安全控制

在 Deferred 層級上執行正式環境工作負載之前，請先檢閱計費規則、配額、酬載限制與安全控制。

### 定價與計費

與 [Standard 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)費率相比，延遲模型呼叫的輸入、輸出與思考 token 享有 50% 折扣。計費遵循下列規則：

- **折扣疊加**：延遲折扣可與合約折扣及[隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) token 折扣疊加使用，適用於快取後的費率。
- **不會退回標準費率**：延遲請求絕不會溢出或降級至 Standard PayGo，因此不會以未折扣的隨選費率計費。
- **按模型呼叫計費**：系統會針對輪次進行的每次模型呼叫計費。以 `completed`、`incomplete`、`requires_action` 或 `requires_continuation` 結束的輪次，會以延遲費率計費。
- **已取消的輪次**：在 `queued` 狀態時取消的輪次不計費。如果在 `in_progress` 狀態時取消輪次，已開始的模型呼叫會計費，包括在產生中途遭到中斷的呼叫。
- **失敗的輪次**：以 `failed` 結束的單次呼叫輪次不計費，包括超過 24 小時完成期限的輪次。在多步驟伺服器端工具迴圈中，失敗前已完成的模型呼叫會計費，但失敗的呼叫不計費。
- **串聯的輪次**：`previous_interaction_id` 鏈結中的每個輪次會分別計費。取消後續輪次或後續輪次失敗，不會改變先前輪次的費用。

如需各模型的 token 費率，請參閱 [Agent Platform 定價頁面](https://cloud.google.com/model-garden/pricing)。

### 配額、酬載限制與保留期限

Deferred 層級沒有專屬的模型呼叫配額。延遲呼叫共用 Flex 隨用隨付配額（`flex_requests_per_minute_per_project_per_base_model`，3,000 RPM），系統會在 `interactions.create` 傳回 `queued` 後，於每次模型呼叫時檢查此配額。主要專案配額與系統限制包括下列各項：

- **建立與並行配額**：建立時 `stateful_genai_interaction_creations` 最高 100 RPM 或無上限。`concurrent_interaction_generations` 最高 500 個，視您的配額層級而定。
- **每日有狀態輸送量（固定）**：每專案每天寫入 240 GiB、讀取 480 GiB。
- **酬載與保留期限限制**：每次 `interactions.create` 呼叫最多 9.75 MiB 未壓縮 HTTP 主體，狀態保留 7 天。鏈結最多支援 100 個不同的 Cloud Storage (`gs://`) URI。

如需完整的配額表格與控制台操作說明，請參閱 [Deferred 層級配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#deferred-tier-quotas)。

### 安全與合規控制

由於 Deferred 層級會在 `global` 端點上排入佇列並保存狀態，請確認其支援的治理控制符合您的合規需求：

- **支援的控制**：[VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt) (VPC-SC；外部 `mcp_server` 工具不得在邊界內使用）、[Access Transparency](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview.md.txt) (AXT)、Cloud Audit Logs 與 FedRAMP High。
- **不支援的控制**：無狀態零資料保留（`store=false` 與強制執行 `constraints/vertexai.disableAPIStorage` 皆會傳回 HTTP `400`，並附 `"code": "invalid_request"`）、[客戶管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt) (CMEK)、[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)、DoD IL5 與 ITAR。

如需完整的功能矩陣，請參閱 [生成式 AI 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt#deferred-tier)。

## 疑難排解

下表說明 Deferred 層級上的常見錯誤與解決方法：

| 錯誤或狀態 | 常見原因 | 解決方法 |
|---|---|---|
| `400` (`error.code: "invalid_request"`；端點、旗標或模型） | 非 `global` 端點、不支援的模型，或在 `interactions.create` 上設定無效的 `background`、`store` 或 `stream` 旗標。 | 以 `locations/global` 為目標，使用[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt#supported-models)，設定 `background=true` 與 `store=true`，並省略 `stream=true`。 |
| `400` (`error.code: "invalid_request"`；酬載、URI 或工具） | 未壓縮主體超過 9.75 MiB、鏈結超過 100 個 `gs://` URI，或在 VPC-SC 內使用外部 `mcp_server` 工具。 | 將大型檔案以 `gs://` URI 傳遞（每條鏈結最多 100 個），並在 VPC-SC 內省略外部 `mcp_server` 工具。 |
| `400` (`error.code: "invalid_request"`，在 `interactions.create` 上；`interactions.delete` 上 `status: "FAILED_PRECONDITION"`） | - 已強制執行 `constraints/vertexai.disableAPIStorage` 政策。 - `interactions.create` 串連至 `queued` 或 `in_progress` 輪次，或在 `requires_continuation` 上設定 `input`。 - `interactions.delete` 以 `queued` 或 `in_progress` 輪次為目標。 | - 請使用允許 API 狀態保存的專案。 - 僅串連至最終輪次。在 `requires_continuation` 上，請傳入 `continuation_token` 並省略 `input`。 - 刪除前，請先取消進行中的輪次。 |
| `401` (`status: "UNAUTHENTICATED"` 或 `error.code: "authentication"`） | 您的 gcloud CLI 憑證（REST 範例）或 ADC（Google Gen AI SDK 範例）遺失或已過期。 | 對於 REST 範例，請執行 `gcloud auth login`。對於 Google Gen AI SDK 範例，請執行 `gcloud auth application-default login`。然後重試請求。 |
| `403` (`status: "PERMISSION_DENIED"` 或 `error.code: "permission_denied"`） | - 呼叫者沒有 `roles/aiplatform.user`。 - 呼叫者在 `gs://` 輸入上沒有 `storage.objects.get`。 | 請授予 `roles/aiplatform.user`。對於 Cloud Storage 輸入，也請授予 `roles/storage.objectViewer`。 |
| `404` (`error.code: "not_found"`；`interactions.delete` 上 `status: "NOT_FOUND"`） | 互動或 `previous_interaction_id` 不存在或已刪除。也可能屬於非 `global` 端點，或已超過 7 天保留期限。 | 請在 `global` 端點上檢查互動 ID。如果父輪次已過期，請在不使用 `previous_interaction_id` 的情況下開始新鏈結。 |
| `409` (`error.code: "aborted"`） | `interactions.cancel` 以已處於最終狀態的互動為目標：`requires_action`、`requires_continuation`、`completed`、`incomplete`、`failed` 或 `cancelled`。 | 請先使用 `interactions.get` 檢查 `status`。您只能取消 `queued` 與 `in_progress` 互動。 |
| `429` (`error.code: "too_many_requests"`） | 專案超過每專案配額，例如互動建立速率、並行互動產生數或每日有狀態輸送量。 | - 在 `Retry-After` 標頭指定的延遲後，以退避與抖動重試。 - 在 [Deferred 層級配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#deferred-tier-quotas) 中申請可調整的配額提升。每日輸送量限制為固定值。 |
| `status="failed"` | - 上游模型或工具發生失敗，或輪次超過 24 小時完成期限。 - 請求使用 `*-cyber*` 模型，且專案沒有許可清單存取權。 | - 請檢查 `interactions.get` 傳回的 `error` 欄位，然後提交新的 `interactions.create` 請求。 - 對於 Cyber 模型，請向 Google Cloud 客戶團隊確認許可清單存取權。 |

## 後續步驟

探索非同步與有狀態 Gemini 工作負載的相關指南與參考文件：

- 請在[用量選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt)中比較運算模式。
- 請在 [Interactions API 開發人員指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt)中建置有狀態多輪應用程式。
- 請在[自主 agent 排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/efficiency/autonomous-scheduling.md.txt)中排程 ADK agent 與受管理研究執行。
- 請在 [Interactions API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)中探索方法結構描述。
