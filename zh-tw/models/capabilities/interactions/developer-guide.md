---
title: "Interactions API 開發人員指南"
original_title: "Developer Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> 如需 Interactions API 的使用範例，請在下列任一環境中執行「Gemini API: Getting started with Interactions API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_interactions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fgetting-started%2Fintro_interactions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/getting-started/intro_interactions_api.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/getting-started/intro_interactions_api.ipynb)

Interactions API 提供統一且具狀態的介面，可在 Gemini Enterprise Agent Platform 上使用 Gemini 模型與自主代理程式建構生成式 AI 應用程式。使用 Interactions API，您可以管理工作階段儲存空間與多回合對話、即時串流回應、強制結構化輸出、叫用內建工具與接地、執行函式呼叫，以及協調長時間執行的背景任務。

本指南說明如何安裝 Google Gen AI SDK、驗證您的用戶端，並實作常見的互動工作流程。互動生命週期的概念詳細資訊，請參閱 [Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)。

## 開始之前

在向 Interactions API 送出請求之前，請先設定您的 Google Cloud 專案與開發環境：

<br />

### 關鍵概念

請先查看下列概念，以瞭解 Interactions API 如何管理狀態與回應：

- **`Interaction`**：Interactions API 以一個核心資源為中心：`Interaction`。`Interaction` 代表對話或任務中的一個完整回合，追蹤模型思考、工具呼叫與最終輸出的時間順序。它為提示詞-回應互動與複雜的多步驟代理程式工作流程提供統一的封裝。

- **具狀態保留**：互動預設會儲存在伺服器端（Python 中為 `store=True`，TypeScript/JavaScript 中為 `store: true`）。已儲存的互動會保留 7 天，之後自動刪除。設定 `store=False` 可改用無狀態模式，停用伺服器端保留，並符合 Zero Data Retention (ZDR)。無狀態模式也會停用 `previous_interaction_id` 串連與非同步執行（`background=True`）。

- **回應輔助工具**：Google Gen AI SDK `2.3.0` 版及後續版本在互動回應上提供便利屬性，包括 `interaction.output_text`、`interaction.output_image` 與 `interaction.output_audio`。使用 `interaction.output_text` 讀取文字回應，無須手動索引 steps 陣列（例如 `interaction.steps[-1].content[0].text`）。

### 需求

在與 Interactions API 整合之前，請確認您的環境與請求符合下列需求：

- **SDK 版本支援**：使用其中一個[支援的 Google Gen AI SDK 程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions#sdks)。

- **支援的模型**：使用受支援的 Gemini 3 或後續模型。較早的模型系列不支援此 API。支援模型的完整清單，請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt#supported-models)與[遷移至最新模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate.md.txt)。

- **回合範圍參數**：`tools`、`system_instruction` 與 `generation_config` 等設定參數只適用於目前的回合。如果您的工作流程需要在多回合對話中持續使用這些參數，請在後續每個互動回合都傳遞它們。

- **Gemini 4 Argon 上的長解碼**：如要在 `gemini-4-argon` 或 `gemini-4-argon-cyber-permissive` 上生成超過 65,536 tokens 的單回合輸出（最多 1,048,576 tokens 減去輸入 tokens），請使用 Google Gen AI SDK 自動接續（Python 為 `google-genai >= 2.34.0`、TypeScript/JavaScript 為 `@google/genai >= 2.32.0`、Go 為 `>= 1.77.0`、Java 為 `>= 1.80.0`）、`background=True`，或在 `v1beta1` 端點上使用 `continuation_token`。程式碼範例與接續規則，請參閱 [Gemini 4 Argon 開發人員指南中的長解碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-4-argon#long-decodes)。

> [!TIP]
> **提示：** 如果您使用 AI 程式撰寫助理，可以從 [`google/skills` GitHub 存放庫](https://github.com/google/skills/blob/main/skills/cloud/gemini-interactions-api/SKILL.md)安裝 Interactions API 代理程式技能。

## 安裝 Google Gen AI SDK

為您偏好的語言安裝或升級 Google Gen AI SDK：

### Python

```bash
pip install --upgrade "google-genai>=2.3.0"
```

### TypeScript / JavaScript

```bash
npm install "@google/genai>=2.3.0"
```

### Go

```bash
go get google.golang.org/genai
```

### Java

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>1.78.0</version>
  </dependency>
</dependencies>
```

## 驗證您的用戶端

您可以使用下列任一驗證方法，連線至 Agent Platform 上的 Interactions API：

- [使用 Application Default Credentials 的 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#connect-adc)
- [使用 API 金鑰的快速模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#connect-api-key)

### 使用 Google Cloud 專案與 Application Default Credentials (ADC) 連線

此驗證方法適用於 Google Cloud 上的企業工作負載與正式部署。如要使用 Application Default Credentials (ADC) 進行驗證，請以以下屬性初始化用戶端：

- `enterprise=True`
- `project="PROJECT_ID"`
- `location="global"`

如果您尚未設定本機憑證，請執行 `gcloud auth application-default login`。

在下列程式碼範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID。

> [!NOTE]
> **注意：** 程式碼範例使用 `gemini-3.8-flash` 作為範例。最適合您使用案例的模型識別碼，請參閱[支援的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions#supported-models)。

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain serverless computing in one sentence.",
)

print(interaction.output_text)
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Explain serverless computing in one sentence.",
});

console.log(interaction.output_text);
```

### REST

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Explain serverless computing in one sentence."
      }]
    }]
  }'
```

> [!TIP]
> **提示：** 您也可以使用環境變數設定 SDK，讓 `genai.Client()` 自動解析您的專案設定，無須內嵌引數：`export GOOGLE_GENAI_USE_ENTERPRISE=true`、`export GOOGLE_CLOUD_PROJECT="PROJECT_ID"` 與 `export GOOGLE_CLOUD_LOCATION="global"`。

### 使用快速模式（API 金鑰）連線

此驗證方法適用於快速原型開發、輕量指令碼，或以 API 金鑰進行驗證的環境。初始化用戶端時傳入您的 API 金鑰，或在 `x-goog-api-key` HTTP 標頭中傳入。

在下列程式碼範例中，請將 <var translate="no">API_KEY</var> 取代為您的 API 金鑰，並將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID。

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    api_key="API_KEY",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain serverless computing in one sentence.",
)

print(interaction.output_text)
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    apiKey: "API_KEY",
});

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Explain serverless computing in one sentence.",
});

console.log(interaction.output_text);
```

