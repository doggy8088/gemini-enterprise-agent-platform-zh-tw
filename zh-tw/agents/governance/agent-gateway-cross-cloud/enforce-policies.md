---
title: "強制執行政策"
original_title: "Enforce Policies"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!NOTE]
> **申請存取權：** Agent Gateway for cross-cloud 目前為有限預覽版。如要使用這項功能，請填寫[存取權申請表單](https://docs.google.com/forms/d/e/1FAIpQLSeUpnNRtYQjLRblii-KoUbJJ7DjEV6fvQAfO21IAXgVSqFjpw/viewform)。

本指南說明在[部署並註冊跨雲端代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/deploy-agents.md.txt)之後，如何使用 Gemini Enterprise Agent Platform 為跨雲端代理程式強制執行治理政策。

## 強制執行集中式雲端政策

您可以將雲端代管的 [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) 範本與 Identity-Aware Proxy (IAP) 政策繫結至本機的 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) for cross-cloud Proxy，藉此強制執行集中式的安全與存取政策。您在 Google Cloud 中定義政策，然後在叢集中建立 `GCPExtensionBinding` 自訂資源，告訴 Proxy 應由哪些服務評估其流量。

您可以繫結下列服務：

- **Model Armor**：篩查提示詞與回應中的提示詞注入、越獄嘗試與有害內容。詳情請參閱[設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt#configure-model-armor)。
- **IAP**：透過評估 IAM 允許政策，授權代理程式存取工具（例如 Model Context Protocol (MCP) 伺服器）。詳情請參閱[設定 IAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt#configure-iap)。

### 識別代理程式主體

IAP 政策以代理程式的 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt) 來識別代理程式。Proxy 會為每個請求取得此身分，IAP 再據此評估您的政策。Model Armor 繫結不使用代理程式主體。代理程式工作負載的主體識別碼格式如下：

```
principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/agentplatformhybrid/projects/PROJECT_NUMBER/locations/LOCATION/clusters/CLUSTER_NAME/namespaces/AGENT_NAMESPACE/serviceaccounts/KSA_NAME
```

若您的專案未與機構建立關聯，且您在[安裝控制平面 Helm chart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#install-control-plane) 時省略了 `gcp.orgId` 值，主體識別碼會改用您的專案編號，而非機構 ID：

```
principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/agentplatformhybrid/projects/PROJECT_NUMBER/locations/LOCATION/clusters/CLUSTER_NAME/namespaces/AGENT_NAMESPACE/serviceaccounts/KSA_NAME
```

如要將政策套用至多個代理程式，請使用下列其中一個主體集：

- 您機構中的所有跨雲端代理程式：`principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platform/agentplatformhybrid`
- 專案中的所有跨雲端代理程式：`principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/agentplatformhybrid/projects/PROJECT_NUMBER`

若您因專案未與機構建立關聯而省略 `gcp.orgId`，機構範圍的主體集不適用。請改用下列主體集，將政策套用至專案中的所有跨雲端代理程式：

- 專案中的所有跨雲端代理程式（無機構）：`principalSet://agents.global.proj-PROJECT_NUMBER.system.id.goog/attribute.platformContainer/agentplatformhybrid/projects/PROJECT_NUMBER`

請替換下列值：

- `ORGANIZATION_ID`：您的 Google Cloud 機構 ID。僅在您安裝控制平面 Helm chart 時有設定 `gcp.orgId` 的情況下使用此值。
- `PROJECT_NUMBER`：您的 Google Cloud 專案編號。
- `LOCATION`：您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域。
- `CLUSTER_NAME`：[已註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的名稱。
- `AGENT_NAMESPACE`：您的代理程式工作負載所在的命名空間。
- `KSA_NAME`：您的代理程式工作負載所使用的 Kubernetes 服務帳戶名稱。

### 設定 Model Armor

如要使用 Model Armor 篩查傳送至大型語言模型 (LLM) 的代理程式流量，請執行下列操作：

1. 建立定義篩選設定的 Model Armor 範本。例如，下列指令會建立一個範本，啟用提示詞注入與越獄偵測以及基本內容篩選：

   ```
   gcloud model-armor templates create TEMPLATE_ID \
       --project=PROJECT_ID \
       --location=LOCATION \
       --pi-and-jailbreak-filter-settings-enforcement=enabled \
       --pi-and-jailbreak-filter-settings-confidence-level=HIGH \
       --basic-config-filter-enforcement=enabled
   ```

   請替換下列值：
   - `TEMPLATE_ID`：範本的名稱。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `LOCATION`：範本所在的區域，例如 `us-central1`。範本必須與您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域相同。不支援其他區域的 Model Armor 範本。

   如需所有可用的篩選設定，請參閱[建立及管理範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt)。
2. 將下列資訊清單儲存為 `model-armor-binding.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPExtensionBinding
   metadata:
     name: BINDING_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     targetRefs:
     - group: networkservices.googleapis.com
       kind: GCPAgentGateway
       name: GATEWAY_NAME
     producerExtension: "modelarmor.LOCATION.rep.googleapis.com"
     producerMetadata:
       model_armor_settings: '[{"request_template_id":"projects/PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID","response_template_id":"projects/PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"}]'
     failOpen: false
   ```

   請替換下列值：
   - `BINDING_NAME`：繫結的名稱。
   - `GATEWAY_NAMESPACE`：您的 `GCPAgentGateway` 資源所在的命名空間。
   - `GATEWAY_NAME`：您在[設定期間建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#create-gateway)的 `GCPAgentGateway` 資源名稱。
   - `LOCATION`：您的 Model Armor 範本所在的區域，與您[註冊叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/setup.md.txt#register-cluster)的區域相同。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `TEMPLATE_ID`：您的 Model Armor 範本 ID。

   繫結包含下列欄位：
   - `targetRefs`：執行政策的 `GCPAgentGateway` 資源。
   - `producerExtension`：由 Google 代管的 Model Armor 服務擴充功能。
   - `producerMetadata.model_armor_settings`：以字串傳遞的 JSON 陣列，內含指定 Proxy 用來篩查請求 (`request_template_id`) 與回應 (`response_template_id`) 的 Model Armor 範本的物件。
   - `failOpen`：Model Armor 無法篩查請求時的行為。若為 `false`，請求會遭到封鎖。若為 `true`，請求會在未經篩查的情況下轉送。建議使用 `false`。

     > [!CAUTION]
     > **注意：** 在有限預覽期間，若 Proxy 無法連線至 Google Cloud（例如發生網路分割或區域性服務中斷時），`failOpen: true` 不會生效。在這種情況下，Proxy 一律封鎖請求並傳回錯誤，例如 HTTP `403` 或 `500`。同樣地，若繫結參照了不存在的 Model Armor 範本，即使 `failOpen` 為 `true`，Proxy 也會傳回 HTTP `404` 錯誤。

   由於提供的繫結範例未指定 `matchConditions`，Model Armor 會篩查所有通過閘道的向外流量。如要將 Model Armor 的範圍限定於特定端點（例如同一個閘道也路由 MCP 或 Agent2Agent (A2A) 流量時），請將 `matchConditions` 加入繫結的 `spec` 欄位：

   ```
   spec:
     matchConditions:
     - to:
         destination:
           hosts:
           - exact: "DESTINATION_HOST"
           paths:
           - prefix: "PATH_PREFIX"
   ```

   請替換下列值：
   - `DESTINATION_HOST`：要篩查的 LLM 端點主機名稱。
   - `PATH_PREFIX`：要篩查的請求路徑前置字串。

   只要請求符合至少一個條件，Model Armor 就會篩查該請求。在 `destination` 內，請求必須符合您所設定的每個欄位中的其中一個項目。每個主機或路徑項目只能取 `exact`、`prefix`、`suffix` 或 `contains` 其中之一。您最多可以指定五個條件。
3. 套用資訊清單：

   ```
   kubectl apply -f model-armor-binding.yaml
   ```
4. 等待繫結完成調和：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpextensionbinding/BINDING_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

### 設定 IAP

IAP 作為集中式政策決策點，根據 IAM 存取政策授權代理程式對工具的請求。開始之前，請先確認目的地 MCP 伺服器已在 [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) 中註冊。

如要使用 IAP 授權代理程式存取 MCP 伺服器，請執行下列操作：

1. 將下列存取政策規則儲存為 `iap-rules.json`。此規則允許您的代理程式呼叫 MCP 伺服器上的特定工具。它使用 Common Expression Language (CEL) 條件來限制代理程式可呼叫的工具：

   ```json
   [
     {
       "description": "Allow agent to call specific MCP tools",
       "effect": "ALLOW",
       "principals": [
         "AGENT_PRINCIPAL"
       ],
       "operation": {
         "permissions": [
           "iap.googleapis.com/resources.egressViaIAP"
         ]
       },
       "conditions": {
         "iap.googleapis.com": {
           "title": "Allow only specific MCP tools",
           "expression": "destination.agent_registry.mcp_server.name == 'MCP_SERVER_ID' && destination.agent_registry.mcp_server.tool.name in ['TOOL_NAME_1', 'TOOL_NAME_2']"
         }
       }
     }
   ]
   ```

   請替換下列值：
   - `AGENT_PRINCIPAL`：您的代理程式工作負載的[主體識別碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/enforce-policies.md.txt#identify-agent-principal)。
   - `MCP_SERVER_ID`：Agent Registry 中 MCP 伺服器的 ID。
   - `TOOL_NAME_1`、`TOOL_NAME_2`：代理程式可呼叫的 MCP 工具名稱。

   此條件使用下列屬性：
   - `destination.agent_registry.mcp_server.name`：Agent Registry 中目標 MCP 伺服器的 ID。
   - `destination.agent_registry.mcp_server.tool.name`：目標工具的名稱。

   如需存取政策規則與條件的詳細資訊，請參閱[建立 IAM 存取政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。
2. 建立存取政策並將其繫結至您的專案：

   ```
   gcloud beta iam access-policies create POLICY_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="POLICY_DISPLAY_NAME" \
       --details-rules=iap-rules.json

   gcloud beta iam policy-bindings create POLICY_BINDING_ID \
       --project=PROJECT_ID \
       --location=global \
       --policy-kind=access \
       --policy=projects/PROJECT_ID/locations/global/accessPolicies/POLICY_ID \
       --target-resource=//cloudresourcemanager.googleapis.com/projects/PROJECT_ID
   ```

   請替換下列值：
   - `POLICY_ID`：存取政策的名稱。
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `POLICY_DISPLAY_NAME`：存取政策的顯示名稱。
   - `POLICY_BINDING_ID`：政策繫結的名稱。
3. 將下列資訊清單儲存為 `iap-binding.yaml`：

   ```
   apiVersion: networkservices.googleapis.com/v1alpha1
   kind: GCPExtensionBinding
   metadata:
     name: BINDING_NAME
     namespace: GATEWAY_NAMESPACE
   spec:
     targetRefs:
     - group: networkservices.googleapis.com
       kind: GCPAgentGateway
       name: GATEWAY_NAME
     producerExtension: "iap.googleapis.com"
     failOpen: false
   ```

   請替換下列值：
   - `BINDING_NAME`：繫結的名稱。
   - `GATEWAY_NAMESPACE`：您的 `GCPAgentGateway` 資源所在的命名空間。
   - `GATEWAY_NAME`：您的 `GCPAgentGateway` 資源名稱。

   `failOpen: false` 設定會在 IAP 無法評估請求時封鎖請求。無論 `failOpen` 設定為何，只要 Proxy 無法連線至 Google Cloud，就一律封鎖請求。由於繫結未指定 `matchConditions`，IAP 會評估所有通過閘道的向外流量。如要將 IAP 的範圍限定於特定端點（例如同一個閘道也路由 LLM 或 A2A 流量時），請將 `matchConditions` 加入繫結的 `spec` 欄位：

   ```
   spec:
     matchConditions:
     - to:
         destination:
           hosts:
           - exact: "DESTINATION_HOST"
           paths:
           - prefix: "/mcp"
   ```

   將 `DESTINATION_HOST` 替換為 MCP 伺服器的主機名稱。

   如要在強制執行存取政策之前先行測試，請在繫結的 `producerMetadata` 欄位中將 `iamEnforcementMode` 設為 `DRY_RUN`。在 `DRY_RUN` 模式下，IAP 會記錄其授權決策，但不會封鎖請求。若您省略 `iamEnforcementMode`，模式預設為 `ENFORCE`，會封鎖存取政策不允許的請求：

   ```
   spec:
     producerMetadata:
       iamEnforcementMode: "DRY_RUN"
   ```

   確認記錄的決策無誤後，請移除 `iamEnforcementMode` 或將其設為 `ENFORCE`，然後重新套用資訊清單以強制執行您的政策。
4. 套用資訊清單：

   ```
   kubectl apply -f iap-binding.yaml
   ```
5. 等待繫結完成調和：

   ```
   kubectl wait --for=condition=Reconciled=True \
       gcpextensionbinding/BINDING_NAME \
       -n GATEWAY_NAMESPACE \
       --timeout=300s
   ```

## 後續步驟

- [設定跨雲端代理程式可觀測性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/governance/agent-gateway-cross-cloud/observability.md.txt)
- [瞭解政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview-uap)
- [在閘道上設定 Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor)
