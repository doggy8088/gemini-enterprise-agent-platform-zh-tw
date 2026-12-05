---
title: "設定 Agent Gateway"
original_title: "Set Up Agent Gateway"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway"
lastmod: "2026-12-04T00:47:36+00:00"
---

如要集中管理存取控制並保護代理式工作流程的連線，您可以設定 Agent Gateway 資源，用於受治理的用戶端存取或受治理的代理程式輸出存取。

在設定 Gateway 之前，請先查看 [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview)中的概念基礎與核心元件。

## 必要權限

建立與管理 Agent Gateway 需要下列權限。您可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)取得這些權限，或使用其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)。

#### 必要權限

- `agentregistry.agents.list`
- `agentregistry.endpoints.list`
- `agentregistry.mcpServers.list`
- `compute.networkAttachments.create`
- `compute.networkAttachments.delete`
- `compute.networkAttachments.get`
- `compute.networkAttachments.list`
- `compute.networkAttachments.update`
- `compute.regionOperations.get`
- `compute.regions.list`
- `modelarmor.templates.list`
- `networksecurity.authzPolicies.create`
- `networksecurity.authzPolicies.delete`
- `networksecurity.authzPolicies.get`
- `networksecurity.authzPolicies.list`
- `networksecurity.operations.get`
- `networkservices.agentConnectivityTemplates.create`
- `networkservices.agentConnectivityTemplates.delete`
- `networkservices.agentConnectivityTemplates.get`
- `networkservices.agentConnectivityTemplates.list`
- `networkservices.agentConnectivityTemplates.update`
- `networkservices.agentGateways.create`
- `networkservices.agentGateways.createPolicyBinding`
- `networkservices.agentGateways.delete`
- `networkservices.agentGateways.deletePolicyBinding`
- `networkservices.agentGateways.get`
- `networkservices.agentGateways.list`
- `networkservices.agentGateways.searchPolicyBindings`
- `networkservices.agentGateways.update`
- `networkservices.agentGateways.updatePolicyBinding`
- `networkservices.agentGateways.use`
- `networkservices.authzExtensions.create`
- `networkservices.authzExtensions.delete`
- `networkservices.authzExtensions.get`
- `networkservices.authzExtensions.list`
- `networkservices.authzExtensions.update`
- `networkservices.authzExtensions.use`
- `networkservices.operations.get`
- `certificatemanager.trustconfigs.create`
- `certificatemanager.trustconfigs.get`
- `certificatemanager.trustconfigs.list`
- `certificatemanager.trustconfigs.use`

> [!NOTE]
> **注意：** 由於 Workforce Identity Federation 處於預覽階段，其對 Agent Platform 與 Agent Gateway 的支援有限。如果您在 Google Cloud 主控台或 gcloud CLI 中遇到載入、建立或匯入錯誤，請使用透過 Cloud Identity 或 Google Workspace 管理的標準 Google 帳戶存取該服務。

## 必要的 API

在您部署 Agent Gateway 的 Google Cloud 專案中，啟用下列最低限度的必要 API：

- **Compute Engine API (`compute.googleapis.com`)：** 提供核心網路基礎架構、子網路、路由，以及 Private Service Connect (PSC) 網路連結。
- **Network Security API (`networksecurity.googleapis.com`)：** 為 Gateway 流量建立並強制執行授權政策 (`authzPolicies`)。
- **Network Services API (`networkservices.googleapis.com`)：** 管理 Agent Gateway 資源 (`agentGateways`)、連線範本 (`agentConnectivityTemplates`) 與授權擴充功能 (`authzExtensions`)。
- **Identity and Access Management API (`iam.googleapis.com`)：** 管理代理程式身分的服務帳戶與 IAM Unified Access Policies (UAP)。
- **Identity-Aware Proxy API (`iap.googleapis.com`)：** 透過評估 IAM Unified Access Policies，授權通過 Gateway 的請求。
- **Agent Registry API (`agentregistry.googleapis.com`)：** 註冊並管理受 Gateway 治理的代理程式、MCP 伺服器與工具端點。

如要啟用最低限度的必要 API，請執行下列指令：

