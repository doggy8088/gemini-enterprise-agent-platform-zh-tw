---
title: "MCP 伺服器 OAuth"
original_title: "MCP Server OAuth"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/mcp-server-oauth"
lastmod: "2026-12-04T00:47:42+00:00"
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

當代理程式呼叫已在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 註冊的 Model Context Protocol (MCP) 伺服器，且該伺服器會代表個別使用者存取資料時，您可以將透過 [Agent Identity auth manager](https://docs.cloud.google.com/iam/docs/agent-identity-overview.md.txt#agent-auth-manager) 進行的三方 OAuth (3LO)，與透過 [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/agent-gateway-overview.md.txt) 及 [Identity and Access Management (IAM) Unified Access Policies (UAPs)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt#uaps) 進行的輸出治理結合使用。

> [!NOTE]
> **注意：**Agent Gateway UAP 與 Agent Identity auth manager 目前為 Preview 版。Agent Registry 繫結（`gcloud agent-registry bindings`）與 IAM 存取政策（`gcloud iam access-policies`）已正式推出 (GA)。

本文件說明工作負載輸出授權與使用者委派的三方 OAuth 驗證如何協同運作，以及如何為已透過三方 OAuth 驗證的 MCP 伺服器設定 IAM UAP。

## 三方 OAuth 驗證與輸出治理如何協同運作

當部署在 Gemini Enterprise Agent Platform 上 Agent Runtime 的代理程式，代表終端使用者呼叫已註冊的 MCP 伺服器時，請求會經過兩個各自獨立的安全層：

1. **Agent Gateway 的工作負載授權**：您的代理程式會透過相互 TLS (mTLS)，向 Agent Gateway 出示其密碼編譯工作負載身分（`principal://agents.global.org-...`）。Identity-Aware Proxy (IAP) 會評估您的 UAP（`iap.googleapis.com/resources.egressViaIAP`），驗證該代理程式身分是否有權連線到已註冊的 MCP 伺服器，並呼叫所要求的 MCP 方法或工具。

2. **MCP 伺服器的使用者委派驗證**：Agent Development Kit (ADK) 會解析 MCP 伺服器在 Agent Registry 中的輸出端 `auth_provider_binding`，並使用 Agent Identity auth manager（`GcpAuthProvider`）管理終端使用者的 OAuth 2.0 授權碼流程。使用者授予同意後，auth manager 會將使用者的 OAuth token 儲存在 Google 代管的憑證保存庫中，而 ADK 會將使用者的 bearer token 附加到輸出的 MCP 工具呼叫上。

## 事前準備

在為已註冊的 MCP 伺服器設定三方 OAuth 驗證與輸出治理之前，請先完成下列先決條件：

1. 如果您打算使用 UAP 強制執行輸出政策，請關閉 **Disable binding access policy to resource**（`constraints/iam.managed.disableAccessPolicyBindings`）機構政策限制條件的強制執行。操作說明請參閱[使用布林規則更新政策](https://docs.cloud.google.com/organization-policy/apply-policies.md.txt#boolean_constraints)。

2. 在您的 Google Cloud 專案中啟用所需的 API：

   ```sh
   gcloud services enable \
       agentidentity.googleapis.com \
       agentregistry.googleapis.com \
       iam.googleapis.com \
       iap.googleapis.com \
       networkservices.googleapis.com \
       --project=PROJECT_ID
   ```

   請將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。
3. [在 Agent Registry 中註冊您的 MCP 伺服器](https://docs.cloud.google.com/agent-registry/register-mcp-servers.md.txt)，並記錄其資源 ID（`MCP_SERVER_ID`）與統一資源名稱 (URN，`TARGET_MCP_URN`)。

4. 部署或佈建已啟用 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt) 的代理程式，並記錄其代理程式資源 ID（`ENGINE_ID`）。

5. 在代理程式環境中安裝或升級 ADK，並加入 Agent Identity 與 MCP 附加功能：

   ```sh
   pip install --upgrade "google-adk[agent-identity,mcp]>=1.29.0"
   ```

### 所需角色

若要取得為 Agent Registry MCP 伺服器設定三方 OAuth 驗證與輸出治理所需的權限，請要求管理員授予您下列 IAM 角色：

- 建立及管理三方 OAuth 驗證提供者：[Agent Identity Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity.md.txt#agentidentity.admin)（`roles/agentidentity.admin`），套用於專案
- 在執行階段從驗證提供者擷取終端使用者 OAuth 憑證（授予代理程式的工作負載身分）：
  - [Agent Identity User](https://docs.cloud.google.com/iam/docs/roles-permissions/agentidentity.md.txt#agentidentity.user)（`roles/agentidentity.user`），套用於驗證提供者或專案
  - [Service Usage Consumer](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageConsumer)（`roles/serviceusage.serviceUsageConsumer`），套用於專案
- 建立及管理 Agent Registry 驗證提供者繫結：[Agent Registry Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry.md.txt#agentregistry.admin)（`roles/agentregistry.admin`），套用於專案
- 在執行階段探索 MCP 伺服器並解析繫結（授予代理程式的工作負載身分）：[Agent Registry Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry.md.txt#agentregistry.viewer)（`roles/agentregistry.viewer`），套用於專案
- 建立及繫結 IAM UAP：
  - [Access Policy Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.accessPolicyAdmin)（`roles/iam.accessPolicyAdmin`），套用於目標專案
  - [Project IAM Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager.md.txt#resourcemanager.projectIamAdmin)（`roles/resourcemanager.projectIamAdmin`），套用於目標專案

如需瞭解授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

## 步驟 1：建立三方 OAuth 驗證提供者

請在 Agent Identity auth manager 中建立三方 OAuth 驗證提供者，以便儲存您的 OAuth 2.0 用戶端憑證並仲介授權碼交換，並授予代理程式的工作負載身分（`principal://agents.global.org-...`）Agent Identity User（`roles/agentidentity.user`）、Service Usage Consumer（`roles/serviceusage.serviceUsageConsumer`）與 Agent Registry Viewer（`roles/agentregistry.viewer`）角色。

> [!CAUTION]
> **警告：**請為驗證提供者、已註冊的 MCP 伺服器與 Agent Registry 用戶端使用相同的區域位置。驗證提供者不支援 `global` 位置。如果位置不相符，建立繫結會失敗，並顯示 `Location of auth provider does not match location of binding`。

如需註冊 OAuth 回呼 URI、建立三方 OAuth 驗證提供者（`gcloud agent-identity auth-providers create`），以及將執行階段角色授予代理程式工作負載身分的逐步操作說明，請參閱《使用 auth manager 透過三方 OAuth 進行驗證》中的[建立三方驗證提供者](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2.md.txt#create-connector)。

## 步驟 2：將三方 OAuth 驗證提供者繫結至已註冊的 MCP 伺服器

請在 Agent Registry 中建立輸出端 [binding](https://docs.cloud.google.com/agent-registry/component-lifecycle-and-discovery.md.txt#bindings)，將已註冊的 MCP 伺服器（`--target-identifier`）連結至三方 OAuth 驗證提供者（`--auth-provider-binding`）、所需的 OAuth 2.0 範圍（`--auth-provider-binding-scopes`），以及同意後的重新導向 URI（`--auth-provider-binding-continue-uri`）。當代理程式從 Agent Registry 擷取 MCP 工具組時，ADK 會自動偵測此繫結，不需要在代理程式程式碼中寫死驗證提供者 ID。

如需完整的 `gcloud agent-registry bindings create` 與 Terraform（`google_agent_registry_binding`）操作說明，請參閱[代表使用者存取工具](https://docs.cloud.google.com/agent-registry/authenticate-toolsets.md.txt#user-delegated-access)與[建立驗證提供者繫結](https://docs.cloud.google.com/agent-registry/manage-bindings.md.txt#auth-provider)。

## 步驟 3：使用 UAP 授權輸出的 MCP 伺服器呼叫

當代理程式透過 Agent Gateway 轉送輸出流量，且 `iapPolicyVersion` 設為 `V2` 時，IAP 預設會封鎖輸出呼叫，直到您繫結授予 `iap.googleapis.com/resources.egressViaIAP` 權限的 IAM UAP 為止。

對於已透過三方 OAuth 驗證的 MCP 伺服器，請設定 UAP 以授權下列項目：

- **已註冊的 MCP 伺服器存取**：允許代理程式的工作負載身分連線到已註冊的 MCP 伺服器（`destination.agent_registry.mcp_server.name`）。您可以選擇將條件限定為唯讀工具（`destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true`），或明確列出工具名稱（`destination.agent_registry.mcp_server.tool.name in [...]`）。

- **控制平面 API 存取**：如果所有輸出代理程式流量都透過 Agent Gateway 轉送，請允許代理程式的工作負載身分連線到 `agentregistry.googleapis.com`、`agentidentity.googleapis.com` 與 `agentidentitycredentials.googleapis.com`，以便 ADK 在執行階段解析 MCP 繫結並擷取三方 OAuth token。

下列範例會建立並繫結專案範圍的 UAP，允許特定代理程式呼叫已註冊 MCP 伺服器上的唯讀工具，並連線到所需的 Agent Identity 與 Agent Registry 控制平面網域：

### gcloud

1. 在代管 Agent Gateway 的專案中建立 UAP：

   ```sh
   gcloud iam access-policies create POLICY_ID \
       --project=PROJECT_ID \
       --location=global \
       --display-name="Allow 3LO MCP server egress" \
       --details-rules='[
         {
           "description": "Allow agent to call read-only tools on the registered 3LO MCP server",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "title": "Allow registered MCP server read-only tools",
               "expression": "(destination.is_registered == true) && (destination.agent_registry.mcp_server.name == '\''projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_ID'\'') && ((destination.agent_registry.mcp_server.method != '\''tools/call'\'') || (destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true))"
             }
           }
         },
         {
           "description": "Allow agent to reach Agent Registry and Agent Identity token endpoints",
           "effect": "ALLOW",
           "principals": [
             "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
           ],
           "operation": {
             "permissions": [
               "iap.googleapis.com/resources.egressViaIAP"
             ]
           },
           "conditions": {
             "iap.googleapis.com": {
               "title": "Scoped allowlist for registry and 3LO token broker APIs",
               "expression": "(destination.is_registered == false) && (destination.unregistered.host in ['\''agentregistry.googleapis.com'\'', '\''agentidentity.googleapis.com'\'', '\''agentidentitycredentials.googleapis.com'\''])"
             }
           }
         }
       ]'
   ```
2. 將 UAP 繫結至代管 Agent Gateway 的專案：

   ```sh
   gcloud iam policy-bindings create POLICY_BINDING_ID \
       --project=PROJECT_ID \
       --location=global \
       --policy-kind=ACCESS \
       --target-resource="//cloudresourcemanager.googleapis.com/projects/PROJECT_ID" \
       --policy="projects/PROJECT_ID/locations/global/accessPolicies/POLICY_ID"
   ```

### Terraform

若要以宣告式方式建立 UAP 並將其繫結至代管 Agent Gateway 的專案，請設定 `google_iam_project_access_policy` 與 `google_iam_projects_policy_binding` 資源：

```terraform
resource "google_iam_project_access_policy" "mcp_3lo_egress_policy" {
  project          = "PROJECT_ID"
  location         = "global"
  access_policy_id = "POLICY_ID"
  display_name     = "Allow 3LO MCP server egress"

  details {
    rules {
      description = "Allow agent to call read-only tools on the registered 3LO MCP server"
      effect      = "ALLOW"

      principals = [
        "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
      ]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == true) && (destination.agent_registry.mcp_server.name == 'projects/PROJECT_ID/locations/LOCATION/mcpServers/MCP_SERVER_ID') && ((destination.agent_registry.mcp_server.method != 'tools/call') || (destination.agent_registry.mcp_server.tool.annotations.read_only_hint == true))"
      }
    }

    rules {
      description = "Allow agent to reach Agent Registry and Agent Identity token endpoints"
      effect      = "ALLOW"

      principals = [
        "principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/ENGINE_ID"
      ]

      operation {
        permissions = ["iap.googleapis.com/resources.egressViaIAP"]
      }

      conditions {
        service    = "iap.googleapis.com"
        expression = "(destination.is_registered == false) && (destination.unregistered.host in ['agentregistry.googleapis.com', 'agentidentity.googleapis.com', 'agentidentitycredentials.googleapis.com'])"
      }
    }
  }
}

resource "google_iam_projects_policy_binding" "mcp_3lo_egress_binding" {
  project           = "PROJECT_ID"
  location          = "global"
  policy_binding_id = "POLICY_BINDING_ID"
  policy_kind       = "ACCESS"
  policy            = "projects/PROJECT_ID/locations/global/accessPolicies/${google_iam_project_access_policy.mcp_3lo_egress_policy.access_policy_id}"

  target {
    resource = "//cloudresourcemanager.googleapis.com/projects/PROJECT_ID"
  }
}
```

請替換下列項目：

- `POLICY_ID`：UAP 的專屬 ID，例如 `mcp-3lo-egress-policy`。
- `POLICY_BINDING_ID`：政策繫結的專屬 ID，例如 `mcp-3lo-egress-binding`。
- `PROJECT_ID`：設定 Agent Gateway 與 MCP 伺服器的專案 ID。
- `ORGANIZATION_ID`：您的 Google Cloud 機構 ID。
- `PROJECT_NUMBER`：部署代理程式的專案編號。
- `LOCATION`：部署代理程式與 MCP 伺服器的區域，例如 `us-central1`。
- `ENGINE_ID`：已部署推理引擎代理程式的資源 ID。
- `MCP_SERVER_ID`：Agent Registry 中已註冊 MCP 伺服器的資源 ID。在 `destination.agent_registry.mcp_server.name` 中，`projects/` 之前請勿加上前置斜線。

## 步驟 4：解析 MCP 工具組並完成三方 OAuth 同意流程

設定三方 OAuth 驗證提供者、Agent Registry 繫結與 UAP 後，請在 ADK 中使用 `AgentRegistry` 用戶端，搭配 `continue_uri` 擷取 MCP 工具組，並在 `AdkApp` 包裝函式的 `set_up()` 方法中註冊 `GcpAuthProvider()`，以便在已部署的容器啟動時初始化該提供者：

```python
import os
from agentplatform.frameworks import AdkApp
from google.adk.agents import Agent
from google.adk.auth.credential_manager import CredentialManager
from google.adk.integrations.agent_identity import GcpAuthProvider
from google.adk.integrations.agent_registry import AgentRegistry

PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "LOCATION")

registry = AgentRegistry(project_id=PROJECT_ID, location=LOCATION)
mcp_toolset = registry.get_mcp_toolset(
    mcp_server_name=f"projects/{PROJECT_ID}/locations/{LOCATION}/mcpServers/MCP_SERVER_ID",
    continue_uri="CONTINUE_URI",
)

root_agent = Agent(
    name="mcp_3lo_agent",
    model="gemini-2.5-flash",
    instruction="Use the registered MCP tools to assist the user.",
    tools=[mcp_toolset],
)


class AuthenticatedAdkApp(AdkApp):

  def set_up(self):
    CredentialManager.register_auth_provider(GcpAuthProvider())
    super().set_up()


app = AuthenticatedAdkApp(agent=root_agent)
```

請替換下列項目：

- `LOCATION`：驗證提供者與 MCP 伺服器的區域位置，例如 `us-central1`。
- `MCP_SERVER_ID`：Agent Registry 中已註冊 MCP 伺服器的資源 ID。
- `CONTINUE_URI`：使用者授予同意後重新導向的 HTTPS 驗證端點。

當使用者查詢觸發需要三方 OAuth 同意的 MCP 工具，且 Agent Identity 保存庫中沒有該使用者的有效 token 時，您的用戶端應用程式會完成三步驟同意交接：

1. **攔截 `adk_request_credential`**：記錄傳回的 `adk_request_credential` 函式呼叫中的 `consent_nonce`、`auth_config` 與函式呼叫 `id`，並將使用者瀏覽器重新導向至 `auth_uri`。
2. **在 `continue_uri` 完成憑證設定**：當 `/oauthcallback` 端點將使用者重新導向至您的 `continue_uri` 時，請驗證使用者工作階段，並使用 `userId`、`userIdValidationState` 與 `consentNonce` 呼叫 `credentials:finalize` 端點。
3. **繼續代理程式對話**：傳送 `FunctionResponse`，其中 `name="adk_request_credential"`，並包含原始函式呼叫的 `id` 與已儲存的 `auth_config`，以便代理程式擷取已完成設定的三方 OAuth 存取 token，並透過 Agent Gateway 呼叫 MCP 工具。

如需完整的程式碼範例，請參閱[在 ADK 程式碼中解析繫結](https://docs.cloud.google.com/agent-registry/authenticate-toolsets.md.txt#bindings-in-code)與[更新用戶端應用程式](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2.md.txt#update-client)。

## 後續步驟

- [使用 auth manager 透過三方 OAuth 進行驗證](https://docs.cloud.google.com/iam/docs/auth-with-3lo-v2.md.txt)

- [在 Agent Registry 中向工具與資源進行驗證](https://docs.cloud.google.com/agent-registry/authenticate-toolsets.md.txt)

- [建立 IAM UAP](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies-uap.md.txt)

- [UAP 的 CEL 屬性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/cel-attributes-uap.md.txt)
