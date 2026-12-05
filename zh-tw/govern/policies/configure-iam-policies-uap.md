---
title: "建立 IAM UAP"
original_title: "Create IAM UAPs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap"
lastmod: "2026-12-04T00:47:13+00:00"
---

您可以建立 [Identity and Access Management（IAM）統一存取政策（UAP）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap#uaps)，用來治理代理程式與目的地資源之間的代理式通訊，例如 [agent registries](https://docs.cloud.google.com/agent-registry/overview.md.txt)、MCP 伺服器、代理程式，以及已註冊和未註冊的端點。

[Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 使用 Identity-Aware Proxy（IAP）來評估並強制執行 UAP。

在 Google Cloud 控制台中，您可以使用 **Policies** 頁面建立 Agent Gateway IAM UAP。UAP 可以包含允許規則、拒絕規則，或兩者兼具。

您可以使用 Google Cloud CLI、REST API 或 Terraform 建立 IAM UAP，並將其繫結至專案或直接繫結至 Agent Gateway 執行個體。

如要了解如何更新與刪除 UAP，請參閱
[管理 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)。

## 事前準備

建立 IAM UAP 之前，請先完成下列事項：

1. 您必須關閉 **Disable binding access policy to resource**（`constraints/iam.managed.disableAccessPolicyBindings`）受管理限制的強制執行。依預設，這個布林限制會為新組織啟用，並會阻止您將 IAM v3 API 存取政策繫結至資源。如需更多資訊，請參閱
   [使用布林規則更新政策](https://docs.cloud.google.com/organization-policy/apply-policies.md.txt#boolean_constraints)。

2. 設定 Google Cloud 計費專案。

3. 啟用必要的 API：

   ```sh
   gcloud services enable \
       agentregistry.googleapis.com \
       aiplatform.googleapis.com \
       iam.googleapis.com \
       networkservices.googleapis.com
   ```
4. 確認您已[設定 Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt)，並使用 IAP v2 政策設定 IAP。我們建議您一開始先以[試運行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/delegate-authorization.md.txt#configure-authz-iap)設定 Agent Gateway。如需更多 Agent Gateway 的資訊，請參閱
   [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)。

5. 在 Agent Registry 中填入目標目的地資源，例如代理程式、MCP 伺服器與端點。

6. 判斷您要管理其存取權的來源代理程式的 [agent identities](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。如要使用 Google Cloud 控制台管理整個登錄庫的存取權，請選取包含該登錄庫的專案。

7. 檢閱 [IAP 與 UAP 最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#best-practices)。

### 必要角色


如要取得為 AI 代理程式設定 Agent Platform 所需的權限，

請管理員在您的專案上授予您下列 IAM 角色：

- 建立 Agent Gateway 執行個體：IAP Policy Admin（`roles/iap.admin`）或 Network Security Admin（`roles/networksecurity.admin`）
- 建立並繫結 UAP：[Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.accessPolicyAdmin)（`roles/iam.accessPolicyAdmin`）
- 將政策繫結至專案：[Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin)（`roles/resourcemanager.projectIamAdmin`）
- 將政策繫結至 Agent Gateway 執行個體：[Network Services Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/networkservices.md.txt#networkservices.admin)（`roles/networkservices.admin`）


如需更多授予角色的資訊，請參閱[管理專案、資料夾和組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您可能也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得必要權限。

## 建立 IAM UAP

UAP 可讓您設定多條規則。每條規則可以有允許效果或拒絕效果。

> [!NOTE]
> **注意：** 拒絕規則會優先評估。如果拒絕規則條件評估為 `true`，存取會立即被封鎖，即使平行的允許規則也評估為 `true`。

### 建立包含允許規則的 UAP

您可以使用 Google Cloud 控制台、gcloud CLI、REST API 或 Terraform 建立包含允許規則的 UAP。

### Console

如要在 Google Cloud 控制台中建立 UAP，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 如要為 Agent Gateway 輸出流量新增 IAM UAP，請按一下 **Create**。
4. 在 **Policy details** 中，執行下列操作：
   1. 按一下 **Policy** 欄位。
   2. 在下拉式清單中，選取 **Create new policy**。
   3. 在 **Policy name** 欄位中，輸入政策名稱。政策 ID 會根據政策名稱自動產生。
   4. 選用：按一下 **Edit** 以編輯政策 ID。在 **Policy ID** 欄位中，您可以變更政策 ID 的名稱。
   5. 在 **Add Rules** 中，展開預設規則 **Rule 1**，或按一下 **Add a rule**。
5. 為您的 UAP 建立一條或多條[規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules)，然後按一下 **Save**。請查看[不同政策的範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies)。
6. 如要建立政策，請按一下 **Create**。

儲存政策後，會發生下列情況：

- 您的政策規則會針對您政策中的主體，允許或拒絕 IAM `iap.googleapis.com/resources.egressViaIAP` 權限。

- 政策會自動繫結至所選專案。

- 此專案中的所有 Agent Gateway 執行個體都可以強制執行與該專案相關聯的任何政策。

### gcloud


如要在 gcloud CLI 中建立 UAP，請按照下列步驟操作：

1. 建立 JSON 格式的政策檔案。UAP 可以包含一條或多條[規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules)。每條規則控管一或多個代理程式主體對一或多個目標資源的存取權。


   ```json
   [
     {
       "description": "RULE_DESCRIPTION",
       "effect": "RULE_EFFECT",
       "principals": [
         AGENT_PRINCIPALS
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION"
         }
       }
       
     }
   ]
   ```

   請替換下列項目：
   - `RULE_DESCRIPTION`：規則的說明
   - `RULE_EFFECT`：規則的效果，可為 `ALLOW` 或 `DENY`
   - `AGENT_PRINCIPALS`：來源代理程式身分的主體。代理程式主體可以是一或多個個別主體或主體集的陣列：
     - **內建代理程式身分：** `principal://TRUST_DOMAIN/AGENT_UNIQUE_IDENTIFIER`

       `AGENT_UNIQUE_IDENTIFIER` 的結構取決於託管代理程式的 Google Cloud 服務：
       - **Agent Runtime（Reasoning Engine）：** `principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/my-agent`
       - **Gemini Enterprise（Discovery Engine）：** `principal://agents.global.org-123456789012.system.id.goog/resources/discoveryengine/projects/9876543210/locations/global/engines/my-engine/assistants/default_assistant/agents/default/core_assistant`
       - **Cloud Run（Agent Identity）：** `principal://agents.global.org-123456789012.system.id.goog/resources/run/projects/9876543210/locations/us-central1/services/my-cloud-run-agent`

       請替換下列項目：
       - `TRUST_DOMAIN`：包含代理程式主體的專案或組織的信任網域（例如 `agents.global.org-ORGANIZATION_ID.system.id.goog` 或 `agents.global.proj-PROJECT_NUMBER.system.id.goog`）
       - `AGENT_UNIQUE_IDENTIFIER`：代理程式執行個體的資源 URI 路徑
     - **Workload Identity Federation（自訂或外部代理程式）：** `principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/POOL_ID/subject/SUBJECT`——例如 `principal://iam.googleapis.com/projects/1234567890/locations/global/workloadIdentityPools/my-agent-identity/subject/ns/default/sa/my-agent`

       請替換下列項目：
       - `PROJECT_NUMBER`：包含 workload identity pool 的專案的專案編號
       - `POOL_ID`：workload identity pool 的 ID
       - `SUBJECT`：代理程式主體的主體識別碼
   - `CONDITION`：條件參數，格式如下：

     ```json
     "conditions": {
       "iap.googleapis.com": {
         "expression": "CEL_EXPRESSION"
       }
     }
     ```

     將 `CEL_EXPRESSION` 替換為條件運算式——例如：

     ```
     "destination.agent_registry.mcp_server.name == 'projects/corp-apim-prod/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'updateRecord'"
     ```

     此運算式必須是有效的 CEL 運算式。它必須評估為
     `true`，存取才會被允許。

   <br />

   在所有代理程式輸出流量政策中，您都必須將權限設為
   `iap.googleapis.com/resources.egressViaIAP`。

   如需更多資訊，請參閱 [UAP 規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules) 與[政策範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies)。
2. 如要建立 UAP，請執行下列指令：


   ```sh
   gcloud iam access-policies create POLICY_NAME \
       --details-rules=POLICY_FILE \
       --project=PROJECT_ID \
       --location=global
   ```

   請替換下列項目：
   - `POLICY_NAME`：政策名稱
   - `POLICY_FILE`：政策檔案的路徑——例如，`my-policy.json`
   - `PROJECT_ID`：包含政策的專案 ID

   <br />

3. 如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### REST API

如要使用 REST API 建立 UAP，請按照下列步驟操作：

1. 將 JSON 格式的政策詳細資料儲存至名為
   `agent-access-policy.json` 的檔案：

   ```json
   {
     "details": {
       "rules": [
         RULES
       ]
     }
   }
   ```

   將 `RULES` 替換為一條或多條[規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules)。
2. 如要建立 UAP，請向
   `accessPolicies` 端點發出 `POST` 請求：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

3. 如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### Terraform

如要以宣告方式建立 UAP 並將其繫結至目標資源，請設定
`google_iam_project_access_policy` 與 `google_iam_projects_policy_binding`
資源：

```terraform
resource "google_iam_project_access_policy" "agent_egress_policy" {
project          = "PROJECT_ID"
location         = "global"
access_policy_id = "POLICY_NAME"
display_name     = "POLICY_DISPLAY_NAME"

details {
  rules {
    effect      = "ALLOW"
    description = "Allow runtime agents to call registered MCP tool"

    principals = [
      "principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/AGENT_RUNTIME_PROJECT_NUMBER"
    ]

    operation {
      permissions = ["iap.googleapis.com/resources.egressViaIAP"]
    }

    conditions {
      service    = "iap.googleapis.com"
      expression = "destination.agent_registry.mcp_server.name == 'projects/PROJECT_ID/locations/REGION/mcpServers/MCP_SERVER_ID' && destination.agent_registry.mcp_server.tool.name == 'TOOL_NAME'"
    }
  }
}
}

resource "google_iam_projects_policy_binding" "agent_egress_binding" {
project           = "PROJECT_ID"
location          = "global"
policy_binding_id = "POLICY_BINDING_ID"
policy_kind       = "ACCESS"
policy            = "projects/PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.agent_egress_policy.access_policy_id}"

target {
  resource = "TARGET_RESOURCE"
}
}
```

請替換下列項目：

- `PROJECT_ID`：託管 Agent Gateway 與 Agent Registry 的專案 ID

- `POLICY_NAME`：存取政策的 ID

- `POLICY_DISPLAY_NAME`：存取政策的人類可讀說明

- `ORGANIZATION_ID`：您的組織 ID

- `AGENT_RUNTIME_PROJECT_NUMBER`：託管代理程式的專案的專案編號

- `REGION`：登錄庫位置

- `MCP_SERVER_ID`：已註冊 MCP 伺服器的 ID

- `TOOL_NAME`：允許使用的 MCP 工具名稱

- `POLICY_BINDING_ID`：政策繫結的 ID

- `TARGET_RESOURCE`：繫結目標的完整資源 URI，格式如下：

- **專案**：
  `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`

- **Agent Gateway**：
  `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，
  `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  請替換下列項目：
  - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
  - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`

### 建立同時包含允許與拒絕規則的 UAP

您可以使用 Google Cloud 控制台、gcloud CLI 與 REST API，設定同時包含允許與拒絕規則的 UAP。

> [!NOTE]
> **注意：** 拒絕規則會在允許規則之前評估，並覆寫允許規則。也就是說，即使允許規則本來會允許存取，拒絕規則仍可禁止存取。

### Console

如要在 Google Cloud 控制台中建立同時包含允許與拒絕規則的 UAP，請按照下列步驟操作：

1. 在 **Add Rules** 中，設定允許規則：
   1. 在 **Rule description** 中，輸入允許規則的說明。
   2. 在 **Rule effect** 中，選取 **Allow**。
   3. 選取代理程式主體與目標資源，並新增允許 [CEL 條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)。
   4. 如要儲存允許規則，請按一下 **Save**。
2. 如要新增拒絕規則，請按一下 **Add a rule**：
   1. 在 **Rule description** 中，輸入拒絕規則的說明。
   2. 在 **Rule effect** 中，選取 **Deny**。
   3. 選取代理程式主體與目標資源，並新增拒絕 [CEL 條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)。
   4. 如要儲存拒絕規則，請按一下 **Save**。
3. 如要建立政策，請按一下 **Create**。

### gcloud

如要建立包含允許與拒絕規則的 UAP 檔案，請按照下列步驟操作：

1. 將下列內容儲存至您的 JSON 格式政策檔案：

   ```json
   [
     {
       "description": "ALLOW_RULE_DESCRIPTION",
       "effect": "ALLOW",
       "principals": [
         "AGENT_PRINCIPALS_ALLOW"
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION_ALLOW"
         }
       }
     },
     {
       "description": "DENY_RULE_DESCRIPTION",
       "effect": "DENY",
       "principals": [
         "AGENT_PRINCIPALS_DENY"
       ],
       "operation": {
         "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
       },
       "conditions": {
         "iap.googleapis.com": {
           "expression": "CEL_EXPRESSION_DENY"
         }
       }
     }
   ]
   ```

   請替換下列項目：
   - `ALLOW_RULE_DESCRIPTION`：允許規則的說明
   - `DENY_RULE_DESCRIPTION`：拒絕規則的說明
   - `AGENT_PRINCIPALS_ALLOW`：您要允許的代理程式主體——例如 `principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME`
   - `AGENT_PRINCIPALS_DENY`：您要拒絕的代理程式主體——例如 `principal://agents.global.proj-PROJECT_NUMBER.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_NAME`
   - `CEL_EXPRESSION_ALLOW`：允許規則的 CEL 運算式——例如 `destination.agent_registry.mcp_server.name == "projects/my-project/locations/us-east1/mcpServers/finance-data-service" && destination.agent_registry.mcp_server.tool.name == "getStatements"`
   - `CEL_EXPRESSION_DENY`：拒絕規則的 CEL 運算式——例如 `destination.agent_registry.mcp_server.name == "projects/my-project/locations/us-east1/mcpServers/finance-data-service" && destination.agent_registry.mcp_server.tool.name == "updateRecord"`
2. 如要建立 UAP，請執行下列指令：


   ```sh
   gcloud iam access-policies create POLICY_NAME \
       --details-rules=POLICY_FILE \
       --project=PROJECT_ID \
       --location=global
   ```

   請替換下列項目：
   - `POLICY_NAME`：政策名稱
   - `POLICY_FILE`：政策檔案的路徑——例如，`my-policy.json`
   - `PROJECT_ID`：包含政策的專案 ID

   <br />

3. 如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### REST API

如要使用 REST API 建立包含允許與拒絕規則的 UAP，請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "ALLOW_RULE_DESCRIPTION",
           "effect": "ALLOW",
           "principals": [
             "AGENT_PRINCIPALS_ALLOW"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CEL_EXPRESSION_ALLOW"
             }
           }
         },
         {
           "description": "DENY_RULE_DESCRIPTION",
           "effect": "DENY",
           "principals": [
             "AGENT_PRINCIPALS_DENY"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CEL_EXPRESSION_DENY"
             }
           }
         }
       ]
     }
   }
   ```

   請替換下列項目：
   - `ALLOW_RULE_DESCRIPTION`：允許規則的說明
   - `DENY_RULE_DESCRIPTION`：拒絕規則的說明
   - `AGENT_PRINCIPALS_ALLOW`：您要允許的代理程式主體
   - `AGENT_PRINCIPALS_DENY`：您要拒絕的代理程式主體
   - `CEL_EXPRESSION_ALLOW`：允許規則的 CEL 運算式
   - `CEL_EXPRESSION_DENY`：拒絕規則的 CEL 運算式
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱
3. 如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### 將 UAP 繫結至目標資源

如要強制執行 UAP，請將其繫結至目標資源，例如專案或 Agent Gateway 執行個體。如果您使用 Terraform，請按照[建立包含允許規則的 UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy-allow)中的說明設定 `google_iam_projects_policy_binding` 資源。

請選擇下列其中一個選項：

### Console

儲存政策後，會發生下列情況：

- 您的政策規則會針對您政策中的主體，允許或拒絕 IAM `iap.googleapis.com/resources.egressViaIAP` 權限。

- 政策會自動繫結至所選專案。

- 此專案中的所有 Agent Gateway 執行個體都可以強制執行與該專案相關聯的任何政策。

### gcloud

如要將政策繫結至目標資源，請執行下列指令：


```sh
gcloud iam policy-bindings create BINDING_NAME \
    --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_NAME" \
    --target-resource="TARGET_RESOURCE" \
    --project=PROJECT_ID \
    --location=global
```

請替換下列項目：

- `BINDING_NAME`：您的政策繫結名稱——例如，`my-policy-binding`
- `PROJECT_ID`：您的 Google Cloud 專案 ID——例如，`my-project`
- `POLICY_NAME`：您的 UAP 名稱——例如，`my-access-policy`
- `TARGET_RESOURCE`：繫結目標的完整資源 URI，格式如下：
  - **專案**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`
  - **Agent Gateway**：`//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，`//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

    請替換下列項目：
    - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
    - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`

<br />

### REST API

如要將政策繫結至目標資源，請向
`policyBindings` 端點發出 `POST` 請求：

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
- `BINDING_NAME`：政策繫結的名稱——例如，`my-policy-binding`
- `POLICY_NAME`：您在本文件稍早建立的 UAP 名稱——例如，`my-access-policy`
- `TARGET_RESOURCE`：繫結目標的完整資源 URI，格式如下：
- **專案**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`
- **Agent Gateway**：
  `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，
  `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

  請替換下列項目：
  - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
  - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`

### 建立規則

UAP 可以包含一條或多條規則。每條規則控管一或多個代理程式主體對一或多個目標資源的存取權。

### Console

在 Google Cloud 控制台中，編輯您的 UAP 並執行下列操作：

1. 編輯您現有的規則。如要新增規則，請按一下 **Add a rule**。
2. **Rule description**：此規則的人類可讀說明
3. **Select principals**：規則管理其存取權的來源代理程式主體。主體可為下列其中之一：
   - **All agents in this project**：目前專案中存在的所有代理程式。
   - **Individual agents**：您可以選取的一或多個特定主體。代理程式由其代理程式身分定義。
   - **Custom principal set**：一或多個您可以透過輸入[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)指定的主體集。主體識別碼必須以 `principalSet://` 開頭，並參照代理程式身分。
4. **Effect**：規則的效果，可為下列其中之一：
   - **Allow**：允許主體存取資源
   - **Deny**：禁止主體存取資源
5. **Select resources**：您可以選取的一或多種目的地資源類型。資源類型包括下列各項：
   - **Registry**：在 Agent Registry 位置中註冊的所有資源
   - **Agent**：在 Agent Registry 中註冊的目的地代理程式
   -
     **MCP server**：在 Agent Registry 中註冊的目的地 MCP 伺服器。您可以使用[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)進一步控管 MCP 伺服器存取權。

     **重要事項：** 條件產生器與條件編輯器支援一部分 CEL 屬性。如要建立具完整屬性支援的條件，請使用 **Select resources** 中的 **Custom** 分頁，或使用 gcloud CLI 或 IAP REST API。
   - **Endpoint**：在 Agent Registry 中註冊的目的地端點
   -
     **Unregistered endpoint**：未在 Agent Registry 中註冊、透過外部 URL 存取的目的地端點。您可以使用[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)進一步控管未註冊端點的存取權。

### gcloud

JSON 格式檔案中的規則具有下列一般格式：

```json
{
  "description": "RULE_DESCRIPTION",
  "effect": "EFFECT",
  "principals": [
    "AGENT_PRINCIPALS"
  ],
  "operation": {
    "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
  },
  "conditions": {
    "iap.googleapis.com": {
      "expression": "CONDITION"
    }
  }
}
```

政策檔案包含下列內容：

- `RULE_DESCRIPTION`：此規則的人類可讀說明
- `EFFECT`：規則的效果，可為下列其中之一：

- `ALLOW` 允許主體存取資源

- `DENY` 禁止主體存取資源

- `CONDITION`：條件式評估為 true 或 false 的 CEL 運算式。如果運算式評估為 true，規則即生效。條件也可以包含對主體可存取的特定資源的參照：

- `destination.agent_registry`：目的地資源已在 Agent Registry 中註冊。

- `destination.unregistered`：目的地資源未註冊。它透過 URL 存取。存取權可以在條件中控管。

如要進一步了解條件，請參閱[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)。如要進一步了解條件屬性，請參閱 [CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)。

### REST API

如要使用 REST API 建立並繫結政策，請按照下列步驟操作：

1. 將 JSON 格式的政策詳細資料儲存至名為
   `agent-access-policy.json` 的檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "RULE_DESCRIPTION",
           "effect": "EFFECT",
           "principals": [
             "AGENT_PRINCIPALS"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "CONDITION"
             }
           }
         }
       ]
     }
   }
   ```

   在 `details` 欄位中新增一條或多條規則。在每條規則中，請替換下列項目：
   - `RULE_DESCRIPTION`：一條或多條[規則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#rules)
   - `EFFECT`：規則的效果，可為下列其中之一：

     - `ALLOW` 允許主體存取資源

     - `DENY` 禁止主體存取資源

   - `AGENT_PRINCIPALS`：您要授予存取權的代理程式主體。

   - `CONDITION`：條件式評估為 true 或 false 的 CEL 運算式。如果運算式評估為 true，規則即生效。條件也可以包含對主體可存取的特定資源的參照：

     - `destination.agent_registry`：目的地資源已在 Agent Registry 中註冊。
     - `destination.unregistered`：目的地資源未註冊。它透過 URL 存取。存取權可以在條件中控管。

   如要進一步了解條件，請參閱[條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#conditions)。如要進一步了解條件屬性，請參閱 [CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)。
2. 如要建立 UAP，請向
   `accessPolicies` 端點發出 `POST` 請求：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱
3. 如要將政策繫結至目標資源，請向
   `policyBindings` 端點發出 `POST` 請求：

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
   - `BINDING_NAME`：政策繫結的名稱——例如，`my-policy-binding`
   - `POLICY_NAME`：您在本文件稍早建立的 UAP 名稱——例如，`my-access-policy`
   - `TARGET_RESOURCE`：繫結目標的完整資源 URI，格式如下：
   - **專案**：`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`——例如，`//cloudresourcemanager.googleapis.com/projects/my-project`
   - **Agent Gateway**：
     `//networkservices.googleapis.com/projects/PROJECT_ID/locations/LOCATION/agentGateways/GATEWAY_NAME`——例如，
     `//networkservices.googleapis.com/projects/my-project/locations/us-central1/agentGateways/my-agent-gateway`

     請替換下列項目：
     - `LOCATION`：Agent Gateway 執行個體所在的位置——例如，`us-central1`
     - `GATEWAY_NAME`：Agent Gateway 執行個體的名稱——例如，`my-agent-gateway`


