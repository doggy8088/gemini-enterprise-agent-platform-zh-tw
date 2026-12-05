---
title: "管理代理程式存取權"
original_title: "Manage agent access"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access"
lastmod: "2026-12-04T21:26:50+00:00"
---

管理 Gemini Enterprise Agent Platform 中已部署代理程式的存取權，涉及為代理程式存取外部資源，以及外部用戶端存取代理程式這兩個方向設定驗證與授權。本文說明可用的驗證方法，包括代理程式身分、服務帳戶、API 金鑰與 OAuth 用戶端。

不同的存取模式適用不同的驗證方法：

| 驗證方法 | 使用案例 | 關於此驗證方法 |
|---|---|---|
| [代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#agent-identity)（預覽） | 直接從代理程式內部存取資料來源。 | 以代理程式身分部署的代理程式，可依您授予該代理程式的 IAM 權限存取資源。 |
| [服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#roles) | 直接從代理程式內部存取資料來源。 | 已部署的代理程式可存取其服務帳戶有權存取的所有資源。 |
| [API 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#secrets) | 從代理程式內部使用 API 金鑰向端點傳送請求。 | 使用此驗證方法前，請先確認您要使用的 API 支援 API 金鑰。 |
| [OAuth 用戶端 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#oauth-clients-and-credentials) | 處理代理程式最終使用者的使用者帳戶、註冊、登入或授權。 | 需要您的代理程式向使用者請求並取得同意。 |

## 控制哪些人可以查詢已部署的代理程式

傳送查詢給已部署的代理程式需要 `aiplatform.reasoningEngines.query` 權限。此權限是代理程式查詢方法（例如 `query`、`streamQuery` 與 `asyncQuery`）所必需的。

`aiplatform.reasoningEngines.query` 權限包含在下列角色中：

- 基本的 Viewer（`roles/viewer`）、Editor（`roles/editor`）與 Owner（`roles/owner`）角色。
- *Agent Platform Viewer*（`roles/aiplatform.viewer`），以及包含此角色的角色，例如 *Agent Platform User*（`roles/aiplatform.user`）與 *Agent Platform Administrator*（`roles/aiplatform.admin`）。
- *Agent Platform Express User*（`roles/aiplatform.expressUser`）。

> [!WARNING]
> **警告：** 查詢代理程式可能會產生副作用，即使 `aiplatform.reasoningEngines.query` 包含在 `roles/viewer` 與 `roles/aiplatform.viewer` 等唯讀角色中也一樣。代理程式會以自己的身分執行工具，也就是其[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#agent-identity)或[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#roles)，而非以呼叫者的身分執行。如果代理程式擁有的工具會建立、修改或刪除資源或資料，那麼即使某個主體在專案上只有檢視者角色，也可以提示代理程式執行這些動作，即使該主體無法直接執行這些動作。

若要降低此風險，建議採取下列做法：

- **檢查專案層級的授予**：檢查哪些主體在您部署代理程式的專案中，持有 `roles/viewer`、`roles/aiplatform.viewer` 或其他包含 `aiplatform.reasoningEngines.query` 的角色。
- **拒絕不需要查詢權限的主體使用該權限**：使用 [IAM 拒絕政策](https://docs.cloud.google.com/iam/docs/deny-overview.md.txt)，從需要讀取專案存取權但不應查詢代理程式的主體身上移除 `aiplatform.reasoningEngines.query`。例如，下列拒絕政策會拒絕某個群組成員的這項權限：

  ```json
  {
    "displayName": "Deny querying agents",
    "rules": [
      {
        "denyRule": {
          "deniedPrincipals": [
            "principalSet://goog/group/GROUP_EMAIL"
          ],
          "deniedPermissions": [
            "aiplatform.googleapis.com/reasoningEngines.query"
          ]
        }
      }
    ]
  }
  ```

  若要將拒絕政策附加到專案，請將其儲存為檔案並執行下列指令：

  ```sh
  gcloud iam policies create POLICY_ID \
      --attachment-point=cloudresourcemanager.googleapis.com/projects/PROJECT_ID \
      --kind=denypolicies \
      --policy-file=POLICY_FILE
  ```

  請替換下列項目：
  - `GROUP_EMAIL`：其成員無法查詢代理程式的群組電子郵件地址。
  - `POLICY_ID`：拒絕政策的 ID，例如 `deny-agent-query`。
  - `PROJECT_ID`：專案 ID。
  - `POLICY_FILE`：包含拒絕政策的檔案路徑。

  詳情（包括如何使用例外主體）請參閱[拒絕存取資源](https://docs.cloud.google.com/iam/docs/deny-access)。
- **在個別代理程式上授予查詢存取權**：不要授予專案層級角色，而是授予僅包含 `aiplatform.reasoningEngines.query` 的自訂角色，且僅針對主體需要使用的特定代理程式授予。操作說明請參閱[共用代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/share-agent)。

- **限制代理程式本身的權限**：僅授予代理程式的身分或服務帳戶其工具所需的權限，如此一來，呼叫者透過代理程式可觸發的動作就會受到限制。

- **篩選提示詞**：使用 [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) 篩選傳送給代理程式的提示詞，檢查提示詞注入與越獄嘗試。

## 代理程式身分

如果您使用代理程式身分[為代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#identity-and-permissions)，請參閱[搭配 Agent Runtime 使用代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)，瞭解如何管理資源的存取控制。

## 服務帳戶

如果您使用服務帳戶[為代理程式設定身分與權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#identity-and-permissions)，您部署在 Agent Runtime 上的代理程式會使用 *AI Platform Reasoning Engine Service Agent* 或您的自訂服務帳戶來執行。

### AI Platform Reasoning Engine Service Agent

*AI Platform Reasoning Engine Service Agent* 服務帳戶的格式為
`service-PROJECT_NUMBER@gcp-sa-aiplatform-re.iam.gserviceaccount.com`。

此服務帳戶具有 *Vertex AI Reasoning Engine Service Agent*
**角色**（`roles/aiplatform.reasoningEngineServiceAgent`），
授予已部署代理程式所需的預設權限。您可以在
[IAM 文件](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.reasoningEngineServiceAgent)中查看預設權限的完整清單。

> [!CAUTION]
> **注意：** *AI Platform Reasoning Engine Service Agent* 由專案中所有未指定代理程式身分或自訂服務帳戶的代理程式共用。授予此服務帳戶的任何角色或密鑰，都可能被任何獲准在專案中部署或更新代理程式的主體存取（即使不使用 `secret_env`，也可以直接從代理程式碼呼叫 API）。對於 Secret Manager 密鑰等敏感資源，請使用隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)（限制對該代理程式的 `aiplatform.reasoningEngines.update` 存取權），或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup#custom-service-account)。

### 列出已部署代理程式的角色

### Console

1. 前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 選取與您的 Google Cloud 專案對應的專案。

3. 找到與您用作代理程式身分的
   [服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
   相符的 **Principal**（主體）。

4. 已部署代理程式的角色可在 **Role**（角色）欄中找到。

> [!NOTE]
> **注意：** 對於 *AI Platform Reasoning Engine Service Agent* 服務帳戶，您需要選取「Include Google-provided role grants」（包含 Google 提供的角色授予），才能在主體表格中顯示該服務帳戶。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud projects get-iam-policy PROJECT_ID_OR_NUMBER \
  --flatten="bindings[].members" \
  --filter="bindings.members:serviceAccount:PRINCIPAL" \
  --format="value(bindings.role)"
```

其中

- `PROJECT_ID_OR_NUMBER` 是您專案的 ID 或編號，且
- `PRINCIPAL` 依據代理程式部署至 Runtime 時所使用的[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)而定。

詳情請參閱 [IAM 文件](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#iam-get-policy-gcloud)與
[CLI 參考文件](https://docs.cloud.google.com/sdk/gcloud/reference/projects/get-iam-policy)。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-api-python-client
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼，列出已部署代理程式的角色：

```python
from google.cloud import resourcemanager_v3
from google.iam.v1 import iam_policy_pb2

project_id = "PROJECT_ID"
principal = "PRINCIPAL"

crm_service = resourcemanager_v3.ProjectsClient()
policy = crm_service.get_iam_policy(iam_policy_pb2.GetIamPolicyRequest(
    resource=f"projects/{project_id}"
))
for binding in policy.bindings:
    for member in binding.members:
        if principal in member:
            print(binding.role)
```

其中 `PRINCIPAL` 依據代理程式部署至 Runtime 時所使用的
[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
而定。

### 為已部署的代理程式授予角色

### Console（建議）

1. 前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 選取與您的 Google Cloud 專案對應的專案。

3. 找到與您用作代理程式身分的
   [服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
   相符的 **Principal**（主體）。

4. 點選編輯按鈕、加入所需角色，再點選儲存按鈕，即可為 **Principal** 加入所需角色。

> [!NOTE]
> **注意：** 對於 *AI Platform Reasoning Engine Service Agent* 服務帳戶，您需要選取「Include Google-provided role grants」（包含 Google 提供的角色授予），才能在主體表格中顯示該服務帳戶。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member=PRINCIPAL --role=ROLE_NAME
```

其中

- `PRINCIPAL` 依據代理程式部署至 Runtime 時所使用的[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)而定。
- `ROLE_NAME` 是您要授予的角色名稱。預先定義角色清單請參閱[瞭解角色](https://docs.cloud.google.com/iam/docs/understanding-roles)。

詳情請參閱 [IAM 文件](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#iam-grant-single-role-gcloud)與
[CLI 參考文件](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding)。

### Python

我們不建議自行撰寫 Python 程式碼來為已部署的代理程式授予或撤銷角色。建議改用 Google Cloud 主控台或 `gcloud`
進行一次性操作，或使用 [Terraform](https://cloud.google.com/blog/topics/developers-practitioners/implementing-iam-access-control-code-hashicorp-terraform) 以程式化方式管理 IAM
存取控制。如果您想或需要在 Python 中進行此操作，請參閱
[IAM 用戶端程式庫文件](https://docs.cloud.google.com/iam/docs/write-policy-client-libraries.md.txt#client-libraries-usage-python)。

### 撤銷已部署代理程式的角色

### Console（建議）

1. 前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 選取與您的 Google Cloud 專案對應的專案。

3. 找到與您用作代理程式身分的
   [服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)
   相符的 **Principal**（主體）。

4. 點選編輯按鈕、移除對應角色，再點選儲存按鈕，即可撤銷 **Principal** 的角色。

> [!NOTE]
> **注意：** 對於 *AI Platform Reasoning Engine Service Agent* 服務帳戶，您需要選取「Include Google-provided role grants」（包含 Google 提供的角色授予），才能在主體表格中顯示該服務帳戶。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID --member=PRINCIPAL --role=ROLE_NAME
```

其中

- `PRINCIPAL` 依據代理程式部署至 Runtime 時所使用的[服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#identity-and-permissions)而定。
- `ROLE_NAME` 是您要撤銷的角色名稱。預先定義角色清單請參閱[瞭解角色](https://docs.cloud.google.com/iam/docs/understanding-roles)。

詳情請參閱 [IAM 文件](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#iam-revoke-single-role-gcloud)與
[CLI 參考文件](https://docs.cloud.google.com/sdk/gcloud/reference/projects/remove-iam-policy-binding)。

### Python

我們不建議自行撰寫 Python 程式碼來為已部署的代理程式授予或撤銷角色。建議改用 Google Cloud 主控台或 `gcloud`
進行一次性操作，或使用 [Terraform](https://cloud.google.com/blog/topics/developers-practitioners/implementing-iam-access-control-code-hashicorp-terraform) 以程式化方式管理 IAM
存取控制。如果您想或需要在 Python 中進行此操作，請參閱
[IAM 用戶端程式庫文件](https://docs.cloud.google.com/iam/docs/write-policy-client-libraries.md.txt#client-libraries-usage-python)。

## API 金鑰

API 金鑰使用密鑰（secret），密鑰包含一或多個密鑰版本，以及標籤與複寫資訊等中繼資料。密鑰的實際酬載儲存在
[密鑰版本](https://docs.cloud.google.com/secret-manager/docs/add-secret-version.md.txt)中。密鑰（透過 Secret Manager）儲存在專案中，可在多個已部署代理程式之間共用，不過 IAM 存取權應繫結在個別密鑰層級，而非專案層級，以遵循[最小權限原則](https://docs.cloud.google.com/secret-manager/docs/access-control.md.txt#principle-of-least-privilege)。若要列出 Secret Manager 中與某個代理程式對應的密鑰，您可以加上標籤並用標籤進行篩選。

請遵循[管理密鑰存取權](https://docs.cloud.google.com/secret-manager/docs/manage-access-to-secrets.md.txt)（例如使用 `gcloud secrets add-iam-policy-binding`），將個別密鑰的 `roles/secretmanager.secretAccessor` 授予隔離的[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)或專用的[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#custom-service-account)，而非共用的預設 [*AI Platform Reasoning Engine Service Agent*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access#service-agent)。使用 `AGENT_IDENTITY` 時，請限制代理程式的 `aiplatform.reasoningEngines.update` 權限，讓只有獲得授權的主體才能修改以該身分執行的程式碼。

### 建立密鑰

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)
2. 在 **Secret Manager** 頁面上，點選 **Create Secret**（建立密鑰）。

3. 在 **Name**（名稱）欄位中，輸入密鑰的名稱（例如 `my-secret`）。

4. 選用：若要在建立初始密鑰時一併加入密鑰版本，請在
   **Secret value**（密鑰值）欄位中輸入密鑰的值（例如 `abcd1234`）。

5. 前往 **Labels**（標籤），然後點選 **Add label**（新增標籤）。

6. 輸入鍵與其對應值以建立標籤。

7. 點選 **Create secret**（建立密鑰）。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud secrets create SECRET_ID --replication-policy="automatic"
gcloud secrets versions add SECRET_ID --data-file="FILE_PATH"
```

其中

- `SECRET_ID` 是密鑰的 ID 或密鑰的完整識別碼。
- `FILE_PATH` 是包含版本詳情的檔案完整路徑（含檔案名稱）。

詳情請參閱 Secret Manager 文件中關於建立
[密鑰](https://docs.cloud.google.com/secret-manager/docs/creating-and-accessing-secrets.md.txt#create-secret-gcloud)
與[密鑰版本](https://docs.cloud.google.com/secret-manager/docs/add-secret-version.md.txt#secretmanager-add-secret-version-gcloud)，
或 CLI 參考文件中關於建立[密鑰](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/create.md.txt)
與[密鑰版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/add)的說明。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-cloud-secret-manager
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼：

```python
from google.cloud import secretmanager
import google_crc32c

client = secretmanager.SecretManagerServiceClient()
secret = client.create_secret(request={
    "parent": "projects/PROJECT_ID",
    "secret_id": "SECRET_ID",
    "secret": {  # google.cloud.secretmanager_v1.types.Secret
        # Required. The replication policy cannot be changed after the Secret has been created.
        "replication": {"automatic": {}},
        # Optional. Labels to associate with the secret.
        "labels": {"type": "api_key", "provider": "anthropic"},
        # Optional. The secret's time-to-live in seconds with format (e.g.,
        # "900s" for 15 minutes). If specified, the secret versions will be
        # automatically deleted upon reaching the end of the TTL period.
        "ttl": "TTL",
    },
})

anthropic_api_key = "API_KEY"  # The secret to be stored.
payload_bytes = anthropic_api_key.encode("UTF-8")
# Optional. Calculate payload checksum.
crc32c = google_crc32c.Checksum()
crc32c.update(payload_bytes)

version = client.add_secret_version(request={
    "parent": secret.name,
    "payload": {
        "data": payload_bytes,
        "data_crc32c": int(crc32c.hexdigest(), 16),  # Optional.
    },
})
print(f"Added secret version: {version.name}")
```

### 取得密鑰

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)
2. 在 **Secret Manager** 頁面上，點選密鑰的名稱以查看其說明。

3. **Secret detail**（密鑰詳情）頁面會列出該密鑰的相關資訊。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud secrets versions describe VERSION_ID --secret=SECRET_ID
```

其中

- `VERSION_ID` 是密鑰版本的 ID，且
- `SECRET_ID` 是密鑰的 ID 或密鑰的完整識別碼。

詳情請參閱 [Secret Manager 文件](https://docs.cloud.google.com/secret-manager/docs/view-secret-version.md.txt#secretmanager-get-secret-version-gcloud)，
或 [CLI 參考文件](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/describe)。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-cloud-secret-manager
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼：

```python
from google.cloud import secretmanager

client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
response = client.get_secret(request={"name": name})
```

### 列出密鑰

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)
2. 在密鑰表格中，點選 **Filter**（篩選）欄位。

3. 選擇篩選屬性及其對應值，例如 `Location:asia-east1`。

4. 表格會依輸入的值自動篩選。

5. （選用）若要篩選密鑰版本：選取一個密鑰以存取其
   版本，然後使用 **Versions**（版本）表格中的 **Filter**（篩選）選項。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI。

若要列出專案的所有密鑰，請執行下列指令：

```bash
gcloud secrets list --filter="FILTER"
```

其中 `FILTER` 是字串（例如 `name:asecret OR name:bsecret`）
或規則運算式（例如 `name ~ "secret_ab.*"`）。

若要列出密鑰的所有版本，請執行下列指令：

```bash
gcloud secrets versions list SECRET_ID
```

其中 `SECRET_ID` 是密鑰的 ID 或密鑰的完整
識別碼。

詳情請參閱 Secret Manager 文件中關於
[篩選密鑰](https://docs.cloud.google.com/secret-manager/docs/filtering.md.txt#secretmanager-filter-secret-gcloud)與
[列出密鑰版本](https://docs.cloud.google.com/secret-manager/docs/view-secret-version.md.txt#secretmanager-list-secret-versions-gcloud)，
或 CLI 參考文件中關於列出[密鑰](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/list)
與[密鑰版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/list)的說明。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-cloud-secret-manager
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼：

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
for secret in client.list_secrets(request={
    "parent": "projects/PROJECT_ID",
    "filter": "FILTER", # e.g. "labels.provider=anthropic"
}):
    print(f"Found secret: {secret.name}")
```

### 更新密鑰

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)
2. 在 **Secret Manager** 頁面上，點選密鑰名稱旁的核取方塊。

3. 如果 **Info Panel**（資訊面板）已關閉，點選 **Show Info Panel**（顯示資訊面板）將其顯示。

4. 在 **Info Panel** 中，選取 **Labels**（標籤）分頁。

5. 點選 **Add label**（新增標籤），並輸入標籤的鍵與值。

6. 點選 **Save**（儲存）。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI，然後執行下列指令：

```bash
gcloud secrets update SECRET_ID --update-labels=KEY=VALUE
```

其中

- `SECRET_ID` 是密鑰的 ID 或密鑰的完整識別碼，
- `KEY` 是標籤的鍵，且
- `VALUE` 是標籤的對應值。

詳情請參閱 [Secret Manager 文件](https://docs.cloud.google.com/secret-manager/docs/edit-secrets.md.txt#secretmanager-update-secret-gcloud)或
[CLI 參考文件](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/update)。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-cloud-secret-manager
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼：

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
response = client.update_secret(request={
    "secret": {
        "name": name,
        "labels": {"type": "api_key", "provider": "anthropic"}, # updated labels
    },
    "update_mask": {"paths": ["labels"]},
})
print(f"Updated secret: {response.name}")
```

### 刪除密鑰

### Console

1. 前往 **Secret Manager** 頁面。

   [前往 Secret Manager](https://console.cloud.google.com/security/secret-manager)
2. 在 **Secret Manager** 頁面上，在該密鑰的 **Actions**（動作）欄中點選 **View more**（查看更多）。

3. 在選單中選取 **Delete**（刪除）。

4. 在 **Delete secret**（刪除密鑰）對話框中，輸入密鑰的名稱。

5. 點選 **Delete secret**（刪除密鑰）按鈕。

### gcloud

先[安裝](https://docs.cloud.google.com/sdk/docs/install)並[初始化](https://docs.cloud.google.com/sdk/docs/initialize.md.txt)
`gcloud` CLI。

若要刪除密鑰版本，請執行下列指令：

```bash
gcloud secrets versions destroy VERSION_ID --secret=SECRET_ID
```

其中

- `VERSION_ID` 是密鑰版本的資源名稱，且
- `SECRET_ID` 是密鑰的 ID 或密鑰的完整識別碼。

若要刪除密鑰及其所有版本，請執行下列指令：

```bash
gcloud secrets delete SECRET_ID
```

其中 `SECRET_ID` 是密鑰的 ID 或密鑰的完整識別碼

詳情請參閱 Secret Manager 文件中關於
[刪除密鑰](https://docs.cloud.google.com/secret-manager/docs/delete-secrets.md.txt#secretmanager-delete-secret-gcloud)與
[銷毀密鑰版本](https://docs.cloud.google.com/secret-manager/docs/destroy-secret-version.md.txt#secretmanager-destroy-secret-version-gcloud)，或
CLI 參考文件中關於[刪除密鑰](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/delete)與
[銷毀密鑰版本](https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions/destroy)的說明。

### Python

先執行下列指令安裝用戶端程式庫：

```bash
pip install google-cloud-secret-manager
```

接著[驗證您的身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#authentication)，
並執行下列程式碼：

```python
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = client.secret_path("PROJECT_ID", "SECRET_ID")
client.delete_secret(request={"name": name})
```

## OAuth 用戶端與憑證

用戶端 ID 用於向 Google 的 OAuth 伺服器識別單一代理程式。如果
您的代理程式在多個平台上執行，每個平台都需要各自的用戶端 ID。整體而言，
若要整合以 OAuth 為基礎的代理程式，步驟如下：

1. 建立 OAuth 用戶端與憑證。

2. 將用戶端 ID 與密鑰儲存在 Secret Manager 中。（請參閱[建立密鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#create-secret)。）

3. 在[開發期間](https://docs.cloud.google.com/agent-builder/agent-engine/develop/custom#secret-manager)從您的代理程式存取該密鑰。

> [!NOTE]
> **注意：** 詳情請參閱[設定 OAuth 2.0](https://developers.google.com/identity/protocols/oauth2/)。如需 OAuth 用戶端類型的詳細資訊，請參閱[瞭解詳情](https://support.google.com/cloud/answer/6158849)。

### 建立 OAuth 用戶端憑證

1. 在 Google Cloud 主控台中，前往 **Google Auth Platform \> Clients**（用戶端）頁面。

   [前往 Google Auth Platform \> Clients](https://console.cloud.google.com/auth/clients)
2. （如有需要）如果畫面顯示「Google Auth Platform not configured yet」（Google Auth Platform 尚未設定），點選 **Get Started**（開始使用）並填寫 **Project Configurations**（專案設定）。（之後可以再更新。）如需生產環境就緒的詳情，請參閱 [OAuth 2.0 政策合規](https://developers.google.com/identity/protocols/oauth2/production-readiness/policy-compliance)。

3. 點選 **Create Client**（建立用戶端）。

4. 將 **Application type**（應用程式類型）設為 `Web application`。

5. 將 OAuth 用戶端的名稱設為 `OAUTH_CLIENT_DISPLAY_NAME`。

6. 在 **Authorized redirect URIs**（已授權的重新導向 URI）下，加入 `REDIRECT_URI` 的 URI。

7. 在 Client Secrets（用戶端密鑰）下，點選「download JSON」（下載 JSON）按鈕。系統會下載一個
   `client_secret.json` 檔案，內容如下：

```python
{'web': {
    'client_id': "CLIENT_ID",
    'client_secret': "CLIENT_SECRET",
    'project_id': "PROJECT_ID",
    'redirect_uris': [REDIRECT_URIs],
    'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
    'token_uri': 'https://www.googleapis.com/oauth2/v3/token',
    'auth_provider_x509_cert_url': 'https://www.googleapis.com/oauth2/v1/certs',
    'javascript_origins': "JAVASCRIPT_ORIGINS",  # Optional.
}}
```

1. 將用戶端 ID 與密鑰儲存在 [Secret Manager](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-agent-access.md.txt#create-secret) 中，例如：

```python
from google.cloud import secretmanager
import google_crc32c
import json

client = secretmanager.SecretManagerServiceClient()
secret = client.create_secret(request={
    "parent": "projects/PROJECT_ID",
    "secret_id": "OAUTH_SECRET_ID", # e.g. "oauth-client-demo"
    "secret": {
        "labels": {"type": "oauth_client"},
        "replication": {"automatic": {}},
    },
})

payload_bytes = json.dumps(cred).encode("UTF-8")
crc32c = google_crc32c.Checksum()
crc32c.update(payload_bytes)

client.add_secret_version(request={
    "parent": secret.name,
    "payload": {
        "data": payload_bytes,
        "data_crc32c": int(crc32c.hexdigest(), 16),
    },
})
```

> [!NOTE]
> **注意：** 您可以透過 [Google Cloud 主控台](https://console.cloud.google.com/security/secret-manager)確認 OAuth 用戶端憑證已儲存在 Secret Manager 中。

### 列出 OAuth 用戶端

1. 在 Google Cloud 主控台中，前往列出 OAuth 用戶端憑證的 **Google Auth Platform \> Clients**（用戶端）頁面。

   [前往 Google Auth Platform \> Clients](https://console.cloud.google.com/auth/clients)

### 刪除 OAuth 用戶端

1. 在 Google Cloud 主控台中，前往 **Google Auth Platform \> Clients**（用戶端）頁面。

   [前往 Google Auth Platform \> Clients](https://console.cloud.google.com/auth/clients)
2. 選取要刪除的 OAuth 用戶端憑證，然後點選刪除。

## 客戶管理的加密金鑰（CMEK）

依預設，Google Cloud 會使用 Google 管理的加密金鑰，自動加密靜態資料。
如果您對保護資料的金鑰有特定的合規或法規要求，可以為已部署的
代理程式使用[客戶管理的加密金鑰（CMEK）](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。

如需 CMEK 的一般要求，以及在 Gemini Enterprise Agent Platform 中使用 CMEK 的指引，請參閱
[Gemini Enterprise Agent Platform 的 CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt)
文件，包括：

- 專案設定（計費與已啟用的 API）
- 建立金鑰環與金鑰
- 所需的權限授予

若要為您的代理程式啟用 CMEK，您需要在建立 Agent Platform 執行個體時，透過 `encryption_spec`
指定您的 Cloud Key Management Service 金鑰。程式碼範例請參閱
[設定客戶管理的加密金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt#cmek)。

### 限制

將 CMEK 搭配
Agent Runtime 使用時，適用以下限制：

- **多區域與全域端點限制：** Agent Runtime 上已部署的
  代理程式僅支援 Cloud Key Management Service 中的單一區域金鑰，且
  金鑰環與金鑰所在的區域必須與您的 Agent Platform
  執行個體所在區域相符。在多區域端點（`us` 或 `eu`）上部署啟用 CMEK 的代理程式執行階段
  並不受支援。不過，如果您建立一個獨立的上層 Agent Platform 執行個體而不部署代理程式
  執行階段程式碼（用來儲存 [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#cmek) 或
  [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt#cmek) 資料），您可以在區域與多區域
  位置（`us` 搭配 `us` 金鑰，或 `eu` 搭配 `europe` 金鑰）設定 CMEK。`global`
  端點不支援任何資源的 CMEK。

- **CMEK 執行個體的加密金鑰無法更新：** 代理程式一旦以 CMEK 金鑰
  部署，該部署的加密金鑰就無法變更。若要使用新金鑰，您必須部署新的 Agent Platform 執行個體。

- **特定中繼資料與營運資料不會以您的金鑰加密：** CMEK
  會加密代理程式靜態的核心資料。不過，特定的中繼資料與
  執行階段營運資料**不會**以您的金鑰加密，而是
  使用 Google 的預設加密方式加密，包括：

  - 代理程式中繼資料：
    - 顯示名稱
    - 說明
  - 執行階段營運資料：
    - 服務帳戶電子郵件
    - 代理程式物件類別方法名稱
    - 環境變數

## VPC Service Controls（VPC-SC）

Agent Runtime 支援 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)，
可強化資料安全性並降低資料外洩的風險。

設定 VPC Service Controls 後，已部署的代理程式仍可安全存取
Google API 與服務（例如 BigQuery API、Cloud SQL Admin API 與
Agent Platform API），確保在您定義的周界內順暢運作。
更重要的是，VPC Service Controls 能有效封鎖所有公開網際網路存取，
將資料移動限制在您授權的網路邊界內，大幅強化
企業的安全態勢。

> [!NOTE]
> **注意：** 如果您在 VPC-SC 環境中使用 Agent Runtime，可能需要在周界中設定額外的輸入規則，允許來自 Agent Runtime Service Agent（`service-PROJECT_NUMBER
> @gcp-sa-aiplatform-re.iam.gserviceaccount.com`）的輸入流量。

可用的部署選項列於[部署
代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent)。
視您的部署選項而定，需要設定下列輸入規則：

- 對於以 pickle 為基礎的部署，需要允許輸入至 `storage.googleapis.com` 服務與 `artifactregistry.googleapis.com` 服務。
- 對於以原始碼為基礎的部署、以 git 為基礎的部署，以及自帶 Dockerfile（BYOD）部署，需要允許輸入至 `artifactregistry.googleapis.com` 服務。
- 對於自帶容器（BYOC）部署，不需要額外的輸入規則。

### 搭配 Agent Gateway 使用 VPC Service Controls

對於 2026 年 9 月 8 日之後建立的 Agent-to-Anywhere（輸出）部署，
Agent Gateway 支援 VPC Service Controls。若要在
VPC Service Controls 服務周界內搭配 Agent Gateway 執行 Agent Runtime，您的部署必須符合
下列要求：

- 閘道必須使用代理程式連線範本（`AgentConnectivityTemplate`），並將 `vpcEgress` 設為 `ALL_TRAFFIC`，讓所有向外的代理程式流量都經由您的 VPC 網路路由。
- 您的 VPC 網路必須為 `googleapis.com.` 設定私有的 Cloud DNS 區域與 DNS 對等互連，將 Google API 流量解析至 `restricted.googleapis.com`（`199.36.153.4/30`）或內部的 Private Service Connect 端點。
- 如果您的代理程式繫結至強制執行的閘道，您必須在 Agent Registry 中將所需的區域與 mTLS `Agent Platform API` 端點加入許可清單。

逐步設定說明請參閱下列資源：

- [Agent Gateway 的 VPC Service Controls 合規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/set-up-vpc-connectivity.md.txt#vpc-sc-compliance)
- [透過 Agent Gateway 路由 Agent Runtime 流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)
- [Sessions 的 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt#vpc-sc)
