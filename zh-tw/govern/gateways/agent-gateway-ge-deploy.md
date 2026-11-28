---
title: "為 Gemini Enterprise 部署 Agent Gateway"
original_title: "Deploy Agent Gateway for Gemini Enterprise"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-ge-deploy"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何將 Gemini Enterprise 流量透過 Agent Gateway 路由。Agent Gateway 是 Gemini Enterprise Agent Platform 生態系統的核心網路與安全元件。它為所有代理式互動提供安全且受治理的連線，無論互動發生在使用者與代理程式之間、代理程式與工具之間，或是代理程式彼此之間。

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

## 將 Gemini Enterprise 流量透過 Agent Gateway 路由

> [!IMPORTANT]
> **重要：** 啟用 Agent Gateway 會將所有 Gemini Enterprise 流量（包括 LLM 呼叫）透過閘道路由。您接著可以使用授權政策保護此流量。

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