### REST

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "x-goog-api-key: API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Explain serverless computing in one sentence."
      }]
    }]
  }'
```

## 常見的互動工作流程

設定好用戶端之後，您可以使用 `interactions.create` 方法管理工作階段儲存空間與多回合對話、即時串流輸出 tokens、生成通過架構驗證的 JSON、叫用內建工具與接地、呼叫外部函式，以及執行自主代理程式。

### 管理工作階段儲存空間與對話狀態

Interactions API 同時支援伺服器端具狀態儲存（`store=True`，預設）與用戶端管理的無狀態執行（`store=False`）。下表比較具狀態與無狀態互動模式：

| 功能 | 具狀態模式（`store=true`，預設） | 無狀態模式（`store=false`） |
|---|---|---|
| **伺服器端保存** | 將輸入、中間步驟與輸出儲存在伺服器上 7 天。 | 停用伺服器端互動儲存，以支援 [Zero Data Retention (ZDR)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention) 工作流程。 |
| **多回合脈絡** | 在 `previous_interaction_id` 中傳遞前一個互動的 `id`，串連各回合。 | 每一回合都需要在 `input` 中傳遞先前對話 `steps` 的完整陣列。傳遞 `previous_interaction_id` 會傳回 `400 Bad Request` 錯誤。 |
| **背景執行（`background=true`）** | 支援長時間執行的模型與代理程式互動。 | 不支援。非同步背景執行需要伺服器端狀態保存。 |
| **工作階段生命週期方法** | 支援擷取（`get`）、列出（`list`）、取消（`cancel`）與刪除（`delete`）互動。 | 在同步或串流回應完成後無法擷取。 |
| **靜態加密** | 預設使用 Google 擁有且管理的加密金鑰加密，或在 `us` 與 `eu` 多區域中使用[客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#cmek)。 | 沒有互動狀態會以靜態方式儲存。 |

#### 執行具狀態的多回合對話

Interactions API 預設會將對話狀態儲存在伺服器上（Python 中為 `store=True`，TypeScript/JavaScript 中為 `store: true`）。如要繼續既有的對話，請將前一個互動的 `id` 傳遞至 `previous_interaction_id` 參數。Agent Platform 會擷取已儲存的對話脈絡、附加新的回合，並重複使用快取的前置 tokens。

在跨端點串連互動時，請遵守下列位置規則：

- **相同位置**：您可以在相同位置內串連互動（例如 `global` 到 `global`、`us` 到 `us`，或 `eu` 到 `eu`）。

- **跨不同位置**：不支援跨不同端點位置串連（在 `global` 與 `us` 或 `eu` 之間，或在 `us` 與 `eu` 之間）。每個端點都將互動狀態儲存在隔離的儲存空間中，因此參照在其他位置建立的互動 ID 會傳回 `404 Not Found` 錯誤。

在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Turn 1: Start a stateful conversation (store=True by default)
turn1 = client.interactions.create(
    model="gemini-3.8-flash",
    input="Hi! My name is John. I am working on AI agents.",
    store=True,
)
print(f"Turn 1: {turn1.output_text}")

# Turn 2: Reference the stored conversation state using previous_interaction_id
turn2 = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is my name?",
    previous_interaction_id=turn1.id,
)
print(f"Turn 2: {turn2.output_text}")
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

// Turn 1: Start a stateful conversation (store: true by default)
const turn1 = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Hi! My name is John. I am working on AI agents.",
    store: true,
});
console.log(`Turn 1: ${turn1.output_text}`);

// Turn 2: Reference the stored conversation state using previous_interaction_id
const turn2 = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "What is my name?",
    previous_interaction_id: turn1.id,
});
console.log(`Turn 2: ${turn2.output_text}`);
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

// Turn 1: Start a stateful conversation (store is true by default)
CreateModelInteraction req1 =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(InteractionsInput.of("Hi! My name is John. I am working on AI agents."))
        .store(true)
        .build();

Interaction turn1 =
    client.interactions.create(CreateInteractionRequestBody.of(req1)).interaction().orElseThrow();
System.out.println("Turn 1: " + turn1.outputText().orElse(""));

// Turn 2: Reference the stored conversation state using previousInteractionId
CreateModelInteraction req2 =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .previousInteractionId(turn1.id().orElseThrow())
        .input(InteractionsInput.of("What is my name?"))
        .build();

Interaction turn2 =
    client.interactions.create(CreateInteractionRequestBody.of(req2)).interaction().orElseThrow();
System.out.println("Turn 2: " + turn2.outputText().orElse(""));
```

### REST

```bash
# Turn 1: Start a stateful conversation
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "store": true,
    "input": "Hi! My name is John. I am working on AI agents."
  }'

# Turn 2: Pass the interaction ID from Turn 1 in previous_interaction_id
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
    "input": "What is my name?"
  }'
```

#### 執行無狀態的多回合對話

如果您的工作負載需要 [Zero Data Retention (ZDR)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt#customer-data-retention)，請在每個請求上明確設定 `store=False`（TypeScript/JavaScript 中為 `store: false`，REST 中為 `"store": false`）。

在無狀態模式下，您需要在用戶端管理對話記錄，方法是維護一份 [`Step`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:Step) 物件清單（`user_input`、`thought`、`function_call`、`function_result` 與 `model_output`），並在每一回合將累積的 `steps` 陣列送入 `input`：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

history = [
    {
        "type": "user_input",
        "content": [{"type": "text", "text": "Hi! My name is John."}],
    }
]

# Turn 1: Stateless request (store=False)
turn1 = client.interactions.create(
    model="gemini-3.8-flash",
    input=history,
    store=False,
)
print(f"Turn 1: {turn1.output_text}")

# Append the model's generated steps and the next user turn to local history
history.extend(turn1.steps)
history.append(
    {
        "type": "user_input",
        "content": [{"type": "text", "text": "What is my name?"}],
    }
)

# Turn 2: Send the full step history with store=False
turn2 = client.interactions.create(
    model="gemini-3.8-flash",
    input=history,
    store=False,
)
print(f"Turn 2: {turn2.output_text}")
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI, Step } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

