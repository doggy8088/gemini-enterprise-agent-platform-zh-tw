---
title: "雲端環境"
original_title: "Cloud Environment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment"
lastmod: "2026-11-20T00:25:30+00:00"
---

為協助您開始使用 Gemini Enterprise Agent Platform，本頁將引導您建立 Google Cloud 專案並啟用 Agent Platform API。如果您沒有執行這些工作的權限，請
[請管理員](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt#ask_admin)為您設定
專案並啟用 Gemini Enterprise Agent Platform。本頁也會說明如何在本地開發環境中設定 Google Cloud CLI。

## 設定專案

請按照下列步驟設定專案：

> [!NOTE]
> **注意：**如果您是為團隊設定專案的管理員，請參閱[為團隊設定專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/set-up-project.md.txt)。

## 設定驗證

1. 選取符合您計畫存取 API 方式的分頁：

### Console


使用 Google Cloud 控制台存取 Google Cloud 服務與 API 時，您不需要設定驗證。

### gcloud

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分識別提供者 (IdP)，必須先
   [使用同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   如要[初始化](https://docs.cloud.google.com/sdk/docs/initializing) gcloud CLI，請執行下列指令：

   ```bash
   gcloud init
   ```
4.
   初始化 gcloud CLI 後，請更新 CLI 並安裝必要元件：

   ```bash
   gcloud components update
   gcloud components install beta
   ```


如要設定 gcloud CLI 使用服務帳戶模擬來向 Google API 進行驗證，而非使用您的使用者憑證，請執行下列指令：

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```


如需更多資訊，請參閱[服務帳戶模擬](https://docs.cloud.google.com/docs/authentication/use-service-account-impersonation.md.txt)。

### 用戶端程式庫


如要在本地開發環境中使用用戶端程式庫，請安裝並初始化 gcloud CLI，然後使用您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分識別提供者 (IdP)，必須先
   [使用同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   初始化 gcloud CLI 後，請更新 CLI 並安裝必要元件：

   ```bash
   gcloud components update
   gcloud components install beta
   ```
4.

   如果您使用本地殼層，請為您的使用者帳戶建立本地驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要這麼做。


   如果傳回驗證錯誤，且您使用的是外部身分識別提供者 (IdP)，請確認您已
   [使用同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


如需更多資訊，請參閱
[為本地開發環境設定 ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)
（Google Cloud 驗證文件）。


如要設定本地 ADC 檔案使用服務帳戶模擬來向 Google API 進行驗證，而非使用您的使用者憑證，請執行下列指令：

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```


如需更多資訊，請參閱[服務帳戶模擬](https://docs.cloud.google.com/docs/authentication/use-service-account-impersonation.md.txt)。

### REST


如要在本地開發環境中使用 REST API，您可以使用提供給 gcloud CLI 的憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分識別提供者 (IdP)，必須先
   [使用同盟身分識別登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   初始化 gcloud CLI 後，請更新 CLI 並安裝必要元件：

   ```bash
   gcloud components update
   gcloud components install beta
   ```


如需更多資訊，請參閱
[使用 REST 進行驗證](https://docs.cloud.google.com/docs/authentication/rest.md.txt)
（Google Cloud 驗證文件）。


您可以使用服務帳戶模擬，為 REST API 請求產生存取 token。如需更多資訊，請參閱
[模擬的服務帳戶](https://docs.cloud.google.com/docs/authentication/rest.md.txt#impersonated-sa)。
2. 
3. 如需瞭解如何為正式環境設定驗證，請參閱 Google Cloud 驗證文件中的[為在 Google Cloud 上執行的程式碼設定應用程式預設憑證](https://docs.cloud.google.com/docs/authentication/set-up-adc-attached-service-account.md.txt)。

<br />

## 請管理員為您設定 Gemini Enterprise Agent Platform 專案

本節說明管理員如何授予使用 Gemini Enterprise Agent Platform 所需的角色。

1. 決定有意義的專案名稱與專案 ID，以識別您的專案。如果您隸屬於某個機構，或計畫建立多個專案，請考量遵循哪些命名慣例與[資料夾](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy.md.txt#folders)階層，以使專案組織架構清晰。
2. 必要角色：
   1. 大多數 Gemini Enterprise Agent Platform 功能的存取權，是由 [Agent Platform 使用者](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user) (`roles/aiplatform.user`) IAM 角色授予，應該足以滿足大多數 Gemini Enterprise Agent Platform 使用者的需求。如需完整控制 Gemini Enterprise Agent Platform 資源，您可以要求 [Agent Platform 管理員](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.admin) (`roles/aiplatform.admin`) 角色。如要瞭解這些角色與其他 Gemini Enterprise Agent Platform 角色之間的差異，請參閱[使用 IAM 進行 Gemini Enterprise Agent Platform 存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control)。
   2. 如果您還打算在 Google Cloud 中使用 [Gemini Enterprise Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction)，請要求管理員授予您專案的 [Notebooks 管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin) (`roles/notebooks.admin`) IAM 角色，以及專案或 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts#default_service_account)上的 [服務帳戶使用者](https://docs.cloud.google.com/iam/docs/roles-permissions/iam#iam.serviceAccountUser) (`roles/iam.serviceAccountUser`) IAM 角色。
   3. 此外，如要啟用必要的 API，您需要 [Service Usage 管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage#serviceusage.serviceUsageAdmin) (`roles/serviceusage.serviceUsageAdmin`) IAM 角色，否則管理員需要按照前幾個步驟為您啟用 API。
3. 請管理員為您啟用 Agent Platform API。如果您獲授 [Service Usage 管理員](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage#serviceusage.serviceUsageAdmin) (`roles/serviceusage.serviceUsageAdmin`) IAM 角色，就可以自行完成這項操作。

> [!NOTE]
> **注意：**Agent Platform 中的某些工作需要您使用 Agent Platform 以外的其他 Google Cloud 產品。舉例來說，在大多數情況下，建立自訂訓練管線時必須使用 Cloud Storage 與 Artifact Registry。您可能需要執行額外的設定工作，才能使用其他 Google Cloud 產品。

## 後續步驟

- 閱讀 [Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning)。

- 逐步完成其中一個 [使用 Agent Platform 的教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials)。

- 瞭解如何
  [使用 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)，
  這是與 Agent Platform 互動的另一種方式。