### 建立條件

條件是布林 CEL 運算式，用來決定代理程式主體對特定資源的存取權。

### Console

在 Google Cloud 控制台中，您可以按照下列步驟建立條件：

1. 在規則的 **Select resource(s)** 區段中，選取下列其中一個分頁：

   - **Standard**：在 **Standard** 分頁中，選取一或多種資源類型，然後使用條件產生器或條件編輯器建立條件。


     **重要事項：** 條件產生器與條件編輯器支援一部分 CEL 屬性。如要建立具完整屬性支援的條件，請使用 **Select resources** 中的 **Custom** 分頁，或使用 gcloud CLI 或 IAP REST API。

     <br />

   - **Custom**：在 **Custom** 分頁中，您可以使用條件編輯器建立自訂條件，在其中使用 CEL 屬性指定目的地資源與其他條件。

2. 如要將條件連同規則一起儲存，請按一下 **Save**。

### gcloud

在政策檔案中，條件決定您的代理程式主體可以存取哪些目的地資源，以及在什麼條件下存取。

條件定義在規則的 `conditions` 欄位中。例如：

```json
"conditions": {
  "iap.googleapis.com": {
    "expression": "destination.agent_registry.mcp_server.name == 'projects/my-project/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'getStatements'"
  }
}
```

如需更多資訊，請參閱[政策範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies)。