const history: Step[] = [
    {
        type: "user_input",
        content: [{ type: "text", text: "Hi! My name is John." }],
    },
];

// Turn 1: Stateless request (store: false)
const turn1 = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: history,
    store: false,
});
console.log(`Turn 1: ${turn1.output_text}`);

// Append the model's generated steps and the next user turn to local history
if (turn1.steps) {
    history.push(...turn1.steps);
}
history.push({
    type: "user_input",
    content: [{ type: "text", text: "What is my name?" }],
});

// Turn 2: Send the full step history with store: false
const turn2 = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: history,
    store: false,
});
console.log(`Turn 2: ${turn2.output_text}`);
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.UserInputContent;
import com.google.genai.gaos.models.interactions.UserInputStep;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.ArrayList;
import java.util.List;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

List<Step> history = new ArrayList<>();
history.add(
    Step.of(
        UserInputStep.builder()
            .content(
                List.of(
                    UserInputContent.of(
                        TextContent.builder().text("Hi! My name is John.").build())))
            .build()));

// Turn 1: Stateless request (store(false))
CreateModelInteraction req1 =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(InteractionsInput.ofSteps(history))
        .store(false)
        .build();

Interaction turn1 =
    client.interactions.create(CreateInteractionRequestBody.of(req1)).interaction().orElseThrow();
System.out.println("Turn 1: " + turn1.outputText().orElse(""));

// Append the model's generated steps and the next user turn to local history
turn1.steps().ifPresent(history::addAll);
history.add(
    Step.of(
        UserInputStep.builder()
            .content(
                List.of(
                    UserInputContent.of(
                        TextContent.builder().text("What is my name?").build())))
            .build()));

// Turn 2: Send the full step history with store(false)
CreateModelInteraction req2 =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(InteractionsInput.ofSteps(history))
        .store(false)
        .build();

Interaction turn2 =
    client.interactions.create(CreateInteractionRequestBody.of(req2)).interaction().orElseThrow();
System.out.println("Turn 2: " + turn2.outputText().orElse(""));
```

### REST

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "store": false,
    "input": [
      {
        "type": "user_input",
        "content": [{"type": "text", "text": "Hi! My name is John."}]
      },
      {
        "type": "model_output",
        "content": [{"type": "text", "text": "Hello John! How can I help you today?"}]
      },
      {
        "type": "user_input",
        "content": [{"type": "text", "text": "What is my name?"}]
      }
    ]
  }'
```

#### 保留與工作階段生命週期

已儲存的互動（`store=True`）遵循下列保留與分支規則：

- **7 天存活時間 (TTL)**：每個已儲存的互動會自其 `created` 時間戳起保留 7 天，並在 7 天 TTL 到期時自動刪除。

- **父項與子項獨立儲存**：當您使用 `previous_interaction_id` 串連新回合時，Agent Platform 會將祖先對話記錄複製到新的互動記錄中。由於每個回合都儲存自己的對話記錄副本，較早回合到期或刪除會產生下列影響：

  - **從較晚的回合繼續可以成功**：如果回合 1（`interaction_1`）在回合 2（`interaction_2`）已建立後到期或被刪除，您仍可使用 `previous_interaction_id=interaction_2.id` 建立回合 3，直到 `interaction_2` 本身到期或被刪除為止。

  - **從已到期或已刪除的回合分支會失敗**：嘗試直接參照已到期或已刪除的互動 ID，在 `previous_interaction_id` 中建立新互動，會傳回 `400 Bad Request`（`Previous Interaction ID not found`）錯誤。

#### 擷取、列出、取消與刪除已儲存的互動

您可以在互動的整個生命週期中，使用下列方法檢查與管理已儲存的互動：

