---
title: "為 Gemini Enterprise 部署 Agent Gateway"
original_title: "Deploy Agent Gateway for Gemini Enterprise"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy"
lastmod: "2026-12-04T00:47:26+00:00"
---

本頁說明如何將 Gemini Enterprise 流量透過 Agent Gateway 路由。Agent Gateway 是 Gemini Enterprise Agent Platform 生態系統的核心網路與安全元件。它為所有代理式互動提供安全且受治理的連線，無論互動發生在代理程式與工具之間，或是代理程式彼此之間。

## 事前準備

- 確認您已熟悉 [Gemini Enterprise 概念](https://docs.cloud.google.com/gemini/enterprise/docs/concepts.md.txt)。
- 瞭解 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)。請注意，Agent Gateway 僅支援 Agent-to-Anywhere（輸出）模式的 Gemini Enterprise。不支援輸入流量。
- 部署 Gemini Enterprise 應用程式（也稱為引擎，engine）。本頁的程序假設您已部署應用程式。詳情請參閱[建立應用程式](https://docs.cloud.google.com/gemini/enterprise/docs/create-app.md.txt)。

## 規劃位置與 Agent Registry 對應

部署 Agent Gateway 之前，請先選定部署閘道的區域，以及註冊資源的 Agent Registry。請注意下列要求：

- **位置對應：** 將 Agent Gateway 部署在與您的 Gemini Enterprise 應用程式位置相對應的特定區域，以確保正確路由。

- **登錄服務對應：** 將 Agent Gateway 與同一個專案、相同區域中的區域 Agent Registry 執行個體建立關聯。部署模式的進一步指引，請參閱[規劃 Agent Gateway 部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#plan-agw)。

| Gemini Enterprise 應用程式位置 | 必要的 Agent Gateway 區域 | Agent Gateway 必要的 Agent Registry 執行個體 |
|---|---|---|
| `global` | `us-central1` | `us-central1`（`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/us-central1`） |
| `us` | `us-central1` | `us-central1`（`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/us-central1`） |
| `eu` | `europe-west1` | `europe-west1`（`//agentregistry.googleapis.com/projects/PROJECT_ID/locations/europe-west1`） |
[**表格：** Gemini Enterprise 應用程式位置與 Agent Registry 對應]

若您的 Gemini Enterprise 應用程式與 Agent Gateway 位於不同的專案，請參閱[將 Gemini Enterprise 連線至跨專案 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#cross-project-integration)。

## 將 Gemini Enterprise 流量透過 Agent Gateway 路由

> [!IMPORTANT]
> **重要：** 在應用程式上設定預設輸出 Agent Gateway，並不會將所有 Gemini Enterprise 流量都透過閘道路由。

閘道會將您應用程式的查詢階段流量路由至下列資源：

- 從 Agent Registry 匯入的 MCP 伺服器與 A2A 代理程式，如本程序稍後所述。
- 您設定為使用 Agent Gateway VPC 輸出的自訂 MCP 伺服器。如需更多資訊，請參閱[設定具備 VPC 連線能力的自訂 MCP 伺服器資料存放區的先決條件](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/set-up-vpc-custom-mcp-server.md.txt)。
- 由 Agent Registry 支援的動作連接器。

閘道不會路由下列流量：

- 未使用 Agent Gateway VPC 輸出、而以網址連線的自訂 MCP 伺服器流量。
- 未從 Agent Registry 匯入的 A2A 代理程式流量。
- 生成式模型推論呼叫、資料存放區擷取、內建助理工具與連接器擷取流量。

您可以使用授權政策來保護閘道所路由的流量。

若要將 Gemini Enterprise 流量透過 Agent Gateway 路由，請執行下列步驟：

1. 建立 Agent Gateway 資源，並確保遵守上一節選定的區域與登錄服務。操作說明請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。

   驗證您的閘道設定。使用 Network Services API 擷取您的 Agent Gateway 設定並檢查各項設定。

   ```
   curl -X GET \
   -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
   "https://networkservices.googleapis.com/v1/projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
   ```

   以下為設定正確之閘道的輸出範例：

   ```json
   {
     "name": "projects/my-ge-project/locations/us-central1/agentGateways/my-egress-gateway",
     "description": "A full configuration for Agent Gateway for Gemini Enterprise egress",
     "googleManaged": {
       "governedAccessPath": "AGENT_TO_ANYWHERE"
     },
     "protocols": [
       "MCP"
     ],
     "registries": [
       "//agentregistry.googleapis.com/projects/my-ge-project/locations/us-central1"
     ]
   }
   ```
2. 使用 `UpdateEngine` API 將閘道繫結至您的 Gemini Enterprise 應用程式。請注意，完成此步驟後，所有既有代理程式流量會立即透過指定的 Agent Gateway 路由。

   ### 控制台

   1. 在 Google Cloud 控制台中，前往 **Gemini Enterprise** 頁面。

      [Gemini Enterprise](https://console.cloud.google.com/gemini-enterprise/)
   2. 按一下您要與 Agent Gateway 建立關聯的應用程式名稱。

   3. 按一下「**Security**」。

   4. 在「**Configuration**」分頁的「**Agent Gateway configuration**」下方，輸入閘道的完整資源名稱。格式為：
      `projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME`。

   5. 按一下「**Save**」。

   ### REST

   1. 使用下列請求更新您的應用程式。

      ```bash
      curl -X PATCH \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      -H "Content-Type: application/json" \
      -H "X-Goog-User-Project: PROJECT_ID" \
      -d '{
        "agentGatewaySetting": {
          "defaultEgressAgentGateway": {
            "name": "projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
          }
        }
      }' \
      "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID?updateMask=agentGatewaySetting.defaultEgressAgentGateway.name"
      ```

      請替換下列項目：
      - `PROJECT_ID`：專案 ID。
      - `AGENT_GATEWAY_REGION`：Agent Gateway 的區域。
      - `AGENT_GATEWAY_NAME`：Agent Gateway 的名稱。
      - `ENDPOINT_LOCATION`：與 `GE_APP_LOCATION` 相符的 API 端點多區域前綴。請指定 `global`、`us` 或 `eu`。例如，`eu` 應用程式使用 `eu-discoveryengine.googleapis.com`。對於 `global` 應用程式，也支援不加前綴的 `discoveryengine.googleapis.com`。
      - `PROJECT_NUMBER`：專案編號。
      - `GE_APP_LOCATION`：Gemini Enterprise 應用程式的位置。請指定 `global`、`us` 或 `eu`。
      - `GE_APP_ID`：Gemini Enterprise 應用程式的 ID。
   2. 若要驗證應用程式設定，請使用下列指令擷取您的設定並檢查各項設定：

      ```
      curl -s -X GET \
      -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
      -H "X-Goog-User-Project: PROJECT_ID" \
      -H "Content-Type: application/json" \
      "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID" \
      | jq '{name: .name, displayName: .displayName, agentGatewaySetting: .agentGatewaySetting}'
      ```

      請替換下列項目：
      - `PROJECT_ID`：專案 ID。
      - `ENDPOINT_LOCATION`：與 `GE_APP_LOCATION` 相符的 API 端點多區域前綴。請指定 `global`、`us` 或 `eu`。
      - `PROJECT_NUMBER`：專案編號。
      - `GE_APP_LOCATION`：Gemini Enterprise 應用程式的位置。請指定 `global`、`us` 或 `eu`。
      - `GE_APP_ID`：Gemini Enterprise 應用程式的 ID。

      以下為設定正確之應用程式的輸出範例：

      ```
      {
      "name": "projects/PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID",
      "displayName": "GE_APP_ID",
      "agentGatewaySetting": {
        "defaultEgressAgentGateway": {
          "name": "projects/PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
        }
      }
      }
      ```
3. 雖然您的 Gemini Enterprise 應用程式現已啟用輸出治理，但應用程式並不會自動知道它可以與 Agent Registry 上的哪些外部資源互動。

   您必須將選定的代理程式、端點與 MCP 伺服器明確匯入您的 Gemini Enterprise 應用程式。匯入的資源必須使用其以登錄服務為基礎的確切資源名稱來參照。操作說明請參閱下列指南：
   - [從 Agent Registry 匯入 MCP 伺服器](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/import-govern-mcp-server-agent-registry)
   - [從 Agent Registry 匯入 A2A 代理程式](https://docs.cloud.google.com/gemini/enterprise/docs/import-govern-agent-registry)。
4. 若要驗證輸出功能運作正常，請執行下列步驟：

   1. 開啟 Gemini Enterprise 網頁應用程式。
   2. 提交一個旨在觸發外部工具的查詢（例如「Give me a list of recent issues from GitHub」）。
   3. 監控執行過程，確保成功擷取回應。在幕後，Gemini Enterprise 代理程式會封裝請求、透過您的 Agent Gateway 路由（閘道會強制執行任何已設定的授權政策），並從目的地擷取回應。

## 將 Gemini Enterprise 連線至跨專案 Agent Gateway

平台團隊通常會在治理專案中代管中央 Agent Gateway 與 Agent Registry，而應用程式團隊則在各自的消費者專案中執行 Gemini Enterprise 應用程式。

請使用本程序，將一個專案中的 Gemini Enterprise 應用程式 (`GE_PROJECT_ID`) 繫結至另一個專案中的 Agent Gateway (`AGENT_GATEWAY_PROJECT_ID`)。開始之前，請先在與應用程式位置相符的區域部署 Agent Gateway（`global` 或 `us` 應用程式使用 `us-central1`；`eu` 應用程式使用 `europe-west1`），如[規劃位置與 Agent Registry 對應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)與[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)所述。

### 設定跨專案繫結

1. **在閘道專案上授予跨專案身分識別與存取權管理 (IAM) 角色**

   授予 Gemini Enterprise 專案的 Discovery Engine 服務代理程式讀取及繫結閘道與其 Agent Registry 的權限（`roles/networkservices.viewer`、`roles/agentregistry.viewer`，以及 `networkservices.agentGateways.use`，該權限包含於 `roles/compute.networkUser` 或自訂角色中）：

   ```bash
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/networkservices.viewer"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/compute.networkUser"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="serviceAccount:service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com" \
    --role="roles/agentregistry.viewer"
   ```

   授予 Gemini Enterprise 工作負載身分識別主體集存取閘道專案 Agent Registry 的權限（若閘道使用 Model Armor 或 Sensitive Data Protection，也請授予 `roles/modelarmor.user` 與 `roles/dlp.user`）：

   ```bash
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/agentregistry.viewer"

   # Optional: required only if your gateway uses Model Armor or Sensitive Data Protection
   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/modelarmor.user"

   gcloud projects add-iam-policy-binding "AGENT_GATEWAY_PROJECT_ID" \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER" \
    --role="roles/dlp.user"
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_PROJECT_ID`：代管 Agent Gateway 的專案 ID。
   - `GE_PROJECT_NUMBER`：代管 Gemini Enterprise 應用程式的專案編號。
   - `ORGANIZATION_ID`：您的組織 ID。

   若您的閘道將授權委派給 Identity-Aware Proxy (IAP) 授權擴充功能，也請在 IAM 統一存取政策 (UAP) 中以 `iap.googleapis.com/resources.egressViaIAP` 授權此主體集（舊版 V1 政策則授予 `roles/iap.egressor`）。請參閱[建立 IAM 代理程式政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)與[使用 Service Extensions 委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization)。

   請等待約 60 秒，讓 IAM 變更生效後再繼續。
2. **將 Gemini Enterprise 應用程式繫結至跨專案閘道**

   將 Gemini Enterprise 應用程式繫結至另一個專案中的閘道時，`UpdateEngine` 會拒絕已列出其他專案登錄服務的閘道。請暫時清除閘道上的 `registries`、繫結應用程式，然後再還原 `registries`：

   > [!CAUTION]
   > **注意：** 暫時清除 `registries` 會暫停共用此閘道的其他工作負載以登錄服務為基礎的治理，直到您在下方最後一個指令中還原 `registries` 為止。若您使用 Terraform 或其他自動化工具管理此閘道，請在此期間暫停自動協調。

   ```bash
   # 1. Clear registries on the central gateway (skip if the gateway has no registries yet)
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    -d '{"registries": []}' \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME?updateMask=registries"

   # 2. Bind the Gemini Enterprise app cross-project to the gateway
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: GE_PROJECT_ID" \
    -d '{
      "agentGatewaySetting": {
        "defaultEgressAgentGateway": {
          "name": "projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME"
        }
      }
    }' \
    "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/GE_PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID?updateMask=agentGatewaySetting.defaultEgressAgentGateway.name"

   # 3. Restore registries on the central gateway
   curl -sS -X PATCH \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    -d '{
      "registries": [
        "//agentregistry.googleapis.com/projects/AGENT_GATEWAY_PROJECT_NUMBER/locations/AGENT_GATEWAY_REGION"
      ]
    }' \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME?updateMask=registries"
   ```

   請替換下列項目：
   - `AGENT_GATEWAY_PROJECT_NUMBER`：閘道專案編號。
   - `AGENT_GATEWAY_REGION`：閘道及其單一區域 Agent Registry 執行個體所在的區域（`global` 或 `us` 應用程式使用 `us-central1`；`eu` 應用程式使用 `europe-west1`，如[規劃位置與 Agent Registry 對應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy#plan-ge-agw)所列）。閘道上請只設定一個登錄服務。若 `eu` 應用程式匯入 `REGISTRY_MCP` 連接器，請使用 `locations/global` 而非 `locations/europe-west1` 做為該單一登錄服務，因為 Agent Gateway 與 Discovery Engine 連接器驗證都接受 `global`。
   - `AGENT_GATEWAY_NAME`：閘道名稱。
   - `GE_PROJECT_ID`、`ENDPOINT_LOCATION`、`GE_APP_LOCATION` 與 `GE_APP_ID`：您的 Gemini Enterprise 專案 ID、API 端點前綴（`global`、`us` 或 `eu`）、應用程式位置與應用程式 ID。

   > [!WARNING]
   > **警告：** 若您日後在閘道上已填入 `registries` 的情況下解除連結並重新連結閘道，`UpdateEngine` 會失敗並傳回 HTTP `400 FAILED_PRECONDITION`。請先清除閘道上的 `registries`、重新連結應用程式，然後再還原 `registries`。

3. **讓自訂連接器選擇加入跨專案閘道輸出**

   使用 `:setUpDataConnector` 為閘道專案 Agent Registry 中的資源建立自訂 MCP 資料連接器時，請在 `actionConfig.actionParams` 中將 `use_agent_gateway_egress` 設為 `true`：

   ```json
   "actionConfig": {
    "isActionConfigured": true,
    "createBapConnection": true,
    "actionParams": {
      "auth_type": "NO_AUTH",
      "instance_uri": "MCP_SERVER_URL",
      "mcp_server_source": "REGISTRY_MCP",
      "registry_mcp_server_name": "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGISTRY_LOCATION/mcpServers/MCP_SERVER_ID",
      "use_agent_gateway_egress": true,
      "agent_gateway_engine": "projects/GE_PROJECT_ID/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID"
    }
   }
   ```

   請將 `MCP_SERVER_URL`、`REGISTRY_LOCATION`（須與閘道的單一登錄服務相符：`global` 與 `us` 應用程式使用 `us-central1`；`eu` 應用程式使用 `global`，以同時滿足 Agent Gateway 與 Discovery Engine 連接器驗證）與 `MCP_SERVER_ID` 替換為閘道專案 Agent Registry 中目標資源的值。
   在 `:setUpDataConnector` 期間設定 `agent_gateway_engine`，會自動將建立的資料存放區連結至該 Gemini Enterprise 應用程式。
   若要為已連結的連接器啟用閘道輸出，請呼叫 `PATCH .../dataConnector?updateMask=actionConfig.actionParams`，並將 `use_agent_gateway_egress` 設為 `true`；更新會保留現有的 `mcp_server_source` 與 `registry_mcp_server_name`，不會將連接器重新連結至其他應用程式。完整匯入操作說明請參閱[從 Agent Registry 匯入 MCP 伺服器](https://docs.cloud.google.com/gemini/enterprise/docs/connectors/custom-mcp-server/import-govern-mcp-server-agent-registry)與[從 Agent Registry 匯入 A2A 代理程式](https://docs.cloud.google.com/gemini/enterprise/docs/import-govern-agent-registry)。

### 驗證跨專案繫結與流量

1. **驗證跨專案應用程式繫結**

   檢查 Gemini Enterprise 應用程式，並確認 `agentGatewaySetting.defaultEgressAgentGateway.name` 參照的是閘道專案中的閘道：

   ```bash
   curl -sS -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "X-Goog-User-Project: GE_PROJECT_ID" \
    "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/GE_PROJECT_NUMBER/locations/GE_APP_LOCATION/collections/default_collection/engines/GE_APP_ID" \
    | jq '{name: .name, displayName: .displayName, agentGatewaySetting: .agentGatewaySetting}'
   ```
2. **驗證已還原的閘道登錄服務**

   確認中央閘道上已填入 `registries`：

   ```bash
   curl -sS -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "X-Goog-User-Project: AGENT_GATEWAY_PROJECT_ID" \
    "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/AGENT_GATEWAY_REGION/agentGateways/AGENT_GATEWAY_NAME" \
    | jq '{name: .name, registries: .registries}'
   ```
3. **驗證跨專案輸出流量**

   開啟 Gemini Enterprise 網頁應用程式，傳送一個會叫用已匯入工具或代理程式的查詢，然後檢查閘道專案中的 Agent Gateway 請求記錄：

   ```bash
   gcloud logging read \
    'logName:"networkservices.googleapis.com%2Fgateway_requests"' \
    --project="AGENT_GATEWAY_PROJECT_ID" \
    --freshness="30m" \
    --limit=10 \
    --format="table(timestamp,httpRequest.status,jsonPayload.agentGatewayInfo.mcpInfo.method,jsonPayload.authzPolicyInfo.result)"
   ```

   確認請求傳回 HTTP `200`，且 `authzPolicyInfo.result` 為 `ALLOWED`。

### 疑難排解跨專案繫結

| 症狀 | 原因 | 解決方法 |
|---|---|---|
| `UpdateEngine` 失敗並傳回 HTTP `400 FAILED_PRECONDITION`。 | 繫結時，閘道已列出跨專案登錄服務。 | 清除閘道上的 `registries`，呼叫 `UpdateEngine` 繫結應用程式，然後再還原 `registries`。 |
| 閘道繫結或登錄服務探索失敗並傳回 HTTP `403`。 | Discovery Engine 服務代理程式在閘道專案上缺少 `roles/networkservices.viewer`、`roles/agentregistry.viewer` 或 `networkservices.agentGateways.use`。 | 在閘道專案上將這些角色授予 `service-GE_PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`，並等待 60 秒。 |
| 閘道記錄在查詢時顯示 HTTP `403`。 | 閘道的授權政策或 IAP UAP 未授權跨專案 Gemini Enterprise 工作負載身分識別主體集。 | 在閘道政策或 UAP 中授權 `principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/discoveryengine/projects/GE_PROJECT_NUMBER`。 |
[**表格：** 常見的跨專案 Gemini Enterprise 繫結問題]

## 限制 Gemini Enterprise 只能繫結至已核准的 Agent Gateway

您可以建立自訂組織政策限制條件，限制 Gemini Enterprise 應用程式是否能繫結至任何或所有 Agent Gateway。

### 建立自訂組織政策限制條件

此範例建立一個自訂限制條件，封鎖 Gemini Enterprise 應用程式與 Agent Gateway 之間的所有繫結。

### Agent-to-Anywhere

1. 若要為 Agent-to-Anywhere 模式（輸出）定義自訂限制條件，請建立一個名為 `constraint-agent-gateway-egress.yaml` 的檔案。

   下列範例示範如何透過不允許任何繫結，強制執行嚴格的網路隔離。`condition` 欄位指定：若指定了 Agent Gateway 資源（欄位存在且不為空），則拒絕該操作。

   <br />

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.disallowGeminiEnterpriseAgentGatewayBinding
   resource_types:



   - discoveryengine.googleapis.com/Engine
     condition: >-
     has(resource.agentGatewaySetting.defaultEgressAgentGateway.name) &&
     resource.agentGatewaySetting.defaultEgressAgentGateway.name != ''
     actionType: DENY
     displayName: "Disallow all Agent Gateway Bindings for Discovery Engines"
     description: "To enforce strict network isolation, Discovery Engines are not permitted to bind to any Agent Gateway."
   ```
2. 請替換下列項目：
   - <var translate="no">ORGANIZATION_ID</var>：您的組織 ID。
   - <var translate="no">PROJECT_ID</var>：您的專案 ID。
   - <var translate="no">REGION</var>：建立閘道的區域。
   - <var translate="no">AGENT_GATEWAY_NAME</var>：您的閘道名稱。
3. 套用自訂限制條件。

   ```
   gcloud org-policies set-custom-constraint EGRESS_CONSTRAINT_PATH
   ```

   將 <var translate="no">EGRESS_CONSTRAINT_PATH</var> 替換為上一個步驟所建立之自訂限制條件檔案的完整路徑。
4. 建立組織政策以強制執行限制條件。若要定義組織政策，請建立一個名為 `policy-agent-gateway-egress.yaml` 的政策 YAML 檔案。在此範例中，我們在專案層級強制執行此限制條件，但您也可以在組織或資料夾層級設定。

   <br />

   ```yaml
   name: projects/PROJECT_ID/policies/custom.disallowGeminiEnterpriseAgentGatewayBinding
   spec:
   rules:



   - enforce: true
   ```
5. 將 `PROJECT_ID` 替換為您的專案 ID。
6. 強制執行組織政策。

   ```
   gcloud org-policies set-policy EGRESS_POLICY_PATH
   ```

   將 <var translate="no">EGRESS_POLICY_PATH</var> 替換為上一個步驟所建立之組織政策 YAML 檔案的完整路徑。此政策最多需要 15 分鐘才會生效。

如需使用自訂組織政策限制條件的詳細資訊，請參閱[建立自訂限制條件](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt)。

## 後續步驟

程式碼研究室（Codelab）

### [Codelab: Govern agentic workloads with Agent Platform](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

指南

### [Delegate authorization for Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor 或您自己的自訂授權服務。

指南

### [Manage Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯與刪除 Agent Gateway 資源。

指南

### [Monitor Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

疑難排解

### [Troubleshoot Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
