---
title: "工作階段"
original_title: "Sessions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions"
lastmod: "2026-11-20T00:25:30+00:00"
---

Agent Platform Sessions 維護使用者與代理程式之間互動的歷史記錄。Sessions 為長期記憶與對話脈絡提供權威來源。

您有多種方式可以使用 Agent Platform Sessions：

- [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk.md.txt)：一旦您將 ADK 代理程式部署至 Gemini Enterprise Agent Platform，工作階段管理就會自動處理。

- [API 呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api.md.txt)：如果您不想使用 ADK 代理程式管理工作階段，可以直接對 Agent Platform Sessions 發出 API 呼叫。

## 核心概念

- **工作階段**：工作階段代表使用者與您的代理程式系統之間，單次持續互動中訊息與動作（事件）依時間順序排列的序列。

- **事件**：事件儲存對話的內容，以及代理程式採取的動作，例如函式呼叫。事件支援彈性的結構定義，以容納自訂資料與不同的框架。

- **狀態**：狀態保存僅與目前對話相關的暫時資料。

- **記憶**：記憶是可供特定使用者跨多個工作階段存取的個人化資訊。代理程式可以使用記憶來個人化對使用者的回應，並確保跨工作階段的連續性。

## 核心功能

Agent Platform Sessions 的核心功能包括下列項目：

- **開始新對話**：當使用者開始與代理程式互動時，建立新的工作階段。

- **恢復現有對話**：擷取特定的工作階段，讓代理程式能恢復已暫停的對話。

- **儲存進度**：將新的互動（事件）附加至工作階段的歷史記錄，以更新工作階段。

- **列出對話**：找出特定使用者與應用程式目前進行中的工作階段串列。

- **清理**：在對話結束或不再需要時，刪除工作階段物件及其相關資料。

## 企業安全性與治理

Agent Platform Sessions 支援企業安全性控管，協助您保護對話歷史記錄、工作階段狀態與事件，避免未經授權的存取或資料外洩。

### VPC Service Controls (VPC Service Controls)

Agent Platform Sessions 支援 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，以降低您的工作階段資料與對話事件發生資料外洩的風險。由於 `sessions` 與 `events` 是透過 Agent Platform API (`aiplatform.googleapis.com`) 提供的 Agent Runtime (`reasoningEngines`) 執行個體的子資源，因此將 Agent Platform API 加入 VPC Service Controls 服務範圍，即可保護所有工作階段作業（`CreateSession`、`GetSession`、`ListSessions`、`UpdateSession`、`DeleteSession`、`AppendEvent` 與 `ListEvents`）。

為 Sessions 設定 VPC Service Controls 時，請遵循下列準則：

- **範圍設定**：將 Agent Platform API (`aiplatform.googleapis.com`) 加入您的 VPC Service Controls 服務範圍。請務必在建立託管您工作階段的父層 Agent Runtime 執行個體之前，先將您的專案加入服務範圍。
- **私人端點連線**：透過 `restricted.googleapis.com` (`199.36.153.4/30`)，或透過 Google API 的內部 Private Service Connect 端點，將來自您 VPC 網路、前往 `LOCATION-aiplatform.googleapis.com`（或全域端點的 `aiplatform.googleapis.com`）的請求路由出去。
- **在服務範圍內搭配 Agent Gateway 使用 Sessions**：當部署在 Agent Runtime 上的代理程式繫結至 Agent-to-Anywhere（輸出）模式下強制執行的 Agent Gateway 時，您的代理程式對 Sessions 發出的對外 API 呼叫會經過該閘道。為避免範圍或閘道封鎖：
  - 使用代理程式連線範本 (`AgentConnectivityTemplate`) 設定閘道，將 `vpcEgress` 設為 `ALL_TRAFFIC`，並為 `googleapis.com.` 設定私人 Cloud DNS 對等互連。詳情請參閱 [Agent Gateway 的 VPC Service Controls 合規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#vpc-sc-compliance)。
  - 在 Agent Registry 中註冊並允許區域與 mTLS `Agent Platform API` 端點，讓您的代理程式能呼叫 Sessions 端點 (`https://LOCATION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/RESOURCE_ID/sessions`)，並授予您的代理程式身分 IAP Egressor (`roles/iap.egressor`) 角色。逐步操作說明請參閱[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#allowlist-essential-apis)。

### 客戶自行管理的加密金鑰 (CMEK)

Google Cloud 預設會使用 Google 擁有並管理的加密金鑰，加密靜態的工作階段狀態與對話事件。如要使用您在 Cloud Key Management Service (Cloud KMS) 中管理的金鑰來保護您的工作階段資料，請在建立父層 Agent Runtime 執行個體時指定 `encryption_spec` (`kms_key_name`)。該執行個體下儲存的所有工作階段與事件都會繼承其 CMEK 設定。一般的專案與金鑰設定步驟，請參閱 [Gemini Enterprise Agent Platform 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)。

搭配 Sessions 使用 CMEK 時，適用下列限制：

- **全域端點與已部署執行階段的限制**：當 Sessions 設定為使用 `global` 端點（`location="global"`）時，您無法使用 CMEK，因為 Cloud Key Management Service 要求加密金鑰必須位於地理資料駐留邊界之內。如要使用 CMEK，請在[支援的區域或多區域位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt)建立獨立的父層執行個體（不部署代理程式執行階段程式碼），並搭配相符的 Cloud KMS 金鑰（對於多區域執行個體，`us` 請使用 `us` 金鑰，`eu` 請使用 `europe` 金鑰）。如果父層執行個體同時在 Agent Runtime 上部署代理程式，您必須使用單一區域位置，因為已部署的執行階段不支援多區域端點（`us` 或 `eu`）上的 CMEK。
- **加密金鑰無法更新**：一旦執行個體以 Cloud KMS 金鑰建立，您就無法變更該執行個體的金鑰。如要使用不同的金鑰，您必須建立新的執行個體。

## 後續步驟

- [使用 ADK 管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-adk.md.txt)。
- [使用 API 呼叫管理工作階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/manage-with-api.md.txt)。
- [使用 IAM Conditions 控制 Agent Platform Sessions 的存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions/iam-conditions.md.txt)。
