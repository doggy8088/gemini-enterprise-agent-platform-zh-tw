---
title: "代理程式身分"
original_title: "Agent Identity"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity"
lastmod: "2026-12-04T00:47:48+00:00"
---

在 Agent Runtime 上使用代理程式身分，能為每個代理程式提供安全的專屬身分，讓存取管理能採取最小權限原則。本文說明如何建立具有代理程式身分的代理程式、授權存取 Google Cloud API，以及管理第三方服務的憑證。

<br />

## 總覽

代理程式身分提供每個代理程式專屬的身分，能採取最小權限原則，且與代理程式的生命週期綁定，因此比服務帳戶更安全。現有的 IAM 存取管理控制支援代理程式身分，可實現強健的治理。

代理程式身分憑證預設由 Google 管理的 Context-Aware Access (CAA) 政策保護。此政策強制 [mTLS 綁定](https://cloud.google.com/blog/products/identity-security/how-to-prevent-account-takeovers-with-new-certificate-based-access?e=48754805)，確保代理程式以[憑證綁定 token](https://datatracker.ietf.org/doc/html/rfc8705) 形式存在的憑證，只能在其預定的受信任執行階段環境中使用（例如 Cloud Run 容器）。這道安全基準讓遭竊的憑證無法被重放使用，防範憑證竊取與帳戶盜用 (ATO)。

本頁涵蓋下列主題：

- [**建立具有代理程式身分的代理程式**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#create-agent-identity)：建立代理程式，讓代理程式在您部署至 Agent Runtime 時自動取得唯一身分。

- [**使用代理程式身分授權存取 Google Cloud API**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#google-cloud-agent-identity)：使用已佈建的代理程式身分，授予或拒絕代理程式存取 Google Cloud 第一方工具、API 與資源。這也包括使用 [Agent2Agent (A2A) Protocol](https://a2a-protocol.org/latest/) 存取其他託管於 Agent Runtime 的代理程式。

- [**記錄代理程式活動**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#log-agent-activity)：在各項 Google Cloud 服務的記錄中查看代理程式身分。對於使用者委派的流程，記錄會同時顯示使用者身分與代理程式身分。

- [**列出代理程式與代理程式身分**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#list-agents-identities)：在 Agent Runtime 中查看您的代理程式清單及其身分。

- [**退出 Context-Aware Access**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#opt-out-caa)（不建議）：退出預設的 Context-Aware Access (CAA) 政策。

### 限制

代理程式身分無法被授予 Cloud Storage 值區的舊版值區角色（`storage.legacyBucketReader`、`storage.legacyBucketWriter` 或 `storage.legacyBucketOwner`）。

## 建立具有代理程式身分的代理程式

您可以在建立 Agent Runtime 執行個體時，為部署至 Agent Runtime 的代理程式佈建唯一身分。此身分與 Agent Runtime 的代理程式資源 ID 綁定，且與您用來開發代理程式的框架無關。

建立代理程式身分時，您有下列選項：

- **建立 Agent Runtime 執行個體，但不部署代理程式程式碼**：若您想在部署代理程式之前先設定 IAM 政策，可以在不部署代理程式程式碼的情況下建立代理程式身分。做法是只帶 `identity_type` 欄位來建立 Agent Runtime 執行個體：

  ```python
  import agentplatform
  from agentplatform import types

  client = agentplatform.Client(
    project=PROJECT_ID,
    location=LOCATION,
    http_options=dict(api_version="v1beta1")
  )
  remote_app = client.runtimes.create(
    config={
      "display_name": "identity-for-agent",
      "identity_type": types.IdentityType.AGENT_IDENTITY,
    },
  )
  ```

  建立具有代理程式身分的 Agent Runtime 執行個體後，您可以使用 [`client.runtimes.update(...)`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#update) 加入代理程式程式碼。
- **在部署代理程式程式碼時建立 Agent Runtime 執行個體**：若您想在部署代理程式程式碼時一併佈建代理程式身分，請使用 Agent Platform SDK for Python 與 `identity_type=AGENT_IDENTITY` 旗標。

  以您偏好的框架定義代理程式：

  ```python
  from google.adk.agents import Agent

  agent = Agent(
      model="gemini-2.5-flash",
      name="minimal_agent",
      instruction="You are a helpful assistant.",
  )
  ```

  接著部署它：

  ```python
  import agentplatform
  from agentplatform import types
  from agentplatform.frameworks import AdkApp

  # Initialize the Agent Platform client with v1beta1 API for agent identity support
  client = agentplatform.Client(
    project=PROJECT_ID,
    location=LOCATION,
    http_options=dict(api_version="v1beta1")
  )

  # Use the proper wrapper class for your Agent Framework
  app = AdkApp(agent=agent)

  # Deploy the agent with Agent Identity
  remote_app = client.runtimes.create(
    agent=app,
    config={
      "display_name": "running-agent-with-identity",
      "identity_type": types.IdentityType.AGENT_IDENTITY,
      "requirements": ["google-cloud-agentplatform[adk,runtimes]"],
      "staging_bucket": f"gs://"BUCKET_NAME",
    },
  )

  print(f"Effective Identity: {remote_app.api_resource.spec.effective_identity}")
  ```

  其中 <var translate="no">BUCKET_NAME</var> 是您的 Cloud Storage 值區名稱。
- **使用 Agents CLI 部署代理程式**：[Agents CLI](https://google.github.io/agents-cli/) 非常適合學習者、原型開發與快速測試，它提供快速的部署方案，並附帶監控所需的基礎資源。下列指令會部署您的代理程式：

  ```bash
  agents-cli deploy --agent-identity
  ```
- **使用 ADK deploy 以 Agent Identity 部署代理程式**：[以 ADK 設定您的代理程式](https://adk.dev/deploy/agent-engine/deploy/)。在執行 `adk deploy` 之前，請在代理程式的資料夾中執行下列指令，加入帶有代理程式身分的設定檔。

  ```bash
  # Create the file
  $ touch .agent_engine_config.json

  # Update the file to specify that you're using Agent Identity
  $ echo '{ "identity_type": "AGENT_IDENTITY" }' > .agent_engine_config.json
  ```

Agent Runtime 執行個體會以唯讀、由系統證明的代理程式身分建立（即[主體識別碼](https://docs.cloud.google.com/iam/docs/principal-identifiers.md.txt)）：

    # Agent identity Format
    principal://TRUST_DOMAIN/NAMESPACE/AGENT_NAME

    # Example agent identity
    principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID

下列部分會作為代理程式身分的一部分自動為您佈建：

- <var translate="no">TRUST_DOMAIN</var>：當您啟用 Agent Platform API 時，系統會為您佈建信任網域：

  - 若您有機構，信任網域會在機構層級建立，格式為 `agents.global.org-ORGANIZATION_ID.system.id.goog`。

  - 若您的專案沒有機構，信任網域會在專案層級建立，格式為 `agents.global.proj-PROJECT_NUMBER.system.id.goog`。

- <var translate="no">NAMESPACE</var>：代理程式不可變的資源路徑。

- <var translate="no">AGENT_NAME</var>：不可變的 `agent-reasoning-engine-id`。

代理程式身分以 [SPIFFE](https://spiffe.io/docs/latest/spiffe-about/spiffe-concepts/) 為基礎。我們也會在代理程式上自動佈建並管理具有相同身分的 x509 憑證，以進行安全驗證。依預設，代理程式可以存取自己的記錄、指標、模型存取、工作階段、記憶體與沙箱（[預覽](https://cloud.google.com/products#product-launch-stages)）。

代理程式身分附帶預設的 `roles/aiplatform.agentContextEditor` 與 `roles/aiplatform.agentDefaultAccess` 角色，讓代理程式具備運作所需的基本權限。

您可以透過 Agent Runtime Google Cloud 主控台與 API [查看身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#list-agents-identities)。

> [!NOTE]
> **注意：** 若未設定身分旗標，Agent Runtime 執行個體會繼續使用服務帳戶。這可確保您若已在代理程式上實作以基礎架構即程式碼為基礎的部署，仍能維持回溯相容性。

## 使用代理程式身分存取 Google Cloud API 與服務

建立具有代理程式身分的代理程式後，您可以使用下列 IAM 政策，授予或拒絕代理程式存取 Google Cloud API 與服務：

- **允許政策**：授予代理程式存取 Google Cloud 資源。

- **拒絕政策**：拒絕代理程式存取 Google Cloud 資源。

### 授予代理程式存取權

將 IAM 權限授予代理程式身分。

> [!NOTE]
> **注意：** 依預設，已部署的代理程式身分會被授予 `roles/aiplatform.agentDefaultAccess` 與 `roles/aiplatform.agentContextEditor` 角色，這些角色提供核心運作所需的一切權限，包括執行推論（`aiplatform.endpoints.predict`）、工作階段與記憶體。請勿將 `roles/aiplatform.expressUser` 或 `roles/aiplatform.user` 等專案層級角色授予代理程式身分，因為這麼做違反最小權限原則，並會讓代理程式能修改或刪除專案中的其他代理程式。

我們建議使用下列角色：

- `roles/serviceusage.serviceUsageConsumer`：授予代理程式使用專案配額與 Agent Platform SDK 的權限。

- `roles/browser`：授予存取基本 Google Cloud 功能的權限。

- `roles/secretmanager.secretAccessor`：使用密鑰層級繫結（例如使用 `gcloud secrets add-iam-policy-binding`；請參閱[管理密鑰存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets)），授予代理程式身分存取 Secret Manager 中特定密鑰的權限，而非專案層級繫結。當您將密鑰以[環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#environment-variables)方式引用時，代理程式身分會在容器啟動時擷取所引用的密鑰。由於代理程式身分主體是在建立代理程式時產生，請先使用 `AGENT_IDENTITY` 建立代理程式（不含 `secret_env`），將特定密鑰的 `roles/secretmanager.secretAccessor` 授予其佈建的身分（繫結 IAM 政策時，在 `spec.effective_identity` 前方加上 `principal://`，例如 `--member="principal://EFFECTIVE_IDENTITY"`），再更新代理程式以附加 `secret_env`。請勿將 `roles/secretmanager.secretAccessor` 授予共用的 Agent Platform Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）或預設的 AI Platform Reasoning Engine Service Agent（`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。

> [!CAUTION]
> **警告：** 任何在設定為 `AGENT_IDENTITY` 的代理程式上擁有 `aiplatform.reasoningEngines.update` 權限的主體，都可以更新其程式碼，並以該代理程式的身分執行。請限制可存取 Secret Manager 密鑰等敏感資源的代理程式上的 `aiplatform.reasoningEngines.update` 權限。

若您使用記錄、指標與 Cloud API registry，以及任何其他您想向代理程式公開的資源，可能還需要額外權限。更多範例請見後文。

建立 [IAM 允許政策](https://docs.cloud.google.com/iam/docs/allow-policies.md.txt)，將 IAM 角色授予代理程式：

      # Example: Grant the agent access to vision API.
      gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
      --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID" \
      --role="ROLE_NAME" \

請取代下列項目：

- <var translate="no">RESOURCE_TYPE</var>：資源的類型（例如 `projects` 或 `organizations`）。

- <var translate="no">RESOURCE_ID</var>：您要授予存取權的資源 ID。

- <var translate="no">ORGANIZATION_ID</var>：您機構的 ID。

- <var translate="no">PROJECT_NUMBER</var>：您的專案編號。

- <var translate="no">LOCATION</var>：您的區域。請參閱 Runtime 的[支援區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations.md.txt#supported-regions-agent-engine)。

- <var translate="no">AGENT_ENGINE_ID</var>：您 Agent Runtime 執行個體的資源 ID。

- <var translate="no">ROLE_NAME</var> 是您要授予的角色名稱。例如 `roles/vision.user`。如需預先定義角色的清單，請參閱[瞭解角色](https://docs.cloud.google.com/iam/docs/understanding-roles)。

IAM 設定完成後，Agent Platform SDK 的[應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/application-default-credentials)會自動使用代理程式身分，向 Google Cloud 資源進行驗證。

### 授予 Agent-to-Agent (A2A) 委派的存取權

當您設計多代理程式系統，由父代理程式呼叫在 [Agent Registry](https://docs.cloud.google.com/agent-registry/overview.md.txt) 中註冊的遠端子代理程式時，父代理程式的身分必須具備在 Agent Registry 中探索子代理程式並呼叫其端點的權限。


為確保父代理程式的身分具備探索與呼叫遠端子代理程式所需的權限，

請管理員將下列 IAM 角色授予父代理程式的身分：

**重要：** 您必須將這些角色授予父代理程式的身分，*而非*您的使用者帳戶。若將角色授予錯誤的主體，可能導致權限錯誤。

- 讓父代理程式能在執行階段查閱子代理程式的端點：在父專案或登錄資源上授予 [Agent Registry API Viewer](https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry.md.txt#agentregistry.viewer)（`roles/agentregistry.viewer`）
- 讓父代理程式能傳送訊息給子代理程式：在目標子代理程式的 reasoning engine 資源上授予 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）


如需授予角色的詳細資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您的管理員也可能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予父代理程式身分所需的權限。

例如，若要在專案上授予 `roles/agentregistry.viewer` 角色，您可以使用下列 Google Cloud CLI 指令：

```bash
gcloud projects add-iam-policy-binding PROJECT_NUMBER \
    --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/PARENT_AGENT_ENGINE_ID" \
    --role="roles/agentregistry.viewer"
```

請取代下列項目：

- `ORGANIZATION_ID`：您機構的 ID。
- `PROJECT_NUMBER`：您的專案編號。
- `LOCATION`：您父代理程式部署所在的區域。
- `PARENT_AGENT_ENGINE_ID`：您父代理程式 Agent Runtime 執行個體的資源 ID。

### 授予多個代理程式存取權

您可以將 IAM 角色授予特定專案中或整個機構範圍內的所有 Agent Runtime 代理程式。

若要將角色授予專案中的所有 Agent Runtime 代理程式，請使用下列其中一個指令。

若您的專案隸屬於某個機構：

    # Grant all agents in a project the following role
    gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role="ROLE_NAME"

若您的專案不隸屬於任何機構：

    # Grant all agents in an orgless project the following role
    gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
    --member="principalSet://agents.global.proj-PROJECT_NUMBER.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role="ROLE_NAME"

將配額、記錄或模型存取等常見權限授予專案中的所有代理程式，可以簡化部署。接著再針對較敏感的權限（例如資料存取），授予個別代理程式特定的狹窄權限。在機構或專案內首次使用代理程式身分功能後的任何時間，都可以授予這類權限，因此也可以在代理程式部署之前進行。

> [!CAUTION]
> **警告：** 請勿將 `roles/secretmanager.secretAccessor` 或其他敏感資料角色授予專案範圍或機構範圍的 `principalSet://` 主體。這麼做會讓專案或機構中任何擁有 `aiplatform.reasoningEngines.create` 權限的主體部署新的 `AGENT_IDENTITY` 代理程式，並存取繫結至該 `principalSet://` 的每個密鑰。請改為僅在個別密鑰上授予個別代理程式身分密鑰存取權（使用先建立再授予的兩步驟工作流程），或使用專屬的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)。

例如，下列指令會將基本角色授予專案中的所有代理程式：

    gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role=roles/serviceusage.serviceUsageConsumer

    gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role=roles/browser

    gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role=roles/cloudapiregistry.viewer

    gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role=roles/logging.logWriter

    gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platformContainer/aiplatform/projects/PROJECT_NUMBER" \
    --role=roles/monitoring.metricWriter

若要將角色授予整個機構範圍內的所有 Agent Runtime 代理程式：

    # Grant all agents in an organization the following role
    gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
    --member="principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/attribute.platform/aiplatform" \
    --role="ROLE_NAME"

### 授予 agent-to-agent (A2A) 呼叫的存取權

若某個代理程式（代理程式 A）需要呼叫另一個代理程式（代理程式 B），請勿授予專案範圍的權限。改為建立一個自訂角色，只包含 `aiplatform.reasoningEngines.query` 與 `aiplatform.reasoningEngines.get`，並綁定至代理程式 B 的資源路徑。

1. 建立包含所需權限的自訂角色 `agentInvoker`：

   ```bash
   gcloud iam roles create agentInvoker --project=PROJECT_ID \
     --permissions=aiplatform.reasoningEngines.query,aiplatform.reasoningEngines.get \
     --stage=GA
   ```
2. 將自訂角色綁定至代理程式 B 的資源，以授予代理程式 A 身分的存取權：

   ```bash
   gcloud beta ai reasoning-engines add-iam-policy-binding AGENT_B_ID \
     --region=LOCATION \
     --member="principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_A_ID" \
     --role="projects/PROJECT_ID/roles/agentInvoker"
   ```
3. 若要防止代理程式身分對其他代理程式執行敏感的管理操作，請為 `reasoningEngines.create`、`.delete` 與 `.update` 建立 IAM 拒絕政策：

   ```yaml
   deniedPrincipals:
     - principalSet://agents.global.org-ORGANIZATION_ID.system.id.goog/*
   deniedPermissions:
     - aiplatform.googleapis.com/reasoningEngines.create
     - aiplatform.googleapis.com/reasoningEngines.delete
     - aiplatform.googleapis.com/reasoningEngines.update
   ```

### 拒絕代理程式的存取權

若要拒絕代理程式存取資源，您可以使用 [IAM 拒絕政策](https://docs.cloud.google.com/iam/docs/deny-overview)，或設定[主體存取邊界政策](https://docs.cloud.google.com/iam/docs/principal-access-boundary-policies)。

- 使用 IAM 拒絕政策拒絕代理程式存取某些資源。

      // Deny policy (deny all agents across the org from ability to create or delete buckets)

      {
      "displayName": "Deny access to bucket for all agent identities in the org",
      "rules": [
        {
          "denyRule": {
            "deniedPrincipals": [
              "principalSet://<org.id>.global.agent.id.goog/*"
            ],
            "deniedPermissions": [
              "iam.googleapis.com/roles.create",
              "storage.googleapis.com/buckets.delete"
            ]
          }
        }
      ]
      }

- 設定主體存取邊界，限制代理程式可存取的資源，即使代理程式可能擁有其他權限亦然：

      // PAB Policy (Only allow agents to operate within resource boundary)

      {
          "name":"organizations/ORGANIZATION_ID/locations/global/principalAccessBoundaryPolicies/example-policy",
          "details": {
          "rules": [
            {
              "description": "Restrict agent identity inside a folder",
              "resources": [
                "//cloudresourcemanager.googleapis.com/folder/0123456789012"
              ],
              "effect": "ALLOW"
            }
          ],
        }
      }

      // Bind PAB policy to all identities in the organization (incl agent id)

      gcloud iam principal-access-boundary-policies bindings create example-pab-binding \
            --organization=organizations/ORGANIZATION_ID \
            --policy=example-policy \ --target-principal-set=cloudresourcemanager.googleapis.com/organizations/ORGANIZATION_ID

## CI/CD 與自動化指引

自動刪除並重新建立代理程式的自動化部署管道（例如藍綠部署、暫時性測試環境或 Terraform 工作流程），可能會發生無聲的執行階段存取權遺失。因為每次重新部署都會建立一個具有唯一 ID 的新 `reasoningEngines` 資源，代理程式會取得新的主體識別碼。先前授予舊主體的任何 IAM 權限，都不會由新主體繼承。

若要在自動化管道中管理權限，請使用下列策略：

- **動態擷取新的主體 ID：** 從部署回應中擷取 `spec.effectiveIdentity` 值，或在部署後查詢 REST API，取得代理程式的有效身分。將所需的 IAM 綁定套用至此新主體，作為部署後的步驟。

  例如，您可以使用下列指令，透過 `gcloud` 查詢有效身分：

  ```bash
  gcloud ai reasoning-engines describe RESOURCE_ID \
    --project=PROJECT_ID \
    --location=LOCATION \
    --format="value(spec.effectiveIdentity)"
  ```

  在 Terraform 中，您可以從已部署的 `google_vertex_ai_reasoning_engine` 資源 ID 動態建構代理程式身分主體，並在 IAM 綁定中引用它：

  ```terraform
  resource "google_vertex_ai_reasoning_engine" "reasoning_engine" {
    provider = google-beta

    project      = var.project_id
    region       = var.region
    display_name = var.display_name
    description  = var.agent_description

    spec {
      agent_framework = "google-adk"
      identity_type   = "AGENT_IDENTITY"

      source_code_spec {
        inline_source {
          source_archive = filebase64(data.archive_file.agent_tarball.output_path)
        }

        python_spec {
          entrypoint_module = var.agent_python_spec.entrypoint_module
          entrypoint_object = var.agent_python_spec.entrypoint_object
          requirements_file = var.agent_python_spec.requirements_path
          version           = var.agent_python_spec.version
        }
      }

      deployment_spec {
        env {
          name  = "GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY"
          value = "true"
        }

        env {
          name  = "OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT"
          value = "true"
        }
      }
    }
  }

  locals {
    agent_resource_id        = element(split("/", google_vertex_ai_reasoning_engine.reasoning_engine.id), -1)
    agent_identity_principal = "principal://agents.global.org-${data.google_organization.org.org_id}.system.id.goog/resources/aiplatform/projects/${data.google_project.project.number}/locations/${var.region}/reasoningEngines/${local.agent_resource_id}"
  }
  ```
- **使用專案範圍的 `principalSets` 作為基準權限：** 因為 `principalSet` 綁定以專案中的所有代理程式為目標，它們能在代理程式刪除與重新建立後存續。請將常見、非敏感的角色（例如服務用量、記錄與一般模型推論）授予專案範圍的 `principalSet`，而非個別代理程式主體。僅將個別 `principal://` 綁定用於高度敏感的資料來源。

## 記錄代理程式活動

若您啟用 Cloud Logging，便可以[查看記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging#query-logs)，瞭解哪個代理程式與哪些使用者存取了 Google Cloud 資源。

- 當代理程式代表使用者行事時，記錄會同時顯示代理程式與使用者的身分。

- 當代理程式以自身權限行事時，記錄只會顯示代理程式的身分。

## 列出代理程式及其身分

您可以使用 Google Cloud 主控台與指令列，查看 Agent Runtime 中代理程式身分的清單。

### 主控台

1. 在 Google Cloud 主控台中，前往 Agent Platform 的 **Deployments** 頁面。

   [前往 Deployments](https://console.cloud.google.com/agent-platform/runtimes)

   所選專案中的已部署代理程式會出現在清單中。您可以使用 **Filter** 欄位，依您指定的欄來篩選清單。
2. 每個代理程式的代理程式身分會列在 **Identity** 欄下。

### REST API

使用 REST API [取得 Agent Runtime 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#get) 時，您可以擷取代理程式身分。

回應會以下列格式包含代理程式身分：

    {
      ...
      spec: {
        "effectiveIdentity": "agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_ID/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID"
      }
      ...
    }

對於未使用代理程式身分的 Agent Runtime 執行個體，`effectiveIdentity` 欄位包含與該 Agent Runtime 執行個體相關聯的服務代理程式或服務帳戶名稱。

## 退出 Context-Aware Access (CAA)

依預設，若嘗試在其預定的 Agent Runtime 執行階段之外使用存取 token，會出現下列錯誤：

    Error Code: "401"
    Error Details: "Context-Aware Access requirements are not met"

對於特殊情況，例如代理程式之間有特定的 token 共用需求，您可以退出預設的 CAA 政策。此操作強烈不建議，因為它會讓代理程式容易遭受憑證竊取。

在[建立 Agent Runtime 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt#create-agent-identity)時，設定下列[環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent#environment-variables)，即可退出預設的 Context-Aware Access (CAA) 政策：

```python
config={
  "env_vars": {
    "GOOGLE_API_PREVENT_AGENT_TOKEN_SHARING_FOR_GCP_SERVICES": False,
  }
}
```

## 後續步驟

指南

### [管理已部署的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt)


瞭解如何管理已部署至 Agent Platform 受管理執行階段的代理程式。

指南

### [使用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt)


搭配 Agent Platform Runtime 使用代理程式。