### REST API

在政策檔案中，條件決定您的代理程式主體可以存取哪些目的地資源，以及在什麼條件下存取。

條件定義在規則的 `conditions` 欄位中。例如：

```json
"conditions": {
  "iap.googleapis.com": {
    "expression": "destination.agent_registry.mcp_server.name == 'projects/my-project/locations/us-east1/mcpServers/finance-data-service' && destination.agent_registry.mcp_server.tool.name == 'getStatements'"
  }
}
```

如需更多資訊，請參閱[政策範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-policies)。

## 測試與驗證 UAP

建立並繫結政策後，請按照下列步驟驗證您的代理程式可以存取資源：

1. 從您的代理程式觸發動作，以測試 UAP 中的規則。請務必測試允許效果規則與拒絕效果規則的表現是否符合您的預期。

2. 檢查 IAP 項目的 Cloud Audit Logs，使用下列查詢篩選記錄：

   ```text
   protoPayload.metadata.iapPolicyVersion="v2"
   protoPayload.serviceName="iap.googleapis.com"
   resource.labels.project_id="PROJECT_ID"
   ```

   將 `PROJECT_ID` 替換為您的專案 ID。

   記錄項目會顯示存取決策、主體、目標與 CEL 運算式評估詳細資料。我們建議您在測試期間使用 `DRY_RUN` 模式（`iamEnforcementMode: "DRY_RUN"`，或在 Google Cloud 控制台中選取 **Audit-only**），讓政策違規不會封鎖存取。如要查詢所有治理控管的試運行違規，請參閱[稽核所有控管的試運行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)。