```
gcloud services enable \
    compute.googleapis.com \
    networksecurity.googleapis.com \
    networkservices.googleapis.com \
    iam.googleapis.com \
    iap.googleapis.com \
    agentregistry.googleapis.com \
    --project=PROJECT_ID
```

將 `PROJECT_ID` 替換為您部署 Agent Gateway 的專案 ID。

視您搭配 Agent Gateway 使用的功能、可觀測性工具與代理程式執行階段而定，您可能還需要啟用選用的 API：

#### 依功能區分的選用 API

- **私有 VPC 連線與 TLS：**
  - **Cloud DNS API (`dns.googleapis.com`)：** 僅在您設定具備 Cloud DNS 對等互連的 [VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt)以進行私域名稱解析時才需要。
  - **Certificate Manager API (`certificatemanager.googleapis.com`)：** 僅在您連線至使用私有 CA 或自我簽署憑證的私有後端時，設定[自訂 TLS 信任錨點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#tls-certificate-requirements) (`TrustConfig`) 時才需要。
- **AI 安全與內容篩選：**
  - **Model Armor API (`modelarmor.googleapis.com`)：** 僅在您啟用 [Model Armor 防護措施](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt)以檢查並篩選提示詞注入、有毒內容與機密資料時才需要。
- **可觀測性與稽核：**
  - **Cloud Logging API (`logging.googleapis.com`)：** 擷取 Gateway 存取記錄、安全稽核記錄，以及試行政策評估事件。
  - **Cloud Monitoring API (`monitoring.googleapis.com`)：** 追蹤 Gateway 健康狀態、延遲、輸送量與錯誤率，並設定營運快訊。
  - **Observability API (`observability.googleapis.com`)：** 為代理程式與 Gateway 活動提供統一的可觀測性與營運資訊主頁。
  - **Telemetry API (`telemetry.googleapis.com`)：** 跨平台元件收集並串流執行階段遙測與效能指標。
  - **Cloud Trace API (`cloudtrace.googleapis.com`)：** 提供分散式追蹤，檢查跨代理程式與後端的多躍請求。
- **代理程式執行階段與語意治理：**
  - **Agent Platform API (`aiplatform.googleapis.com`)：** 在託管 Agent Runtime 代理程式或使用[語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)的專案中需要。
  - **Discovery Engine API (`discoveryengine.googleapis.com`)：** 在託管 Gemini Enterprise 應用程式與代理程式的專案中需要。
  - **Agent Identity API (`agentidentity.googleapis.com`)：** 僅在您使用 [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/auth-manager-overview.md.txt) 管理輸出憑證，或在 Google Cloud 主控台中檢視 Agent Identity 驗證提供者時才需要。

## 規劃您的 Agent Gateway 部署

使用本節規劃您的 Agent Gateway 部署，並瞭解治理架構需求。當您註冊新目的地、加入新的存取控制政策或部署更多代理程式時，可以隨時回顧這些步驟。

### 選擇部署模式

Agent Gateway 支援兩種部署模式：

- **用戶端至代理程式（用於受治理用戶端存取的 Agent Gateway）**：保護從用戶端到您在 Google Cloud 上執行的代理程式的通訊。
- **代理程式至任意位置（用於受治理代理程式輸出存取的 Agent Gateway）**：保護從您的代理程式到外部目標、公開 API 與 MCP 伺服器的通訊。

### 選取部署的執行階段、專案與區域

Agent Gateway 治理來自在 Gemini Enterprise 與 Runtime 上執行的代理程式的流量。

- **Agent Runtime**：Agent Gateway 同時支援代理程式至任意位置與用戶端至代理程式兩種模式。在代理程式至任意位置模式下，代理程式可以與 Gateway 位於同一個專案，也可以位於不同的專案。在用戶端至代理程式模式下，代理程式必須與 Gateway 位於同一個專案。在任一模式下，代理程式都必須與 Gateway 位於同一個區域。

- **Gemini Enterprise**：Agent Gateway 僅支援代理程式至任意位置（輸出）模式。應用程式可以綁定至同一個專案或不同專案中的 Gateway，前提是 Gateway 部署在與應用程式位置相對應的區域。跨專案設定步驟與驗證方式，請參閱[將 Gemini Enterprise 連接至跨專案 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration)。

如要跨 Gemini Enterprise 與 Runtime 治理代理程式，您可以使用單一 Agent Gateway 執行個體。或者，您也可以為 Gemini Enterprise 與 Runtime 部署各自獨立的 Agent Gateway 執行個體。

#### 部署模式範例

以下提供一些部署模式範例供您參考：

Runtime 代理程式的跨專案治理

:   在此部署模式中，您在專屬的治理專案中部署用於受治理代理程式輸出存取（代理程式至任意位置）的 Agent Gateway。Runtime 代理程式部署在與 Gateway 相同區域的其他專案中，且可以屬於組織內的任何資料夾。

    如要設定用於受治理代理程式輸出存取的跨專案 Agent Gateway，您需要設定下列資源：

    在**中央治理專案**中：

    - 建立 Agent Gateway。確認 Gateway 已與 Agent Registry 執行個體建立關聯。
    - 將跨專案代理程式以及任何工具、伺服器或端點，註冊至附加於 Gateway 的 Agent Registry。
    - 授予每個代理程式所在專案的 Runtime 服務代理程式跨專案 IAM 權限，讓這些專案中的代理程式能綁定至治理專案中的 Gateway。範例請參閱[透過 Agent Gateway 路由 Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)。
    - 設定 IAP 政策、Principal Access Boundaries，以及與 SPIFFE 相容的工作負載身分，以治理並保護傳送至授權端點的輸出流量。
    - 建立您想用於輸出的任何 Model Armor 範本。
    - 如果您想[輸出至 VPC 網路](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity)，您可以在治理專案中建立 PSC 網路連結、供私有 CA 使用的自訂 TLS 信任錨點 (`tlsConfig`)，以及 DNS 對等互連設定。

    在 **Agent Runtime 專案**中：

    - 部署代理程式，並將其綁定至治理專案中的中央 Gateway。

    如要瞭解 Gemini Enterprise 應用程式的跨專案治理，請參閱[將 Gemini Enterprise 連接至跨專案 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration)。

Gemini Enterprise 與 Runtime 代理程式的共用治理

:   在此部署模式中，來自 Gemini Enterprise 應用程式與 Runtime 代理程式的所有流量，都會透過單一 Agent Gateway 路由。

    以下是一個部署範例：

    - Gemini Enterprise 應用程式部署為 `global` 部署。
    - Runtime 代理程式部署在與 [Gemini Enterprise 部署相對應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)的單一區域 (`us-central1`) 內。
    - Agent Gateway 部署在同一個區域 (`us-central1`)。
    - `us-central1` Agent Registry 執行個體與 Agent Gateway 建立關聯。您必須在此 Agent Registry 執行個體中註冊您的代理程式與目的地。

Gemini Enterprise 與 Runtime 代理程式的獨立治理

:   在此部署模式中，每個區域都有專屬的 Agent Gateway 來監控與治理代理程式流量，確保區域隔離：

    - Gemini Enterprise 應用程式部署在 `global`、`us` 或 `eu`。
    - Runtime 代理程式依需求部署在各個區域。
    - Agent Gateway 執行個體部署在代理程式與應用程式所在的各個區域。
    - 您必須將代理程式與目的地註冊至與每個 Gateway 關聯的區域 Agent Registry 執行個體。

### 設定代理程式身分

每個受 Agent Gateway 治理的代理程式都需要自己獨一無二的 Agent Identity（一個 SPIFFE ID）。由於 IAM 存取政策取決於此工作負載身分，來自未識別身分之代理程式的流量預設會被封鎖。

您可以在 Runtime 中部署代理程式時佈建 Agent Identity，或將其指派給現有的代理程式工作負載。詳細操作說明請參閱[搭配 Runtime 使用 Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)。

### 註冊您的代理程式與目的地資源

為了啟用安全通訊，您必須識別您的 Agent Registry 執行個體，並註冊受 Gateway 治理的資源。

1. 識別要使用的區域 Agent Registry 執行個體。每個 Agent Gateway 都與單一區域 Registry（`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/REGION`）建立關聯，該 Registry 與 Gateway 位於同一個專案與區域：

   - **Agent Runtime**：參照與 Agent Gateway 位於同一個專案與區域的區域 Registry。將跨專案代理程式註冊至託管 Gateway 的中央治理專案的區域 Registry。
   - **Gemini Enterprise**：參照與 Agent Gateway 位於同一個專案與區域的區域 Registry（`global` 與 `us` 應用程式使用 `us-central1`，`eu` 應用程式使用 `europe-west1`）。詳情請參閱[規劃您的位置與 Agent Registry 對應關係](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)。

   請確認您與 Agent Gateway 建立關聯的區域 Registry 執行個體，就是您的代理程式、端點與 MCP 伺服器註冊所在的執行個體。
2. 向 Agent Registry 註冊您的代理程式。如果您尚未建立代理程式，必須稍後再完成此步驟。操作說明請參閱[註冊代理程式](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)。

3. 建議：識別並註冊您的代理程式將呼叫的所有工具、MCP 伺服器與 API 端點（包括[必要的平台 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)）。代理程式對目的地的存取一律需要 IAM 存取政策，將 `iap.resources.egressViaIAP` 權限授予代理程式身分。我們建議將目的地註冊至 Agent Registry，因為這樣可以讓您將政策範圍限定於特定資源，並套用精細的工具控制。如果目的地未在 Agent Registry 中註冊，您必須透過為[未註冊的端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#unregistered-resources)設定政策，將 `iap.resources.egressViaIAP` 權限授予代理程式。請確認任何 Registry 範圍的規則都與為您的 Agent Gateway 設定的區域 Agent Registry 執行個體相符。

   與 Gateway 位於不同專案的目的地，必須向 Gateway 專案中的 Agent Registry 註冊。這類目的地僅在代理程式至任意位置模式下有效（適用於 Runtime 代理程式與 Gemini Enterprise 應用程式）。

   操作說明請參閱下列指南：
   - [註冊 MCP 伺服器](https://docs.cloud.google.com/agent-registry/register-mcp-servers.md.txt)
   - [註冊端點](https://docs.cloud.google.com/agent-registry/register-endpoints.md.txt)

### 設定存取控制政策

每個代理程式至任意位置的 Agent Gateway 都需要附加授權政策 (`AuthzPolicy`)。如果未附加授權政策，代理程式至任意位置的 Agent Gateway 會採用預設拒絕政策，封鎖所有輸出流量。

用戶端至代理程式的 Agent Gateway 部署不會採用預設拒絕政策。對於這類 Gateway，附加 `CONTENT_AUTHZ` 授權政策（例如 Model Armor 或語意治理政策）為選用；如果未附加授權政策，傳入請求將直接通過。

IAM（僅限代理程式至任意位置模式）

:   設定 IAM UAP，將 `iap.resources.egressViaIAP` 權限指派給您的代理程式身分主體，適用於代理程式呼叫的每個[目的地資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#destination-resources)或[未註冊的端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#unregistered-resources)。請注意，除非 IAM UAP 明確授權代理程式存取，否則 Agent Gateway 會封鎖所有輸出流量。

    您可以在下列任一範圍[綁定 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)：

    - **專案**：專案中的所有 Agent Gateway 執行個體都會強制執行該政策。
    - **Agent Gateway 執行個體**：僅該特定 Agent Gateway 執行個體強制執行該政策。

    如要在不封鎖流量的情況下驗證您的設定，我們建議您一開始先以試行模式部署 IAP。操作說明請參閱[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。

    > [!NOTE]
    > **注意：** 請關閉 **Disable binding access policy to
    > resource**（`constraints/iam.managed.disableAccessPolicyBindings`）受管理組織政策限制的強制執行。此布林限制預設對新組織啟用，會阻止您將 IAM UAP 綁定至資源。如需更多資訊，請參閱[使用布林規則更新政策](https://docs.cloud.google.com/organization-policy/apply-policies#boolean_constraints)。

Model Armor

:   （選用）如果您的部署需要防範提示詞注入攻擊、越獄、有毒內容或機密資料外洩，您應規劃 Model Armor 防護措施整合，並以您需要的安全篩選器建立範本。

    如需更多資訊，請參閱下列文件：

    - [在 Gateway 上設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)
    - [使用 Service Extensions 委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)

語意治理政策

:   （選用）您可以選擇在代理程式上加入以自然語言為基礎、具脈絡感知能力的控制，以防範工具的有毒組合。

    我們建議您一開始先以試行模式部署語意治理政策，以便在不封鎖流量的情況下驗證您的設定。詳情請參閱[設定語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance)。

自訂授權引擎

:   （選用）如果您想使用 Service Extensions 將授權委派給自訂授權引擎或第三方系統，您應確保自訂授權引擎在部署 Gateway 時已可使用。

Model Armor、語意治理政策，以及任何其他自訂授權引擎，都可以在 Agent Gateway 初始設定期間啟用，或在部署後作為增量安全政策更新附加。

## 設定用於受治理代理程式輸出存取的 Agent Gateway（代理程式至任意位置）

設定用於受治理代理程式輸出存取（代理程式至任意位置）的 Agent Gateway 時，您可以設定受治理流量如何抵達目的地端點與工具。視您的網路與安全需求而定，請在下列部署選項中擇一：

- **網際網路輸出**：Gateway 透過網際網路將代理程式流量安全地路由至可公開存取的端點與 API。如要設定具備網際網路輸出的 Agent Gateway，您可以使用本頁的操作說明。

- **VPC 網路輸出**：Gateway 使用 Private Service Connect 網路連結，將代理程式流量私下路由至 VPC 網路。您可以選擇將所有流量都透過 VPC 網路路由（`ALL_TRAFFIC`），或僅將目的地為私有 IP 位址範圍的流量路由至 VPC 網路（`PRIVATE_RANGES_ONLY`）。

  如要設定具備 VPC 輸出的 Agent Gateway，您必須使用[為 Agent Gateway 設定 VPC 連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity)中的操作說明。

  > [!NOTE]
  > **注意：** 如果您想為 Agent Gateway 部署啟用 VPC Service Controls 邊界強制執行，就必須設定 VPC 輸出。VPC Service Controls 僅支援 2026 年 9 月 8 日之後建立、且使用 agent connectivity template 設定 VPC 連線的 Agent Gateway 部署。

使用下列步驟，為[代理程式至任意位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#governed-access-paths)通訊建立 Agent Gateway 資源。

### Google Cloud 主控台

1. 在 Google Cloud 主控台中，前往 **Agent Gateway** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 點按 **Add gateway**。
3. 輸入 **Name**。
4. 從 **Region** 清單中選取區域。
5. 在 **Deployment mode** 處，確認已選取 **Google-managed**。
6. **Agent registry** 欄位會自動填入與您的 Agent Gateway 區域相符的區域 Registry URI。
7. 從 **Governed Access Path** 清單中，選取 **Agent-to-Anywhere (egress)**。
8. 在 **Access Authorization** 區段中，選擇 IAP 如何處理流量：

   - 如要將 Gateway 部署為試行模式（Gateway 允許所有流量通過，僅產生[稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)），請選取 **Audit-only**（這會在授權擴充功能上設定 `iamEnforcementMode: "DRY_RUN"`）。在試行模式下，IAP 不會強制執行您的 IAM 政策。待您有信心後，可以停用試行模式以強制執行 IAM 政策。
   - 如要封鎖沒有明確 `Allow` IAM 政策的請求，請選取 **Enforce policies**（這會在建立 Gateway 時於授權擴充功能上寫入 `iamEnforcementMode: "ENFORCED"`，或在更新現有 Gateway 時移除 `iamEnforcementMode`）。建議正式環境使用此選項。
   - 在 **Policy model** 處，選取 **Unified Access Policy**。

   > [!NOTE]
   > **注意：** 我們強烈建議使用 Unified Access Policy，以獲得進階、具表達力且精細的存取控制。如要取代現有 Gateway 上的舊版 Allow 政策，請前往 Policies UI，並在 UAP 分頁下手動重新定義您的規則。如需更多資訊，請參閱[建立 IAM 代理程式政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。

9. 選用：在 **AI Security** 區段中，設定額外的安全措施：

   1. 如要以 Model Armor 保護 AI 模型互動，請開啟 **Enable Model Armor**。
   2. 從清單中選取一個適用於傳入 Gateway 請求的[範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt)。
   3. 如要為回應使用不同的範本，請清除 **Use same template for
      requests and responses**，並從清單中選取範本。

      > [!IMPORTANT]
      > **重要：** 使用 Model Armor 時，您必須授予 Agent Gateway 服務帳戶使用 Model Armor 範本所需的權限。詳情請參閱[將授權委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

10. 點按 **Add Gateway**。

### gcloud

您可以使用 YAML 以宣告方式定義 Agent Gateway。

1. 定義資源，並將設定儲存至 YAML 檔案。在此範例中，我們使用 `my-agent-gateway-egress.yaml`。

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   registries:
     - AGENT_REGISTRY_PATH
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_NAME`：Agent Gateway 資源的名稱。
   - `AGENT_REGISTRY_PATH`：與 Gateway 位於同一個專案與區域的區域 Agent Registry 執行個體路徑，格式為 `//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION`。指引請參閱[規劃您的 Agent Gateway 部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#plan-agw)。
2. 執行下列指令，依據 YAML 規格建立 Agent Gateway 資源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-egress.yaml" \
    --location=LOCATION
   ```

   將 `LOCATION` 替換為您要建立 Agent Gateway 資源的位置。例如 `us-central1`。

   請注意，對於 Gemini Enterprise，您必須將 Agent Gateway 部署在與您的應用程式位置相對應的區域。必要的位置對應關係請參閱[透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)。
3. 建立並附加授權政策 (`AuthzPolicy`)，對通過 Agent Gateway 的流量強制執行集中式存取控制與治理政策。如果未附加授權政策，代理程式至任意位置的 Agent Gateway 會採用預設拒絕政策，封鎖所有輸出流量。下列步驟示範如何設定使用 IAP 的授權政策。

   1. 設定指向 IAP 的授權擴充功能。在 YAML 檔案（例如 `iap-request-authz-extension.yaml`）中定義該擴充功能。使用提供的範例值：

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: AUTHORIZATION_EXTENSION_NAME
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
      EOF
      ```

      如果您想將擴充功能部署為試行*僅稽核*模式，在不強制執行的情況下測試授權政策，您可以在 `metadata` 區塊內指定 `iamEnforcementMode` 欄位。這可讓您驗證政策，並將因設定錯誤而中斷流量的風險降至最低：

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: AUTHORIZATION_EXTENSION_NAME
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
        iamEnforcementMode: "DRY_RUN"
      EOF
      ```

      當您準備好開始強制執行政策時，請從 `metadata` 區塊移除 `iamEnforcementMode: "DRY_RUN"` 欄位。在啟用強制執行之前，跨控制措施稽核試行違規的操作說明請參閱[跨控制措施稽核試行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)。

      > [!NOTE]
      > **注意：** 我們強烈建議使用 UAP（`iapPolicyVersion: "V2"`），以獲得進階、具表達力且精細的存取控制。如要取代現有 Gateway 上的舊版 Allow 政策（`iapPolicyVersion:
      > "V1"`），請前往 Policies UI，並在 UAP 分頁下手動重新定義您的規則。如需更多資訊，請參閱[建立 IAM 代理程式政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。

   2. 將 YAML 設定檔案匯入至授權擴充功能。

      ```
      gcloud beta service-extensions authz-extensions import AUTHORIZATION_EXTENSION_NAME \
        --source=iap-request-authz-extension.yaml \
        --location=LOCATION
      ```

      將 `AUTHORIZATION_EXTENSION_NAME` 替換為授權擴充功能的名稱，例如 `my-iap-request-authz-ext`。
   3. 在 YAML 檔案（例如 `iap-request-authz-policy.yaml`）中定義授權政策，將擴充功能與您的 Gateway 建立關聯：

      ```yaml
      cat >iap-request-authz-policy.yaml <<EOF
      name: AUTHORIZATION_POLICY_NAME
      target:
        resources:
          - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: REQUEST_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
            - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/AUTHORIZATION_EXTENSION_NAME"
      EOF
      ```

      請替換下列項目：
      - `AUTHORIZATION_POLICY_NAME`：授權政策的名稱，例如 `my-iap-request-authz-policy`
      - `PROJECT_ID`：[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)
   4. 將 YAML 設定檔案匯入至授權政策。

      ```
      gcloud network-security authz-policies import AUTHORIZATION_POLICY_NAME \
        --source=iap-request-authz-policy.yaml \
        --location=LOCATION
      ```
4. 選用：如果您想設定 Model Armor 防護措施，協助保護您的部署免於提示詞注入攻擊與機密資料外洩，請參閱[將授權委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

### Terraform

如要使用 `google` provider，在中央治理專案中以宣告方式佈建用於受治理代理程式輸出存取（代理程式至任意位置）的 Agent Gateway 及其關聯的 IAP 授權擴充功能與政策，請完成下列步驟。

> [!IMPORTANT]
> **重要：** 如果沒有 `google_network_security_authz_policy` 資源，Gateway 會採用預設拒絕政策，封鎖所有輸出流量。

1. 建立 `google_network_services_agent_gateway` 資源，並與您的區域 Agent Registry 執行個體建立關聯：

   ```terraform
   resource "google_network_services_agent_gateway" "egress_gateway" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "AGENT_GATEWAY_NAME"
     protocols = ["MCP"]

     google_managed {
       governed_access_path = "AGENT_TO_ANYWHERE"
     }

     registries = [
       "//agentregistry.googleapis.com/projects/PROJECT_ID/locations/LOCATION",
     ]
   }
   ```
2. 設定 IAP `google_network_services_authz_extension`，並以 `google_network_security_authz_policy` 將其附加至 Gateway：

   ```terraform
   resource "google_network_services_authz_extension" "iap_request_authz_ext" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "my-iap-request-authz-ext"
     service   = "iap.googleapis.com"
     timeout   = "1s"
     fail_open = false

     metadata = {
       iapPolicyVersion = "V2"
       # Uncomment the following line to deploy in dry-run (audit-only) mode:
       # iamEnforcementMode = "DRY_RUN"
     }
   }

   resource "google_network_security_authz_policy" "iap_request_authz_policy" {
     project        = "PROJECT_ID"
     location       = "LOCATION"
     name           = "my-iap-request-authz-policy"
     policy_profile = "REQUEST_AUTHZ"
     action         = "CUSTOM"

     target {
       resources = [
         google_network_services_agent_gateway.egress_gateway.id
       ]
     }

     custom_provider {
       authz_extension {
         resources = [
           google_network_services_authz_extension.iap_request_authz_ext.id
         ]
       }
     }
   }
   ```

1. Agent Gateway 建立後，它會成為在您的專案與所選區域內路由代理程式流量的主要連線點。您現在可以使用此端點，在代理程式與其目的地（工具、其他代理程式或其他端點）之間建立安全、加密且經驗證的通訊管道。

   請再次查看本頁的[規劃您的 Agent Gateway 部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#plan-agw)一節，確認您的代理程式已向 Agent Registry 註冊，且您的代理程式已獲授其嘗試連線之所有目的地的 `iap.resources.egressViaIAP` 權限。如果您遇到連線問題，請參閱[排解 Agent Gateway 連線問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway)。

接下來，瞭解如何[部署代理程式並透過 Agent Gateway 路由流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#route-traffic)。

## 設定用於受治理用戶端存取的 Agent Gateway（用戶端至代理程式）

本節示範如何為[用戶端至代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt#governed-access-paths)通訊設定 Agent Gateway。

使用下列步驟建立 Agent Gateway 資源。

### Google Cloud 主控台

1. 在 Google Cloud 主控台中，前往 **Agent Gateway** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 點按 **Add gateway**。
3. 輸入 **Name**。
4. 從 **Region** 清單中選取區域。
5. 在 **Deployment mode** 處，確認已選取 **Google-managed**。
6. **Agent registry** 設定維持原樣。Registry 不用於輸入。
7. 從 **Governed Access Path** 清單中，選取 **Client-to-Agent (ingress)**。
8. 選用：在 **AI Security** 區段中，設定額外的安全措施：

   1. 如要以 Model Armor 保護 AI 模型互動，請開啟 **Enable Model Armor**。

      > [!NOTE]
      > **注意：** 如果您的 Model Armor 範本與 Gateway 位於不同的專案，您需要手動授予 Agent Gateway 服務帳戶特定權限。詳情請參閱[將授權委派給 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#configure-authz-ma)。

   2. 從清單中選取一個適用於傳入 Gateway 請求的[範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt)。

   3. 如要為回應使用不同的範本，請清除 **Use same template for
      requests and responses**，並從清單中選取範本。

9. 點按 **Add Gateway**。

### gcloud

您可以使用 YAML 以宣告方式定義 Agent Gateway。

1. 定義資源，並將設定儲存至 YAML 檔案。在此範例中，我們使用 `my-agent-gateway-ingress.yaml`。

   ```yaml
   name: AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: CLIENT_TO_AGENT
   ```

   將 <var translate="no">AGENT_GATEWAY_NAME</var> 替換為 Agent Gateway 資源的名稱。
2. 執行下列指令，依據 YAML 規格建立 Agent Gateway 資源：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="my-agent-gateway-ingress.yaml" \
    --location=LOCATION
   ```

   將 `LOCATION` 替換為您要建立 Agent Gateway 資源的位置。例如 `us-central1`。

### Terraform

如要使用 `google` provider 以宣告方式佈建用於受治理用戶端存取（用戶端至代理程式）的 Agent Gateway：

```terraform
resource "google_network_services_agent_gateway" "ingress_gateway" {
  project   = "PROJECT_ID"
  location  = "LOCATION"
  name      = "AGENT_GATEWAY_NAME"
  protocols = ["MCP"]

  google_managed {
    governed_access_path = "CLIENT_TO_AGENT"
  }
}
```

Agent Gateway 建立後，它會成為在您的專案與所選區域內將流量路由至代理程式的主要連線點。

接下來，瞭解如何部署代理程式並透過 Agent Gateway 路由流量。

## 部署代理程式並透過 Agent Gateway 路由流量

如要部署透過 Agent Gateway 路由流量的 Agent Runtime 代理程式，請參閱[透過 Agent Gateway 路由流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy)。

如要部署透過 Agent Gateway 路由流量的 Gemini Enterprise 代理程式，請參閱[透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy)。

## 程式碼研究室

如需瞭解如何設定與使用 Agent Gateway 的端對端示範，請參閱下列程式碼研究室：

- **[使用 Agent Platform 治理代理式工作負載](https://codelabs.developers.google.com/cloudnet-agent-gateway)**：瞭解如何在 Agent Runtime 上部署受治理的 ADK 代理程式。
- **[Agent Gateway 從 Agent Runtime 輸出至 Google Cloud MCP 伺服器](https://codelabs.developers.google.com/agw-cuj-arun-egress-gmcp)**：瞭解如何以代理程式至任意位置模式設定 Agent Gateway，治理 ADK 代理程式對 Google Cloud MCP 伺服器的呼叫。
- **[Agent Gateway 從 Agent Runtime 輸出至外部 MCP 伺服器](https://codelabs.developers.google.com/agw-cuj-arun-egress-emcp)**：瞭解如何以代理程式至任意位置模式設定 Agent Gateway，治理 ADK 代理程式對外部 MCP 伺服器的呼叫。
- **[Agent Gateway 從 Agent Runtime 輸出至 VPC 網路](https://codelabs.developers.google.com/agw-cuj-arun-egress-vpc)**：瞭解如何以代理程式至任意位置模式設定 Agent Gateway，治理 ADK 代理程式對 VPC 網路中目的地的呼叫。
- **[跨專案 Agent Runtime 代理程式的 Agent Gateway 治理](https://codelabs.developers.google.com/agw-multiproject)**：瞭解如何以代理程式至任意位置模式設定 Agent Gateway，治理跨專案的 Agent Runtime 代理程式。
- **[Gemini Enterprise 的私有 Agent Gateway 輸出](https://codelabs.developers.google.com/agw-ge-custom-mcp-egress-vpc-registry)**：瞭解如何為 Gemini Enterprise 設定私有 Agent Gateway 輸出治理。

## 後續步驟

指南

### [透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Agent Runtime 流量，以獲得安全且受治理的連線。

指南

### [為 Agent Gateway 委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor，或您自己的自訂授權服務。

指南

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何檢視、更新、解除關聯及刪除 Agent Gateway 資源。

指南

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。

指南

### [透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt)


瞭解如何透過 Agent Gateway 路由 Gemini Enterprise 流量。