- **擷取互動（[`interactions.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#getInteractionById)）**：依 `id` 取得完整的 `Interaction` 資源，包括 `user_input` 步驟、中間的 `thought` 與工具步驟，以及 `model_output` 步驟。設定 `stream=True`（以及選用的 `last_event_id`）可串流或恢復進行中的互動。

- **列出互動（[`interactions.list`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#listInteractions)）**：透過 REST 使用 `page_size`（預設 `10`，上限 `500`）與 `page_token`，查詢專案中已儲存的互動 ID。傳回 [`InteractionMetadata`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:InteractionMetadata) 資源清單。

- **取消進行中的互動（[`interactions.cancel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#cancelInteractionById)）**：停止處於 `in_progress` 或 `requires_action` 狀態的非同步背景互動（`background=True`），並將其狀態轉換為 `cancelled`。取消前已生成的 tokens 仍會向您收費。

- **刪除已儲存的互動（[`interactions.delete`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#deleteInteraction)）**：在 7 天 TTL 到期之前，永久移除已儲存的互動。只有處於終止狀態（`completed`、`failed` 或 `cancelled`）的互動可以刪除；如果互動仍在背景執行，請先取消再刪除。

在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID，並將 <var translate="no">INTERACTION_ID</var> 取代為目標互動 ID：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Retrieve a stored interaction by ID
interaction = client.interactions.get(id="INTERACTION_ID")
print(f"Status: {interaction.status}")

# Cancel an in-progress background interaction
cancelled = client.interactions.cancel(id="INTERACTION_ID")
print(f"After cancel: {cancelled.status}")

# Delete a completed, failed, or cancelled interaction before its 7-day TTL
client.interactions.delete(id="INTERACTION_ID")
print("Interaction deleted.")
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

// Retrieve a stored interaction by ID
const interaction = await ai.interactions.get("INTERACTION_ID");
console.log(`Status: ${interaction.status}`);

// Cancel an in-progress background interaction
const cancelled = await ai.interactions.cancel("INTERACTION_ID");
console.log(`After cancel: ${cancelled.status}`);

// Delete a completed, failed, or cancelled interaction before its 7-day TTL
await ai.interactions.delete("INTERACTION_ID");
console.log("Interaction deleted.");
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionStatus;
import com.google.genai.gaos.models.operations.CancelInteractionByIdResponse;
import com.google.genai.gaos.models.operations.GetInteractionByIdRequest;
import com.google.genai.gaos.models.operations.GetInteractionByIdResponse;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

String interactionId = "INTERACTION_ID";

// Retrieve a stored interaction by ID
GetInteractionByIdResponse getResponse =
    client.interactions.get(new GetInteractionByIdRequest(interactionId));
Interaction interaction = getResponse.interaction().orElseThrow();
System.out.println("Status: " + interaction.status().map(InteractionStatus::value).orElse(""));

// Cancel an in-progress background interaction
CancelInteractionByIdResponse cancelResponse = client.interactions.cancel(interactionId);
Interaction cancelled = cancelResponse.interaction().orElseThrow();
System.out.println("After cancel: " + cancelled.status().map(InteractionStatus::value).orElse(""));

// Delete a completed, failed, or cancelled interaction before its 7-day TTL
client.interactions.delete(interactionId);
System.out.println("Interaction deleted.");
```

### REST

```bash
# Retrieve a stored interaction by ID
curl -X GET "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"

# List stored interactions (up to 500 per page)
curl -X GET "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions?page_size=10" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"

# Cancel an in-progress background interaction
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID/cancel" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"

# Delete a completed, failed, or cancelled interaction
curl -X DELETE "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions/INTERACTION_ID" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"
```

#### 具狀態儲存空間的配額與限制

除了模型 token 與請求速率限制之外，具狀態互動（`store=True`）還受下列專案層級的儲存與並行限制：

| 配額或系統限制 | 預設限制（每個專案） | 說明 |
|---|---|---|
| **每天具狀態互動建立輸送量** | 每天 `240 GiB` | 在 `store=true` 的 `interactions.create` 請求中，每天寫入伺服器端儲存空間的互動資料總量上限。 |
| **每天具狀態互動擷取輸送量** | 每天 `480 GiB` | 在 `interactions.get` 請求，以及使用 `previous_interaction_id` 載入先前回合的多回合請求中，每天讀取的已儲存互動資料總量上限。 |
| **並行的具狀態互動** | `500` 個並行互動 | 專案中同時執行的有效具狀態互動數量上限。 |

如需在 Agent Platform 上查看與管理配額的詳細資訊，請參閱[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

### 即時串流回應

如要降低互動式應用程式感知到的延遲，您可以在模型回應生成時即時串流。呼叫 `interactions.create` 時設定 `stream=True`（TypeScript/JavaScript 中為 `stream: true`），即可接收可疊代的伺服器送出事件串流。篩選 `step.delta` 事件，即可在文字區塊到達時增量呈現：

### Python

```python
response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Write a short poem about debugging.",
    stream=True,
)

for event in response:
    if event.event_type == "step.delta" and hasattr(event.delta, "text"):
        print(event.delta.text, end="", flush=True)
print()
```

### TypeScript / JavaScript

```typescript
const responseStream = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Write a short poem about debugging.",
    stream: true,
});

for await (const event of responseStream) {
    if (event.event_type === "step.delta" && event.delta && "text" in event.delta) {
        process.stdout.write(event.delta.text);
    }
}
console.log();
```

### 生成結構化輸出

當您的應用程式需要可預測、機器可讀格式的回應時，您可以限制模型輸出，使其符合特定的 JSON 架構。將您的目標架構——例如 Python 中的 Pydantic 模型 JSON 架構，或 TypeScript/JavaScript 中的 `Type` 架構物件——直接傳遞至多型 `response_format` 參數：

### Python

```python
from pydantic import BaseModel, Field

class Book(BaseModel):
    title: str = Field(description="The title of the book")
    author: str = Field(description="The book's author")
    year_published: int

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Recommend one famous sci-fi book.",
    response_format=Book.model_json_schema(),
)

# The output text is valid JSON matching the Book schema
print(interaction.output_text)
```

### TypeScript / JavaScript

```typescript
import { Type } from "@google/genai";

const BookSchema = {
    type: Type.OBJECT,
    properties: {
        title: { type: Type.STRING, description: "The title of the book" },
        author: { type: Type.STRING, description: "The book's author" },
        yearPublished: { type: Type.INTEGER },
    },
    required: ["title", "author", "yearPublished"],
};

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Recommend one famous sci-fi book.",
    response_format: BookSchema,
});

console.log(interaction.output_text);
```

### 使用函式呼叫（工具使用）

函式呼叫讓模型可以要求執行自訂函式或外部 API，以在形成最終回應之前收集資訊。在具狀態互動工作流程中，函式呼叫遵循兩回合模式：

1. **宣告並傳遞工具**：在初始請求的 `tools` 參數中提供您的函式宣告。

2. **執行並傳回結果**：檢查回應步驟（`interaction.steps`）中的 `function_call` 步驟，使用模型提供的 `arguments` 執行您的本機函式，然後送出後續互動，其中包含以 `call_id` 與 `previous_interaction_id` 連結的 `function_result` 項目。

### Python

```python
# Define a declarative function tool schema
stock_tool = {
    "type": "function",
    "name": "get_stock_price",
    "description": "Gets the stock price for a given ticker symbol.",
    "parameters": {
        "type": "object",
        "properties": {
            "ticker": {"type": "string", "description": "The stock ticker symbol"}
        },
        "required": ["ticker"],
    },
}

def get_stock_price(ticker: str) -> float:
    """Executes the local tool function."""
    if ticker.upper() == "GOOG":
        return 175.50
    return 100.0

# Turn 1: Pass the tool declaration to the model
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="What is the stock price of GOOG?",
    tools=[stock_tool],
)

# Inspect the interaction steps for function call requests
for step in interaction.steps:
    if step.type == "function_call" and step.name == "get_stock_price":
        ticker_arg = step.arguments.get("ticker")
        price = get_stock_price(ticker_arg)

        # Turn 2: Submit the function execution result to the conversation
        final_turn = client.interactions.create(
            model="gemini-3.8-flash",
            input=[{
                "type": "function_result",
                "call_id": step.id,
                "result": {"price": price},
            }],
            previous_interaction_id=interaction.id,
        )
        print(final_turn.output_text)
