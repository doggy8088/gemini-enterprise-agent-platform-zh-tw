---
title: "委派授權"
original_title: "Delegate Authorization"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization"
lastmod: "2026-12-04T00:47:42+00:00"
---

使用本頁瞭解如何使用 Service Extensions，將 Agent Gateway 的授權委派給 Identity-Aware Proxy、Model Armor 與其他自訂授權引擎。

## 授權政策與擴充功能

授權政策讓您能對通過 Agent Gateway 發布之端點的流量，強制執行集中式的存取控制與治理政策。為了處理複雜的存取控制、內容安全與治理決策，Agent Gateway 讓您能以[授權擴充功能](https://docs.cloud.google.com/service-extensions/docs/lb-extensions-overview#authorization-extensions)設定授權政策，將授權與內容安全決策委派給您指定的授權引擎。

授權擴充功能會攔截通過 Agent Gateway 部署的請求，並即時以 gRPC 呼叫指定的授權服務。這讓該服務能在流量繼續前往目的地之前，檢查、修改或阻擋流量。您可以將授權委派給 Identity-Aware Proxy、Model Armor 與 semantic governance policies 等 Google Cloud 服務，或委派給您自選的任何自訂授權引擎。

授權政策使用 *policy profiles* 決定傳送至授權擴充功能的流量資料類型：

- **以請求為基礎的授權 (`REQUEST_AUTHZ`)**：在處理任何應用程式酬載之前，評估 HTTP 請求標頭。此設定檔用於身分驗證與存取控制，例如將授權委派給 **Identity-Aware Proxy**。
- **以內容為基礎的授權 (`CONTENT_AUTHZ`)**：評估完整的 HTTP 請求與回應酬載。此設定檔用於深度內容檢查與 AI 安全，例如委派給 **Model Armor** 進行提示詞與回應安全檢查，或委派給 **semantic governance policies** 強制執行自然語言限制。

自訂授權引擎可依其檢查的是標頭還是完整的應用程式酬載，使用 `REQUEST_AUTHZ` 或 `CONTENT_AUTHZ` 擴充功能。

您可以分別為以請求為基礎與以內容為基礎的政策設定授權擴充功能，或在同一個閘道上結合兩者，以獲得全面的安全防護。如需建議的設定，請參閱[建議的輸入與輸出設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#recommended-ingress-egress-config)。

如需進一步瞭解授權政策、政策設定檔及其使用案例，請參閱[授權政策總覽](https://docs.cloud.google.com/load-balancing/docs/auth-policy/auth-policy-overview)。

### 建議的輸入與輸出設定

為了在整個代理程式生命週期中獲得全面的安全防護，我們建議採用下列多閘道架構模式：

- **用戶端至代理程式閘道：** 用戶端至代理程式（輸入）閘道僅支援單一 `CONTENT_AUTHZ` 政策。這表示您無法在輸入端同時使用 Model Armor 與 semantic governance policies。我們強烈建議使用 Model Armor `CONTENT_AUTHZ` 政策，防範提示詞注入攻擊。不過，若您想改用 semantic governance policy 擴充功能，則必須確保閘道上未設定 Model Armor。輸入閘道不支援其他類型的服務擴充功能。

- **Agent-to-Anywhere 閘道：** Agent-to-Anywhere（輸出）閘道最多支援[四個](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#limitations)授權政策。輸出閘道同時支援 `REQUEST_AUTHZ` 與 `CONTENT_AUTHZ` 政策設定檔，您可以在此限制內設定多個各類型的政策。

  我們建議採用下列設定：
  - 一個委派給 Identity-Aware Proxy (IAP) 的 `REQUEST_AUTHZ` 政策，用於授權代理程式身分。
  - 一個或多個委派給 Model Armor 或 semantic governance policies 的 `CONTENT_AUTHZ` 政策，進一步做出決策，防範機敏資料暴露，並對輸出的工具呼叫與回應強制執行自然語言限制。

  如需政策評估方式的更多資訊，請參閱[輸出端的政策評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#policy-evaluation-sequence-egress)。

此多閘道拓撲可確保 Model Armor 篩檢輸入的提示詞，而 IAP、Model Armor 與 semantic governance policies 則篩檢輸出的回應。

### 輸出端的政策評估

當輸出閘道上設定了多個授權政策時，它們會依政策設定檔類型依序評估：

1. **`REQUEST_AUTHZ`（以標頭為基礎）政策**：這類政策會最先評估。例如，IAP 擴充功能會在處理任何內容之前，檢查呼叫端代理程式的 mTLS 身分並驗證其 IAM 允許政策。若請求未通過此檢查，將立即被拒絕。
2. **`CONTENT_AUTHZ`（以內容為基礎）政策**：這類政策接著評估。若請求通過以標頭為基礎的檢查，酬載會串流至以內容為基礎的授權擴充功能（例如 semantic governance policy 引擎），進行深度內容檢查與合規評估。

## 事前準備

開始之前，請確保您符合下列需求：

- Agent Gateway 已部署。請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway)。

- 您必須在已部署的 Agent Gateway 資源上擁有 `networkservices.agentGateways.use` IAM 權限，才能將授權政策附加至閘道。

## 使用擴充功能設定授權政策

本節說明如何設定授權政策，將授權與內容安全決策委派給 Identity-Aware Proxy、Model Armor 與其他自訂服務。

### 將授權委派給 IAP

您可以設定請求授權擴充功能，將授權政策的存取決策委派給 IAP。

下列步驟說明如何為 Agent Gateway 執行個體設定含有授權政策的授權擴充功能。

1. **事前準備**：關閉 **Disable binding access policy to resource**（`constraints/iam.managed.disableAccessPolicyBindings`）受管理組織政策限制的強制執行。依預設，此布林限制會對新組織啟用，並會阻止您將 [IAM Unified Access Policy](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap) 繫結至資源。如需更多資訊，請參閱[使用布林規則更新政策](https://docs.cloud.google.com/organization-policy/apply-policies#boolean_constraints)。

2. 為您的代理程式與工具建立所需的 IAM 輸出政策。如需更多資訊，請參閱[建立 IAM 代理程式政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。

3. 請參閱[以 Agent-to-Anywhere（輸出）模式設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway#config-agent-to-anywhere)，在建立 Agent Gateway 時啟用 IAP（使用 **Access authorization** 參數）。

4. 設定指向 IAP 的授權擴充功能。

   1. 在 YAML 檔案中定義擴充功能。使用提供的範例值。若您想以試運轉 *僅稽核* 模式部署擴充功能，在不強制執行的情況下測試授權政策，您可以在 `metadata` 區塊內指定 `iamEnforcementMode` 欄位。

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: my-iap-request-authz-ext
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
      EOF
      ```

      若您想以試運轉 *僅稽核* 模式部署擴充功能，在不強制執行的情況下測試授權政策，您可以在 `metadata` 區塊內指定 `iamEnforcementMode` 欄位。這讓您能驗證政策，並將設定錯誤導致流量中斷的風險降至最低：

      ```yaml
      cat >iap-request-authz-extension.yaml <<EOF
      name: my-iap-request-authz-ext
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
        iamEnforcementMode: "DRY_RUN"
      EOF
      ```

      當您準備好開始強制執行政策時，請從 `metadata` 區塊中移除 `iamEnforcementMode: "DRY_RUN"` 欄位（或在 Google Cloud 控制台中選取 **Enforce policies**）。如需在啟用強制執行前稽核試運轉違規的說明，請參閱[跨控制稽核試運轉政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)。

      > [!NOTE]
      > **注意：** 我們強烈建議使用 Unified Access Policy (UAP)（`iapPolicyVersion: "V2"`），以獲得進階、具表達力且精細的存取控制。您可以將 UAP 繫結至專案，讓專案中的所有 Agent Gateway 執行個體強制執行該政策，或使用 gcloud CLI 或 REST API 將 UAP 直接繫結至特定的 Agent Gateway 執行個體。如要取代現有閘道上的舊版 Allow 政策（`iapPolicyVersion: "V1"`），請前往 Google Cloud 控制台中的 **Policies** 頁面，並在 **Unified Access Policies** 分頁下手動重新定義您的規則。如需更多資訊，請參閱[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap)。

   2. 匯入授權擴充功能。使用 [`gcloud service-extensions authz-extensions import` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/authz-extensions/import)，並使用下列範例值。

      ```
      gcloud service-extensions authz-extensions import my-iap-request-authz-ext \
          --source=iap-request-authz-extension.yaml \
          --location=LOCATION
      ```
5. 在同一個專案中，設定將決策委派給該擴充功能的授權政策。

   1. 定義授權政策，將 `my-iap-request-authz-ext` 擴充功能與您的閘道建立關聯。使用提供的範例值。

      ```yaml
      cat >iap-request-authz-policy.yaml <<EOF
      name: my-iap-request-authz-policy
      target:
        resources:
          - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: REQUEST_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
            - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/my-iap-request-authz-ext"
      EOF
      ```

      將 `PROJECT_ID` 換成您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
   2. 將授權政策匯入專案。使用 [`gcloud network-security authz-policies import` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/network-security/authorization-policies/import)，並使用下列範例值。

      ```
      gcloud network-security authz-policies import my-iap-request-authz-policy \
          --source=iap-request-authz-policy.yaml \
          --location=LOCATION
      ```

### 將授權委派給 Model Armor

您可以設定授權擴充功能，將授權政策的內容安全決策委派給 Model Armor。您的 Model Armor 範本可以與 Agent Gateway 及代理程式位於同一個專案，或位於不同的專案，例如中央安全或治理專案。

> [!NOTE]
> **注意：** 若您的 Model Armor 範本與包含代理程式或 Agent Gateway 的專案不同，且您使用 VPC Service Controls，則兩個專案都必須位於同一個 [VPC Service Controls 服務邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#vpc-sc-compliance)內。

下列範例說明如何為 Agent Gateway 設定這類含有授權政策的授權擴充功能。

### 控制台

如要使用 Google Cloud 控制台為 Agent Gateway 啟用 Model Armor，請執行下列步驟：

1. 建立所需的 [Model Armor 範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt#create-ma-template)。

2. 請參閱[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)，在建立 Agent Gateway 時啟用 Model Armor（使用 **Enable Model Armor** 核取方塊）。Client-to-Agent 與 Agent-to-Anywhere 兩種模式都支援 Model Armor 範本。

3. 使用 Model Armor 時，您必須授予 Agent Gateway 服務帳戶使用 Model Armor 範本所需的權限。服務帳戶的格式為：`service-PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com`，其中 <var translate="no">PROJECT_NUMBER</var> 是您建立閘道之專案的專案編號。

   即使閘道與範本位於同一個專案，您也必須完成此步驟。授予下列角色：
   - 包含閘道之專案中的 `roles/modelarmor.calloutUser` 與 `roles/serviceusage.serviceUsageConsumer` 角色。
   - 包含 Model Armor 範本之專案中的 `roles/modelarmor.user` 角色。

   您需要使用 gcloud CLI 完成此步驟。

   ```
   gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/modelarmor.calloutUser
   gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/serviceusage.serviceUsageConsumer
   gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/modelarmor.user
   ```

   請替換下列項目：
   - `GATEWAY_PROJECT_ID`：您建立閘道之專案的專案 ID。
   - `GATEWAY_PROJECT_NUMBER`：您建立閘道之專案的專案編號。
   - `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本之專案的專案 ID。

   若您將閘道用於 Agent Runtime，Agent Runtime 服務代理程式也需要這些權限，詳見[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#route-traffic)。

### gcloud

1. 建立所需的 [Model Armor 範本](https://docs.cloud.google.com/model-armor/manage-templates.md.txt#create-ma-template)。

2. 使用 Model Armor 時，您必須授予 Agent Gateway 服務帳戶使用 Model Armor 範本所需的權限。服務帳戶的格式為：`service-PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com`，其中 <var translate="no">PROJECT_NUMBER</var> 是您建立閘道之專案的專案編號。

   即使閘道與範本位於同一個專案，您也必須完成此步驟。授予下列角色：
   - 包含閘道之專案中的 `roles/modelarmor.calloutUser` 與 `roles/serviceusage.serviceUsageConsumer` 角色。
   - 包含 Model Armor 範本之專案中的 `roles/modelarmor.user` 角色。

   ```
   gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/modelarmor.calloutUser
   gcloud projects add-iam-policy-binding GATEWAY_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/serviceusage.serviceUsageConsumer
   gcloud projects add-iam-policy-binding MODEL_ARMOR_PROJECT_ID \
       --member=serviceAccount:service-GATEWAY_PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com \
       --role=roles/modelarmor.user
   ```

   請替換下列項目：
   - `GATEWAY_PROJECT_ID`：您建立閘道之專案的專案 ID。
   - `GATEWAY_PROJECT_NUMBER`：您建立閘道之專案的專案編號。
   - `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本之專案的專案 ID。
3. 設定指向 Model Armor 的授權擴充功能。

   1. 在 YAML 檔案中定義擴充功能。使用提供的範例值。

      ```yaml
      cat >ma-content-authz-extension.yaml <<EOF
      name: my-ma-content-authz-ext
      service: modelarmor.LOCATION.rep.googleapis.com
      metadata:
        model_armor_settings: '[
          {
          "response_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID",
          "request_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"
          }
        ]'
      failOpen: false
      timeout: 1s
      EOF
      ```
   2. 匯入授權擴充功能。使用 [`gcloud service-extensions authz-extensions import` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/service-extensions/authz-extensions/import)，並使用下列範例值。

      ```
      gcloud service-extensions authz-extensions import my-ma-content-authz-ext \
         --source=ma-content-authz-extension.yaml \
         --location=LOCATION
      ```
4. 使用該擴充功能設定授權政策。

   1. 定義授權政策，將擴充功能 `my-ma-content-authz-ext` 與 Agent Gateway 建立關聯。

      ### Agent-to-Anywhere

      ```yaml
      cat >ma-content-authz-policy.yaml <<EOF
      name: my-ma-content-authz-policy
      target:
        resources:
          - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: CONTENT_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
            - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/my-ma-content-authz-ext"
      httpRules:
        - to:
            operations: [ { "paths": [ { "prefix": "/" } ] } ]
          when: >
            request.headers['content-type'] == 'application/json' ||
            request.headers['content-type'].startsWith('text/')
      EOF
      ```

      請注意下列事項：
      - `policyProfile` 的值設定為 `CONTENT_AUTHZ`。這表示自訂政策供應商會處理包括請求主體在內的請求與回應流量。

      - `httpRules` 參數示範如何使用 [CEL](https://docs.cloud.google.com/service-extensions/docs/cel-matcher-language-reference.md.txt) 屬性建立條件，媒合您想轉送至 Model Armor 評估的特定流量。在此範例中，規則會媒合所有 `application/json` 或 `text/` 內容類型的流量。我們建議使用這類規則，將 Model Armor 評估限制在相關流量上。這讓您能將受支援的 LLM API、MCP 與 A2A 流量路由至 Model Armor，同時排除代理程式 gRPC 呼叫等內部流量。

      ### Client-to-Agent

      ```yaml
      cat >ma-content-authz-policy.yaml <<EOF
      name: my-ma-content-authz-policy
      target:
        resources:
          - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: CONTENT_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
            - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/my-ma-content-authz-ext"
      EOF
      ```

      `policyProfile` 的值設定為 `CONTENT_AUTHZ`。這表示自訂政策供應商會處理包括請求主體在內的請求與回應流量。
   2. 將授權政策匯入專案。使用 [`gcloud network-security authz-policies import` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/network-security/authorization-policies/import)，並使用下列範例值。

      ```
      gcloud network-security authz-policies import my-ma-content-authz-policy \
        --source=ma-content-authz-policy.yaml \
        --location=LOCATION
      ```

### Terraform

如要使用 `google` provider 以宣告方式設定 Model Armor 授權擴充功能與 `CONTENT_AUTHZ` 政策，請定義所需的服務代理程式 IAM 繫結、授權擴充功能與授權政策。無論您的 Model Armor 範本與 Agent Gateway 及代理程式位於同一個專案或不同的專案，此設定都適用。若您的 Model Armor 範本與包含代理程式或 Agent Gateway 的專案不同，且您使用 VPC Service Controls，則兩個專案都必須位於同一個 [VPC Service Controls 服務邊界](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity#vpc-sc-compliance)內。

1. 在包含 Agent Gateway 的專案與包含 Model Armor 範本的專案中，授予 Service Extensions 服務代理程式所需的角色。即使閘道與範本位於同一個專案，您也必須完成此步驟：

   ```terraform
   resource "google_project_iam_member" "dep_ma_callout_user" {
     project = "PROJECT_ID"
     role    = "roles/modelarmor.calloutUser"
     member  = "serviceAccount:service-PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com"
   }

   resource "google_project_iam_member" "dep_service_usage_consumer" {
     project = "PROJECT_ID"
     role    = "roles/serviceusage.serviceUsageConsumer"
     member  = "serviceAccount:service-PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com"
   }

   resource "google_project_iam_member" "dep_ma_template_user" {
     project = "MODEL_ARMOR_PROJECT_ID"
     role    = "roles/modelarmor.user"
     member  = "serviceAccount:service-PROJECT_NUMBER@gcp-sa-dep.iam.gserviceaccount.com"
   }
   ```

   若您將閘道用於 Agent Runtime，Agent Runtime 服務代理程式也需要權限，詳見[透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy#route-traffic)。
2. 定義指向 Model Armor 的 `google_network_services_authz_extension` 資源：

   ```terraform
   resource "google_network_services_authz_extension" "ma_content_authz_ext" {
     project   = "PROJECT_ID"
     location  = "LOCATION"
     name      = "my-ma-content-authz-ext"
     service   = "modelarmor.LOCATION.rep.googleapis.com"
     timeout   = "1s"
     fail_open = false

     metadata = {
       model_armor_settings = jsonencode([
         {
           response_template_id = "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"
           request_template_id  = "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"
         }
       ])
     }

     depends_on = [
       google_project_iam_member.dep_ma_callout_user,
       google_project_iam_member.dep_service_usage_consumer,
       google_project_iam_member.dep_ma_template_user,
     ]
   }
   ```
3. 使用 `google_network_security_authz_policy` 資源，將擴充功能附加至您的 Agent Gateway：

   ### Agent-to-Anywhere

   ```terraform
   resource "google_network_security_authz_policy" "ma_content_authz_policy" {
     project        = "PROJECT_ID"
     location       = "LOCATION"
     name           = "my-ma-content-authz-policy"
     policy_profile = "CONTENT_AUTHZ"
     action         = "CUSTOM"

     target {
       resources = [
         "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
       ]
     }

     custom_provider {
       authz_extension {
         resources = [
           google_network_services_authz_extension.ma_content_authz_ext.id
         ]
       }
     }

     http_rules {
       to {
         operations {
           paths {
             prefix = "/"
           }
         }
       }
       when = "request.headers['content-type'] == 'application/json' || request.headers['content-type'].startsWith('text/')"
     }
   }
   ```

   ### Client-to-Agent

   ```terraform
   resource "google_network_security_authz_policy" "ma_content_authz_policy" {
     project        = "PROJECT_ID"
     location       = "LOCATION"
     name           = "my-ma-content-authz-policy"
     policy_profile = "CONTENT_AUTHZ"
     action         = "CUSTOM"

     target {
       resources = [
         "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
       ]
     }

     custom_provider {
       authz_extension {
         resources = [
           google_network_services_authz_extension.ma_content_authz_ext.id
         ]
       }
     }
   }
   ```

請替換下列項目：

- `PROJECT_ID`：您建立 Agent Gateway 之專案的專案 ID。

- `PROJECT_NUMBER`：您建立 Agent Gateway 之專案的專案編號。

- `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本之專案的專案 ID。這可以與 `PROJECT_ID` 相同，或是不同的專案。若範本與代理程式或 Agent Gateway 專案不同，且您使用 VPC Service Controls，則兩個專案都必須位於同一個服務邊界內。

- `LOCATION`：您的 Agent Gateway 與 Model Armor 範本所在的區域。

- `TEMPLATE_ID`：Model Armor 範本的 ID。

- `AGENT_GATEWAY_NAME`：Agent Gateway 資源的名稱。

### 將授權委派給自訂授權擴充功能

您可以設定自訂授權擴充功能，將決策委派給自訂服務。這些自訂擴充功能的目標只能是完整網域名稱 (FQDN)。

使用 FQDN 目標時，擴充功能會使用具備 TLS 加密的 HTTP2 通訊協定，與連接埠 443 上的端點通訊。不過，擴充功能不會驗證伺服器憑證。因此，為了提高安全性，您必須確保解析出的端點位於 VPC 網路內。也請確保您已在 Agent Gateway 專案與您的 VPC 網路之間設定 DNS 對等互連。

1. 如要為特定 FQDN（例如 `mycustomauthz.internal.net`）設定含有授權政策的授權擴充功能，請如下列範例所示，在擴充功能 YAML 檔案中將其指定為 `service` 的值。此範例假設您已在 VPC 網路中部署了一個伺服器，該伺服器以 `FULL_DUPLEX_STREAMED` 主體處理模式實作 [`ext_proc`](https://docs.cloud.google.com/service-extensions/docs/callouts-overview.md.txt#ext-proc) 通訊協定。

   ```yaml
   cat >custom-authz-extension.yaml <<EOF
   name: my-custom-authz-ext
   service: mycustomauthz.internal.net
   failOpen: false
   timeout: 1s
   EOF
   ```
2. 建立指向自訂服務的授權擴充功能。

   ```
   gcloud beta service-extensions authz-extensions import custom-authz-extension \
     --source=custom-authz-extension.yaml \
     --location=LOCATION
   ```
3. 建立擴充功能後，設定將決策委派給該授權擴充功能的 `CUSTOM` 授權政策。

   ```yaml
     cat >authz-policy.yaml <<EOF
     name: authz-with-extension
     target:
       resources:
         - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
     policyProfile: CONTENT_AUTHZ
     action: CUSTOM
     customProvider:
       authzExtension:
         resources:
           - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/custom-authz-extension"
     EOF
   ```
4. 建立授權政策。

   ```
   gcloud network-security authz-policies import authz-policy-with-extension \
   --source=authz-policy.yaml \
   --location=LOCATION
   ```

請注意，當授權擴充功能如本範例所示與使用 `CONTENT_AUTHZ` 設定檔的授權政策建立關聯時，閘道會針對請求與回應酬載（標頭與主體）呼叫該擴充功能，從而為您的代理程式流量提供深度內容檢查、提示詞防護措施與資料淨化。依預設，`CONTENT_AUTHZ` 政策使用 Envoy `ext_proc` 通訊協定的 `FULL_DUPLEX_STREAMED` 模式處理主體事件。

### 結合 IAP 授權與 Model Armor 防護措施

為了獲得全面的安全防護，我們建議您設定一個具有 `REQUEST_AUTHZ` 政策設定檔的 CUSTOM 授權政策，以及另一個具有 `CONTENT_AUTHZ` 政策設定檔的 CUSTOM 授權政策。

下列範例使用 IAP 作為集中式請求授權系統，並使用 Model Armor 作為 AI 防護措施。如先前範例所示，您可以將其中任一者換成服務擴充功能，以使用您自己的自訂解決方案。

1. 設定委派給 IAP 的 `REQUEST_AUTHZ` 授權擴充功能，以及指向該擴充功能的授權政策。

   1. 定義授權擴充功能。`metadata` 下的 `iapPolicyVersion` 欄位為必填。

      ```yaml
      cat >iap-extension.yaml <<EOF
      name: iap-extension
      service: iap.googleapis.com
      failOpen: false
      timeout: 1s
      metadata:
        iapPolicyVersion: "V2"
      EOF
      ```
   2. 建立授權擴充功能。

      ```
      gcloud service-extensions authz-extensions import iap-extension \
      --source=iap-extension.yaml \
      --location=LOCATION
      ```

      將 `LOCATION` 換成擴充功能所在的區域。
   3. 設定委派給該擴充功能的 `REQUEST_AUTHZ` 授權政策。

      ```yaml
      cat >authz-policy-request-authz.yaml <<EOF
      name: authz-iap
      target:
        resources:
        - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: REQUEST_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
          - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/iap-extension"
      EOF
      ```

      請替換下列項目：
      - `PROJECT_ID`：您的專案 ID。
      - `LOCATION`：資源的位置。
      - `AGENT_GATEWAY_NAME`：Agent Gateway 的名稱。
   4. 建立授權政策。

      ```
      gcloud network-security authz-policies import authz-iap \
      --source=authz-policy-request-authz.yaml \
      --location=LOCATION
      ```
2. 設定委派給 Model Armor 的 `CONTENT_AUTHZ` 授權擴充功能，以及指向該擴充功能的授權政策。

   1. 定義擴充功能。

      ```yaml
      cat >ma-extension-file.yaml <<EOF
      name: ma-extension
      service: modelarmor.LOCATION.rep.googleapis.com
      metadata:
        model_armor_settings: '[
          {
          "response_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/RESPONSE_TEMPLATE_ID",
          "request_template_id": "projects/MODEL_ARMOR_PROJECT_ID/locations/LOCATION/templates/REQUEST_TEMPLATE_ID"
          }
        ]'
      failOpen: false
      timeout: 1s
      EOF
      ```

      請替換下列項目：
      - `LOCATION`：您的 Model Armor 範本所在的區域。
      - `MODEL_ARMOR_PROJECT_ID`：包含 Model Armor 範本的專案 ID。
      - `RESPONSE_TEMPLATE_ID`：回應範本的 ID。
      - `REQUEST_TEMPLATE_ID`：請求範本的 ID。
   2. 建立授權擴充功能。

      ```
      gcloud service-extensions authz-extensions import ma-extension \
      --source=ma-extension-file.yaml \
      --location=LOCATION
      ```
   3. 設定委派給該擴充功能的 `CONTENT_AUTHZ` 授權政策。

      ```yaml
      cat >authz-policy-content-authz.yaml <<EOF
      name: authz-ma
      target:
        resources:
        - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
      policyProfile: CONTENT_AUTHZ
      action: CUSTOM
      customProvider:
        authzExtension:
          resources:
          - "projects/PROJECT_ID/locations/LOCATION/authzExtensions/ma-extension"
      EOF
      ```
   4. 建立授權政策。

      ```
      gcloud network-security authz-policies import ma-authz-policy \
      --source=authz-policy-content-authz.yaml \
      --location=LOCATION
      ```

當授權擴充功能與 `CONTENT_AUTHZ` 設定檔建立關聯時，它會接收所有 `ext_proc` 事件，包括請求與回應標頭、主體與尾端資料。若您以 `ext_proc` 為基礎的授權擴充功能有能力同時處理請求時授權與以內容為基礎的授權，我們建議設定單一具有 `CONTENT_AUTHZ` 政策設定檔的 `CUSTOM` 授權政策。此政策應指向您多功能的授權擴充功能。此做法能透過單一擴充功能與 `ext_proc` 連線實現兩種類型的授權，有助於改善延遲表現。

### 將授權委派給 Semantic governance policies

您可以設定授權擴充功能，將授權政策的意圖把關與自然語言限制決策，委派給 Semantic governance policy 引擎（`semanticGovernancePolicyEngine`）。

如需瞭解如何佈建政策引擎，並在閘道上建立所需的 `CONTENT_AUTHZ` 授權政策與授權擴充功能繫結，請參閱[將政策引擎連接至 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt#connect-policy-engine)。

### 根據 MCP 通訊協定屬性進行授權

> [!NOTE]
> **注意：** 對於授權政策，根據代理式通訊協定屬性的條件僅支援 Model Context Protocol (MCP)。其他代理式通訊協定不受支援。

Agent Gateway 會剖析請求中的 MCP 通訊協定酬載，並將擷取出的屬性提供給授權政策使用。

您可以根據 MCP 方法參數（例如特定工具的名稱）限制存取。本節提供兩個範例，一個是 `ALLOW` 政策，另一個是 `DENY` 政策。

1. 設定授權政策。

   **`ALLOW` 政策範例**

   此範例允許存取 MCP 伺服器上的一組特定工具與基礎通訊協定功能，但不允許存取提示詞與資源。

   撰寫 `ALLOW` 政策時，請務必指定 `baseProtocolMethodsOption: MATCH_BASE_PROTOCOL_METHODS`，讓 initialize、logging、completion、notifications 與 ping 等非存取特定的 MCP RPC 能繼續運作。若未如此設定，將無法建立 MCP 工作階段。

   ```yaml
   cat >authz-policy-restrict-tools.yaml <<EOF
   name: my-authz-policy-restrict-tools
   target:
     resources:
     - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
   policyProfile: REQUEST_AUTHZ
   httpRules:
   - to:
       operations:
       - mcp:
           baseProtocolMethodsOption: MATCH_BASE_PROTOCOL_METHODS
           methods:
           - name: "tools/list"
           - name: "tools/call"
             params:
             - exact: "get_weather"
             - exact: "get_location"
   action: ALLOW
   EOF
   ```

   **`DENY` 政策範例**

   此範例不允許對 Agent Gateway 後方的 MCP 伺服器進行所有 prompts/ 方法存取。

   ```yaml
   cat >authz-policy-disallow-prompts.yaml <<EOF
   name: my-authz-policy-disallow-prompts
   target:
     resources:
     - "projects/PROJECT_ID/locations/LOCATION/agentGateways/AGENT_GATEWAY_NAME"
   policyProfile: REQUEST_AUTHZ
   httpRules:
   - to:
       operations:
       - mcp:
           methods:
           - name: "prompts"
   action: DENY
   EOF
   ```
2. 建立授權政策。

   ```
   gcloud network-security authz-policies import AUTHZ_POLICY_NAME \
   --source=AUTH_POLICY_YAML_FILE_PATH \
   --location=LOCATION
   ```

   請替換下列項目：
   - `AUTHZ_POLICY_NAME`：授權政策的名稱。
   - `AUTH_POLICY_YAML_FILE_PATH`：授權政策 YAML 檔案的路徑。
   - `LOCATION`：資源的位置。

## 限制

使用授權政策時，適用下列限制：

- 每個閘道的授權政策數量上限取決於閘道模式：

  - 對於 Agent-to-Anywhere（輸出）閘道，無論政策設定檔為何（`REQUEST_AUTHZ` 或 `CONTENT_AUTHZ`），每個閘道最多可設定四個授權政策。
  - 對於 Client-to-Agent（輸入）閘道，最多可設定一個 `CONTENT_AUTHZ` 政策。

  如需更多資訊，請參閱[建議的輸入與輸出設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization#recommended-ingress-egress-config)。
- 若您使用具有 `CONTENT_AUTHZ` 設定檔的自訂授權擴充功能，它們必須支援 `ext_proc` 通訊協定與主體事件的 `FULL_DUPLEX_STREAMED` 模式。

- 若您設定多個使用相同設定檔的自訂授權政策，其執行順序不保證固定。

此外，請參閱下列各節，瞭解授權擴充功能限制的更多資訊：

- 如需適用於所有擴充功能的限制，請參閱[擴充功能的限制](https://docs.cloud.google.com/service-extensions/docs/lb-extensions-overview.md.txt#limitations)。

- 如需適用於 callout 的限制，請參閱[callout 的限制](https://docs.cloud.google.com/service-extensions/docs/callouts-overview.md.txt#limitations)。

## 後續步驟

程式碼研究室

### [程式碼研究室：使用 Agent Platform 治理代理式工作負載](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

指南

### [管理 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/manage-agent-gateways.md.txt)


瞭解如何查看、更新、解除關聯及刪除 Agent Gateway 資源。

指南

### [監控 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway.md.txt)


瞭解如何監控 Agent Gateway。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