3. 根據稽核記錄中的評估結果調整政策規則。

4. 確認規則運作符合預期後，在 Google Cloud 控制台中選取 **Enforce policies** 以啟用主動強制執行（建立閘道時會寫入 `iamEnforcementMode: "ENFORCED"`，更新現有閘道時則會移除 `iamEnforcementMode`），或在閘道授權擴充功能中繼資料中移除 `iamEnforcementMode: "DRY_RUN"`。

## 政策範例

以下是代理程式主體互動的輸出流量政策範例：

- [代理程式對登錄庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-registry)
- [代理程式對代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-agent)
- [代理程式對 MCP 伺服器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-mcp-server)
- [代理程式對端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#agent-to-endpoint)
- [代理程式對未註冊端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#example-unregistered-endpoints)

如需建立與繫結政策的操作說明，請參閱[建立 UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#create-ag-iam-policy)。

### 建立代理程式對登錄庫 UAP

代理程式對登錄庫政策可讓您的代理程式存取專案中特定 Agent Registry 位置的所有代理程式、MCP 伺服器與端點。

### Console

如要在 Google Cloud 控制台中建立代理程式對登錄庫政策，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 在 **Policy details** 中，選取政策或建立新政策。如果您要建立新政策，請輸入政策名稱——例如 `allow-registry-access`。
4. 在 **Add Rules** 中，設定規則：
   - **Rule description**：`Allow all agents in project to access us-central1 registry`
   - **Rule effect**：**Allow**
   - **Select principals**：在 **Principal sets** 中，選取 **All agents in this project**。
   - **Select resource(s)**：選取 **Standard** \> **Registry**，並選取 `us-central1`。
5. 如要儲存規則，請按一下 **Save**。
6. 如要建立政策，請按一下 **Create**。

如要了解如何建立與繫結政策，請參閱[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#create-ag-iam-policy)。

### gcloud

下列政策範例顯示一條 UAP 規則，允許專案中的所有代理程式存取特定登錄庫中的所有目的地資源：

```json
[
  {
    "description": "Allow all agents in project 9876543210 to access all destination resources in the us-central1 registry",
    "effect": "ALLOW",
    "principals": [
      "principalSet://agents.global.org-123456789012.system.id.goog/attribute.platformContainer/aiplatform/projects/9876543210"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.is_registered == true && destination.agent_registry.location == 'us-central1'"
      }
    }
  }
]
```

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### REST API

如要建立 UAP，允許專案中的所有代理程式存取特定登錄庫中的所有目的地資源，請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow all agents in project 9876543210 to access all destination resources in the us-central1 registry",
           "effect": "ALLOW",
           "principals": [
             "principalSet://agents.global.org-123456789012.system.id.goog/attribute.platformContainer/aiplatform/projects/9876543210"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.is_registered == true && destination.agent_registry.location == 'us-central1'"
             }
           }
         }
       ]
     }
   }
   ```
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

#### 代理程式對登錄庫 CEL 屬性

下表說明您可以在代理程式對登錄庫規則條件中使用的 CEL 屬性：
屬性 詳細資料 `destination.is_registered` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.resource_type` 值類型 String 支援的值 `'AGENT'`、`'ENDPOINT'`、`'MCP_SERVER'`、`'SKILL'` 支援的運算 `==`、`!=`、`in` `destination.agent_registry.location` 值類型 String 支援的值 Google Cloud 位置 ID（例如 `'global'`、`'us-central1'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.project_id` 值類型 String 支援的值 Google Cloud 專案 ID 支援的運算 `==`、`!=`、`in`