```

### TypeScript / JavaScript

```typescript
// Define a declarative function tool schema
const stockTool = {
    type: "function",
    name: "getStockPrice",
    description: "Gets the stock price for a given ticker symbol.",
    parameters: {
        type: "object",
        properties: {
            ticker: { type: "string", description: "The stock ticker symbol" },
        },
        required: ["ticker"],
    },
};

function getStockPrice({ ticker }: { ticker: string }): number {
    if (ticker.toUpperCase() === "GOOG") return 175.50;
    return 100.00;
}

// Turn 1: Pass the tool declaration to the model
const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "What is the stock price of GOOG?",
    tools: [stockTool],
});

// Inspect the interaction steps for function call requests
for (const step of interaction.steps ?? []) {
    if (step.type === "function_call" && step.name === "getStockPrice") {
        const tickerArg = step.arguments.ticker as string;
        const price = getStockPrice({ ticker: tickerArg });

        // Turn 2: Submit the function execution result to the conversation
        const finalTurn = await ai.interactions.create({
            model: "gemini-3.8-flash",
            input: [{
                type: "function_result",
                call_id: step.id,
                result: { price },
            }],
            previous_interaction_id: interaction.id,
        });
        console.log(finalTurn.output_text);
    }
}
```

### 使用內建工具

除了用戶端[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#function-calling)之外，Interactions API 也為 Gemini 3 模型支援內建的伺服器端工具。當您在 `tools` 參數中啟用內建工具時，Agent Platform 會在單一 `interactions.create` 呼叫期間在伺服器上執行該工具，並將工具叫用（`*_call`）與輸出（`*_result`）步驟記錄在 `interaction.steps` 中。

Interactions API 支援下列內建工具：

- **[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#code-execution)** (`{"type": "code_execution"}`)：在沙箱環境中生成並執行 Python 程式碼，進行計算、資料分析與以程式碼為基礎的推理。支援的程式庫、計費與限制，請參閱[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt)。

- **[URL 脈絡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#url-context)** (`{"type": "url_context"}`)：擷取並分析提示詞中所含公開網路 URL 的內容。索引快取、即時擷取，以及將 URL 脈絡與搜尋結合的詳細資訊，請參閱 [URL 脈絡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt)。

- **[使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#grounding)** (`{"type": "google_search"}`)：以即時網路資訊為模型回應接地，並傳回內嵌引文。請參閱[使用 Google 搜尋為回應接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#grounding)。

- **[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt)** (`{"type": "computer_use"}`)：啟用瀏覽器與使用者介面自動化工作流程。設定與安全控制，請參閱[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt)。

#### 執行 Python 程式碼

如要啟用程式碼執行，請在 `tools` 清單中納入 `{"type": "code_execution"}`。傳回的 `interaction.steps` 陣列包含 `code_execution_call` 步驟（帶有 `arguments.code` 與 `arguments.language`）、`code_execution_result` 步驟（帶有 `result` 與 `is_error`），以及最終的 `model_output` 步驟。

在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Calculate the 50th Fibonacci number and find its closest prime.",
    tools=[{"type": "code_execution"}],
)

for step in interaction.steps:
    if step.type == "code_execution_call":
        print(f"Generated code:\n{step.arguments.code}")
    elif step.type == "code_execution_result":
        print(f"Execution result:\n{step.result}")
    elif step.type == "model_output":
        for content in step.content:
            if content.type == "text":
                print(content.text)
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Calculate the 50th Fibonacci number and find its closest prime.",
    tools: [{ type: "code_execution" }],
});

for (const step of interaction.steps ?? []) {
    if (step.type === "code_execution_call") {
        console.log(`Generated code:\n${step.arguments?.code}`);
    } else if (step.type === "code_execution_result") {
        console.log(`Execution result:\n${step.result}`);
    } else if (step.type === "model_output") {
        for (const content of step.content ?? []) {
            if (content.type === "text") {
                console.log(content.text);
            }
        }
    }
}
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CodeExecution;
import com.google.genai.gaos.models.interactions.CodeExecutionCallStep;
import com.google.genai.gaos.models.interactions.CodeExecutionResultStep;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

CreateModelInteraction request =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(
            InteractionsInput.of(
                "Calculate the 50th Fibonacci number and find its closest prime."))
        .tools(List.of(CodeExecution.builder().build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(request)).interaction().orElseThrow();

for (Step step : interaction.steps().orElse(List.of())) {
    if (step instanceof CodeExecutionCallStep callStep) {
        callStep
            .arguments()
            .flatMap(args -> args.code())
            .ifPresent(code -> System.out.println("Generated code:\n" + code));
    } else if (step instanceof CodeExecutionResultStep resultStep) {
        resultStep
            .result()
            .ifPresent(res -> System.out.println("Execution result:\n" + res));
    }
}
System.out.println(interaction.outputText().orElse(""));
```

### REST

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Calculate the 50th Fibonacci number and find its closest prime.",
    "tools": [{"type": "code_execution"}]
  }'
```

#### 使用 URL 脈絡擷取網頁內容

如要讓模型擷取並分析提示詞中參照的網頁，請在 `tools` 清單中納入 `{"type": "url_context"}`。API 會將擷取的 URL 記錄在 `url_context_call` 與 `url_context_result` 步驟中，並將 `url_citation` 註釋附加到 `model_output` 中生成的文字上。

在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID，並將 <var translate="no">YOUR_URL_1</var> 與 <var translate="no">YOUR_URL_2</var> 取代為要比較的公開 URL：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Compare the key findings from YOUR_URL_1 and YOUR_URL_2.",
    tools=[{"type": "url_context"}],
)

print(interaction.output_text)
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Compare the key findings from YOUR_URL_1 and YOUR_URL_2.",
    tools: [{ type: "url_context" }],
});

console.log(interaction.output_text);
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.URLContext;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

CreateModelInteraction request =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(
            InteractionsInput.of(
                "Compare the key findings from YOUR_URL_1 and YOUR_URL_2."))
        .tools(List.of(URLContext.builder().build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(request)).interaction().orElseThrow();

System.out.println(interaction.outputText().orElse(""));
```

### REST

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Compare the key findings from YOUR_URL_1 and YOUR_URL_2.",
    "tools": [{"type": "url_context"}]
  }'
