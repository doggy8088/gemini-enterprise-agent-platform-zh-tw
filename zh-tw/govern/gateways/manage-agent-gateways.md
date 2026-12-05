---
title: "管理 Agent Gateway"
original_title: "Manage Agent Gateways"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways"
lastmod: "2026-12-04T00:47:13+00:00"
---

本文件說明 Agent Gateway 資源在部署後的維護工作。如果您尚未建立 Gateway，請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。

## 事前準備

在管理 Agent Gateway 資源之前，請確認下列必要條件：

- 確認您具備檢視、更新與刪除 Gateway、連線範本、授權政策與授權擴充功能所需的權限。完整權限清單請參閱[必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#required-roles)。
- 在您的專案中啟用必要的服務。詳情請參閱[必要的 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#required-apis)。
- 如果您打算將工作負載與 Gateway 解除關聯，請確認您也具備管理 [Agent Runtime on Gemini Enterprise Agent Platform 部署作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents)或 [Gemini Enterprise 應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#before-you-begin)的權限。

## 檢視與檢查 Gateway

您可以列出 Google Cloud 專案中的 Agent Gateway 資源，並檢查 Gateway 的設定、附加的擴充功能，以及僅供輸出的中繼資料。

### 主控台

1. 在 Google Cloud 主控台中，前往 **Gateways** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 檢視所選專案中的 Gateway 清單。

3. 點按 Gateway 的名稱以開啟其詳細資料頁面：

   - 在 **Details** 分頁中，查看 **Overview**、**Access
     authorization**、**AI Security**、**Service Extensions** 與 **VPC
     configuration** 等區段。
   - 在 **Observability** 分頁中，查看 Gateway 流量與政策指標。如需更多資訊，請參閱[監控 Agent Gateway 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway)。

### gcloud

- 列出特定區域中的所有 Gateway：

  ```
  gcloud network-services agent-gateways list \
    --location=LOCATION \
    --project=PROJECT_ID
  ```

  請替換下列項目：
  - `LOCATION`：您的 Gateway 部署所在的區域，例如 `us-central1`。
  - `PROJECT_ID`：託管 Gateway 的 Google Cloud 專案 ID。
- 檢查特定 Gateway 的設定：

  ```
  gcloud network-services agent-gateways describe AGENT_GATEWAY_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
  ```

  將 `AGENT_GATEWAY_NAME` 替換為 Agent Gateway 資源的名稱。

## 不可變的設定

大多數 Agent Gateway 設定（例如其關聯的 Agent Registry 執行個體，以及安全與治理政策）都可以就地修改，方式如[更新 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways#update-gateway)所述。然而，某些核心設定不可變更，必須部署替代 Gateway 才能修改。修改 Gateway 之前，請先查看下表：

| 設定 | 可變性 | 需求或限制 |
| Gateway 名稱與區域 | 不可變 | 如要變更名稱或區域，請部署[替代 Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt#replace-gateway)。 |
| 受治理的存取路徑（`AGENT_TO_ANYWHERE` 或 `CLIENT_TO_AGENT`） | 不可變 | 於建立時在 `googleManaged.governedAccessPath` 中設定。無法就地修改。 |
| Private Service Connect 網路連結 (`networkAttachment`) | 設定後不可變 | 一旦將網路連結與 Gateway 建立關聯，就無法變更或移除。 |
| Agent 連線範本及關聯的 Cloud DNS 對等互連、TLS 信任設定與 VPC 輸出設定 | 有條件可變 | 您可以更新 Gateway 的設定，改為參照具有新設定的不同連線範本，前提是新範本仍參照**相同**的 `networkAttachment`。 |
|---|---|---|

### 部署替代 Gateway 以變更不可變的設定

如果您需要變更不可變的設定（例如與 Gateway 關聯的 PSC 網路連結），您需要部署替代 Gateway，並將工作負載遷移至新 Gateway：

1. 建立替代 Agent Gateway，並設定其 Identity and Access Management (IAM) 與授權政策。操作說明請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。
2. 更新您的工作負載，改用替代 Gateway：

   - **Gemini Enterprise 應用程式**：在應用程式的 **Security > Configuration** 設定中更新 Gateway 資源名稱。請參閱[透過 Agent Gateway 路由 Gemini Enterprise 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy)。
   - **Agent Runtime 代理程式**：在單一專案與區域內，所有 Agent Runtime 代理程式都必須綁定至同一個 Gateway。不支援從一個 Gateway 直接就地更新至另一個 Gateway。如要遷移您的代理程式：
     1. 確認每個已綁定的代理程式都將 100% 流量路由至其最新修訂版本 (`trafficConfig.trafficSplitAlwaysLatest`)。
     2. 使用 [`reasoningEngines.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/patch.md.txt) 將 `spec.deploymentSpec.agentGatewayConfig` 設為 `{}`，[解除該專案與區域中所有代理程式與先前 Gateway 的關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt#disassociate-agent-runtime)，並等待每個更新作業完成。
     3. 對每個代理程式呼叫 `reasoningEngines.patch`，將 `spec.deploymentSpec.agentGatewayConfig` 設為替代 Gateway 的資源名稱。請求範例請參閱[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#route-traffic)。
3. 所有工作負載不再參照先前的 Gateway 後，請按照[刪除 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt#delete-gateway)中的步驟，拆除先前的 Gateway。

## 更新 Agent Gateway

您可以直接在 Google Cloud 主控台更新某些 Agent Gateway 設定，或使用 gcloud CLI 將 Gateway 設定匯出至 YAML 檔案、進行變更後再重新匯入檔案。

### 更新 Agent Registry

您可以在 Google Cloud 主控台或 gcloud CLI 中更新關聯的 Agent Registry。您的 Gateway 應參照與 Gateway 所在區域相對應的單一區域 Registry。如果 Gateway 連結至 Gemini Enterprise 應用程式，Gateway 必須保留與[該應用程式位置相符](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy.md.txt#plan-ge-agw)的單一 Registry。

### 主控台

1. 在 Google Cloud 主控台中，前往 **Gateways** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 點按您要更新的 Gateway 名稱。

3. 在 **Details** 分頁的 **Overview** 區段中，點按 **Edit
   registries**。

4. 選取與您的 Gateway 部署區域相符的區域 Agent Registry，然後點按 **Save**。

### gcloud

使用 `gcloud network-services agent-gateways export` 將 Gateway 設定匯出至 `agent-gateway.yaml`，編輯 `registries`、`description` 或 `labels`（移除僅供輸出的欄位，例如 `createTime`、`updateTime`、`agentGatewayCard` 與 `selfLink`），再使用 `gcloud network-services agent-gateways import` 重新匯入檔案，方式如[更新 Gateway 的連線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways#update-gateway-config)所示。

### 更新連線範本

您可以使用 gcloud CLI 更新 Agent Gateway 資源的連線範本。

### gcloud

1. 使用您更新後的連線設定建立新的 `AgentConnectivityTemplate`，並確認它使用與現有 Gateway 相同的 `networkAttachment`。範本語法與設定方式的詳細說明請參閱[設定具備 VPC 連線的 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#configure-vpc-connectivity)。

2. 將現有 Gateway 設定匯出至 YAML 檔案：

   ```
   gcloud network-services agent-gateways export AGENT_GATEWAY_NAME \
    --destination="agent-gateway.yaml" \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_NAME`：要更新的 Gateway 名稱。
   - `LOCATION`：Gateway 部署所在的區域。
   - `PROJECT_ID`：Gateway 部署所在的專案 ID。
3. 在匯出的 `agent-gateway.yaml` 檔案中，保留現有的 `protocols`、`registries`、`description` 與 `labels` 欄位不動，移除僅供輸出的欄位（`createTime`、`updateTime`、`agentGatewayCard`、`selfLink`），並更新 `agentConnectivityTemplate` 以參照新範本：

   ```yaml
   name: projects/PROJECT_NUMBER/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME
   protocols:
     - MCP
   googleManaged:
     governedAccessPath: AGENT_TO_ANYWHERE
   registries:
     - //agentregistry.googleapis.com/projects/PROJECT_NUMBER/locations/LOCATION
   agentConnectivityTemplate: projects/PROJECT_NUMBER/locations/LOCATION/agentConnectivityTemplates/NEW_TEMPLATE_NAME
   ```

   請替換下列項目：
   - `PROJECT_NUMBER`：Gateway 部署所在的數字專案編號（`agentConnectivityTemplate` 需要的是專案編號而非專案 ID）。
   - `LOCATION`：Gateway 的區域。
   - `AGENT_GATEWAY_NAME`：Gateway 的名稱。
   - `NEW_TEMPLATE_NAME`：替代連線範本的名稱。
4. 重新匯入更新後的 YAML 檔案以套用變更：

   ```
   gcloud network-services agent-gateways import AGENT_GATEWAY_NAME \
    --source="agent-gateway.yaml" \
    --location=LOCATION \
    --project=PROJECT_ID
   ```
5. 選用：Gateway 更新完成後，刪除先前的連線範本：

   ```
   gcloud network-services agent-connectivity-templates delete OLD_TEMPLATE_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

### 修改 IAP 設定或 Model Armor 範本

您可以透過更新附加至 Gateway 的授權擴充功能，修改 IAP 強制執行設定與 Model Armor 範本。

### 主控台

1. 在 Google Cloud 主控台中，前往 **Gateways** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
2. 點按您要更新的 Gateway 名稱。

3. 在 **Details** 分頁中，更新您附加的安全擴充功能：

   - **變更 IAP 強制執行模式**：在 **Access authorization** 區段中，點按 **Access authorization** 旁的 **Edit
     access authorization**。選取 **Audit-only**（試行模式）或 **Enforce
     policies**，然後點按 **Save**。

   - **變更 Model Armor 範本**：在 **AI Security** 區段中，點按 **Template for
     requests** 旁的 **Edit request template**，或 **Template for
     responses** 旁的 **Edit response template**。選取替代範本，然後點按 **Save**。

   > [!NOTE]
   > **注意：** **Access authorization** 與 **AI Security** 區段僅在您建立 Gateway 時啟用了這些功能，才會出現在 Google Cloud 主控台中。如要將新的 IAP、Model Armor 或自訂授權政策附加至現有 Gateway，請使用 gcloud CLI，方式如[委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)所述。

### gcloud

1. 列出 Gateway 所在區域的授權擴充功能，以識別擴充功能名稱：

   ```
   gcloud service-extensions authz-extensions list \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

   將 `LOCATION` 替換為 Gateway 的區域，並將 `PROJECT_ID` 替換為您的專案 ID。
2. 檢查擴充功能目前的設定：

   ```
   gcloud service-extensions authz-extensions describe AUTHZ_EXTENSION_NAME \
    --location=LOCATION \
    --project=PROJECT_ID \
    --format=yaml
   ```

   將 `AUTHZ_EXTENSION_NAME` 替換為您的 IAP 或 Model Armor `AuthzExtension` 資源名稱。
3. 將更新後的擴充功能規格儲存至 `authz-extension.yaml`，並省略僅供輸出的欄位，例如 `createTime` 與 `updateTime`：

   - **IAP 擴充功能**：加入 `iamEnforcementMode: "DRY_RUN"` 表示僅稽核模式，或移除 `iamEnforcementMode` 以強制執行政策：

     ```yaml
     name: AUTHZ_EXTENSION_NAME
     service: iap.googleapis.com
     failOpen: false
     timeout: 1s
     metadata:
       iapPolicyVersion: "V2"
       iamEnforcementMode: "DRY_RUN" # Omit this line to enforce policies
     ```
   - **Model Armor 擴充功能**：更新 `metadata.model_armor_settings` 中的 `request_template_id` 與 `response_template_id`：

     ```yaml
     name: AUTHZ_EXTENSION_NAME
     service: modelarmor.LOCATION.rep.googleapis.com
     failOpen: false
     timeout: 1s
     metadata:
       model_armor_settings: '[
         {
           "request_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/REQUEST_TEMPLATE_ID",
           "response_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/RESPONSE_TEMPLATE_ID"
         }
       ]'
     ```

     請替換下列項目：
     - `AUTHZ_EXTENSION_NAME`：您的 Model Armor `AuthzExtension` 資源名稱。
     - `LOCATION`：Gateway 的區域。
     - `MODEL_ARMOR_PROJECT_ID`：託管您的 Model Armor 範本的專案 ID。
     - `REQUEST_TEMPLATE_ID` 與 `RESPONSE_TEMPLATE_ID`：您的請求與回應範本 ID。

     請確認 Gateway 服務帳戶（`agentGatewayCard.serviceExtensionsServiceAccount`）在任何新參照的範本專案上具有 `roles/modelarmor.user`，並在 Gateway 專案上具有 `roles/modelarmor.calloutUser` 與 `roles/serviceusage.serviceUsageConsumer`（請參閱[委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)）。
4. 匯入更新後的擴充功能 YAML 檔案：

   ```
   gcloud service-extensions authz-extensions import AUTHZ_EXTENSION_NAME \
    --source="authz-extension.yaml" \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

如要在現有 `AuthzPolicy` 上附加新的授權政策或修改流量比對規則，請參閱[委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)。

## 將工作負載與 Agent Gateway 解除關聯

在刪除 Agent Gateway 之前，您必須先解除每個參照該 Gateway 的 Gemini Enterprise 應用程式與 Agent Runtime 代理程式的關聯。

### 解除 Gemini Enterprise 應用程式的關聯

您可以在 Google Cloud 主控台中解除 Agent Gateway 與 Gemini Enterprise 應用程式的連結：

1. 在 Google Cloud 主控台中，前往 **Gemini Enterprise** 頁面。

   [前往 Gemini Enterprise](https://console.cloud.google.com/gemini-enterprise/)
2. 點按與 Gateway 關聯的應用程式名稱。

3. 點按 **Security**。

4. 在 **Configuration** 分頁的 **Agent Gateway configuration** 下，清除 **Agent Gateway resource name** 欄位。

5. 點按 **Save**。

解除 Agent Gateway 的關聯後，應用程式的輸出流量將不再透過 Gateway 路由。已匯入的代理程式與 Model Context Protocol (MCP) 伺服器仍會保留在 Agent Registry 中註冊，但應用程式在您重新連結 Gateway 之前將無法存取它們。請注意，新 Gateway 必須參照相同的 Agent Registry。

### 解除 Agent Runtime 代理程式的關聯

Google Cloud 主控台與 gcloud CLI 不支援修改 Agent Runtime 的 Gateway 綁定。如要在讓代理程式持續運行的同時，解除 Agent Gateway 與已部署 Agent Runtime 代理程式的關聯，您可以呼叫 [`reasoningEngines.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/patch.md.txt) REST API 方法，清除 `spec.deploymentSpec.agentGatewayConfig`：

1. 確認代理程式將所有流量路由至最新修訂版本（`trafficConfig.trafficSplitAlwaysLatest` 設為 `true`，或未設定手動 `trafficConfig` 分流）。如果手動修訂版本流量分流正在作用中，清除或變更 Gateway 綁定將失敗，並會不可逆地封存所有先前的修訂版本。詳情請參閱 [Agent Gateway 與修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic#agent-gateway)。

2. 向推理引擎傳送 `PATCH` 請求，帶入 `updateMask=spec.deploymentSpec.agentGatewayConfig` 與空的 `agentGatewayConfig` 物件 (`{}`)：

   ```
   curl -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{
      "spec": {
        "deploymentSpec": {
          "agentGatewayConfig": {}
        }
      }
    }' \
    "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig"
   ```

   請替換下列項目：
   - `REGION`：代理程式部署所在的區域。
   - `PROJECT_ID`：代理程式部署所在的專案 ID。
   - `RESOURCE_ID`：代理程式的[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#resource-identifier)。

> [!NOTE]
> **注意：** 如果您不再需要已部署的代理程式，也可以改為在 Google Cloud 主控台中刪除該代理程式，以釋放它對 Gateway 的參照。詳情請參閱[刪除已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#delete)。

## 刪除 Agent Gateway

Agent Gateway 強制執行嚴格的參照追蹤，以防止孤立的安全政策與中斷的代理程式流量路徑。如果符合下列任一條件，刪除 Gateway 將失敗，且 Google Cloud 主控台中的 **Delete** 按鈕將保持無法使用：

- 一個以上的 Agent Runtime 代理程式或 Gemini Enterprise 應用程式仍參照該 Gateway。
- 任何 `AuthzPolicy`（適用於 IAP、Model Armor 或自訂提供者）或 `TelemetryPolicy` 仍以該 Gateway 為目標。
- 任何 [IAM 統一存取政策 (UAP)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap#delete-policy-binding) 仍直接綁定至該 Gateway 執行個體。
- Gateway 上仍有 VPC 設定更新作業正在執行。

請依序完成下列步驟，刪除 Agent Gateway 並清除其關聯資源：

### 主控台

1. 確認沒有 Gemini Enterprise 應用程式或 Agent Runtime 代理程式參照該 Gateway。請按照[將工作負載與 Agent Gateway 解除關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways#disassociate-workloads)中的操作說明進行。
2. 在 Google Cloud 主控台中，前往 **Gateways** 頁面。

   [前往 Gateways](https://console.cloud.google.com/agent-platform/gateways)
3. 點按您要刪除的 Gateway 名稱。

4. 在 **Details** 分頁中，移除所有以該 Gateway 為目標的政策關聯：

   - 如果出現 **Access authorization** 區段，點按 **Remove**，然後確認刪除。此操作會同時刪除 IAP `AuthzPolicy` 與其 `AuthzExtension`。
   - 如果出現 **AI Security** 區段，點按 **Remove**，然後確認刪除。此操作會同時刪除 Model Armor `AuthzPolicy` 與其 `AuthzExtension`。
   - 檢查 **Service Extensions** 表格。如果仍有任何自訂 `AuthzPolicy` 資源附加，請先使用本程序的 **gcloud** 分頁將其刪除，再繼續進行。
5. 所有政策關聯都移除且沒有 VPC 更新進行中之後，點按 **Delete**，然後確認刪除。

6. 確認該 Gateway 不再出現在您專案的 **Gateways** 清單中。

7. 選用：如果沒有其他 Gateway 使用這些連線資源，請清除未使用的連線資源。使用 **gcloud** 分頁刪除 `AgentConnectivityTemplate`，並[刪除網路連結](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments#delete)。

### gcloud

1. 確認沒有 Gemini Enterprise 應用程式或 Agent Runtime 代理程式參照該 Gateway。請按照[將工作負載與 Agent Gateway 解除關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways#disassociate-workloads)中的操作說明進行。
2. 如果您已將任何 IAM UAP 直接綁定至 Agent Gateway 執行個體，請[刪除這些政策綁定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap#delete-policy-binding)。
3. 移除授權政策與授權擴充功能：

   > [!IMPORTANT]
   > **重要：** 務必先刪除每個 `AuthzPolicy`，**再**刪除它所參照的 `AuthzExtension`。如果先刪除 `AuthzExtension` 將會失敗，因為 `AuthzPolicy` 對該擴充功能持有作用中的參照。

   1. 列出 Gateway 所在區域的授權政策，找出 `target.resources` 欄位參照您的 Gateway 的政策，並記下任何被參照的 `authzExtensions`：

      ```
      gcloud network-security authz-policies list \
        --location=LOCATION \
        --project=PROJECT_ID \
        --format="yaml(name,target.resources,customProvider.authzExtension.resources)"
      ```

      將 `LOCATION` 替換為 Gateway 的區域，並將 `PROJECT_ID` 替換為您的專案 ID。
   2. 刪除每個以該 Gateway 為目標的 `AuthzPolicy`：

      ```
      gcloud network-security authz-policies delete AUTHZ_POLICY_NAME \
        --location=LOCATION \
        --project=PROJECT_ID
      ```

      將 `AUTHZ_POLICY_NAME` 替換為每個以該 Gateway 為目標的授權政策 ID（例如主控台建立的政策為 `AGENT_GATEWAY_NAME-iap-authzpolicy` 或 `AGENT_GATEWAY_NAME-aisecurity-authzpolicy`）。
   3. 選用：刪除參照的 `AuthzPolicy` 資源後，刪除任何沒有其他政策使用的 `AuthzExtension` 資源：

      ```
      gcloud service-extensions authz-extensions delete AUTHZ_EXTENSION_NAME \
        --location=LOCATION \
        --project=PROJECT_ID
      ```

      將 `AUTHZ_EXTENSION_NAME` 替換為未使用的授權擴充功能的 ID。
4. 刪除 Agent Gateway：

   ```
   gcloud network-services agent-gateways delete AGENT_GATEWAY_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

   將 `AGENT_GATEWAY_NAME` 替換為要刪除的 Gateway 名稱。
5. 確認該 Gateway 不再出現在區域 Gateway 清單中：

   ```
   gcloud network-services agent-gateways list \
    --location=LOCATION \
    --project=PROJECT_ID
   ```
6. 選用：只要 Agent Gateway 仍參照 `AgentConnectivityTemplate`，您就無法刪除它。刪除 Gateway 後，請刪除任何未使用的連線範本：

   ```
   gcloud network-services agent-connectivity-templates delete CONNECTIVITY_TEMPLATE_NAME \
    --location=LOCATION \
    --project=PROJECT_ID
   ```

   將 `CONNECTIVITY_TEMPLATE_NAME` 替換為未使用的連線範本名稱。如果您不再需要底層的 Private Service Connect 網路連結、私有 Cloud DNS 區域，或 Certificate Manager `TrustConfig` 資源，請參閱[刪除網路連結](https://docs.cloud.google.com/vpc/docs/create-manage-network-attachments#delete)。

## 後續步驟

指南

### [為 Agent Gateway 委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor，或您自己的自訂授權服務。

指南

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

指南

### [設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)


瞭解如何設定 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
