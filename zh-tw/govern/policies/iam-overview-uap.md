---
title: "IAM UAP 總覽"
original_title: "IAM Overview UAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以建立 Identity and Access Management (IAM) Unified Access Policies (UAPs)，協助安全地治理*代理程式主體*與*目的地資源*之間的通訊，例如目的地代理程式、MCP 伺服器與端點。這些政策會綁定至包含您 Agent Gateway 執行個體的專案。

Agent Gateway 使用 Identity-Aware Proxy (IAP) 來評估並強制執行 UAPs。

IAP 也與 Context-Aware Access 整合，[提供端對端的代理程式身分驗證與授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#end-to-end-security)。

如要為 Agent Gateway 設定 UAPs，請參閱 [Configure IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

您也可以在代理程式身分上建立 Principal Access Boundary (PAB)。Agent Gateway 可以使用 IAP 來強制執行 Principal Access Boundary 政策。

## 啟用 Agent Gateway

如要使用代理程式通訊政策，您必須[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。

我們建議您先在預備環境中以試運行模式（`iamEnforcementMode: "DRY_RUN"`，或 Google Cloud console 中的 **Audit-only**）設定 Agent Gateway，以確認您的政策如預期運作。

> [!IMPORTANT]
> **Important:** In dry-run mode, IAP logs disallowed agentic communications to Cloud Audit Logs (`protoPayload.metadata.dryRun=true` and `protoPayload.authorizationInfo.granted=false`) but doesn't block them. To query dry-run violations across controls, see [Audit dry-run policy violations across
> controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report).

當您確認政策運作正確後，您可以選取 Google Cloud console 中的 **Enforce policies** 來啟用主動強制執行（建立閘道時會寫入 `iamEnforcementMode: "ENFORCED"`，更新現有閘道時則會移除 `iamEnforcementMode`），或從您的授權擴充功能中繼資料中移除 `iamEnforcementMode`。在主動強制執行模式下，違反政策的代理程式通訊會被禁止，且與該資源的通訊會被封鎖。

## Unified Access Policies 總覽

UAPs 控制一或多個代理程式主體是否能存取一或多個目的地資源。UAPs 擴充了 IAM 政策模型，支援在單一政策中包含多條*規則*。與 IAM 允許政策和拒絕政策不同，UAP 中的每條規則都可以同時具有允許效果和拒絕效果。如需瞭解詳情，請參閱 [IAM policy types](https://docs.cloud.google.com/iam/docs/policy-types.md.txt)。

這些規則會指定應授予或拒絕使用者的權限。例如，如要控制輸出流量，您可以將 `iap.googleapis.com/resources.egressViaIAP` 權限加入 UAP 規則中。

> [!NOTE]
> **Note:** UAPs as a feature are in [Preview](https://cloud.google.com/products/#product-launch-stages). However, UAPs that include only the `iap.googleapis.com/resources.egressViaIAP` permission are in General Availability.

規則也包含以 Common Expression Language (CEL) 表示的*條件*。條件是控制閘道後資源存取的主要機制。透過 Agent Gateway 與 IAP 強制執行 UAPs，可對部署在整個企業中的代理程式施加嚴格的行為控制。您可以在單一政策中呈現真實世界中精細的代理程式治理使用案例。

典型的政策至少包含兩條不同的規則：

- **允許規則：** 允許規則具有[允許效果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#rule-effect)，讓代理程式主體能存取特定且安全的操作，例如對工具執行讀取操作以擷取追蹤資料，或查看登錄項目。
- **拒絕規則：** 拒絕規則具有[拒絕效果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#rule-effect)，禁止代理程式執行不想要的動作，例如對關鍵資源執行未經指示的刪除或更新操作。

例如，假設有一個自動化客戶支援代理程式，需要與對客戶資料庫具有特殊權限存取的內部工具互動。管理員設定了搭配 IAP 的 Agent Gateway 來強制執行 IAM UAPs。管理員可以設定一個 UAP，其中包含一條授權代理程式主體讀取支援票證的允許規則，以及一條禁止代理程式主體刪除或更新資料庫記錄的拒絕規則。

透過使用同時包含允許與拒絕規則的 UAPs，組織可以直接將單一企業合規政策部署到底層雲端基礎架構上，以約束代理程式的行為。

## 最佳做法

設定代理程式輸出政策時，請遵循下列最佳做法：

- **使用試運行模式：** 先以試運行模式部署新增或修改的政策，確保政策如預期運作，且不會封鎖作用中的代理程式流量。
- **套用最小權限原則：** 僅授予必要的權限。在 CEL 條件中使用特定的工具名稱或路徑，而不是萬用字元。
- **使用拒絕規則作為防護措施：** 使用明確的拒絕規則來實施關鍵防護措施，例如封鎖正式環境端點上的破壞性工具。使用拒絕規則作為防護措施很有效，因為拒絕規則會覆寫允許規則。
- **定期稽核：** 定期檢視 Cloud Audit Logs 記錄與政策設定，確認它們符合您組織的安全政策。

## Unified Access Policy 元件

UAPs 包含一或多條規則。規則具有下列元件：

### 代理程式主體

在您的 IAM UAPs 中，您會定義一或多個代理程式主體。代理程式主體是您授予存取權的成員。您透過代理程式身分來指定代理程式，也就是發起與資源通訊的代理程式身分。如需瞭解不同類型的代理程式如何取得身分，請參閱 [Agent identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)。代理程式身分以[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)表示，其中包含代理程式的 SPIFFE 格式身分（例如 `principal://agents.global.org-...`）。

> [!IMPORTANT]
> **Important:** Agent identifiers in URN format, such as `urn:agent:...`, are used solely for inventory and catalog lookup and are not used in IAM policy bindings.

您可以指定個別代理程式身分的陣列，或主體集合的陣列。

內建代理程式身分是在 Google Cloud 各服務之間佈建的，例如 Agent Runtime（Reasoning Engine）、Gemini Enterprise (Discovery Engine)，以及設定了代理程式身分的 Cloud Run 服務。這些代理程式主體的形式為 `principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER`，其中識別碼代表代理程式在其代管服務上的資源路徑。您也可以使用 Workload Identity Federation 主體識別碼來指定代理程式。

### 規則效果

規則效果定義該規則是允許還是禁止代理程式主體存取資源。

### 目的地資源

IAM UAPs 管理從代理程式主體到目的地資源的存取。目的地資源是代理程式主體嘗試存取的資源。目的地資源是在規則的[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#conditions)中指定的。目的地資源可以是[已註冊的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#registered-resources)，也可以是[未註冊的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#unregistered-resources)。

#### 已註冊的資源

已註冊的資源是在 Agent Registry 登錄中註冊的資源。

已註冊的資源包括下列項目：

- 登錄：專案內的整個代理程式登錄。
- MCP 伺服器：在代理程式登錄中註冊的 MCP 伺服器。
- 代理程式：在代理程式登錄中註冊的代理程式。個別代理程式可以依其代理程式身分逐一指定；一組代理程式可以透過主體集合識別碼指定。
- 端點：在代理程式登錄中註冊的端點。

個別服務可以在 Agent Registry 中註冊。如果您將代理程式登錄區域化，且您的規則管理對已註冊資源的存取，那麼您的 UAPs 僅適用於該登錄區域內的資源。

#### 未註冊的資源

未註冊的資源是未在代理程式登錄中註冊的資源。如要在您的 UAP 規則中授予或拒絕對未註冊資源的存取，您必須在規則[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#conditions)中指定未註冊的資源，方法是使用包含[未註冊主機與路徑屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap#unregistered-destination)的 Common Expression Language (CEL) 運算式。

### 條件

在 UAPs 規則中，您會在 `conditions` 區塊中使用 Common Expression Language (CEL) 運算式，同時定義**目標資源範圍**與**精細的存取條件**：

- **目標資源範圍**：辨識該規則治理*哪些*目的地資源。在 JSON 格式的政策檔案中，您會指定目的地屬性，例如 `destination.agent_registry.mcp_server.name` 或 `destination.unregistered.host`。在 Google Cloud console 中，在 **Target resources** 下選取目的地，會自動將這些資源條件加入規則的條件運算式中。

- **存取條件**：使用布林運算式來決定規則效果在*何時*以及*在哪些限制下*適用。例如，您可以使用 [UAP CEL attributes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#cel-attributes)，根據工具名稱、唯讀狀態、HTTP 方法或路徑前綴來限制存取。規則效果（允許或拒絕）僅在整個 CEL 運算式評估為 `true` 時才生效。

在 gcloud CLI 與 REST API 中，您會在規則定義的 `conditions` 欄位中指定這些 CEL 運算式。

在 Google Cloud console 中，您可以使用 **Condition builder** 設定標準規則，或直接在 **Condition editor** 中撰寫自訂 CEL 運算式。

### 權限

在搭配 IAM UAPs 的 IAP V2 中，`iap.googleapis.com/resources.egressViaIAP` 權限永遠會授予在目的地資源上。在 gcloud CLI 與 REST API 中，您會在政策檔案的 `operation.permissions` 欄位中指定該權限。

## 政策建立選項

在 Google Cloud console 的 **Policies** 頁面中，您可以建立 IAM UAPs。我們建議您僅建立 [UAPs (IAM v3 policies)](https://docs.cloud.google.com/iam/docs/policy-types.md.txt)。

在 gcloud CLI 與 REST API 中，您都可以透過先建立 JSON 格式的檔案來設定 IAM UAPs。我們建議您僅建立 UAPs。

## 端對端驗證與授權

IAP 與 Context-Aware Access 使用下列通訊協定，提供預設的端對端代理程式身分驗證與授權：

- Mutual TLS (mTLS)
- Demonstrating Proof of Possession (DPoP)

代理程式身分會佈建 X.509 憑證與憑證綁定的 token。IAP 會強制要求代理程式身分使用相互 TLS (mTLS) 向 Agent Gateway 進行驗證。當閘道允許代理程式輸出並存取 Google Cloud APIs、MCP 伺服器、其他代理程式與端點時，代理程式會嘗試在 mTLS 邊界之外進行存取。為了協助保護通訊，Context-Aware Access 會強制執行 Google 代管的 Context-Aware Access 政策。該政策要求使用 DPoP 來驗證綁定至代理程式身分的憑證綁定 token。如需瞭解 Context-Aware Access 如何使用 mTLS 與 DPoP，請參閱 [Context-Aware Access agent security](https://docs.cloud.google.com/access-context-manager/docs/caa-agent-security.md.txt)。

## Unified Access Policy CEL 屬性


在您的 UAPs 中，您可以使用條件運算式來定義條件。這些運算式可以包含多個子運算式。您在每個關係子條件中使用的目的地資源類型，決定了您可以使用的屬性。

例如，在下列條件中，子運算式 `destination.unregistered.path.startsWith('/v1/statements')` 裡，資源類型是未註冊的目的地，屬性是 `destination.unregistered.path`，而 `startsWith()` 是 CEL 函式。

```text
destination.unregistered.host == 'finance.example.com' &&
destination.unregistered.path.startsWith('/v1/statements')
```

下表所述的屬性可供每種資源類型使用：

<br />

Destination resource type Attribute Details

### Agent Registry

`destination.is_registered` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.resource_type` Value type String Supported values `'AGENT'`, `'ENDPOINT'`, `'MCP_SERVER'`, `'SKILL'` Supported operations `==`, `!=`, `in` `destination.agent_registry.location` Value type String Supported values Google Cloud location ID (for example, `'global'`, `'us-central1'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.project_id` Value type String Supported values Google Cloud project ID Supported operations `==`, `!=`, `in`

### Agent

`destination.agent_registry.agent.name` Value type String Supported values Agent resource name (`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`) Supported operations `==`, `!=`, `in`

### MCP Server

`destination.agent_registry.mcp_server.name` Value type String Supported values MCP server resource name (`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.method` Value type String Supported values MCP method name (for example, `'tools'`, `'prompts'`, `'resources'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.tool.name` Value type String Supported values Tool name (for example, `'search_code'`, `'execute'`) Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.tool.annotations.read_only_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.destructive_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.idempotent_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.tool.annotations.open_world_hint` Value type Boolean Supported values `true`, `false` Supported operations `==`, `!=` `destination.agent_registry.mcp_server.prompt.name` Value type String Supported values Prompt name Supported operations `==`, `!=`, `in` `destination.agent_registry.mcp_server.resource.name` Value type String Supported values Resource name Supported operations `==`, `!=`, `in`

### Endpoint

`destination.agent_registry.endpoint.name` Value type String Supported values Endpoint resource name (`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`) Supported operations `==`, `!=`, `in`

### Unregistered Destination

`destination.unregistered.host` Value type String Supported values Hostname (for example, `'google.com'`, `'example.com'`) Supported operations `==`, `!=`, `in`, `.startsWith()`, `.endsWith()`, `.contains()` `destination.unregistered.path` Value type String Supported values Request path (for example, `'/admin'`, `'/api/v1'`) Supported operations `==`, `!=`, `in`, `.startsWith()`, `.endsWith()`, `.contains()` `destination.unregistered.method` Value type String Supported values HTTP method (for example, `'get'`, `'post'`, `'put'`, `'delete'`) Supported operations `==`, `!=`, `in`

> [!NOTE]
> **Note:** The `startsWith()`, `endsWith()`,
> and `contains()` functions (or `STARTS_WITH`,
> `ENDS_WITH`, and `CONTAINS`) are supported only for the
> `destination.unregistered.host` and
> `destination.unregistered.path` attributes. Other attributes don't
> support these string functions.

## 後續步驟

- [CEL attributes for UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
- [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
- [Manage IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)
- [Audit dry-run policy violations across controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report.md.txt)
- [Troubleshoot IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)

Codelab

### [Codelab: Secure cross-cloud agentic AI applications](https://codelabs.developers.google.com/next26/aiinfra-learning-pod/screen1-securing-cross-cloud-agentic)


Learn how to secure your agentic applications in the Securing Cross-Cloud Agentic AI Applications codelab.

Overview

### [Agent Gateway overview](https://docs.cloud.google.com/iap/govern/gateways/agent-gateway-overview)


Get an overview of Agent Gateway.

Guide

### [Security controls](https://docs.cloud.google.com/iap/models/security-controls)


Learn about security controls for Google Agent Platform.