```

### 使用 Google 搜尋為回應接地

接地將 Gemini 模型連接到可驗證的外部來源，以減少幻覺並提供附引文的最新答案。Agent Platform 上接地選項的總覽，請參閱[接地總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview)、[使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)與 [Web Grounding for Enterprise](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/web-grounding-enterprise.md.txt)。

當您在 `tools` 清單中傳遞 `{"type": "google_search"}` 啟用使用 Google 搜尋接地時，Interactions API 會直接在 `interaction.steps` 時間軸中傳回搜尋與歸因資料：

- **`google_search_call`**：包含模型發出的搜尋查詢（`step.arguments.queries`）。

- **`google_search_result`**：包含搜尋建議（`result[].search_suggestions`），這是一段用於在使用者介面中呈現搜尋建議的 HTML/CSS 程式碼片段。帶有來源 URL 與標題的網路資源，會以內嵌 `url_citation` 註釋的形式，提供在 `model_output` 文字區塊上。

- **內嵌 `url_citation` 註釋**：`model_output` 步驟內的每個 `text` 內容區塊（`TextContent`）都可以包含 `annotations` 陣列。每個 `url_citation` 註釋會識別回應文字中的字元或位元組範圍（`start_index` 與 `end_index`），以及來源 `title` 與 `url`。

在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID：

### Python

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Who won the 2026 Super Bowl?",
    tools=[{"type": "google_search"}],
)

print(interaction.output_text)

# Parse inline url_citation annotations from model_output steps
print("\nSources:")
for step in interaction.steps:
    if step.type == "model_output" and step.content:
        for content in step.content:
            if content.type == "text" and getattr(content, "annotations", None):
                for annotation in content.annotations:
                    if annotation.type == "url_citation":
                        span = content.text[annotation.start_index:annotation.end_index]
                        print(f"- [{annotation.title}]({annotation.url}) (cited text: {span!r})")
```

### TypeScript / JavaScript

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
    enterprise: true,
    project: "PROJECT_ID",
    location: "global",
});

const interaction = await ai.interactions.create({
    model: "gemini-3.8-flash",
    input: "Who won the 2026 Super Bowl?",
    tools: [{ type: "google_search" }],
});

console.log(interaction.output_text);

// Parse inline url_citation annotations from model_output steps
console.log("\nSources:");
for (const step of interaction.steps ?? []) {
    if (step.type === "model_output") {
        for (const content of step.content ?? []) {
            if (content.type === "text" && content.annotations) {
                for (const annotation of content.annotations) {
                    if (annotation.type === "url_citation") {
                        const span = content.text.slice(
                            annotation.start_index,
                            annotation.end_index,
                        );
                        console.log(
                            `- [${annotation.title}](${annotation.url}) (cited text: "${span}")`,
                        );
                    }
                }
            }
        }
    }
}
```

### Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Annotation;
import com.google.genai.gaos.models.interactions.Content;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.GoogleSearch;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.interactions.ModelOutputStep;
import com.google.genai.gaos.models.interactions.Step;
import com.google.genai.gaos.models.interactions.TextContent;
import com.google.genai.gaos.models.interactions.URLCitation;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client =
    Client.builder()
        .enterprise(true)
        .project("PROJECT_ID")
        .location("global")
        .build();

CreateModelInteraction request =
    CreateModelInteraction.builder()
        .model(Model.of("gemini-3.8-flash"))
        .input(InteractionsInput.of("Who won the 2026 Super Bowl?"))
        .tools(List.of(GoogleSearch.builder().build()))
        .build();

Interaction interaction =
    client.interactions.create(CreateInteractionRequestBody.of(request)).interaction().orElseThrow();

System.out.println(interaction.outputText().orElse(""));

// Parse inline URLCitation annotations from ModelOutputStep blocks
System.out.println("\nSources:");
for (Step step : interaction.steps().orElse(List.of())) {
    if (step instanceof ModelOutputStep outputStep) {
        for (Content content : outputStep.content().orElse(List.of())) {
            if (content instanceof TextContent textContent) {
                for (Annotation annotation : textContent.annotations().orElse(List.of())) {
                    if (annotation instanceof URLCitation citation) {
                        System.out.printf(
                            "- %s: %s (span: %d..%d)%n",
                            citation.title().orElse(""),
                            citation.url().orElse(""),
                            citation.startIndex().orElse(0L),
                            citation.endIndex().orElse(0L));
                    }
                }
            }
        }
    }
}
```

### REST

```bash
# Request
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": "Who won the 2026 Super Bowl?",
    "tools": [{"type": "google_search"}]
  }'
```

回應包含 `google_search_call`、`google_search_result` 與 `model_output` 步驟，並帶有內嵌 `url_citation` 註釋：

```json
{
  "id": "v1_ChdPU0F4YWFtNkFwS2kxZThQZ05lbXdROA",
  "model": "gemini-3.8-flash",
  "status": "completed",
  "steps": [
    {
      "type": "google_search_call",
      "id": "search_call_1",
      "arguments": {
        "queries": ["2026 Super Bowl winner"]
      }
    },
    {
      "type": "google_search_result",
      "call_id": "search_call_1",
      "result": [
        {
          "search_suggestions": "<!-- HTML and CSS for search suggestions -->"
        }
      ]
    },
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "The Seattle Seahawks won Super Bowl LX on February 8, 2026.",
          "annotations": [
            {
              "type": "url_citation",
              "start_index": 0,
              "end_index": 59,
              "title": "Super Bowl LX",
              "url": "https://example.com/super-bowl-lx"
            }
          ]
        }
      ]
    }
  ]
}
```

### 執行代理程式與長時間執行的背景任務

除了基礎模型之外，Interactions API 也讓您可以使用 `agent` 參數叫用專門的自主代理程式：

- **`antigravity-preview-05-2026`**：通用型託管代理程式，在安全的沙箱 Linux 環境中具備程式碼執行、檔案管理與網路瀏覽功能。如需詳細資訊，請參閱[與代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)。
- **`deep-research-preview-04-2026`**：Gemini Deep Research Agent，負責規劃並執行多步驟網路研究任務，將多個來源的發現綜整為完整的報告。如需詳細資訊，請參閱[使用 Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt)。
- **自訂代理程式**：使用 `client.agents.create()` 設定與佈建的自訂代理程式資源。

