---
title: "驗證"
original_title: "Authentication"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication"
lastmod: "2026-11-20T00:25:38+00:00"
---

本文件說明如何以程式設計方式向 Gemini Enterprise Agent Platform Workbench 進行驗證。您如何向 Gemini Enterprise Agent Platform Workbench 進行驗證，取決於您用來存取 API 的介面，以及程式碼執行的環境。


如要進一步瞭解 Google Cloud 驗證，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

## API 存取


Agent Platform Workbench 支援程式化存取。您可以透過下列方式存取 API：

- [用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#client-libraries)
- [Google Cloud CLI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#gcloud)
- [REST](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#rest)

### 用戶端程式庫


[Agent Platform Workbench 用戶端程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/libraries.md.txt)提供高階語言支援，可向 Agent Platform Workbench 進行程式化驗證。


如要向 Google Cloud API 進行驗證呼叫，用戶端程式庫支援[應用程式預設憑證 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)；程式庫會在一組定義的位置中尋找憑證，並使用這些憑證向 API 驗證要求。透過 ADC，您可以在各種環境（例如本機開發或正式環境）中提供憑證給應用程式，而不必修改應用程式程式碼。

### Google Cloud CLI


當您使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud/reference/workbench) 存取 Agent Platform Workbench 時，您會以主體身分向 Google Cloud 進行驗證，由此提供 gcloud CLI 指令所使用的憑證。


如果您機構的安全政策禁止使用者帳戶擁有必要的權限，您可以使用[服務帳戶模擬](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#sa-impersonation)。

如要進一步瞭解，請參閱[為 gcloud CLI 進行驗證](https://docs.cloud.google.com/sdk/docs/authenticate.md.txt)。如要進一步瞭解如何搭配 Agent Platform Workbench 使用 gcloud CLI，請參閱 [gcloud CLI 參考頁面](https://docs.cloud.google.com/sdk/gcloud/reference/workbench)。


### REST


您可以透過使用您的 [gcloud CLI 憑證](https://docs.cloud.google.com/sdk/docs/authenticate.md.txt)，或使用[應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)，向 [Notebooks API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest.md.txt) 進行驗證。如要進一步瞭解 REST 要求的驗證，請參閱[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。

## 設定 Agent Platform Workbench 的驗證


如何設定驗證，取決於程式碼執行的環境。


以下設定驗證的選項是最常使用的選項。如要瞭解更多選項和驗證相關資訊，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

### 本機開發環境


您可以透過下列方式，為本機開發環境設定憑證：

- [適用於用戶端程式庫或第三方工具的使用者憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#client-libs)
- [適用於從指令列發出 REST 要求的使用者憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#rest-requests)
- [服務帳戶模擬](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/authentication.md.txt#sa-impersonation)

#### 用戶端程式庫或第三方工具


在您的本機環境中設定[應用程式預設憑證 (ADC)](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt)：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   安裝完成後，執行下列指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

   ```bash
   gcloud init
   ```


   如果您使用外部身分識別提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2.

   如果您使用本機殼層，請為您的使用者帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不必執行此步驟。


   如果傳回驗證錯誤，且您使用外部身分識別提供者 (IdP)，請確認您已[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


   登入畫面隨即出現。登入後，您的憑證會儲存在 [ADC 使用的本機憑證檔案](https://docs.cloud.google.com/docs/authentication/application-default-credentials.md.txt#personal)中。


如要進一步瞭解如何在本地環境中使用 ADC，請參閱[為本機開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

#### 從指令列發出 REST 要求


從指令列發出 REST 要求時，您可以在傳送要求的指令中加入 [`gcloud auth print-access-token`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token.md.txt)，藉此使用您的 gcloud CLI 憑證。


以下範例會列出指定專案的服務帳戶。您可以對任何 REST 要求使用相同的模式。


使用任何要求資料之前，請先進行下列替換：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。

如要傳送要求，請展開下列其中一個選項：

#### curl (Linux、macOS 或 Cloud Shell)


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts"
```

#### PowerShell (Windows)


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts" | Select-Object -Expand Content
```


如要進一步瞭解如何使用 REST 和 gRPC 進行驗證，請參閱[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。如要瞭解本機 ADC 憑證與 gcloud CLI 憑證之間的差異，請參閱 [gcloud CLI 驗證設定與 ADC 設定](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt#gcloud-credentials)。

#### 服務帳戶模擬


在大多數情況下，您可以使用使用者憑證，從本機開發環境進行驗證。如果無法這麼做，或是您需要測試指派給服務帳戶的權限，可以使用服務帳戶模擬。您必須具備 `iam.serviceAccounts.getAccessToken` 權限，該權限包含在 [Service Account Token Creator](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountTokenCreator) (`roles/iam.serviceAccountTokenCreator`) IAM 角色中。


您可以透過使用 [`gcloud config set` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/config.md.txt)，將 gcloud CLI 設定為使用服務帳戶模擬：

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```


對於特定語言，您可以使用服務帳戶模擬，為用戶端程式庫建立本機 ADC 檔案。這種做法僅支援 Go、Java、Node.js 和 Python 用戶端程式庫，不支援其他語言。如要使用服務帳戶模擬設定本機 ADC 檔案，請將 [`--impersonate-service-account` 旗標](https://docs.cloud.google.com/sdk/gcloud/reference.md.txt#--impersonate-service-account)搭配 [`gcloud auth application-default login` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login.md.txt)使用：

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```


如要進一步瞭解服務帳戶模擬，請參閱[使用服務帳戶模擬](https://docs.cloud.google.com/docs/authentication/use-service-account-impersonation.md.txt)。

### 在 Google Cloud 上


如要驗證在 Google Cloud 上執行的工作負載，請使用附加至程式碼執行所在運算資源的服務帳戶憑證，例如 [Compute Engine 虛擬機器 (VM) 執行個體](https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances.md.txt#using)。這種方法是在 Google Cloud 運算資源上執行程式碼時，建議使用的驗證方法。


對於大多數服務，您必須在建立將執行程式碼的資源時附加服務帳戶；之後無法新增或替換服務帳戶。Compute Engine 是例外，它允許您隨時將服務帳戶附加至 VM 執行個體。

使用 gcloud CLI 建立服務帳戶，並將其附加至您的資源：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

   安裝完成後，執行下列指令來[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

   ```bash
   gcloud init
   ```


   如果您使用外部身分識別提供者 (IdP)，必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。
2. 設定驗證：

   1. 確認您具備建立服務帳戶 IAM 角色 (`roles/iam.serviceAccountCreator`) 和專案 IAM 管理員角色 (`roles/resourcemanager.projectIamAdmin`)。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。
   2.
      建立服務帳戶：

      ```bash
      gcloud iam service-accounts create SERVICE_ACCOUNT_NAME
      ```


      將 `SERVICE_ACCOUNT_NAME` 替換為服務帳戶的名稱。
   3.
      如要提供專案和資源的存取權，請授予服務帳戶一個角色：

      ```bash
      gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com" --role=ROLE
      ```


      替換下列項目：
      - `SERVICE_ACCOUNT_NAME`：服務帳戶的名稱
      - `PROJECT_ID`：建立服務帳戶的專案 ID
      - `ROLE`：要授予的角色

      > [!NOTE]
      > **注意**：`--role` 旗標會影響服務帳戶可以存取專案中的哪些資源。您可以稍後撤銷這些角色或授予其他角色。在正式環境中，請勿授予 Owner、Editor 或 Viewer 角色。請改為授予符合需求的[預先定義的角色](https://docs.cloud.google.com/iam/docs/understanding-roles#predefined_roles)或[自訂角色](https://docs.cloud.google.com/iam/docs/understanding-custom-roles)。

   4. 如要授予服務帳戶另一個角色，請按照上一個步驟的方式執行指令。
   5.
      將必要的角色授予將把服務帳戶附加至其他資源的主體。

      ```bash
      gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com --member="user:USER_EMAIL" --role=roles/iam.serviceAccountUser
      ```


      替換下列項目：
      - `SERVICE_ACCOUNT_NAME`：服務帳戶的名稱
      - `PROJECT_ID`：建立服務帳戶的專案 ID
      - `USER_EMAIL`：Google 帳戶的電子郵件地址
3.
   建立將執行程式碼的資源，並將服務帳戶附加至該資源。舉例來說，如果您使用 Compute Engine：

   建立 Compute Engine 執行個體。設定執行個體如下：
   - 將 `INSTANCE_NAME` 替換為您偏好的執行個體名稱。
   - 將 `--zone` 旗標設定為您要在其中建立執行個體的[可用區](https://docs.cloud.google.com/compute/docs/zones#available)。
   - 將 `--service-account` 旗標設定為您建立的服務帳戶的電子郵件地址。

   ```bash
   gcloud compute instances create INSTANCE_NAME --zone=ZONE --service-account=SERVICE_ACCOUNT_EMAIL
   ```


如要進一步瞭解如何向 Google API 進行驗證，請參閱[驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt)。

### 在地端或使用其他雲端供應商


如要從 Google Cloud 以外設定驗證，建議的方法是使用工作負載身分聯盟。如要進一步瞭解，請參閱驗證文件中的[為地端或另一個雲端供應商設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-on-premises.md.txt)。

## Agent Platform Workbench 的存取控制


向 Agent Platform Workbench 進行驗證後，您必須獲得授權才能存取 Google Cloud 資源。Agent Platform Workbench 使用身分與存取權管理 (IAM) 進行授權。


如要進一步瞭解 Agent Platform Workbench 的角色，請參閱[存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam.md.txt)。如要進一步瞭解 IAM 和授權，請參閱 [IAM 總覽](https://docs.cloud.google.com/iam/docs/overview.md.txt)。

## 後續步驟

- 進一步瞭解 Agent Platform Workbench 執行個體的存取控制：
  - [Agent Platform Workbench 執行個體存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/iam.md.txt)
  - [管理 Agent Platform Workbench 執行個體的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access.md.txt)
  - [管理 Agent Platform Workbench 執行個體中 JupyterLab 的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/manage-access-jupyterlab.md.txt)
- 瞭解 [Google Cloud 驗證方法](https://docs.cloud.google.com/docs/authentication.md.txt#auth-decision-tree)。
- 查看[驗證使用案例](https://docs.cloud.google.com/docs/authentication/use-cases.md.txt)清單。
