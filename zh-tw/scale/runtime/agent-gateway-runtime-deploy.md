---
title: "將 Agent Runtime 流量透過 Agent Gateway 路由"
original_title: "Agent Gateway Runtime Deploy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何將 Agent Runtime 流量透過 Agent Gateway 路由。Agent Gateway 是 Gemini Enterprise Agent Platform 生態系的核心網路與安全元件。它為所有代理式互動提供安全且受治理的連線，無論互動發生在使用者與代理程式之間、代理程式與工具之間，或代理程式彼此之間。

## 事前準備

- 請確保您已熟悉[在 Agent Runtime 上部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent)。

- 瞭解 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)。您可以將 Agent Gateway 用於 Agent-to-Anywhere（輸出）模式，保護並治理所有對工具、模型、API 與其他代理程式的對外通訊。您也可以將閘道用於 Client-to-Agent（輸入）模式，控制哪些用戶端可以存取您的代理程式。閘道可讓您選擇必須套用至這些互動的 IAP 政策與 Model Armor 範本。

  單一 Runtime 執行個體可以同時綁定 Agent-to-Anywhere（輸出）閘道與 Client-to-Agent（輸入）閘道。
- 請檢閱與 Agent Gateway 相關聯的 Runtime 部署的[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#limitations)。

## 將 Agent Runtime 流量透過 Agent Gateway 路由

若要將 Agent Runtime 流量透過 Agent Gateway 路由，請執行下列步驟：

1. **建立 Agent Gateway**

   建立 Agent Gateway 資源，並依需要附加任何授權政策。您可以以 Agent-to-Anywhere（輸出）模式或 Client-to-Agent（輸入）模式建立閘道。
   - 對於 Client-to-Agent（輸入）模式，代理程式與閘道必須在同一個專案與區域中建立。
   - 對於 Agent-to-Anywhere（輸出）模式，閘道可以在與代理程式不同的專案中建立，但必須在同一個區域中建立。請注意，任何相關聯的 Agent Registry 註冊與 IAM 政策綁定，都必須在與 Agent Gateway 相同的專案中建立。

   如需操作說明，請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。

   請確保閘道的設定符合您的部署需求。例如，若您的代理程式需要存取 LLM，請設定閘道允許此存取，以避免潛在的 Agent Runtime 部署失敗。
2. **選用：設定跨專案輸出閘道存取**

   若您的 Agent-to-Anywhere（輸出）閘道位於與 Runtime 代理程式不同的專案，請執行下列步驟，授予 Runtime 服務代理程式存取輸出閘道專案的權限：

   ### gcloud

   1. 在 Agent Gateway 專案中建立自訂 IAM 角色：

   ```bash
   gcloud iam roles create ar_agw_cross_project_sa \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --title="Runtime Agent Gateway Cross-Project SA" \
       --description="Custom role for the cross-project service agent to access Agent Gateway" \
       --permissions="networkservices.agentGateways.get,networkservices.operations.get"
   ```

   將 `AGENT_GATEWAY_PROJECT_ID` 取代為部署 Agent Gateway 的專案 ID。
   1. 在閘道專案中，將自訂角色指派給代理程式專案的 Agent Runtime 服務代理程式：

   ```bash
   gcloud projects add-iam-policy-binding AGENT_GATEWAY_PROJECT_ID \
       --member="serviceAccount:service-AGENT_RUNTIME_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
       --role="projects/AGENT_GATEWAY_PROJECT_ID/roles/ar_agw_cross_project_sa"
   ```

   將 `AGENT_RUNTIME_PROJECT_NUMBER` 取代為部署 Runtime 代理程式之專案的專案編號。

   ### Terraform

   若要以宣告方式授予多個 Runtime 工作負載專案對中央 Agent Gateway 專案的跨專案存取權，請在中央閘道專案中建立自訂 IAM 角色，並將其授予每個工作負載專案的 Runtime 服務代理程式：

   ```terraform
   variable "runtime_project_numbers" {
     type        = set(string)
     description = "Project numbers hosting cross-project Agent Runtime workloads"
     default     = ["AGENT_RUNTIME_PROJECT_NUMBER"]
   }

   resource "google_project_iam_custom_role" "ar_agw_cross_project_sa" {
     project     = "AGENT_GATEWAY_PROJECT_ID"
     role_id     = "ar_agw_cross_project_sa"
     title       = "Runtime Agent Gateway Cross-Project SA"
     description = "Custom role for cross-project service agents to access Agent Gateway"
     permissions = [
       "networkservices.agentGateways.get",
       "networkservices.operations.get",
     ]
   }

   resource "google_project_iam_member" "ar_agw_cross_project_binding" {
     for_each = var.runtime_project_numbers

     project = "AGENT_GATEWAY_PROJECT_ID"
     role    = google_project_iam_custom_role.ar_agw_cross_project_sa.name
     member  = "serviceAccount:service-${each.value}@gcp-sa-aiplatform.iam.gserviceaccount.com"
   }
   ```
3. **設定您的代理程式，將流量透過 Agent Gateway 路由**

   > [!CAUTION]
   > **注意：** 將代理程式綁定至強制執行的閘道，會立即將其對外流量（包括平台呼叫，例如 Agent Platform Sessions API）透過閘道路由。若您尚未將所需端點加入允許清單（請參閱[將必要 API 加入允許清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt#allowlist-essential-apis)），所有代理程式呼叫都會以 `498` 錯誤失敗。為避免此情況，請在執行此綁定步驟*之前*先將必要 API 加入允許清單，或確保相關聯的 IAP 政策處於 `DRY_RUN` 模式，直到允許清單完成為止。

   依您是部署新代理程式還是設定現有代理程式，選擇下列其中一個選項：
   - **使用 Python SDK 的新代理程式**

     在部署代理程式時指定閘道資源。例如，若要在 Agent Runtime 上部署代理程式，請使用 `client.runtimes.create` 傳入 `local_agent` 物件以及任何[選用設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#configure-agent)。

     若您想搭配此代理程式使用閘道中介的平台功能，例如 [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) 或[語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)，請在建立呼叫中同時設定 `agent_gateway_config` 與 [`identity_type=AGENT_IDENTITY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)，如本範例所示。只要指定了 `agent_gateway_config`，後端就會在 API 層級強制 `identity_type = "AGENT_IDENTITY"`，若 Runtime 執行個體的身分遺漏或設定錯誤，部署驗證便會失敗。

     ### Agent-to-Anywhere

     ```python
     remote_agent = client.runtimes.create(
       agent=local_agent,
       config={
           "agent_gateway_config": {
             "agent_to_anywhere_config": {"agent_gateway": projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME}
           },
           "identity_type": types.IdentityType.AGENT_IDENTITY,
           # Other optional configuration ...
           # "requirements": requirements,
           # "gcs_dir_name": gcs_dir_name,
           # https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity#opt-out-caa
           "env_vars": {
             "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
           }
       },
     )
     ```

     請取代下列項目：
     - `AGENT_GATEWAY_PROJECT_ID`：部署 Agent Gateway 的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`：您以 Agent-to-Anywhere（輸出）模式建立的 Agent Gateway 名稱

     ### Client-to-Agent

     ```python
     remote_agent = client.runtimes.create(
       agent=local_agent,
       config={
           "agent_gateway_config": {
             "client_to_agent_config": {"agent_gateway": projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME}
           },
           "identity_type": types.IdentityType.AGENT_IDENTITY,
           # Other optional configuration ...
           # "requirements": requirements,
           # "gcs_dir_name": gcs_dir_name,
           # https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity#opt-out-caa
           "env_vars": {
             "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
           }
       },
     )
     ```

     請取代下列項目：
     - `PROJECT_ID`：部署代理程式與閘道的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`：您以 Client-to-Agent（輸入）模式建立的 Agent Gateway 名稱
   - **使用 Terraform 的新代理程式**

     當您以 Terraform 佈建代理程式時，請使用 `google-beta` 供應商，並在 `google_vertex_ai_reasoning_engine` 資源內設定 `agent_gateway_config` 區塊。如需 Terraform 設定的詳情，請參閱[以 Terraform 佈建代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-terraform)。

     > [!NOTE]
     > **注意：** 指定 `agent_gateway_config` 的部署必須設定 `identity_type = "AGENT_IDENTITY"`。若沒有 `identity_type = "AGENT_IDENTITY"`，資源驗證會失敗。

     ### Agent-to-Anywhere

     使用下列 Terraform 設定，將代理程式與用於輸出的 Agent-to-Anywhere 閘道建立關聯。

     ```terraform
     resource "google_vertex_ai_reasoning_engine" "agent" {
     provider = google-beta

     project      = "AGENT_RUNTIME_PROJECT_ID"
     region       = "REGION"
     display_name = "AGENT_DISPLAY_NAME"
     description  = "AGENT_DESCRIPTION"

     spec {
       identity_type = "AGENT_IDENTITY"

       container_spec {
         image_uri = "REGION-docker.pkg.dev/AGENT_RUNTIME_PROJECT_ID/REPOSITORY/IMAGE:TAG"
       }

       deployment_spec {
         agent_gateway_config {
           agent_to_anywhere_config {
             agent_gateway = "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME"
           }
         }
       }
     }
     }
     ```

     請取代下列項目：
     - `AGENT_RUNTIME_PROJECT_ID`：部署代理程式的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_DISPLAY_NAME`：您代理程式的顯示名稱
     - `AGENT_DESCRIPTION`：代理程式的說明
     - `REPOSITORY`：包含您容器映像檔的 Artifact Registry 存放區
     - `IMAGE`：容器映像檔名稱
     - `TAG`：容器映像檔標記
     - `AGENT_GATEWAY_PROJECT_ID`：部署 Agent Gateway 的專案 ID
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`：您以 Agent-to-Anywhere（輸出）模式建立的 Agent Gateway 名稱

     ### Client-to-Agent

     使用下列 Terraform 設定，將代理程式與用於輸入的 Client-to-Agent 閘道建立關聯。

     ```terraform
     resource "google_vertex_ai_reasoning_engine" "agent" {
     provider = google-beta

     project      = "PROJECT_ID"
     region       = "REGION"
     display_name = "AGENT_DISPLAY_NAME"
     description  = "AGENT_DESCRIPTION"

     spec {
       identity_type = "AGENT_IDENTITY"

       container_spec {
         image_uri = "REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG"
       }

       deployment_spec {
         agent_gateway_config {
           client_to_agent_config {
             agent_gateway = "projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME"
           }
         }
       }
     }
     }
     ```

     請取代下列項目：
     - `PROJECT_ID`：部署代理程式與閘道的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_DISPLAY_NAME`：您代理程式的顯示名稱
     - `AGENT_DESCRIPTION`：代理程式的說明
     - `REPOSITORY`：包含您容器映像檔的 Artifact Registry 存放區
     - `IMAGE`：容器映像檔名稱
     - `TAG`：容器映像檔標記
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`：您以 Client-to-Agent（輸入）模式建立的 Agent Gateway 名稱
   - **使用 REST API 的現有代理程式**

     > [!NOTE]
     > **注意：** 更新現有 reasoning engine 以設定 `agentGatewayConfig`，並*不會*變更其 `identity_type`。若該引擎最初建立時沒有 `identity_type=AGENT_IDENTITY`，您無法透過修補讓它事後符合[語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance) 的資格。您必須重新部署一個新的 reasoning engine，並在建立代理程式時同時設定 `agent_gateway_config` 與 `identity_type=AGENT_IDENTITY`。

     ### Agent-to-Anywhere

     使用下列 REST API 請求，將現有代理程式與用於輸出的 **Agent-to-Anywhere 閘道**建立關聯。

     ```yaml
     curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "spec": {
         "deploymentSpec": {
           "agentGatewayConfig": {
             "agentToAnywhereConfig": {
               "agentGateway": "projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_TO_ANYWHERE_NAME"
             }
           }
         }
       }
     }' \
     "https://REGION-aiplatform.googleapis.com/v1/projects/AGENT_RUNTIME_PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig"
     ```

     請取代下列項目：
     - `AGENT_GATEWAY_PROJECT_ID`：部署閘道的專案 ID
     - `AGENT_RUNTIME_PROJECT_ID`：部署代理程式的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_GATEWAY_TO_ANYWHERE_NAME`：您以 Agent-to-Anywhere（輸出）模式建立的 Agent Gateway 名稱
     - `RESOURCE_ID`：代理程式的[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#resource-identifier)

     ### Client-to-Agent

     使用下列 REST API 請求，將現有代理程式與用於輸入的 **Client-to-Agent 閘道**建立關聯。

     ```yaml
     curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "spec": {
         "deploymentSpec": {
           "agentGatewayConfig": {
             "clientToAgentConfig": {
               "agentGateway": "projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_CLIENT_TO_AGENT_NAME"
             }
           }
         }
       }
     }' \
     "https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID?updateMask=spec.deploymentSpec.agentGatewayConfig"
     ```

     請取代下列項目：
     - `PROJECT_ID`：部署代理程式與閘道的專案 ID
     - `REGION`：部署代理程式與閘道的區域
     - `AGENT_GATEWAY_CLIENT_TO_AGENT_NAME`：您以 Client-to-Agent（輸入）模式建立的 Agent Gateway 名稱
     - `RESOURCE_ID`：代理程式的[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier)
4. **向 Agent Registry 註冊代理程式**

   請確保代理程式已向與 Agent Gateway 位於相同專案與區域的 Agent Registry 執行個體註冊。

   ### gcloud

   ```
   gcloud agent-registry services create RUNTIME_AGENT_SERVICE_NAME \
    --project=AGENT_GATEWAY_PROJECT_ID \
    --location=REGION \
    --display-name="RUNTIME_AGENT_DISPLAY_NAME" \
    --endpoint-spec-type=no-spec \
    --interfaces=url="https://REGION-aiplatform.mtls.googleapis.com/v1/projects/RUNTIME_AGENT_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID",protocolBinding="jsonrpc" \
    --format="value(registryResource)"
   ```

   請取代下列項目：
   - `RUNTIME_AGENT_SERVICE_NAME`：您想給予登錄中代理程式項目的名稱
   - `AGENT_GATEWAY_PROJECT_ID`：部署閘道的專案 ID
   - `REGION`：部署代理程式與閘道的區域
   - `RUNTIME_AGENT_DISPLAY_NAME`：登錄中代理程式項目易於閱讀的顯示名稱
   - `RUNTIME_AGENT_PROJECT_NUMBER`：部署 Runtime 代理程式之專案的專案編號
   - `ENGINE_ID`：代理程式的[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#resource-identifier)

   ### Terraform

   ```terraform
   resource "google_agent_registry_service" "runtime_agent_entry" {
     project      = "AGENT_GATEWAY_PROJECT_ID"
     location     = "REGION"
     service_id   = "RUNTIME_AGENT_SERVICE_NAME"
     display_name = "RUNTIME_AGENT_DISPLAY_NAME"

     endpoint_spec {
       no_spec {}
     }

     interfaces {
       url              = "https://REGION-aiplatform.mtls.googleapis.com/v1/projects/RUNTIME_AGENT_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID"
       protocol_binding = "jsonrpc"
     }
   }
   ```

   如需詳細資訊，請參閱[註冊代理程式](https://docs.cloud.google.com/agent-registry/register-agents.md.txt)。若要瞭解多專案設定中代理程式的手動註冊，請參閱[從其他專案註冊代理程式](https://docs.cloud.google.com/agent-registry/manual-registration#cross-project)。
5. **授權對已註冊目的地的對外輸出**

   當您的 Agent Gateway 授權擴充功能設定為 `iapPolicyVersion: "V2"`（[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt) 中的建議設定）時，IAP 會評估綁定至您的專案或機構的 [IAM Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

   > [!CAUTION]
   > **注意：** 在 `iapPolicyVersion: "V2"` 下，無論是專案範圍的 IAM 允許綁定，還是端點層級的 `roles/iap.egressor` 綁定（`gcloud iap web add-iam-policy-binding --resource-type=agent-registry`），都不會開啟對外流量。您必須建立並綁定一個授予 `iap.googleapis.com/resources.egressViaIAP` 的 UAP。僅當您閘道的授權擴充功能明確設定為舊版 `iapPolicyVersion: "V1"` 時，才使用 `roles/iap.egressor`。

   ### gcloud（UAP---V2，建議）

   1. 建立一個 UAP，在已註冊的端點上授予 `iap.googleapis.com/resources.egressViaIAP`：

   ```sh
   gcloud iam access-policies create POLICY_ID \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --location=global \
       --display-name="Allow agent egress to registered endpoint" \
       --details-rules='[
         {
           "description": "Allow agent egress to registered endpoint",
           "effect": "ALLOW",
           "principals": [
             "MEMBER"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "(destination.is_registered == true) && (destination.agent_registry.endpoint.name == '\''projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/endpoints/AGENT_ENDPOINT_ID'\'')"
             }
           }
         }
       ]'
   ```
   1. 將 UAP 綁定至託管您 Agent Gateway 的專案：

   ```sh
   gcloud iam policy-bindings create POLICY_BINDING_ID \
       --project=AGENT_GATEWAY_PROJECT_ID \
       --location=global \
       --policy-kind=ACCESS \
       --target-resource="//cloudresourcemanager.googleapis.com/projects/AGENT_GATEWAY_PROJECT_ID" \
       --policy="projects/AGENT_GATEWAY_PROJECT_ID/locations/global/accessPolicies/POLICY_ID"
   ```

   ### Terraform（UAP---V2，建議）

   ```terraform
   resource "google_iam_project_access_policy" "egress_policy" {
   project          = "AGENT_GATEWAY_PROJECT_ID"
   location         = "global"
   access_policy_id = "POLICY_ID"
   display_name     = "Allow agent egress to registered endpoint"

   details {
    rules {
      description = "Allow agent egress to registered endpoint"
      effect      = "ALLOW"
      principals  = ["MEMBER"]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == true) && (destination.agent_registry.endpoint.name == 'projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/endpoints/AGENT_ENDPOINT_ID')"
      }
    }
   }
   }

   resource "google_iam_projects_policy_binding" "egress_binding" {
   project           = "AGENT_GATEWAY_PROJECT_ID"
   location          = "global"
   policy_binding_id = "POLICY_BINDING_ID"
   policy_kind       = "ACCESS"
   policy            = "projects/AGENT_GATEWAY_PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.egress_policy.access_policy_id}"

   target {
    resource = "//cloudresourcemanager.googleapis.com/projects/AGENT_GATEWAY_PROJECT_ID"
   }
   }
   ```

   ### gcloud（舊版 V1 允許政策）

   若您閘道的授權擴充功能設定為 `iapPolicyVersion: "V1"`，請在與 Agent Gateway 相同的專案與區域中綁定 `roles/iap.egressor`：

   ```sh
   gcloud iap web add-iam-policy-binding \
    --resource-type=agent-registry \
    --endpoint=AGENT_ENDPOINT_ID \
    --region=REGION \
    --project=AGENT_GATEWAY_PROJECT_ID \
    --member=MEMBER \
    --role=roles/iap.egressor
   ```

   ### Terraform（舊版 V1 允許政策）

   ```terraform
   resource "google_iap_agent_registry_endpoint_iam_member" "egress_binding" {
     project     = "AGENT_GATEWAY_PROJECT_ID"
     location    = "REGION"
     endpoint_id = "AGENT_ENDPOINT_ID"
     role        = "roles/iap.egressor"
     member      = "MEMBER"
   }
   ```

   請取代下列項目：
   - `POLICY_ID`：UAP 的唯一 ID，例如 `agent-endpoint-egress-policy`。

   - `POLICY_BINDING_ID`：政策綁定的唯一 ID，例如 `agent-endpoint-egress-binding`。

   - `AGENT_GATEWAY_PROJECT_ID`：設定 Agent Gateway 與 Agent Registry 端點的專案 ID。

   - `REGION`：Agent Gateway 與端點所在的區域。

   - `AGENT_ENDPOINT_ID`：Agent Registry 中已註冊端點的服務端點 ID，在步驟 4 的 `registryResource` 輸出中回傳。此 ID 與 `RUNTIME_AGENT_SERVICE_NAME` 不同。在 `destination.agent_registry.endpoint.name` 中的 `projects/` 之前不要加上前導斜線。

   - `MEMBER`：要授予存取權的代理程式身分主體。個別 reasoning engine 的格式為：`principal://TRUST_DOMAIN/resources/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER/locations/REGION/reasoningEngines/ENGINE_ID`。

     請取代主體字串中的下列項目：
     - `TRUST_DOMAIN`：`agents.global.org-ORGANIZATION_ID.system.id.goog`，其中 `ORGANIZATION_ID` 是您的 Google Cloud 機構 ID。
     - `AGENT_RUNTIME_PROJECT_NUMBER`：部署 Runtime 代理程式的專案編號。
     - `ENGINE_ID`：代理程式執行階段部署的資源 ID。

     若您想將輸出存取權授予專案中或整個機構範圍內的所有代理程式，而非綁定個別執行個體，您可以將政策綁定至主體集合：
     - 若要授予專案中所有代理程式存取權：`principalSet://TRUST_DOMAIN/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER`

     - 若要授予整個機構範圍內所有代理程式存取權：`principalSet://TRUST_DOMAIN/*`

6. **將 Runtime 操作所需的必要 API 加入允許清單**

   此時，您的代理程式流量已透過 Agent Gateway 導向。不過，Agent Gateway 採用*預設拒絕*政策。若要啟用某些 Agent Platform 功能，您必須確保代理程式能與下列端點通訊：

   Agent Gateway 中的主機名稱比對為精確比對。不支援萬用字元（例如 `*.googleapis.com`）或前置形式。您必須註冊代理程式 SDK 或用戶端應用程式所解析到的每個標準、區域與安全（mTLS）主機名稱變體。

   若要啟用某些 Agent Platform 功能，並確保初始化與遙測成功，您必須在 Agent Registry 中允許對下列端點的流量：

   ### 必要平台端點

   下表列出您的代理程式在標準操作、追蹤、記錄與中繼資料解析方面所需的必要平台端點：

   | 服務名稱 | 標準主機名稱 | mTLS 主機名稱 | 區域與其他變體 |
   |---|---|---|---|
   | **Agent Registry** | `agentregistry.googleapis.com` | --- | --- |
   | **Cloud Logging** | `logging.googleapis.com` | `logging.mtls.googleapis.com` | --- |
   | **Cloud Trace / Telemetry** | `telemetry.googleapis.com` | `telemetry.mtls.googleapis.com` | --- |
   | **Trace API** | `cloudtrace.googleapis.com` | `cloudtrace.mtls.googleapis.com` | --- |
   | **Cloud Monitoring** | `monitoring.googleapis.com` | `monitoring.mtls.googleapis.com` | --- |
   | **Secret Manager** | `secretmanager.googleapis.com` | `secretmanager.mtls.googleapis.com` | --- |
   | **Resource Manager** | `cloudresourcemanager.googleapis.com` | `cloudresourcemanager.mtls.googleapis.com` | --- |
   | **IAM credentials** | `iamcredentials.googleapis.com` | `iamcredentials.mtls.googleapis.com` | --- |
   | **Agent Platform (aiplatform)** | `aiplatform.googleapis.com` | `aiplatform.mtls.googleapis.com` | `REGION-aiplatform.googleapis.com` `REGION-aiplatform.mtls.googleapis.com` `aiplatform.REGION.rep.googleapis.com` |

   ### 功能專屬端點

   此外，若您的代理程式使用 [Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt) 或 [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt) 等功能，您必須確保代理程式能與這些服務使用的特定端點通訊：
   - **Sessions**：`https://REGION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID/sessions`
   - **Memory Bank**：`https://REGION-aiplatform.googleapis.com/API_VERSION/projects/PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID/memories`

   基於安全考量，我們建議您只註冊並將代理程式實際存取的特定 URI 加入允許清單。由於閘道直接比對主機名稱，您必須確保註冊代理程式 SDK 使用的所有變體。例如，依 SDK 版本、區域用戶端設定或 mTLS 使用情況而定，Google API 可能透過下列端點主機名稱解析：
   - `https://REGION-aiplatform.googleapis.com`
   - `https://REGION-aiplatform.mtls.googleapis.com`
   - `https://aiplatform.REGION.rep.googleapis.com`

   > [!CAUTION]
   > **注意：** 雖然您可以為了方便註冊基礎 URI（例如 `https://REGION-aiplatform.googleapis.com/`），但這麼做會提供廣泛的存取政策，讓代理程式能存取該網域下的任何服務。請注意，即使您註冊了基礎 URI，仍必須註冊其所有區域與 mTLS 變體。

   若要瞭解如何註冊端點，請參閱[註冊端點](https://docs.cloud.google.com/agent-registry/register-endpoints)。若您採用多專案設定，可以在單一 Agent Registry 服務中註冊多個核心 Google API 端點。如需詳細資訊，請參閱[註冊複合 Google APIs 端點](https://docs.cloud.google.com/agent-registry/register-endpoints#google-apis-endpoint)。您也必須確保代理程式對這些端點具備 `iap.googleapis.com/resources.egressViaIAP` 權限。如需操作說明，請參閱[建立代理程式至端點的輸出政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#agent-to-endpoint)。

   或者，若您未在 Agent Registry 中註冊這些平台端點，請在您的 UAP 中加入一條限定範圍的網域允許清單規則，明確列出所需的主機名稱：

   ```text
   (destination.is_registered == false) && (destination.unregistered.host in ['agentregistry.googleapis.com', 'logging.googleapis.com', 'logging.mtls.googleapis.com', 'telemetry.googleapis.com', 'telemetry.mtls.googleapis.com', 'cloudtrace.googleapis.com', 'cloudtrace.mtls.googleapis.com', 'monitoring.googleapis.com', 'monitoring.mtls.googleapis.com', 'secretmanager.googleapis.com', 'secretmanager.mtls.googleapis.com', 'cloudresourcemanager.googleapis.com', 'cloudresourcemanager.mtls.googleapis.com', 'iamcredentials.googleapis.com', 'iamcredentials.mtls.googleapis.com', 'aiplatform.googleapis.com', 'aiplatform.mtls.googleapis.com', 'REGION-aiplatform.googleapis.com', 'REGION-aiplatform.mtls.googleapis.com', 'aiplatform.REGION.rep.googleapis.com'])
   ```

   請取代下列項目：
   - `REGION`：Agent Gateway 與端點所在的區域，例如 `us-central1`。

   > [!CAUTION]
   > **注意：** 在正式環境中，切勿使用萬用字元的未註冊輸出規則（例如允許 `destination.is_registered == false` 而未附 `destination.unregistered.host` 允許清單）。萬用字元未註冊規則會繞過 Agent Gateway 的輸出治理，讓代理程式能連往任意外部主機。如需詳細資訊，請參閱[建立代理程式至未註冊端點的 UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#example-unregistered-endpoints)。

7. **驗證代理程式設定**

   ### 主控台

   1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments** 頁面。

      [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)
   2. 點按您部署的代理程式名稱。

   3. 點按 **Service configuration**。代理程式的 **Observability** 窗格隨即開啟。

   4. 點按 **Deployment details**。Agent Gateway 的輸入與輸出設定可在 **Deployment spec** 欄位下查看。

   ### gcloud

   使用下列 REST API 請求，驗證代理程式現在已與閘道建立關聯。若回傳的輸出為 `null`，表示 Runtime 未能綁定至閘道。

   ```yaml
   curl -s -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://REGION-aiplatform.googleapis.com/v1/projects/AGENT_RUNTIME_PROJECT_ID/locations/REGION/reasoningEngines/RESOURCE_ID" \
     | jq '.spec.deploymentSpec.agentGatewayConfig'
   ```

   請取代下列項目：
   - `AGENT_RUNTIME_PROJECT_ID`：專案 ID
   - `REGION`：部署代理程式的區域
   - `RESOURCE_ID`：代理程式的[資源 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#resource-identifier)

## 為 Agent Gateway 設定自訂容器 (BYOC) 代理程式

若您想為以自訂容器映像檔部署的代理程式（[自備容器 / BYOC](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#byoc)），將對外流量透過 Agent-to-Anywhere（輸出）Agent Gateway 路由，您必須將閘道的根憑證授權單位 (CA) 憑證烘入自訂容器映像檔的信任存放區中。

由於 Agent Gateway 會對代理程式的對外通訊執行 TLS 解密與檢查，非 BYOC（以原始碼為基礎）的代理程式部署會在映像檔建立期間自動注入 CA 憑證。對於自訂容器映像檔，您必須明確擷取閘道的 CA 憑證、將其安裝至 `Dockerfile` 內的系統 CA 信任存放區，並設定 Python SDK、HTTP 用戶端程式庫與 gRPC 所需的憑證套件環境變數。

若要為 Agent Gateway 輸出設定 BYOC 容器映像檔，請執行下列步驟：

1. 從 Agent Gateway 資源擷取根憑證。

   直接從 Agent Gateway 資源的 `agentGatewayCard.rootCertificates` 欄位匯出 CA 根憑證 PEM 字串：

   ```bash
   export AGW_CERT=$(gcloud network-services agent-gateways describe AGENT_GATEWAY_NAME \
      --location=REGION \
      --project=PROJECT_ID \
      --format="value[delimiter=\\n](agentGatewayCard.rootCertificates)")
   ```

   或者，您可以使用 REST API 擷取閘道資源：

   ```bash
   curl -s -X GET \
      -H "Authorization: Bearer $(gcloud auth print-access-token)" \
      "https://networkservices.googleapis.com/v1/projects/AGENT_GATEWAY_PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_NAME" \
      | jq -r '.agentGatewayCard.rootCertificates[]'
   ```

   請取代下列項目：
   - `AGENT_GATEWAY_NAME`：您輸出 Agent Gateway 的名稱
   - `REGION`：部署閘道的區域
   - `AGENT_GATEWAY_PROJECT_ID`：部署閘道的專案 ID
2. 更新您的 `Dockerfile`，使其信任 CA 憑證。

   將 `AGENT_GATEWAY_ROOT_CERTIFICATES` 建置引數加入您的 `Dockerfile`。建置指令會將憑證拆成個別檔案、使用 `update-ca-certificates` 安裝它們，並設定環境變數，讓 OpenSSL、Python HTTP 用戶端程式庫（`requests`、`httpx`）與 gRPC 能辨識自訂 CA：

   > [!NOTE]
   > **注意：** 下列範例假設使用以 Debian 或 Ubuntu 為基礎的容器映像檔。若您使用不同的 Linux 發行版（例如 RHEL、CentOS 或 Alpine），更新 CA 存放區的指令（例如 `update-ca-certificates` 與 `update-ca-trust`）、憑證檔案的目錄，以及系統憑證套件路徑可能不同。請依您的發行版文件調整這些指令與路徑。

   ```docker
   # Install root certificates under root user
   USER root

   ARG AGENT_GATEWAY_ROOT_CERTIFICATES
   RUN if [ -n "$AGENT_GATEWAY_ROOT_CERTIFICATES" ]; then \
        echo "Installing Agent Gateway root certificates..."; \
        printf "%b" "$AGENT_GATEWAY_ROOT_CERTIFICATES" | awk 'BEGIN {c=0} /BEGIN CERTIFICATE/ {c++} c > 0 { print > "/usr/local/share/ca-certificates/agw-" c ".crt" }'; \
        update-ca-certificates; \
      fi

   # Configure SSL/TLS trust paths for Python HTTP libraries, OpenSSL, and gRPC
   ENV GRPC_DEFAULT_SSL_ROOTS_FILE_PATH=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV REQUESTS_CA_BUNDLE=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV SSL_CERT_FILE=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}
   ENV AGENT_GATEWAY_ROOT_CERT_302034098528=${AGENT_GATEWAY_ROOT_CERTIFICATES:+/etc/ssl/certs/ca-certificates.crt}

   # Switch back to application execution user
   USER 1000
   ```
3. 使用 Cloud Build 建置容器映像檔。

   建立 `cloudbuild.yaml` 檔案，使用 substitutions 將根憑證字串傳遞給 Cloud Build：

   ```yaml
   steps:
   - name: 'gcr.io/cloud-builders/docker'
     args:
     - 'build'
     - '--build-arg'
     - 'AGENT_GATEWAY_ROOT_CERTIFICATES=${_AGW_CERT}'
     - '-t'
     - '$_IMAGE_URI'
     - '.'

   images:
   - '$_IMAGE_URI'
   ```

   將容器映像檔建置提交至 Cloud Build：

   ```
   export IMAGE_URI="REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY_NAME/IMAGE_NAME:latest"

   gcloud builds submit \
      --project=PROJECT_ID \
      --region=REGION \
      --config=cloudbuild.yaml \
      --substitutions=_IMAGE_URI="$IMAGE_URI",_AGW_CERT="$AGW_CERT" \
      .
   ```

   將 `REPOSITORY_NAME` 與 `IMAGE_NAME` 取代為您的 Artifact Registry 存放區與映像檔名稱。
4. 部署您的容器化代理程式。

   在部署請求中，連同您的 Agent Gateway 設定一起指定已建置的容器映像檔 URI（在 `spec.deploymentSpec` 下使用 `agent_gateway_config`，或使用 SDK 部署呼叫）。

## 將 Agent Runtime 限制為僅能使用已核准的 Agent Gateway

您可以建立自訂機構政策限制，定義部署代理程式時可使用的合格 Agent Gateway 資源集合。

### 建立自訂機構政策限制

本範例建立自訂限制，只允許往返預先核准閘道清單的流量。

### Agent-to-Anywhere

1. 若要為 Agent-to-Anywhere 模式（輸出）定義自訂限制，請建立名為 `constraint-agent-gateway-egress.yaml` 的檔案。

   在下列範例中，`condition` 欄位指定：僅當指定了 Agent Gateway 資源（欄位存在且不為空），且指定的閘道位於預先核准清單中時，才允許該操作。

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.allowlistedEgressAgentGatewaysForAgentEngine
   resource_types:
   - aiplatform.googleapis.com/ReasoningEngine
   condition: >-
   has(resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway) &&
   resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway != '' &&
   (resource.spec.deploymentSpec.agentGatewayConfig.agentToAnywhereConfig.agentGateway in [
     'projects/AGENT_PROJECT_ID_1/locations/REGION_1/agentGateways/AGENT_GATEWAY_ID_1',
     'projects/AGENT_PROJECT_ID_2/locations/REGION_2/agentGateways/AGENT_GATEWAY_ID_2',
   ])
   method_types:
   - CREATE
   - UPDATE
   action_type: ALLOW
   display_name: Restrict Reasoning Engine Egress to Approved Agent Gateways
   description: Reasoning Engines can only be bound to a pre-approved list of
   Agent Gateway instances. Binding to any other gateway is denied.
   ```

   請取代下列項目：
   - <var translate="no">ORGANIZATION_ID</var>：您的機構 ID。
   - <var translate="no">AGENT_PROJECT_ID</var>：您的專案 ID。
   - <var translate="no">REGION</var>：建立閘道的區域。
   - <var translate="no">AGENT_GATEWAY_ID</var>：您的閘道 ID。
2. 套用自訂限制。

   ```
   gcloud org-policies set-custom-constraint EGRESS_CONSTRAINT_PATH
   ```

   將 <var translate="no">EGRESS_CONSTRAINT_PATH</var> 取代為前一步驟建立的自訂限制檔案完整路徑。
3. 建立機構政策以強制執行該限制。若要定義機構政策，請建立名為 `policy-agent-gateway-egress.yaml` 的政策 YAML 檔案。在本範例中，我們在專案層級強制執行此限制，但您也可以在機構或資料夾層級設定。

   ```yaml
   name: projects/AGENT_PROJECT_ID/policies/custom.allowlistedEgressAgentGatewaysForAgentEngine
   spec:
     rules:
     - enforce: true
   ```

   將 `AGENT_PROJECT_ID` 取代為您的專案 ID。
4. 強制執行機構政策。

   ```
   gcloud org-policies set-policy EGRESS_POLICY_PATH
   ```

   將 <var translate="no">EGRESS_POLICY_PATH</var> 取代為前一步驟建立的機構政策 YAML 檔案完整路徑。此政策最多需要 15 分鐘才會生效。

### Client-to-Agent

1. 若要為 Client-to-Agent 模式（輸入）定義自訂限制，請建立名為 `constraint-agent-gateway-ingress.yaml` 的檔案。

   在下列範例中，`condition` 欄位指定：僅當指定了 Agent Gateway 資源（欄位存在且不為空），且指定的閘道位於預先核准清單中時，才允許該操作。

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.allowlistedIngressAgentGatewaysForAgentEngine
   resource_types:
   - aiplatform.googleapis.com/ReasoningEngine
   condition: >-
   has(resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway) &&
   resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway != '' &&
   (resource.spec.deploymentSpec.agentGatewayConfig.clientToAgentConfig.agentGateway in [
     'projects/AGENT_PROJECT_ID_1/locations/REGION_1/agentGateways/AGENT_GATEWAY_ID_1',
     'projects/AGENT_PROJECT_ID_2/locations/REGION_2/agentGateways/AGENT_GATEWAY_ID_2',
   ])
   method_types:
   - CREATE
   - UPDATE
   action_type: ALLOW
   display_name: Restrict Reasoning Engine Ingress to Approved Agent Gateways
   description: Reasoning Engines can only be bound to a pre-approved list of
   Agent Gateway instances. Binding to any other gateway is denied.
   ```

   請取代下列項目：
   - <var translate="no">ORGANIZATION_ID</var>：您的機構 ID。
   - <var translate="no">AGENT_PROJECT_ID</var>：您的專案 ID。
   - <var translate="no">REGION</var>：建立閘道的區域。
   - <var translate="no">AGENT_GATEWAY_ID</var>：您的閘道 ID。
2. 套用自訂限制。

   ```
   gcloud org-policies set-custom-constraint INGRESS_CONSTRAINT_PATH
   ```

   將 <var translate="no">INGRESS_CONSTRAINT_PATH</var> 取代為前一步驟建立的自訂限制檔案完整路徑。
3. 建立機構政策以強制執行該限制。若要定義機構政策，請建立名為 `policy-agent-gateway-ingress.yaml` 的政策 YAML 檔案。在本範例中，我們在專案層級強制執行此限制，但您也可以在機構或資料夾層級設定。

   ```yaml
   name: projects/AGENT_PROJECT_ID/policies/custom.allowlistedIngressAgentGatewaysForAgentEngine
   spec:
     rules:
     - enforce: true
   ```

   將 `AGENT_PROJECT_ID` 取代為您的專案 ID。
4. 強制執行機構政策。

   ```
   gcloud org-policies set-policy INGRESS_POLICY_PATH
   ```

   將 <var translate="no">INGRESS_POLICY_PATH</var> 取代為前一步驟建立的機構政策 YAML 檔案完整路徑。此政策最多需要 15 分鐘才會生效。

如需如何使用自訂機構政策限制的詳細資訊，請參閱[建立自訂限制](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt)。

### 限制

- 跨專案治理有下列限制：

  - 代理程式與閘道之間的跨專案綁定僅在 Agent-to-Anywhere（輸出）模式下支援。在 Client-to-Agent（輸入）模式下，代理程式與 Agent Gateway 必須位於同一個專案。
  - 您必須使用 REST API 或 gcloud 來設定端到端的跨專案治理。Google Cloud 主控台不支援建立跨專案 IAM 政策綁定或 Agent Registry 項目。
- Agent Gateway 無法綁定至 2026 年 4 月 29 日之前建立的 Runtime Reasoning Engine。

- 雖然單一專案與區域可以託管多個 Agent-to-Anywhere（輸出）與 Client-to-Agent（輸入）Agent Gateway 執行個體，但部署在同一個專案與區域內的所有 Agent Runtime 代理程式，都必須綁定至相同的特定輸出與輸入 Agent Gateway 執行個體。

  例如，若某個專案與區域包含 `egress-gateway-X` 與 `egress-gateway-Y`，該專案與區域中的所有代理程式都必須設定為使用同一個閘道進行輸出。也就是說，所有代理程式要麼都使用 `egress-gateway-X`，要麼都使用 `egress-gateway-Y`。您無法將 `agent-A` 設定為使用 `egress-gateway-X`，同時將 `agent-B` 設定為使用 `egress-gateway-Y`。

  此相同的綁定規則也適用於專案與區域內的輸入閘道。
- 當為代理程式啟用 Agent Gateway 時，[Security Command Center Agent Engine Threat Detection 服務](https://docs.cloud.google.com/security-command-center/docs/agent-platform-threat-detection-overview)無法使用。

- 在 Client-to-Agent（輸入）模式下，Agent Gateway 只能治理 Agent Runtime 的 `query` 與 `streamQuery` 方法。若要保護其他不受支援的方法（例如 `asyncQuery`），您可以直接從您的應用程式或代理程式套用 Model Armor 範本。請參閱[清理提示詞與回應](https://docs.cloud.google.com/model-armor/sanitize-prompts-responses)，或這份關於[使用 Model Armor 建構安全代理程式系統](https://codelabs.developers.google.com/secure-agent-modelarmor) 的程式碼研究室。

- 變更 Runtime 代理程式上的 Agent Gateway 綁定，會封存該代理程式所有既有的[修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt)。封存無法復原。請參閱 [Agent Gateway 與修訂版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic.md.txt#agent-gateway)。

  > [!NOTE]
  > **注意：** 僅當所有流量都位於最新修訂版本時，才允許變更綁定——亦即已設定 `traffic_config.traffic_split_always_latest`，或未設定 `traffic_config`。

  若要在不變更 reasoning engine ID 或不中斷政策綁定的情況下更新代理程式，請依[更新 Agent Runtime 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/sdk-migration#updating-runtime-instance)所述，就地更新您的代理程式執行個體。

## 後續步驟

程式碼研究室

### [程式碼研究室：使用 Agent Platform 治理代理式工作負載](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

指南

### [為 Agent Gateway 委派授權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt)


瞭解如何將 Agent Gateway 的授權委派給 IAP、Model Armor 或您自己的自訂授權服務。

指南

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯與刪除 Agent Gateway 資源。

指南

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