> [!NOTE]
> **注意：** 託管代理程式會在安全的雲端執行環境中自主執行，可存取多步驟搜尋、推理與執行工具。

由於代理程式工作流程通常需要幾分鐘才能完成，請設定 `background=True`，將其以非同步方式在背景執行。API 會立即傳回帶有 `id` 的 `Interaction` 物件，您可以使用 `client.interactions.get()` 輪詢，直到 `interaction.status` 轉換為 `completed`：

在試用此範例之前，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID。

```python
import time
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    input="Analyze competitive positioning for solar energy providers.",
    agent="deep-research-preview-04-2026",
    background=True,
)

print(f"Research started: {interaction.id}")

while True:
    interaction = client.interactions.get(interaction.id)
    if interaction.status == "completed":
        print(interaction.output_text)
        break
    elif interaction.status in ("failed", "cancelled"):
        print(f"Research ended with status: {interaction.status}")
        break
    time.sleep(10)
```

### 存取已上傳的 Cloud Storage 檔案

您可以使用 Interactions API 存取已上傳的 Cloud Storage 檔案。
files. 在下列範例中，請將 <var translate="no">PROJECT_ID</var> 取代為您的 Google Cloud 專案 ID：

```python
from google import genai

# Credentials must belong to an identity with storage.objects.get permissions
client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "user_input",
            "content": [
                {"type": "text", "text": "Summarize the attached document:"},
                {
                    "type": "document",
                    "uri": "gs://my-secure-bucket/quarterly_report.pdf",
                    "mime_type": "application/pdf",
                },
            ],
        }
    ],
)

print(interaction.output_text)
```

將 Cloud Storage URI（例如 `gs://bucket-name/path/to/file`）傳遞至 Interactions API 時，請求會先使用呼叫者的憑證驗證讀取權限，然後呼叫專案的 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）才會從 Cloud Storage 擷取該物件。

如要在互動請求中傳遞 Cloud Storage 檔案，呼叫主體（使用者帳戶、服務帳戶或聯合身分）必須對所有參照的物件具有 `storage.objects.get` 權限。對於跨專案 Cloud Storage 值區，或具有自訂 IAM 政策的 Cloud Storage 值區，請同時授予呼叫主體與呼叫專案的服務代理程式讀取權限。

每個標準 Gemini 模型互動請求最多支援 100 個不重複的 Cloud Storage（`gs://`）URI（每個檔案最多 2 GiB 減 500 KiB）。當您使用 `previous_interaction_id` 串連具狀態回合時，Agent Platform 會在對話記錄與目前回合之間，累計計算不重複的 `gs://` URI。託管代理程式互動（設定 `agent` 而非 `model` 的請求）、Gemini Omni 模型與 Lyria 3 模型不受此 100 個 URI 限制。

#### 設定存取 Cloud Storage 檔案的 IAM 角色

授予包含 `storage.objects.get` 權限的其中一個標準預先定義角色：

- Storage Object Viewer（`roles/storage.objectViewer`）：物件的讀取權限（建議）。

- Storage Object User（`roles/storage.objectUser`）：物件的讀取與寫入權限。

如要使用 Google Cloud CLI 授予使用者帳戶存取權限，請使用下列指令：

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
    --member="user:user-email@example.com" \
    --role="roles/storage.objectViewer"
```

如要授予特定呼叫服務帳戶存取權限，請使用下列指令：

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
    --member="serviceAccount:sa-name@PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/storage.objectViewer"
```

#### 疑難排解 Cloud Storage 檔案存取

如果呼叫主體缺少足夠的權限，Interactions API 會傳回類似下列的 `403 Forbidden` 錯誤：

    Access error:
    PERMISSION_DENIED - 403 Forbidden: Calling principal lacks
    storage.objects.get on one or more Cloud Storage URIs.

如要解決此問題，請在 Cloud Storage 值區或物件上，將 Storage Object Viewer 角色（`roles/storage.objectViewer`）授予已驗證的呼叫者（對於跨專案或自訂 IAM 的 Cloud Storage 值區，也授予呼叫專案的 Agent Platform Service Agent）。

如果指定的物件不存在，或值區權限使呼叫者無法查看物件是否存在，Interactions API 會傳回類似下列的 `404 Not Found` 錯誤：

    Access error:
    NOT_FOUND - 404 Not Found: The object does not exist, or bucket
    permissions prevent revealing object existence.

如要解決此問題，請確認 Cloud Storage URI 正確，並確認已驗證的呼叫者對該值區具有讀取權限。

如果模型互動請求在目前回合與任何連結的 `previous_interaction_id` 記錄之間，參照了超過 100 個不重複的 Cloud Storage URI，Interactions API 會傳回類似下列的 `400 Bad Request` 錯誤：

    INVALID_ARGUMENT - 400 Bad Request: Request references 101 distinct gs:// URIs, which exceeds the maximum of 100.

如要解決此問題，請執行下列其中一項操作：

- 當不再需要較早回合的檔案時，開始一個不帶 `previous_interaction_id` 的新互動。
- 合併較小的文件，或在請求酬載限制內（同步或串流請求為壓縮後 256 MiB；當 `service_tier` 設定為 `deferred` 且 `background` 與 `store` 都設為 `true` 時為未壓縮 9.75 MiB）以內嵌方式傳遞額外檔案。
- 對於參照 `gs://` URI 數量達到各模態模型項目上限（圖片與 PDF 合計 3,000 個、音訊檔案 1,000 個、影片 10 部，納入純文字檔案時最多 6,500 個檔案）的請求，請使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)。

### 使用 CMEK 加密互動資料

具狀態互動（Python 中為 `store=True`，TypeScript/JavaScript 中為 `store: true`）會將互動資料以靜態方式儲存最多 7 天。如要使用您自己的加密金鑰（而非 Google 擁有且管理的加密金鑰）保護這些資料，請使用*服務設定檔*。服務設定檔會將 Cloud Key Management Service 金鑰連結到專案、位置與 API 範圍。只要服務設定檔存在，Agent Platform 就會自動加密已儲存的互動資料——您的互動請求格式不會改變。

Interactions API 的服務設定檔 CMEK 支援 `us` 與 `eu` 多區域。不支援 `global` 區域。

如要為 Interactions API 設定 CMEK，請執行下列步驟：