### 建立代理程式對代理程式輸出流量 UAP

代理程式對代理程式政策允許來源代理程式呼叫在 Agent Registry 中註冊的目標代理程式。

### Console

如要在 Google Cloud 控制台中建立代理程式對代理程式政策，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 在 **Policy details** 中，選取政策或建立新政策。如果您要建立新政策，請輸入政策名稱——例如 `allow-orchestrator-to-support-agent`。
4. 在 **Add Rules** 中，設定規則：
   - **Rule description**：`Allow orchestrator agent to invoke customer-support agent`
   - **Rule effect**：**Allow**
   - **Select principals**：選取 **Specific agents**，並選取 `orchestrator-agent`。
   - **Select resource(s)**：選取 **Standard** \> **Agent**，並選取 `customer-support-agent`。
5. 如要儲存規則，請按一下 **Save**。
6. 如要建立政策，請按一下 **Create**。

當您按一下 **Create** 時，IAM 會自動將政策繫結至所選專案。

### gcloud

下列政策範例顯示一條 IAM 允許規則，允許協調器代理程式呼叫在 Agent Registry 中註冊的特定子代理程式：

```json
[
  {
    "description": "Allow orchestrator agent to invoke customer-support agent",
    "effect": "ALLOW",
    "principals": [
      "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/orchestrator-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.agent.name == 'projects/9876543210/locations/us-central1/agents/customer-support-agent'"
      }
    }
  }
]
```

