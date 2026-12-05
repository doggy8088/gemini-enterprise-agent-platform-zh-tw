---
title: "共用代理程式"
original_title: "Share an agent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/share-agent"
lastmod: "2026-12-04T21:26:23+00:00"
---

本頁說明如何透過授予 Identity and Access Management (IAM) 權限給使用者或服務帳戶，來共用專案中的單一代理程式。

若要共用代理程式，您需要在特定的代理程式資源上授予 `aiplatform.reasoningEngines.query` 權限。

## 何時共用代理程式

共用代理程式可讓多位使用者或自動化系統查詢該代理程式。常見的共用情境包括：

- **協作**：與團隊或組織中的其他成員共用代理程式，讓他們用於各自的工作。
- **應用程式整合**：授予服務帳戶存取權，讓自訂應用程式（例如內部聊天機器人或客戶支援入口網站）能呼叫代理程式，處理特定的使用者請求。
- **代理程式對代理程式通訊**：在多代理程式系統中，一個代理程式可能需要呼叫另一個代理程式來取得資訊，或委派子任務。
- **資訊存取**：透過對話式介面讓使用者以受控方式存取資料，而不直接授予底層資料來源的存取權。例如，將連接到知識庫（例如 HR 政策或技術文件）的代理程式與所有員工共用。

## 事前準備

1. 找出您要共用的代理程式。您需要該代理程式的專案 ID 與推理引擎 ID。
2. 找出您要授予存取權的使用者或服務帳戶。

## 步驟 1：建立自訂角色

為了遵循最小權限原則，請建立一個僅包含 `aiplatform.reasoningEngines.query` 權限的自訂角色。

### gcloud

若要在專案中建立自訂角色，請執行下列指令：

```sh
gcloud iam roles create ROLE_ID  --project=PROJECT_ID \
  --title="ROLE_TITLE" \
  --description="ROLE_DESCRIPTION" \
  --permissions=aiplatform.reasoningEngines.query
```

或者，若要為整個組織建立角色：

```sh
gcloud iam roles create ROLE_ID --organization=ORGANIZATION_ID \
  --title="ROLE_TITLE" \
  --description="ROLE_DESCRIPTION" \
  --permissions=aiplatform.reasoningEngines.query
```

請替換下列值：

- `ROLE_ID`：角色的 ID，例如 `agentUser`。
- `ROLE_TITLE`：角色的標題，例如 `Agent Runtime user`。
- `ROLE_DESCRIPTION`：角色的簡短說明，例如 `Allows querying agents`。
- `PROJECT_ID`：專案 ID。
- `ORGANIZATION_ID`：組織 ID。

### Terraform

若要使用 Terraform 建立自訂角色，請使用 `google_project_iam_custom_role` 資源：

```tf
resource "google_project_iam_custom_role" "reasoning_engine_query" {
role_id     = "ROLE_ID"
title       = "ROLE_TITLE"
project     = "PROJECT_ID"
permissions = ["aiplatform.reasoningEngines.query"]
}
```

請替換下列值：

- `ROLE_ID`：角色的 ID，例如 `agentUser`。
- `ROLE_TITLE`：角色的標題，例如 `Agent Runtime user`。
- `PROJECT_ID`：專案 ID。

自訂角色的名稱將會是 `projects/PROJECT_ID/roles/ROLE_ID` 或
`organizations/ORGANIZATION_ID/roles/ROLE_ID`。

## 步驟 2：在代理程式上授予角色

建立角色後，將該角色繫結到代理程式，並指定要授予權限的使用者或服務帳戶。

### Python

若要使用 Python 授予角色，請使用 `google-cloud-aiplatform` 程式庫：

```py
from google.cloud.aiplatform_v1 import ReasoningEngineServiceClient
from google.api_core.client_options import ClientOptions

# Initialize the client
client = ReasoningEngineServiceClient(
  client_options=ClientOptions(api_endpoint="LOCATION-aiplatform.googleapis.com")
)

# Define the resource path
resource = "projects/PROJECT_ID/locations/LOCATION/reasoningEngines/REASONING_ENGINE_ID"

# Get the current IAM policy and add the new binding
policy = client.get_iam_policy(request={"resource": resource})
binding = policy.bindings.add()
binding.role = "projects/PROJECT_ID/roles/ROLE_ID"
binding.members.append("USER_OR_SA")

# Update the IAM policy on the resource
client.set_iam_policy(request={"resource": resource, "policy": policy})
```

請替換下列值：

- `LOCATION`：代理程式部署所在的區域，例如 `us-central1`。
- `PROJECT_ID`：專案 ID。
- `REASONING_ENGINE_ID`：代理程式的推理引擎 ID。
- `ROLE_ID`：角色的 ID，例如 `agentUser`。
- `USER_OR_SA`：使用者電子郵件或服務帳戶，例如 `user:someone@example.com` 或 `serviceAccount:my-sa@my-project.iam.gserviceaccount.com`。

### Terraform

若要使用 Terraform 授予角色，請使用 `google_vertex_ai_reasoning_engine_iam_member` 資源：

```tf
resource "google_vertex_ai_reasoning_engine_iam_member" "example" {
project          = "PROJECT_ID"
region           = "REGION"
reasoning_engine = "REASONING_ENGINE_ID"
role             = google_project_iam_custom_role.reasoning_engine_query.name
member           = "USER_OR_SA"
}
```

請替換下列值：

- `PROJECT_ID`：專案 ID。
- `REGION`：區域。
- `REASONING_ENGINE_ID`：代理程式的推理引擎 ID。
- `USER_OR_SA`：使用者或服務帳戶。

## 安全性考量

授予代理程式存取權，即代表直接授予向代理程式端點傳送訊息的權限。安全控制由接收端代理程式的程式碼決定。

- **受信任的前端**：大多數預設的 Agent Development Kit (ADK) 代理程式是從受信任的前端運作。代理程式信任前端的指令，因此前端能完全控制工作階段與使用者。在這類情況下，請勿將代理程式的直接存取權授予不受信任的實體。
- **A2A 代理程式**：其他代理程式，例如 Agent2Agent (A2A) 代理程式，若實作了自己的驗證與授權機制，就可以向不受信任的實體開放。Gemini Enterprise Agent Platform 上的 Agent Runtime 僅提供對代理程式介面的粗粒度存取控制。

- **專案層級角色**：擁有部分專案層級角色（包括 Viewer（`roles/viewer`）等唯讀角色）的主體，已可查詢專案中的每個代理程式。共用代理程式之前，請先檢閱這些授權。詳情請參閱[控制哪些人可以查詢已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#query-access)。

## 後續步驟

- 瞭解 [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt)。
- 瞭解[管理已部署代理程式的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt)。
- 瞭解[為 Agent Gateway 建立 IAM 政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/configure-iam-policies.md.txt)。