1. 在您的專案上啟用 Cloud KMS API 與 Agent Platform API。請參閱[開始之前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profile-before-you-begin)。
2. 在 `us` 或 `eu` 多區域中建立 Cloud KMS 金鑰。請參閱[建立金鑰環與金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#creating-key-ring-and-key)。
3. 在該金鑰上，授予 Gemini Enterprise Agent Platform 服務代理程式 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色。請參閱[授予 Agent Platform 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#grant-permissions)。
4. 在同一個多區域（`us` 或 `eu`）中建立服務設定檔，將 `scope` 設定為 `INTERACTIONS_API`，並將 `cmekConfig.encryptionSpec.kmsKeyName` 設定為您的金鑰：

   ```bash
   curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json" \
     "https://aiplatform.LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/servingProfiles?servingProfileId=SERVING_PROFILE_ID" \
     -d '{
       "displayName": "Interactions API CMEK profile",
       "description": "CMEK for Interactions API",
       "scope": "INTERACTIONS_API",
       "cmekConfig": {
         "encryptionSpec": {
           "kmsKeyName": "projects/KMS_PROJECT_ID/locations/LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME"
         }
       }
     }'
   ```

   等待長時間執行的建立作業完成（`"done": true`）。如需管理、更新或刪除服務設定檔的詳細資訊，請參閱[建立服務設定檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profile-create)。
5. 將您的互動請求送至與服務設定檔相同的 `us` 或 `eu` 多區域。服務設定檔 CMEK 在 `global` 端點上無法使用。

   - **Google Gen AI SDK**：以 `location="us"` 或 `location="eu"` 初始化用戶端（TypeScript/JavaScript 中為 `location: "us"` 或 `location: "eu"`）。
   - **REST**：將請求送至多區域端點 `https://aiplatform.LOCATION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/interactions`，其中 <var translate="no">LOCATION</var> 為 `us` 或 `eu`。

   如果您停用金鑰或撤銷服務代理程式的存取權限，建立或讀取已儲存互動的請求會以 `FAILED_PRECONDITION` 錯誤失敗。

> [!NOTE]
> **注意：** 在您建立服務設定檔之前儲存的資料，不會以您的金鑰追溯重新加密。

## 進階 REST 工作流程

對於以 Shell 為基礎的自動化、CI/CD 管線，或沒有 Python 或 TypeScript/JavaScript 執行階段的環境，您可以使用 `curl` 透過 HTTP 直接呼叫 Interactions API。

### REST 端點

將 `POST` 請求送至下列 Interactions API 端點：

```console
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/interactions
```

在您的請求中取代下列變數：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION</var>：設定為 `global`（或使用多區域主機 `https://aiplatform.LOCATION.rep.googleapis.com` 的 `us` 或 `eu`，用於[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)或 [CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#cmek)）。

### 設定環境變數與驗證

在執行下列各節的 `curl` 範例之前，請匯出您的專案 ID、目標模型或代理程式 ID，以及從 Application Default Credentials 生成的 OAuth 2.0 存取 token：

```bash
PROJECT_ID="PROJECT_ID"
MODEL_ID="gemini-3.8-flash"
AGENT_ID="deep-research-preview-04-2026"
ACCESS_TOKEN=$(gcloud auth print-access-token)
```

### 同步回應格式

同步 `POST` 請求會傳回 JSON `interaction` 物件，其中包含唯一的互動 `id`、執行 `status`、對話 `steps`，以及 token `usage` 中繼資料：

```json
{
  "id": "your-interaction-id",
  "status": "completed",
  "steps": [
    {
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Serverless computing is a cloud execution model where the cloud provider dynamically manages the allocation and provisioning of servers, charging customers based on actual usage rather than pre-purchased capacity."
        }
      ]
    }
  ],
  "usage": {
    "total_tokens": 24751,
    "total_input_tokens": 23894,
    "total_output_tokens": 857
  },
  "created": "2026-05-08T10:44:43Z",
  "updated": "2026-05-08T10:44:43Z",
  "environment_id": "your-environment-id",
  "object": "interaction"
}
```

### 繼續多回合具狀態互動

如要透過 REST 繼續已儲存的對話，請在 JSON 請求主體的 `previous_interaction_id` 欄位中，傳遞先前回應的 `id`。

在試用此範例之前，請將 <var translate="no">PREVIOUS_INTERACTION_ID</var> 取代為先前互動傳回的 `id`。

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/interactions" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"${MODEL_ID}"'",
    "store": true,
    "previous_interaction_id": "PREVIOUS_INTERACTION_ID",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Can you elaborate on that?"
      }]
    }]
  }'
```

### 使用伺服器送出事件串流輸出

如要透過 REST 串流增量更新，請在 JSON 請求主體中納入 `"stream": true`：

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/interactions" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"${MODEL_ID}"'",
    "stream": true,
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Write a long story about space travel."
      }]
    }]
  }'
```

當 `"stream": true` 設定後，伺服器會以 `Transfer-Encoding: chunked` 與 `Content-Type: text/event-stream`（Server-Sent Events）回應。串流中的每個事件都包含 `data:` 前置字串，其中帶有包含 `event_type` 與步驟差異內容的 JSON 酬載。`curl` 會自動保持 HTTP 連線開啟，並在互動完成之前，將傳入的區塊即時寫入 `stdout`。

### 在背景執行託管代理程式

如要透過 REST 以非同步方式啟動長時間執行的託管代理程式任務，請指定目標 `agent`、設定 `"background": true`，並設定 `"environment": "remote"`：

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/interactions" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "agent": "'"${AGENT_ID}"'",
    "environment": "remote",
    "background": true,
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Analyze competitive positioning for commercial solar energy providers."
      }]
    }]
  }'
```

## 後續步驟

探索下列資源，進一步瞭解 Interactions API、內建工具與接地：

- 在 [Interactions API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt)中進一步瞭解關鍵概念。

- 在 [Interactions API 參考文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt)中探索請求與回應架構。

- 進一步瞭解[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt)、[URL 脈絡](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/url-context.md.txt)與[使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt)。

- 瞭解如何[與託管代理程式互動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents/interact-with-agents.md.txt)
  and [use the Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/use-deep-research.md.txt).