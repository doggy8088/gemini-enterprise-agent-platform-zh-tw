---
title: "驗證"
original_title: "Authentication"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication"
lastmod: "2026-11-11T18:22:32+00:00"
---

本文件說明如何以程式設計方式向 Gemini Enterprise Agent Platform 進行驗證。您向 Gemini Enterprise Agent Platform 進行驗證的方式，取決於您用來存取 API 的介面，以及程式碼執行的環境。如需使用 Agent Platform API 的資訊，請參閱 [API 與參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis.md.txt)。如果您是想向 Gemini Enterprise Agent Platform Workbench 進行驗證，請參閱[向 Gemini Enterprise Agent Platform Workbench 進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication)。

如需 Google Cloud 驗證的詳細資訊，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

## API 存取

Agent Platform 支援程式設計存取。您可以透過以下方式存取 API：

- [用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libraries)
- [Google Cloud CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#gcloud)
- [REST](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#rest)

### 用戶端程式庫

[Agent Platform 用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt)提供高階語言支援，讓您以程式設計方式向 Agent Platform 進行驗證。

如要驗證對 Google Cloud API 的呼叫，用戶端程式庫支援 [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)；程式庫會在一組定義的位置中尋找憑證，並使用這些憑證來驗證對 API 的請求。透過 ADC，您可以在本機開發或正式環境等各種環境中，讓應用程式取得憑證，無須修改應用程式程式碼。

### Google Cloud CLI

當您使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud/reference/ai.md.txt) 存取 Agent Platform 時，您會以主體身分向 Google Cloud 進行驗證，該主體提供 gcloud CLI 指令所使用的憑證。

如果貴組織的安全政策不允許使用者帳戶擁有必要權限，您可以使用[服務帳戶模擬](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#sa-impersonation)。

如需詳細資訊，請參閱[為 gcloud CLI 進行驗證](https://docs.cloud.google.com/sdk/docs/authenticate.md.txt)。如需搭配 Agent Platform 使用 gcloud CLI 的詳細資訊，請參閱 [gcloud CLI 參考頁面](https://docs.cloud.google.com/sdk/gcloud/reference/ai.md.txt)。

### REST

您可以使用 [gcloud CLI 憑證](https://docs.cloud.google.com/sdk/docs/authenticate.md.txt)，或使用 [Application Default Credentials](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)，向 [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest.md.txt) 進行驗證。如需 REST 請求驗證的詳細資訊，請參閱[為使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## API 金鑰

API 金鑰提供一種將 API 呼叫與專案建立關聯的方式，用於計費與配額目的，而無須判定呼叫者的身分。API 金鑰只能搭配支援 API 金鑰的 API 方法使用。

Agent Platform 為以下 API 方法支援 API 金鑰：

- `generateContent`
- `streamGenerateContent`

如需搭配 Agent Platform 使用 API 金鑰的詳細資訊，請參閱[使用 API 金鑰進行驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt)。

如需使用 API 金鑰的一般資訊，請參閱[使用 API 金鑰進行驗證](https://docs.cloud.google.com/docs/authentication/api-keys.md.txt)。

## 為 Agent Platform 設定驗證

您設定驗證的方式，取決於程式碼執行的環境。

以下設定驗證的選項是最常用的。如需更多選項與驗證資訊，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

在完成這些指示之前，您必須先完成 Agent Platform 的基本設定，如[設定專案與開發環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)所述。

### 本機開發環境

您可以透過以下方式，為本機開發環境設定憑證：

- [用戶端程式庫或第三方工具的使用者憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#client-libs)
- [從指令列發出 REST 請求的使用者憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#rest-requests)
- [服務帳戶模擬](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication.md.txt#sa-impersonation)

#### 用戶端程式庫或第三方工具

在本機環境中設定 [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   安裝後，執行以下指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

   ```bash
   gcloud init
   ```

   如果您使用外部身分提供者 (IdP)，必須先[使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則無須執行此步驟。

   如果傳回驗證錯誤，且您使用外部身分提供者 (IdP)，請確認您已[使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

   登入畫面隨即顯示。登入後，您的憑證會儲存在 [ADC 使用的本機憑證檔案](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt#personal)中。

如需在本機環境中使用 ADC 的詳細資訊，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

#### 從指令列發出 REST 請求

當您從指令列發出 REST 請求時，可以在傳送請求的指令中包含 [`gcloud auth print-access-token`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token.md.txt)，以使用您的 gcloud CLI 憑證。

以下範例列出指定專案的服務帳戶。您可以對任何 REST 請求使用相同模式。

使用任何請求資料之前，請先進行以下替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

執行以下指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts"
```

#### PowerShell (Windows)

執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts" | Select-Object -Expand Content
```

如需使用 REST 與 gRPC 進行驗證的詳細資訊，請參閱[為使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。如需本機 ADC 憑證與 gcloud CLI 憑證之間差異的資訊，請參閱 [gcloud CLI 驗證設定與 ADC 設定](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt#gcloud-credentials)。

#### 服務帳戶模擬

在大多數情況下，您可以使用使用者憑證，從本機開發環境進行驗證。如果不可行，或如果您需要測試指派給服務帳戶的權限，可以使用服務帳戶模擬。您必須擁有 `iam.serviceAccounts.getAccessToken` 權限，該權限包含在 [Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountTokenCreator) (`roles/iam.serviceAccountTokenCreator`) IAM 角色中。

您可以使用 [`gcloud config set` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/config.md.txt)，設定 gcloud CLI 使用服務帳戶模擬：

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```

對於特定語言，您可以使用服務帳戶模擬，為用戶端程式庫建立本機 ADC 檔案。此做法僅支援 Go、Java、Node.js 與 Python 用戶端程式庫，其他語言不支援。如要透過服務帳戶模擬設定本機 ADC 檔案，請在 [`gcloud auth application-default login` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)中搭配使用 [`--impersonate-service-account` 旗標](https://docs.cloud.google.com/sdk/gcloud/reference.md.txt#--impersonate-service-account)：

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```

如需服務帳戶模擬的詳細資訊，請參閱[使用服務帳戶模擬](https://docs.cloud.google.com/docs/authentication/use-service-account-impersonation.md.txt)。

### 在 Google Cloud 上

如要驗證在 Google Cloud 上執行的工作負載，請使用附加至程式碼執行所在運算資源的服務帳戶憑證，例如 [Compute Engine 虛擬機器 (VM) 執行個體](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances.md.txt#using)。此做法是在 Google Cloud 運算資源上執行程式碼時的首選驗證方法。

對於大多數服務，您必須在建立將執行程式碼的資源時附加服務帳戶；之後無法新增或替換服務帳戶。Compute Engine 是例外，它可讓您隨時將服務帳戶附加至 VM 執行個體。

使用 gcloud CLI 建立服務帳戶，並將其附加至您的資源：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   安裝後，執行以下指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

   ```bash
   gcloud init
   ```

   如果您使用外部身分提供者 (IdP)，必須先[使用您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2. 設定驗證：

   1. 確認您擁有 Create Service Accounts IAM 角色 (`roles/iam.serviceAccountCreator`) 與 Project IAM Admin 角色 (`roles/resourcemanager.projectIamAdmin`)。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。
   2.
      建立服務帳戶：

      ```bash
      gcloud iam service-accounts create SERVICE_ACCOUNT_NAME
      ```

      將 `SERVICE_ACCOUNT_NAME` 替換為服務帳戶的名稱。
   3.
      如要提供對專案與資源的存取權，請將角色授予服務帳戶：

      ```bash
      gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com" --role=ROLE
      ```

      請替換以下項目：
      - `SERVICE_ACCOUNT_NAME`：服務帳戶的名稱
      - `PROJECT_ID`：您建立服務帳戶的專案 ID
      - `ROLE`：要授予的角色

      > [!NOTE]
      > **Note** : The `--role` flag affects which resources the service account can access in your project. You can revoke these roles or grant additional roles later. In production environments, do not grant the Owner, Editor, or Viewer roles. Instead, grant a [predefined role](https://docs.cloud.google.com/iam/docs/understanding-roles#predefined_roles) or [custom role](https://docs.cloud.google.com/iam/docs/understanding-custom-roles) that meets your needs.

   4. 如要將另一個角色授予服務帳戶，請比照前一步驟執行指令。
   5.
      將必要角色授予將把服務帳戶附加至其他資源的主體。

      ```bash
      gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com --member="user:USER_EMAIL" --role=roles/iam.serviceAccountUser
      ```

      請替換以下項目：
      - `SERVICE_ACCOUNT_NAME`：服務帳戶的名稱
      - `PROJECT_ID`：您建立服務帳戶的專案 ID
      - `USER_EMAIL`：Google 帳戶的電子郵件地址
3.
   建立將執行程式碼的資源，並將服務帳戶附加至該資源。例如，如果您使用 Compute Engine：

   建立 Compute Engine 執行個體。依下列方式設定執行個體：
   - 將 `INSTANCE_NAME` 替換為您偏好的執行個體名稱。
   - 將 `--zone` 旗標設為您要在其中建立執行個體的[可用區](https://docs.cloud.google.com/compute/docs/zones#available)。
   - 將 `--service-account` 旗標設為您所建立服務帳戶的電子郵件地址。

   ```bash
   gcloud compute instances create INSTANCE_NAME --zone=ZONE --service-account=SERVICE_ACCOUNT_EMAIL
   ```

如需向 Google API 進行驗證的詳細資訊，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

### 內部部署或在其他雲端供應商上

從 Google Cloud 外部設定驗證的首選方法是使用 workload identity federation。如需詳細資訊，請參閱驗證文件中的[為內部部署或其他雲端供應商設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-on-premises.md.txt)。

## Agent Platform 的存取控制

向 Agent Platform 進行驗證後，您必須獲得授權才能存取 Google Cloud 資源。Agent Platform 使用 Identity and Access Management (IAM) 進行授權。

如需 Agent Platform 角色的詳細資訊，請參閱[使用 IAM 進行 Gemini Enterprise Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt)。如需 IAM 與授權的詳細資訊，請參閱 [IAM 總覽](https://docs.cloud.google.com/iam/docs/overview.md.txt)。

## 後續步驟

- 瞭解如何[向 Gemini Enterprise Agent Platform Workbench 進行驗證。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt)
- 瞭解 [Google Cloud 驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt#auth-decision-tree)。
- 查看[驗證使用案例](https://docs.cloud.google.com/docs/authentication/use-cases.md.txt)清單。
