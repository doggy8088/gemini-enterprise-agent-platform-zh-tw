---
title: "管理 IAM UAP"
original_title: "Manage IAM Policies UAP"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap"
lastmod: "2026-12-04T00:47:13+00:00"
---

您可以使用 Google Cloud console、Google Cloud CLI 或 REST API，在 Google Cloud 中建立、列出、查看、更新與刪除 Identity and Access Management (IAM) Unified Access Policies (UAPs) 及政策綁定。

Agent Gateway 使用 Identity-Aware Proxy (IAP) 在您的代理程式、MCP 伺服器與端點之間強制執行這些輸出政策。如需瞭解政策運作方式的總覽，請參閱 [IAM UAPs overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt)。如需詳細的規則範例與 CEL 屬性，請參閱 [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

## 所需角色


如需取得管理 UAPs 與政策綁定所需的權限，

請管理員在您的專案上授予您下列 IAM 角色：

- 查看 UAPs：[Access Policy Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.accessPolicyViewer)（`roles/iam.accessPolicyViewer`）
- 建立、更新與刪除 UAPs 與綁定：[Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.accessPolicyAdmin)（`roles/iam.accessPolicyAdmin`）
- 查看或管理專案上的政策綁定：[Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin)（`roles/resourcemanager.projectIamAdmin`）
- 查看或管理 Agent Gateway 執行個體上的政策綁定：[Network Services Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/networkservices.md.txt#networkservices.admin)（`roles/networkservices.admin`）


如需瞭解如何授予角色，請參閱 [Manage access to projects, folders, and organizations](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需的權限。

## 建立 UAP

UAP 包含一或多條允許或拒絕規則。在政策生效之前，您必須先[將它綁定至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt#bind-policy)。

如需瞭解如何建立 UAPs，請參閱 [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。

### Console

1.
   在 Google Cloud console 中，前往 **Policies** 頁面：


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用該 UAP 的代理程式閘道的專案。
3. 如要為 Agent Gateway 輸出新增 IAM UAP，請點按 **Create**。
4. 在 **Policy details** 窗格中，執行下列操作：
   1. 點按 **Policy** 欄位。
   2. 在下拉式清單中，選取 **Create new policy**。
   3. 在 **Policy name** 欄位中，為政策輸入描述性名稱。
   4. 在 **Add Rules** 中，設定您的允許或拒絕規則與 CEL 條件。如需 UAP 設定步驟與範例，請參閱 [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)。
   5. 如要儲存規則，請點按 **Save**。
5. 如要建立政策，請點按 **Create**。

### gcloud

如要使用 gcloud CLI 建立 UAP，請在 JSON 檔案中定義您的政策規則，並執行 `create` 指令：


```sh
gcloud iam access-policies create POLICY_NAME \
    --details-rules=POLICY_FILE \
    --project=PROJECT_ID \
    --location=global
```

請替換下列項目：

- `POLICY_NAME`：政策名稱
- `POLICY_FILE`：政策檔案的路徑——例如，`my-policy.json`
- `PROJECT_ID`：包含該政策的專案 ID

<br />

### API

如要使用 REST API 建立 UAP，請對 `accessPolicies` 端點發出 `POST` 請求：

```sh
curl -X POST \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "details": {
    "rules": [
      {
        "description": "RULE_DESCRIPTION",
        "effect": "ALLOW",
        "principals": [
          "principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME"
        ],
        "operation": {
          "permissions": [
            "iap.resources.egressViaIAP"
          ]
        },
        "conditions": {
          "iap.googleapis.com": {
            "expression": "CEL_EXPRESSION"
          }
        }
      }
    ]
  }
}'
```

請替換下列項目：

- `PROJECT_ID`：您的專案 ID
- `POLICY_NAME`：新政策的 ID
- `PROJECT_NUMBER`：專案編號
- `LOCATION`：代理程式位置
- `AGENT_NAME`：來源代理程式 ID
- `CEL_EXPRESSION`：您的 CEL 條件運算式

## 將政策綁定至目標資源

如要強制執行 UAP，請將它綁定至目標資源範圍，例如專案或 Agent Gateway 執行個體。

### Console

當您儲存政策時，它會自動綁定至專案。

### gcloud

如要使用 gcloud CLI 將 UAP 綁定至目標資源，請執行下列指令：


```sh
gcloud iam policy-bindings create BINDING_NAME \
    --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
    --target-resource="TARGET_RESOURCE" \
    --project=PROJECT_ID \
    --location=global
```

請替換下列項目：

- `BINDING_NAME`：您的政策綁定名稱——例如，`my-policy-binding`
- `PROJECT_ID`：您的 Google Cloud 專案 ID——例如，`my-project`
- `POLICY_NAME`：您的 UAP 名稱——例如，`my-access-policy`
- `TARGET_RESOURCE`：綁定目標的完整資源 URI，格式如下：
  - **專案**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`
  - **Agent Gateway**：`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，`//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

    請替換下列項目：
    - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
    - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`

<br />

### API

如要使用 REST API 將 UAP 綁定至目標資源，請對 `policyBindings` 端點發出 `POST` 請求：

```sh
curl -X POST \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings?policyBindingId=BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "policy": "projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME",
  "target": {
    "resource": "TARGET_RESOURCE"
  }
}'
```

請替換下列項目：

- `PROJECT_ID`：您的 Google Cloud 專案 ID——例如，`my-project`
- `BINDING_NAME`：政策綁定的名稱——例如，`my-policy-binding`
- `POLICY_NAME`：UAP 的名稱——例如，`my-access-policy`
- `TARGET_RESOURCE`：綁定目標的完整資源 URI，格式如下：
- **專案**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`
- **Agent Gateway**：
  `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，
  `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  請替換下列項目：
  - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
  - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`


## 列出政策與政策綁定

您可以列出專案中的所有 UAPs，或列出附加至目標資源的所有政策綁定。

### List UAPs

### Console

1. 在 Google Cloud console 中，前往 **Policies** 頁面。
2. 在您的專案中建立的所有 UAPs 都會出現在 **Unified Access Policies** 分頁的清單中。

### gcloud

如要列出專案中的 UAPs，請執行下列指令：

```sh
gcloud iam access-policies list \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 列出 UAPs，請對 `accessPolicies` 端點發出 `GET` 請求：

```sh
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### List policy bindings

### Console

由於透過 console 管理的政策會自動綁定至專案，您必須使用 gcloud CLI 或 REST API 來查看政策綁定。

### gcloud

如要列出專案中的政策綁定，請執行下列指令：

```sh
gcloud iam policy-bindings list \
  --project=PROJECT_ID \
  --location=global
```

如要依特定目標資源篩選政策綁定，請執行 `search-target-policy-bindings` 指令：

```sh
gcloud iam policy-bindings search-target-policy-bindings \
  --target="TARGET_RESOURCE" \
  --project=PROJECT_ID \
  --location=global
```

請替換下列項目：

- `TARGET_RESOURCE`：目標資源的完整資源 URI——例如，專案為 `//cloudresourcemanager.googleapis.com/projects/my-project`，Agent Gateway 執行個體為 `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`
- `PROJECT_ID`：您的 Google Cloud 專案 ID——例如，`my-project`

### API

如要使用 REST API 列出政策綁定，請對 `policyBindings` 端點發出 `GET` 請求：

```sh
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 描述政策或政策綁定

您可以擷取特定 UAP 或政策綁定的詳細設定與規則。

### Describe a UAP

### Console

1.
   在 Google Cloud console 中，前往 **Policies** 頁面：


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用該 UAP 的代理程式閘道的專案。
3. 在 UAPs 分頁的 **Agent policies** 資料表中，找到您要描述的政策。
4. 在該政策的列中，點按 **More actions**，然後點按 **View rule**。

### gcloud

如要描述特定的 UAP，請執行下列指令：

```sh
gcloud iam access-policies describe POLICY_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 擷取特定的 UAP，請發出 `GET` 請求：

```sh
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### Describe a policy binding

### Console

由於透過 console 管理的政策會自動綁定至專案，您必須使用 gcloud CLI 或 REST API 來查看政策綁定。


### gcloud

如要描述特定的政策綁定，請執行下列指令：

```sh
gcloud iam policy-bindings describe BINDING_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 擷取特定的政策綁定，請發出 `GET` 請求：

```sh
curl -X GET \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 更新政策與政策綁定

您可以更新現有 UAP 內的規則，或更新政策綁定所參照的目標或政策。

### Update a UAP

### Console

1.
   在 Google Cloud console 中，前往 **Policies** 頁面：


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用該 UAP 的代理程式閘道的專案。
3. 在 UAPs 分頁的 **Agent policies** 資料表中，找到您要編輯的政策列。
4. 點按 **More actions**，然後點按 **Edit rule**。
5. 修改規則、效果、主體或 CEL 條件。
6. 點按 **Save**。

### gcloud

如要使用 gcloud CLI 更新現有的 UAP，請將修改後的規則儲存至 JSON 檔案，並執行下列指令：

```sh
gcloud iam access-policies update POLICY_NAME \
  --details-rules=POLICY_FILE.json \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 更新 UAP，請對 UAP 端點發出 `PATCH` 請求：

```sh
curl -X PATCH \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME?updateMask=details" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "details": {
    "rules": [
      {
        "description": "RULE_DESCRIPTION",
        "effect": "ALLOW",
        "principals": [
          "principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME"
        ],
        "operation": {
          "permissions": [
            "iap.resources.egressViaIAP"
          ]
        }
      }
    ]
  }
}'
```

### Update a policy binding

### Console

如要更新政策綁定，您必須使用 gcloud CLI 或 REST API。


### gcloud

如要更新政策綁定以參照不同的政策或目標，請執行下列指令：

```sh
gcloud iam policy-bindings update BINDING_NAME \
  --policy="projects/PROJECT_ID/locations/global/accessPolicies/NEW_POLICY_NAME" \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 更新政策綁定，請發出 `PATCH` 請求：

```sh
curl -X PATCH \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME?updateMask=policy" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{
  "policy": "projects/PROJECT_ID/locations/global/accessPolicies/NEW_POLICY_NAME"
}'
```

## 刪除政策與政策綁定

> [!CAUTION]
> **警告：** 刪除 UAP 之前，您必須先刪除所有參照該 UAP 的政策綁定。

### Delete a policy binding

### Console

如要刪除政策綁定，您必須使用 gcloud CLI 或 REST API。


### gcloud

如要刪除政策綁定，請執行下列指令：

```sh
gcloud iam policy-bindings delete BINDING_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 刪除政策綁定，請發出 `DELETE` 請求：

```sh
curl -X DELETE \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/policyBindings/BINDING_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### Delete a UAP

### Console

如要刪除 UAP，您必須刪除該政策中的所有規則。

1.
   在 Google Cloud console 中，前往 **Policies** 頁面：


   [Go to Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用該 UAP 的代理程式閘道的專案。
3. 在 **Unified Access Policies** 分頁的 **Agent Policies** 資料表中，篩選 **Filter** 或找到您要刪除的政策。
4. 點按 **More actions**，然後點按 **Delete rule**。

### gcloud

如要在刪除其綁定後刪除 UAP，請執行下列指令：

```sh
gcloud iam access-policies delete POLICY_NAME \
  --project=PROJECT_ID \
  --location=global
```

### API

如要使用 REST API 刪除 UAP，請發出 `DELETE` 請求：

```sh
curl -X DELETE \
"https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

## 後續步驟

- [CEL attributes for UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
- [Create IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)
- [Troubleshoot IAM UAPs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)
- [在 Agent-to-Anywhere（輸出）模式中設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#config-agent-to-anywhere)
- [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)
