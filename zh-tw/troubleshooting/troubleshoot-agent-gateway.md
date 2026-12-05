---
title: "Agent Gateway 疑難排解"
original_title: "Troubleshoot Agent Gateway"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway"
lastmod: "2026-12-04T00:47:31+00:00"
---

本指南協助您除錯並排解 Gemini Enterprise Agent Platform 的連線問題，特別是當您使用 Agent Gateway、代理程式身分、Identity and Access Management (IAM) 政策，以及透過 Service Extensions 進行委派授權時。

如果部署或更新代理程式在啟動前就失敗，請參閱[排解部署代理程式的問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment)。如果繫結閘道失敗，請參閱 [Agent Gateway 繫結錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/agent-deployment#agent-gateway-binding-errors)。

## 使用 Agent Platform Troubleshooting skill 進行疑難排解

如需透過 AI 程式設計助理，以互動方式診斷連線、授權與啟動問題，您可以從 Google Cloud Agent Skills 存放區安裝 [`agent-platform-troubleshooting`](https://github.com/google/skills/tree/main/skills/cloud/agent-platform-troubleshooting) skill。

這個 skill 為 AI 代理程式提供特定領域的診斷手冊、記錄篩選條件與解決步驟，涵蓋整個 Agent Platform 堆疊，包括：

- **Agent Gateway 輸出流量拒絕**：診斷被閘道攔截的 `403 Forbidden` 錯誤，並驗證 IAP 授權決策。
- **Agent Runtime 啟動失敗**：找出缺少的角色（例如 `roles/browser` 或 `resourcemanager.projects.get`）與啟動例外狀況。
- **Agent Registry 目的地問題**：驗證服務項目、端點介面，以及整合式 Google API 設定。
- **IAM 存取政策**：驗證 Unified Access Policy (UAP) 繫結、條件運算式，以及 Principal Access Boundary (PAB) 的範圍界定。
- **容器信任**：診斷自訂容器 (BYOC) 或私人 Certificate Authority (CA) 的 TLS 憑證與交握錯誤。

如需在您的代理程式環境中安裝此 skill，請執行下列指令：

```
npx skills add https://github.com/google/skills --skill agent-platform-troubleshooting
```

## 輸出請求流程

Agent Platform 對所有傳出流量採用*預設拒絕*政策。代理程式如要連線至外部資源，您必須在每個網路與身分層級明確允許存取。啟用 Agent Gateway 後，閘道會攔截來自代理程式的所有請求，並套用已設定的政策。

請求如要成功，必須滿足下列所有條件：

- **IAM 存取政策**：指派給代理程式的*代理程式身分*，必須直接或透過主體集，取得目的地資源上的 `iap.resources.egressViaIAP` 權限。詳情請參閱[建立 IAM 代理程式政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。瞭解如何[排解 IAP 政策問題](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap)。
- **Agent Registry**：建議將目的地註冊至 Agent Registry，以強制執行精細的逐資源存取政策與工具層級控管。如果代理程式嘗試連線的目的地尚未註冊，您必須透過為[未註冊的端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap)設定政策，將 `iap.resources.egressViaIAP` 權限授予代理程式身分。
- **Agent Gateway**：閘道必須與明確以其為目標的授權政策建立關聯。閘道預設使用 IAP 與 Model Armor 來保護請求。
- **透過 Service Extensions 進行委派授權**：您可以使用 Service Extensions，將授權決策委派給自訂授權引擎。視已設定的授權政策而定，其中一個或多個授權引擎會允許或拒絕該請求。

## 常見問題

排解 Agent Gateway 問題時，請檢視下列常見問題及其解決方法。

### Agent Runtime 啟動期間發生錯誤

如果您的 Agent Runtime 執行個體無法啟動或部署，可能表示 IAP 正在阻擋內部流量，或您的代理程式缺少初始化所需的基本角色。

1. **確認 IAP 未阻擋對內部服務的呼叫**

   **症狀**：啟動期間出現 `403 Forbidden` 錯誤。

   **原因**：Agent Gateway 對所有流量採用*預設拒絕*政策。因此，當 IAP 處於強制執行模式時，即使是對內部服務（例如 `aiplatform` 或 `logging`）的呼叫也會被阻擋，除非這些服務已註冊，且代理程式具備所需的 IAM 權限。

   **修正方法**：暫時將 IAP 切換為試運行模式，在不阻擋啟動的情況下查看哪些連線失敗，或查詢 Cloud Logging 以找出確切被阻擋的主機名稱。找出目標服務主機名稱後，請將其註冊至 Agent Registry，並將 `iap.resources.egressViaIAP` 權限授予代理程式。

   如需使用 Cloud Logging 找出特定被阻擋的主機名稱，請在 Logs Explorer 中執行下列查詢：

   ```
   resource.type="networkservices.googleapis.com/Gateway"
   resource.labels.gateway_type="SECURE_WEB_GATEWAY"
   httpRequest.status=403
   ```

   請檢查結果中的 `httpRequest.requestUrl` 或 `jsonPayload.authzPolicyInfo` 欄位，找出目的地主機名稱。

   啟動期間可能需要註冊的常見內部服務包括：
   - Agent Platform（Reasoning Engine 與 Agent Platform Sessions）：`https://REGION-aiplatform.mtls.googleapis.com`
   - Resource Manager：`https://cloudresourcemanager.mtls.googleapis.com` 與 `https://cloudresourcemanager.mtls.googleapis.com/`
   - Google Cloud Observability（如已啟用）：`https://telemetry.mtls.googleapis.com/`
   - Cloud Logging（如已啟用）：`https://logging.googleapis.com/`
   - Cloud Monitoring：`https://monitoring.googleapis.com/` 與 `https://monitoring.mtls.googleapis.com/`
   - Cloud Trace：`https://cloudtrace.googleapis.com/` 與 `https://cloudtrace.mtls.googleapis.com/`
   - Secret Manager：`https://secretmanager.googleapis.com/` 與 `https://secretmanager.mtls.googleapis.com/`
2. **確認代理程式身分具備所需的基本角色**

   **症狀**：在 `aiplatform.googleapis.com/reasoning_engine_stderr` 記錄中，您會看到例如 `google.api_core.exceptions.Unknown: None` 或 `Failed to convert project number to project ID` 等錯誤。此錯誤出現在 Reasoning Engine 啟動期間。

   **原因**：代理程式身分缺少初始化期間解析專案名稱所需的 `resourcemanager.projects.get` 權限。

   **修正方法**：請確認代理程式身分（或其主體集）具備讀取其自身執行階段設定所需的權限。需要下列角色：
   - `roles/aiplatform.agentDefaultAccess`：預設代理程式角色。
   - `roles/aiplatform.user`：執行代理程式所需。
   - `roles/agentregistry.viewer`：檢視已註冊資源所需。
   - `roles/logging.logWriter` 與 `roles/monitoring.metricWriter`：可觀測性所需。
   - `roles/browser`：在 SDK 初始化期間執行 `resourcemanager.projects.get` 所需。

   如需驗證指派給代理程式身分的角色，請執行下列指令：

   ```
   gcloud projects get-iam-policy PROJECT_ID \
     --flatten="bindings[].members" \
     --filter="bindings.members:AGENT_IDENTITY_PRINCIPAL"
   ```

   請替換下列項目：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `AGENT_IDENTITY_PRINCIPAL`：代理程式身分主體。格式為：`principal://TRUST_DOMAIN/resources/SERVICE/RESOURCE_PATH`

   如需瞭解如何授予角色，請參閱[將 Agent Identity 與 Agent Runtime 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)。

### `403 Forbidden` 錯誤

如果您遇到 `403 Forbidden` 錯誤，請確認它與 Agent Gateway 輸出流量有關。以下是輸出錯誤訊息範例：

```json
{"code": 403, "message": "403 Forbidden. {'message': 'Egress request is not authorized.', 'status': 'Forbidden'}"}
```

查詢 Logging 中的代理程式記錄，找出特定失敗的呼叫：

```
resource.type="aiplatform.googleapis.com/ReasoningEngine"
resource.labels.location="LOCATION"
resource.labels.reasoning_engine_id="AGENT_ID"
textPayload:"403"
```

請替換下列項目：

- `LOCATION`：代理程式部署所在的區域，例如 `us-central1`。
- `AGENT_ID`：代理程式 (Reasoning Engine) 的 ID。

在記錄項目的 `textPayload` 中尋找 `Egress request is not authorized` 訊息。如果 403 錯誤包含不同的文字，目的地服務可能是直接拒絕該呼叫，而非 Agent Gateway。

您也可以使用內建的[可觀測性儀表板](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard)，查看包括 `403` 拒絕在內的輸出流量記錄。

### 自簽或私人 CA 目的地無法連線

- **症狀：** 代理程式無法連線至出示自簽憑證或私人 CA 核發憑證的目的地。
- **原因：** Agent Gateway 預設只信任由公開信任的 CA 核發的憑證。連線至使用私人 CA 或自簽憑證的目的地，需要額外的設定。
- **緩解措施：** 如需連線至使用私人 CA 或自簽憑證的目的地，您必須使用[代理程式連線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#tls-certificate-requirements)中的 `tlsConfig` 設定，設定自訂 TLS 信任錨點。如果您的代理程式也會連線至 Google Cloud API（`*.googleapis.com`）或其他公開 HTTPS 端點，請確認 `tlsConfig` 中的 `additionalRoots` 已設為 `PUBLICLY_TRUSTED_ROOTS`。如果您更新 `tlsConfig` 設定，必須繫結新的連線範本（或解除繫結後重新繫結該範本），因為 Agent Gateway 不會自動套用已附加範本上就地變更的 `tlsConfig`。

### 以自訂容器 (BYOC) 部署的代理程式無法連線至 Agent Gateway

- **症狀：** [BYOC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#byoc) 代理程式透過 Agent Gateway 路由時無法建立連線。記錄中可能顯示 TLS 交握或憑證驗證錯誤。
- **原因：** 代理程式的自訂容器不信任 Agent Gateway 的憑證授權單位。
- **修正方法：** 請確認您已將 Agent Gateway 的根憑證加入容器的 CA 存放區。請參閱[為 Agent Gateway 設定自訂容器 (BYOC) 代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#configure-byoc)。

### 政策繫結失敗或模擬治理拒絕

- **症狀：** 政策繫結設定失敗、繫結政策時系統以互動方式提示您輸入 `etag`，或請求因錯誤的治理拒絕錯誤而失敗（例如「unregistered destination correctly rejected」）。
- **原因：** 您的專案中已停用 Identity-Aware Proxy API（`iap.googleapis.com`）。
- **修正方法：** 啟用 IAP API。

### 使用 Workforce Identity Federation 管理 Agent Gateway 時發生失敗

如果您在 Google Cloud 控制台中管理 Agent Gateway，或在使用 Workforce Identity Federation (WIF) 驗證的情況下使用 gcloud CLI，可能會遇到此問題。

控制台會顯示一般的載入或建立錯誤，例如：

- "There was an error while loading..."
- "The server was not able to fulfill your request"
- "Failed to create agent gateway"
- "Failed to load"

此外，`gcloud` 指令（例如 `gcloud network-services agent-gateways import`）可能傳回內部錯誤，例如 `error 13: an internal error has occurred`。

如需解決此問題，請使用透過 Cloud Identity 或 Google Workspace 管理、且具備所需權限（例如 `roles/networkservices.admin`）的標準 Google 帳戶進行驗證。

聯合身分在 Preview 期間對 Agent Platform Governance 與 Gateway 服務的支援有限。為聯合主體授予更廣泛的 IAM 角色無法解決此問題。

## 除錯工作流程

如果[輸出請求流程章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#request-flow)所述的任何條件缺失，您的請求可能會被阻擋。

### 檢視 IAP 決策

如需將記錄搜尋範圍縮小至 IAP 輸出決策，請在 Logging 中執行下列查詢：

```
protoPayload.serviceName="iap.googleapis.com"
protoPayload.authorizationInfo.permission="iap.resources.egressViaIAP"
protoPayload.metadata.mcp_attributes.base_protocol_method="true"
```

如果完全看不到相符的 IAP 記錄項目，閘道可能在 IAP 評估之前就已拒絕該請求。請繼續進行下一步。

> [!NOTE]
> **注意：** 您可以使用內建的 [observability dashboard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard) 監控授權失敗。

如果確實看到相符的記錄項目，請檢視下列欄位：

- `protoPayload.authorizationInfo[].granted`：表示請求被允許（`true`）或拒絕（`false`）。
- `protoPayload.authenticationInfo.principalSubject`：呼叫者的 SPIFFE ID 或 `principal://...` 身分。請確認此值與您代理程式的身分相符。
- `protoPayload.authorizationInfo[].resource`：呼叫解析到的已註冊目的地資源。
- `labels."iap.googleapis.com/audited_resource_name"`：如果此值為 `unregisteredResource`，表示目的地主機名稱尚未註冊。請將目的地主機名稱註冊至 Agent Registry，並確認代理程式具備此目的地的 `iap.resources.egressViaIAP` 權限。
- **強制執行模式**：檢視請求的強制執行模式。如需篩選試運行請求，您可以在查詢中加入 `protoPayload.metadata.iamEnforcementMode="DRY_RUN"`。在 `DRY_RUN` 模式下，IAP 會記錄拒絕但不強制執行。因此，如果代理程式在試運行模式下因 `403` 錯誤失敗，拒絕很可能來自閘道的輸出 Proxy 或目的地資源。

### 檢視 Agent Gateway 決策

如需檢視 Agent Gateway 如何評估請求，請在 Logging 中查詢閘道記錄。在此範例中，我們只篩選 `403` 錯誤的記錄：

```
resource.type="networkservices.googleapis.com/Gateway"
resource.labels.gateway_type="SECURE_WEB_GATEWAY"
resource.labels.location="REGION"
resource.labels.gateway_name="AGENT_GATEWAY_NAME"
httpRequest.status=403
-httpRequest.requestMethod="CONNECT"
```

請檢視相符記錄項目中的下列欄位：

- `jsonPayload.authzPolicyInfo.policies.result`：整體授權結果，為 `ALLOWED` 或 `DENIED`。
- `httpRequest.requestUrl`：記下代理程式嘗試連線的確切目的地 URL。在下一步中，我們會檢查目的地資源使用的主機名稱是否已註冊至 Agent Registry。

### 驗證目的地註冊與 IAM 存取政策涵蓋範圍

存取目的地一律需要 IAM 允許政策，將 `iap.resources.egressViaIAP` 權限授予代理程式身分。建議將目的地註冊至 Agent Registry，以強制執行精細的逐資源存取政策，並確保主機名稱比對正確。對於尚未註冊的目的地，請確認針對[未註冊端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)的政策是否已將所需權限授予代理程式身分。

如果您仰賴逐資源政策，代理程式嘗試連線的每個目的地主機名稱及其任何變體，都必須註冊至 Agent Registry。這是因為像 `aiplatform.googleapis.com` 這類 Google API，可能會依 SDK 版本、區域用戶端設定或 mTLS 使用方式，透過多個主機名稱解析（例如 `us-central1-aiplatform.googleapis.com` 或 `us-central1-aiplatform.mtls.googleapis.com`）。

由於閘道會精確比對主機名稱，如果您註冊了 `aiplatform.googleapis.com`，但代理程式呼叫的是 `us-central1-aiplatform.googleapis.com`，閘道會將其視為未註冊的資源並拒絕該請求。

> [!NOTE]
> **注意：** 您可以使用內建的 [observability dashboard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#observability-dashboard) 查看流向未註冊目的地的對外流量記錄。

執行下列範例指令碼，依資源類型列出您的 Registry 項目，並檢查代理程式呼叫所使用的特定主機名稱項目：

```bash
HOSTNAME="HOSTNAME"
PROJECT_ID="PROJECT_ID"
LOCATION="REGION"

echo "Checking Endpoints..."
gcloud agent-registry endpoints list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"

echo "Checking MCP Servers..."
gcloud agent-registry mcp-servers list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"

echo "Checking Agents..."
gcloud agent-registry agents list \
  --project="$PROJECT_ID" \
  --location="$LOCATION" | grep "$HOSTNAME"
```

請替換下列項目：

- `HOSTNAME`：代理程式嘗試連線的目的地主機名稱，例如 `us-central1-aiplatform.mtls.googleapis.com`。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `REGION`：您的 Agent Registry 與 Agent Gateway 資源所在位置，例如 `us-central1`。

#### 輸出 1：主機名稱已註冊

如果該主機名稱存在於 Agent Registry 項目中，您會看到類似下列範例的輸出：

```bash
Checking Endpoints...
  url: https://us-central1-aiplatform.mtls.googleapis.com
Checking MCP Servers...
Checking Agents...
```

請繼續前往[驗證目的地資源上的 IAM 繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#verify-iam-bindings)，檢查逐資源或整個 Registry 的政策是否已將存取權授予代理程式身分。

#### 輸出 2：主機名稱不存在於 Registry 中

如果該主機名稱不存在於 Registry 中，您會看到類似下列範例的輸出：

```bash
Checking Endpoints...
Checking MCP Servers...
Checking Agents...
```

如果您打算使用逐資源或整個 Registry 的政策，請先將目的地註冊至 Agent Registry。如果您使用針對未註冊端點的政策，請繼續前往[驗證目的地資源上的 IAM 繫結](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#verify-iam-bindings)。

> [!NOTE]
> **注意：** 在正式環境中，您應僅授權代理程式所需的確切端點。做法如下：
>
> 1. 以試運行（dry-run）模式執行 IAP，記錄代理程式使用的端點組合。
> 2. 在 Gateway 或 IAP 記錄中找出這些端點。
> 3. 註冊這些端點、授權代理程式存取，然後啟用 IAP 強制執行。

### 驗證目的地資源上的 IAM 繫結

請確認代理程式身分或其主體集，在目的地資源上具備 `iap.googleapis.com/resources.egressViaIAP` 權限（在舊版 V1 允許政策中為 `iap.resources.egressViaIAP`）。

> [!CAUTION]
> **警告：** 請檢查閘道授權擴充功能上的 `iapPolicyVersion` 設定（[檢查授權政策與擴充功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway#inspect-auth-policy)）。當 `iapPolicyVersion` 設為 `V2`（建議）時，IAP 只會評估綁定至您專案或組織的 UAP——專案層級的 IAM 允許綁定與端點層級的 V1 `roles/iap.egressor` 綁定都不會在 `V2` 下開放流量。

您可以在三個範圍內設定政策繫結：

- **整個 Registry**：可存取 Registry 中註冊的每個代理程式、MCP 伺服器與端點。
- **逐資源**：範圍較窄的存取。在舊版 V1 允許政策中，逐資源繫結會取代該特定資源的整個 Registry 繫結，而非與其合併。
- **針對未註冊端點的政策**：可存取未註冊至 Agent Registry 的目的地，且限定於特定網域的允許清單範圍。

#### 檢查 UAP（`iapPolicyVersion: "V2"`，建議）

1. 列出附加至代管您 Agent Gateway 之專案的 UAP 繫結：

   ```bash
   gcloud iam policy-bindings list \
       --project=PROJECT_ID \
       --location=global \
       --filter='target.resource="//cloudresourcemanager.googleapis.com/projects/PROJECT_ID"'
   ```

   > [!NOTE]
   > **注意：** 如果您使用專案編號（而非專案 ID）繫結政策，也請檢查 `//cloudresourcemanager.googleapis.com/projects/<var>PROJECT_NUMBER</var>`。

2. 檢查每個已繫結的 UAP，驗證其主體、權限（`iap.googleapis.com/resources.egressViaIAP`），以及 Common Expression Language (CEL) 條件：

   ```bash
   gcloud iam access-policies describe POLICY_ID \
       --project=PROJECT_ID \
       --location=global
   ```

   > [!NOTE]
   > **注意：** 如果政策定義在組織層級，請傳入 `--organization=<var>ORGANIZATION_ID</var>`，而非 `--project=<var>PROJECT_ID</var>`。

   請替換下列項目：
   - `PROJECT_ID`：部署 Agent Gateway 的專案 ID。
   - `PROJECT_NUMBER`：部署 Agent Gateway 的專案編號。
   - `POLICY_ID`：`gcloud iam policy-bindings list` 傳回的 UAP 唯一 ID。
   - `ORGANIZATION_ID`：如果政策定義於機構層級，則為您的 Google Cloud 機構 ID。

   請驗證政策規則中的下列事項：
   - `principals` 清單包含您代理程式的工作負載身分（`principal://agents.global.org-...`）或專案主體集（`principalSet://agents.global.org-...`）。

   - 已註冊資源的條件（`destination.agent_registry.endpoint.name`、`destination.agent_registry.mcp_server.name` 或 `destination.agent_registry.agent.name`）在 `projects/` 之前未加上前置斜線。

   - 未註冊端點的條件（`destination.is_registered == false`）包含代理程式 SDK 在 `destination.unregistered.host in [...]` 中呼叫的每個標準、區域與 mTLS 主機名稱變體，且沒有全面性的 `DENY` 規則阻擋 `destination.is_registered == false`。

#### 檢查舊版 V1 允許政策（`iapPolicyVersion: "V1"`）

如果您閘道的授權擴充功能使用 `iapPolicyVersion: "V1"`，請使用下列其中一個指令，檢查 V1 `roles/iap.egressor` 繫結：

- 如需檢查 **Registry 層級**的 IAM 政策繫結，請執行下列指令：

  ```
  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry:getIamPolicy" \
    -H "Content-Type: application/json"
  ```
- 如需檢查**逐端點**的 IAM 政策繫結，請執行下列指令：

  ```bash
  export HOSTNAME=HOSTNAME

  ENDPOINT_ID=$(gcloud agent-registry endpoints list \
    --project="PROJECT_ID" \
    --location="REGION" \
    --filter="interfaces.url:$HOSTNAME" \
    --format="value(name.basename())")

  echo "ENDPOINT_ID=$ENDPOINT_ID"

  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry/endpoints/${ENDPOINT_ID}:getIamPolicy"
  ```

  請將 `HOSTNAME` 替換為代理程式嘗試連線之目的地的主機名稱，例如 `us-central1-aiplatform.mtls.googleapis.com`。
- 如需檢查**逐 MCP 伺服器**的 IAM 政策繫結，請執行下列指令：

  ```bash
  export MCP_SERVER=MCP_SERVER

  MCP_SERVER_ID=$(gcloud agent-registry mcp-servers list \
    --project="PROJECT_ID" \
    --location="REGION" \
    --filter="interfaces.url:$MCP_SERVER" \
    --format="value(name.basename())")

  echo "MCP_SERVER_ID=$MCP_SERVER_ID"

  curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    -H "Content-Type: application/json" \
    -d '{}' \
    -X POST "https://iap.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/iap_web/agentRegistry/mcpServers/${MCP_SERVER_ID}:getIamPolicy"
  ```

  請將 `MCP_SERVER` 替換為 MCP 伺服器的 URL（例如 `https://example-abc12345-uc.a.run.app/mcp`）。

在傳回的政策資訊中，尋找與代理程式身分或主體集相符、且具備 `iap.resources.egressViaIAP` 權限（`roles/iap.egressor`）的繫結。如果傳回的輸出包含 `"etag"` 欄位但沒有任何繫結，表示該資源上不存在 V1 IAM 政策。

如果繫結存在但包含 `condition`，請確認 CEL 運算式未排除該代理程式。依代理程式所缺少的屬性進行篩選的條件，可能會在無聲無息中排除該代理程式。

#### 授予缺少的輸出權限

如果目標目的地沒有相符的政策繫結、將輸出權限授予您的代理程式身分或主體集，請使用下列其中一個政策選項授予權限：

- **Registry 層級政策（建議）**：[設定代理程式對 Registry 的政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-registry)，授予對 Agent Registry 中註冊之所有資源的存取權。
- **逐資源政策（MCP 伺服器或端點）**：在 Agent Registry 中[註冊 MCP 伺服器](https://docs.cloud.google.com/agent-registry/register-mcp-servers)或[註冊端點](https://docs.cloud.google.com/agent-registry/register-endpoints)，並建立[代理程式對 MCP 伺服器的政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-mcp-server)或[代理程式對端點的政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-endpoint)。
- **針對未註冊端點的限定網域允許清單**：[為未註冊端點設定政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-unregistered-endpoints)，在不註冊資源的情況下，授予對明確主機名稱清單的存取權。

### 驗證政策繫結範圍

即使 [IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap) 已將 `iap.resources.egressViaIAP` 授予目的地資源，政策也只有在繫結至專案或處理請求的特定 Agent Gateway 執行個體時才會被評估：

- **專案繫結**：由專案中的所有 Agent Gateway 執行個體強制執行。
- **Agent Gateway 執行個體繫結**：僅由該特定 Agent Gateway 執行個體強制執行。

如要驗證哪些政策已繫結至您的專案或 Agent Gateway 執行個體，請執行下列指令：

```
gcloud iam policy-bindings search-target-policy-bindings \
    --project=PROJECT_ID \
    --location=global \
    --target=TARGET_RESOURCE
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `TARGET_RESOURCE`：專案（`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`）或 Agent Gateway 執行個體（`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`）的完整資源 URI。若目標為 Agent Gateway，請替換下列項目：
  - `LOCATION`：Agent Gateway 執行個體所在的區域，例如 `us-central1`。
  - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱。

如需 UAP 規則、CEL 條件與繫結錯誤的詳細疑難排解資訊，請參閱[疑難排解 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap)。

### 檢查授權政策與擴充功能

在本節中，我們要確認有一項授權政策，明確以與代理程式相關聯的 Agent Gateway 為目標。

1. 取得與閘道相關聯之授權擴充功能的詳細資料，並確認您使用的擴充功能設定符合預期。

   ```
     gcloud service-extensions authz-extensions describe AUTHORIZATION_EXTENSION_NAME \
       --location=LOCATION \
       --project=PROJECT_ID
   ```

   請將 <var translate="no">AUTHORIZATION_EXTENSION_NAME</var> 替換為與閘道相關聯之擴充功能的名稱。如果您不知道擴充功能的名稱，可以前往 Google Cloud Google Cloud 控制台中的閘道詳細資料頁面，記下 Service Extensions 下 **Extension name** 欄位的值。
2. 確認有一項授權政策明確以閘道資源為目標，並連結至同一個授權擴充功能。您可以前往 Google Cloud Google Cloud 控制台中的閘道詳細資料頁面，記下 Service Extensions 下 **Policy name** 欄位的值。

   如果沒有任何政策以閘道為目標，或閘道對政策的對應不正確，授權擴充功能將不會被執行。

### 檢查主體存取邊界政策

主體存取邊界政策的優先順序高於 IAM 允許政策。也就是說，即使您已正確設定所有 IAM 繫結，如果有生效中的主體存取邊界政策將目的地資源排除在代理程式的範圍之外，請求仍會失敗。

如需列出整個機構的政策，請執行：

```
gcloud iam principal-access-boundary-policies list \
  --organization="ORGANIZATION_ID" \
  --location=global
```

如需找出繫結至代理程式主體集的政策，請執行：

```
gcloud iam policy-bindings search-target-policy-bindings \
  --project="PROJECT_ID" \
  --target="PRINCIPAL_SET"
```

請替換下列項目：

- `ORGANIZATION_ID`：您的 Google Cloud 機構 ID。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `PRINCIPAL_SET`：代理程式身分的主體集。

如果繫結存在，請檢查 `details.rules[].resources[]` 欄位，確認目的地在您代理程式的範圍內。

### 測試主體與主體集繫結

如果權限運作不一致或意外失敗，問題可能與您代理程式的群組身分（[主體集](https://docs.cloud.google.com/iam/docs/principals-overview#crm-principal-sets)）設定方式有關。主體集型權限可能因下列原因失敗：

- **同步延遲**：當您將身分加入集合時，IAM 可能需要幾分鐘才能更新並辨識新成員。
- **缺少屬性**：如果主體集的成員資格需要特定屬性，代理程式的身分必須帶有完全相同的屬性（例如部門或團隊標籤）。如果身分缺少這些屬性，代理程式可能會被無聲無息地排除在群組之外。

如需測試群組成員資格是否為問題所在，請直接為特定代理程式授予權限：在受影響的資源上加入直接的 `principal://` 繫結。如果代理程式以直接繫結成功連線，根本原因很可能是主體集的屬性不符或同步延遲。如需解決此問題，請驗證並修正代理程式的身分屬性，或使用直接的 `principal://` 繫結。

## 後續步驟

Codelab

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何透過 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理程式工作負載。

Guide

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。