如要使用 gcloud CLI 建立並繫結政策，請參閱
[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy)。

### REST API

如要建立 IAM 政策，其中包含允許協調器代理程式呼叫在 Agent Registry 中註冊的特定子代理程式的允許規則，請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow orchestrator agent to invoke customer-support agent",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/orchestrator-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.agent.name == 'projects/9876543210/locations/us-central1/agents/customer-support-agent'"
             }
           }
         }
       ]
     }
   }
   ```
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

#### 代理程式對代理程式 CEL 屬性

下表說明您可以在代理程式對代理程式政策條件中使用的 CEL 屬性：
屬性 詳細資料 `destination.agent_registry.agent.name` 值類型 String 支援的值 Agent 資源名稱（`projects/PROJECT_ID/locations/LOCATION/agents/AGENT_NAME`） 支援的運算 `==`、`!=`、`in`

### 建立代理程式對 MCP 伺服器輸出流量 UAP

代理程式對 MCP 伺服器輸出流量政策控管代理程式對 Model Context Protocol（MCP）伺服器上特定工具或註解的存取權。

### Console

如要在 Google Cloud 控制台中建立代理程式對 MCP 伺服器政策，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 在 **Policy details** 中，選取政策或建立新政策。如果您要建立新政策，請輸入政策名稱——例如 `allow-github-read-only`。
4. 在 **Add Rules** 中，設定規則：
   - **Rule description**：`Allow read-only access to GitHubTool on MCP server`
   - **Rule effect**：**Allow**
   - **Select principals**：選取代理程式主體——例如 `my-ae-agent`。
   - **Select resource(s)**：選取 **Custom** 分頁。
   - **Conditions**：在條件編輯器中，輸入：

     ```text
     destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true
     ```
5. 如要儲存規則，請按一下 **Save**。
6. 如要建立政策，請按一下 **Create**。

當您按一下 **Create** 時，IAM 會自動將政策繫結至所選專案。

### gcloud

下列政策範例顯示一條 IAM 允許規則，允許採 Workload Identity Federation 格式的代理程式主體對名為 `GitHubTool` 的工具進行唯讀存取：

```json
[
  {
    "description": "Allow read-only access to GitHubTool on MCP server",
    "effect": "ALLOW",
    "principals": [
      "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true"
      }
    }
  }
]
```

請替換下列項目：

- `POOL_ID`：workload identity pool ID。請依您的集區類型，依下列格式設定 ID：
- **Google 代管集區：** `PROJECT_ID.svc.id.goog`
- **自行管理集區：** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`

如要使用 gcloud CLI 建立並繫結政策，請參閱
[建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy)。

### REST API

如要建立 IAM 存取政策，允許使用 Workload Identity Federation 的代理程式對名為 `GitHubTool` 的工具進行唯讀存取，請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow read-only access to GitHubTool on MCP server",
           "effect": "ALLOW",
           "principals": [
             "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.mcp_server.tool.name == 'GitHubTool' && destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true"
             }
           }
         }
       ]
     }
   }
   ```
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `POOL_ID`：workload identity pool ID。請依您的集區類型，依下列格式設定 ID：
   - **Google 代管集區：** `PROJECT_ID.svc.id.goog`
   - **自行管理集區：** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

如要使用 REST API 建立並繫結政策，請參閱
[建立 UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt#create-ag-iam-policy)。

#### 代理程式對 MCP CEL 屬性

下表說明您可以在代理程式對 MCP 伺服器政策條件中使用的 CEL 屬性：
屬性 詳細資料 `destination.agent_registry.mcp_server.name` 值類型 String 支援的值 MCP 伺服器資源名稱（`projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_NAME`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.method` 值類型 String 支援的值 MCP 方法名稱（例如 `'tools'`、`'prompts'`、`'resources'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.tool.name` 值類型 String 支援的值 工具名稱（例如 `'search_code'`、`'execute'`） 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.tool.annotations.read_only_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.destructive_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.idempotent_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.tool.annotations.open_world_hint` 值類型 Boolean 支援的值 `true`、`false` 支援的運算 `==`、`!=` `destination.agent_registry.mcp_server.prompt.name` 值類型 String 支援的值 提示詞名稱 支援的運算 `==`、`!=`、`in` `destination.agent_registry.mcp_server.resource.name` 值類型 String 支援的值 資源名稱 支援的運算 `==`、`!=`、`in`

### 建立代理程式對端點輸出流量 UAP

代理程式對端點輸出流量政策允許代理程式存取 Agent Registry 中已註冊的服務端點。

### Console

如要在 Google Cloud 控制台中建立代理程式對端點政策，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 在 **Policy details** 中，選取政策或建立新政策。如果您要建立新政策，請輸入政策名稱——例如 `allow-translator-to-endpoint`。
4. 在 **Add Rules** 中，設定規則：
   - **Rule description**：`Allow translator agent to access translation endpoint`
   - **Rule effect**：**Allow**
   - **Select principals**：選取 **Specific agents**，並選取 `translator-agent`。
   - **Select resource(s)**：選取 **Custom** 分頁。
   - **Conditions**：在條件編輯器中，輸入：

     ```text
     destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'
     ```
5. 如要儲存規則，請按一下 **Save**。
6. 如要建立政策，請按一下 **Create**。

當您按一下 **Create** 時，IAM 會自動將政策繫結至所選專案。

### gcloud

下列範例顯示一條 IAM 允許政策，允許代理程式存取已註冊的服務端點：

```json
[
  {
    "description": "Allow translator agent access to registered translation endpoint",
    "effect": "ALLOW",
    "principals": [
      "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/translator-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'"
      }
    }
  }
]
```

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### REST API

如要建立 IAM 允許政策，允許代理程式存取已註冊的服務端點，請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow translator agent access to registered translation endpoint",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-123456789012.system.id.goog/resources/aiplatform/projects/9876543210/locations/us-central1/reasoningEngines/translator-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "destination.agent_registry.endpoint.name == 'projects/9876543210/locations/us-central1/endpoints/translation-service'"
             }
           }
         }
       ]
     }
   }
   ```
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

#### 代理程式對端點 CEL 屬性

下表說明您可以在代理程式對端點政策條件中使用的 CEL 屬性：
屬性 詳細資料 `destination.agent_registry.endpoint.name` 值類型 String 支援的值 端點資源名稱（`projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_NAME`） 支援的運算 `==`、`!=`、`in`

### 建立代理程式對未註冊端點 UAP

代理程式對未註冊端點政策允許代理程式存取未在 Agent Registry 中註冊的外部第三方 API 與端點。

> [!CAUTION]
> **注意：** 不要在正式環境中使用萬用字元或未錨定的輸出流量規則：
>
> - **將每條未註冊允許規則的範圍限定於明確的網域允許清單**：絕對不要在未限制 `destination.unregistered.host` 的情況下允許 `destination.is_registered == false`。優先使用確切的主機名稱清單（`destination.unregistered.host in
>   ['api.example-ocr.com', 'ocr.example-ocr.com']`）。如果您使用 `endsWith()` 比對子網域，請務必包含開頭的句點並明確檢查頂層網域——例如 `(destination.unregistered.host == 'example-ocr.com' ||
>   destination.unregistered.host.endsWith('.example-ocr.com'))`——讓 `untrusted-example-ocr.com` 等相似網域不會符合。
> - **將路徑前置字元錨定於斜線邊界**：請檢查 `(destination.unregistered.path == '/v2/process' ||
>   destination.unregistered.path.startsWith('/v2/process/'))`，而不是未錨定的 `startsWith('/v2/process')`，後者也會符合 `/v2/process-admin` 等同層路徑。
> - **不要對 `destination.is_registered == false` 建立全面性的 `DENY` 規則**：當沒有 `ALLOW` 規則符合時，Agent Gateway 本來就會強制執行預設拒絕，而明確的全面性 `DENY` 規則會覆寫 `ALLOW` 規則，並封鎖 `telemetry.mtls.googleapis.com` 等必要的執行階段遙測。

### Console

如要在 Google Cloud 控制台中建立具備限定範圍網域允許清單的代理程式對未註冊端點政策，請按照下列步驟操作：

1.
   在 Google Cloud 控制台中，前往 **Policies** 頁面：


   [前往 Policies](https://console.cloud.google.com/agent-platform/policies/iam)
2. 在專案選取器中，選取包含將使用此 UAP 的代理程式閘道的專案。
3. 在 **Policy details** 中，選取政策或建立新政策。如果您要建立新政策，請輸入政策名稱——例如 `allow-ocr-api-access`。
4. 在 **Add Rules** 中，設定規則：
   - **Rule description**：`Allow POST access to scoped OCR domain allowlist`
   - **Rule effect**：**Allow**
   - **Select principals**：選取代理程式主體（例如 `my-ae-agent`）。
   - **Select resource(s)**：選取 **Custom** 分頁。
   - **Conditions**：在條件編輯器中，輸入：

     ```text
     (destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')
     ```
5. 如要儲存規則，請按一下 **Save**。
6. 如要建立政策，請按一下 **Create**。

當您按一下 **Create** 時，IAM 會自動將政策繫結至所選專案。

### gcloud

下列範例顯示一條 UAP，允許代理程式僅能將 `POST` 請求傳送至 `/v2/process` 路徑下的明確網域允許清單（`api.example-ocr.com` 與 `ocr.example-ocr.com`）：

```json
[
  {
    "description": "Allow POST access to scoped OCR domain allowlist",
    "effect": "ALLOW",
    "principals": [
      "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
    ],
    "operation": {
      "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
    },
    "conditions": {
      "iap.googleapis.com": {
        "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')"
      }
    }
  }
]
```

請替換下列項目：

- `POOL_ID`：workload identity pool ID。請依您的集區類型，依下列格式設定 ID：
- **Google 代管集區：** `PROJECT_ID.svc.id.goog`
- **自行管理集區：** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

### REST API

如要建立 UAP，允許代理程式僅能將 `POST` 請求傳送至 `/v2/process` 路徑下的明確網域允許清單（`api.example-ocr.com` 與 `ocr.example-ocr.com`），請按照下列步驟操作：

1. 將下列內容儲存至名為
   `agent-access-policy.json` 的 JSON 格式政策檔案：

   ```json
   {
     "details": {
       "rules": [
         {
           "description": "Allow POST access to scoped OCR domain allowlist",
           "effect": "ALLOW",
           "principals": [
             "principal://iam.googleapis.com/projects/9876543210/locations/global/workloadIdentityPools/POOL_ID/subject/ns/default/sa/my-ae-agent"
           ],
           "operation": {
             "permissions": ["iap.googleapis.com/resources.egressViaIAP"]
           },
           "conditions": {
             "iap.googleapis.com": {
               "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['api.example-ocr.com', 'ocr.example-ocr.com']) && ((destination.unregistered.path == '/v2/process') || destination.unregistered.path.startsWith('/v2/process/')) && (destination.unregistered.method == 'POST')"
             }
           }
         }
       ]
     }
   }
   ```
2. 如要建立政策，請執行下列 `curl` 指令：

   ```sh
   curl -X POST \
   "https://iam.googleapis.com/v3beta/projects/PROJECT_ID/locations/global/accessPolicies?accessPolicyId=POLICY_NAME" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json" \
   -d @agent-access-policy.json
   ```

   請替換下列項目：
   - `POOL_ID`：workload identity pool ID。請依您的集區類型，依下列格式設定 ID：
   - **Google 代管集區：** `PROJECT_ID.svc.id.goog`
   - **自行管理集區：** `POOL_NAME.global.POOL_HOST_PROJECT_NUMBER.workload.id.goog`
   - `PROJECT_ID`：專案 ID
   - `POLICY_NAME`：政策名稱

如要啟用政策，請[將 UAP 繫結至目標資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap#bind-uap)。

#### 代理程式對未註冊端點 CEL 屬性

下表說明您可以在代理程式對未註冊端點政策條件中使用的 CEL 屬性：
屬性 詳細資料 `destination.unregistered.host` 值類型 String 支援的值 主機名稱（例如 `'google.com'`、`'example.com'`） 支援的運算 `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` `destination.unregistered.path` 值類型 String 支援的值 請求路徑（例如 `'/admin'`、`'/api/v1'`） 支援的運算 `==`、`!=`、`in`、`.startsWith()`、`.endsWith()`、`.contains()` `destination.unregistered.method` 值類型 String 支援的值 HTTP 方法（例如 `'get'`、`'post'`、`'put'`、`'delete'`） 支援的運算 `==`、`!=`、`in`

> [!NOTE]
> **注意：** `startsWith()`、`endsWith()`
> 和 `contains()` 函式（或 `STARTS_WITH`、
> `ENDS_WITH` 和 `CONTAINS`）僅支援
> `destination.unregistered.host` 和
> `destination.unregistered.path` 屬性。其他屬性不
> 支援這些字串函式。

## 後續步驟

- [UAP 的 CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
- [管理 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/manage-iam-policies-uap.md.txt)
- [稽核所有控管的試運行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report.md.txt)
- [疑難排解 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-iam-policies-uap.md.txt)

總覽

### [Agent Gateway 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt)


了解 Agent Gateway 的總覽。

指南

### [設定內容與業務政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-semantic-governance.md.txt)


了解如何設定內容與業務政策。

指南

### [測試政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-agent-gateway.md.txt#config-agent-to-anywhere)


了解如何測試政策。
