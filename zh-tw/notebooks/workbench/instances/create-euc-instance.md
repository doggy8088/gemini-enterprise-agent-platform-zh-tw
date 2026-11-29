---
title: "建立 EUC 執行個體"
original_title: "Create an EUC instance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-euc-instance"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何建立 Gemini Enterprise Agent Platform Workbench 執行個體，該執行個體可透過您的使用者憑證存取 Google Cloud 服務與 API。

您的使用者憑證是與您的 Google 帳戶相關聯的憑證。您的使用者憑證會決定您的 Google 帳戶可以存取哪些 Google Cloud 服務與 API。

依預設，當您在 Agent Platform Workbench 執行個體中執行程式碼時，執行個體可以使用與執行個體服務帳戶相關聯的憑證來存取 Google Cloud 服務與 API。這表示執行個體對 Google Cloud 的存取權與服務帳戶相同。

本頁說明如何建立並設定執行個體，使其對 Google Cloud 的存取權與您的使用者憑證相同。

## 總覽

Agent Platform Workbench 使用全域 Google 代管的 OAuth 用戶端來管理使用者憑證存取權，其範圍涵蓋使用者專案中的 Google Cloud 資源。使用者必須同意 OAuth 用戶端為每個 Agent Platform Workbench 執行個體管理其憑證。此操作每個執行個體只需執行一次，方式是在 Google Cloud 控制台中按一下 **Open JupyterLab** 按鈕時開啟的對話方塊中完成。

用於建立 Agent Platform Workbench 執行個體的服務帳戶是下列服務代理：

`service-PROJECT_NUMBER@gcp-sa-notebooks-vm.iam.gserviceaccount.com`。

此服務代理為匯出記錄等必要服務提供有限權限。如果啟用了終端使用者憑證功能，使用者無法指定不同的服務帳戶。

已啟用終端使用者憑證的執行個體，其 VM 資源上會附加 `notebooks-managed-euc: true` Compute Engine 標籤與 `euc-enabled: true` 中繼資料鍵，以表示已啟用此功能。

## 使用啟動後指令碼建立執行個體

您可以使用啟動後指令碼，在執行個體啟動後執行動作。如果您在 Agent Platform Workbench 執行個體上啟用終端使用者憑證，憑證在啟動時尚不可用，只有在執行個體擁有者首次存取 JupyterLab 介面後才可使用。由於這項延遲，您的指令碼必須先輪詢憑證是否可用，再執行需要驗證的指令。為了讓指令碼能夠執行，您必須授予執行個體的服務帳戶權限，使其能夠從 Cloud Storage 位置讀取指令碼檔案。基於安全考量，執行個體建立後，您無法變更指令碼位置。

支援使用終端使用者憑證的執行個體的啟動後指令碼目前處於私人 GA 階段。如要瞭解如何存取此版本，請參閱 [存取權申請頁面](https://docs.google.com/forms/d/e/1FAIpQLSdzNZUFsRRbB0KaMCObGUYzIo6lK3X2tO7JZOm_DZrUhBYw5Q/viewform)。

## 限制

規劃專案時，請考量下列限制：

- Agent Platform Workbench 使用全域 Google 代管的 OAuth 用戶端來管理使用者憑證存取權。機構無法制定精細的控制措施、存取 OAuth 用戶端，或使用記錄來檢查 OAuth 用戶端的使用情形。

- 為了保護使用代管使用者憑證的 Agent Platform Workbench 執行個體的安全，**使用者無法執行下列操作**：

  - 使用 SSH 存取執行個體。
  - 執行 [Compute Engine 啟動指令碼](https://docs.cloud.google.com/compute/docs/instances/startup-scripts/linux.md.txt)。
  - 存取詳細的 VM 頁面。
  - 使用非 Google 建立的映像。
- 不支援使用 [第三方憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance)，因為 OAuth 用戶端僅支援 Google 代管的 OAuth 憑證。

## 開始之前

<br />

### 必要角色


要取得建立 Agent Platform Workbench 執行個體所需的權限，

請要求管理員在專案上授予您 [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner) (`roles/notebooks.runner`) IAM 角色。


如要進一步瞭解授予角色的相關資訊，請參閱 [管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得所需的權限。

## 建立單一使用者執行個體

要使用 Google Cloud 控制台建立 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 按一下 **Create new**。

3. 在 **New instance** 對話方塊中，按一下 **Advanced options**。

4. 在 **Create instance** 對話方塊的 **Details** 部分，為新執行個體提供下列資訊：

   - **Name**：為新執行個體提供名稱。名稱必須以字母開頭，後接最多 62 個小寫字母、數字或連字號 (-)，且不得以連字號結尾。
   - **Region** 與 **Zone**：為新執行個體選取區域與可用區。為了獲得最佳網路效能，請選取地理位置最接近您的區域。請參閱可用的 [Agent Platform Workbench 位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#instances)。
5. 在 **IAM and Security** 部分，選取 **Single user**。

6. 在 **User email** 欄位中，輸入要授予存取權的使用者帳戶。如果指定的使用者不是執行個體的建立者，您必須在執行個體的服務帳戶上授予指定使用者 [Service Account User 角色](https://docs.cloud.google.com/iam/docs/service-account-permissions#user-role) (`roles/iam.serviceAccountUser`)。

7. 選取 **Enable managed end user credentials**。

8. 完成執行個體建立對話方塊的其餘部分，然後按一下 **Create**。

   Agent Platform Workbench 會建立執行個體並自動啟動。當執行個體可供使用時，Agent Platform Workbench 會在 Google Cloud 控制台中啟用 **Open JupyterLab** 連結。
9. 使用者必須同意 OAuth 用戶端為每個 Agent Platform Workbench 執行個體管理其憑證。此操作每個執行個體只需執行一次。要授予同意權，請按一下 **Open JupyterLab**，並完成隨即出現的對話方塊。

   如果您在未授予同意權的情況下嘗試存取執行個體，JupyterLab 會顯示訊息，要求您從 Google Cloud 控制台開啟 JupyterLab 進行驗證。
10. 要確認終端使用者憑證可在 JupyterLab 中使用，請在 JupyterLab 中開啟終端機，並輸入下列指令：

    ```bash
    gcloud auth list
    ```

## 使用您的使用者憑證驗證執行個體

Agent Platform Workbench 可以使用應用程式預設憑證 (ADC)，以您的使用者憑證向 Google Cloud 服務與 API 進行驗證。本節說明如果任何限制導致您無法啟用代管憑證，如何將使用者憑證提供給 ADC。

驗證步驟取決於您使用的是 Google 帳戶還是第三方憑證。

### Google 帳戶

能夠在執行個體上存取 JupyterLab 後，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在執行個體名稱旁邊，按一下 **Open JupyterLab**。

3. 在 JupyterLab 中，依序選取 **File \> New \> Terminal**。

4. 在終端機視窗中，執行下列指令：

   ```bash
   gcloud auth login
   ```
5. 輸入 `Y`。

6. 按照指示複製驗證碼並輸入終端機。

### 第三方憑證

如果您 [使用第三方憑證建立了執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-third-party-instance)，請在 JupyterLab Proxy 可用後執行下列操作：

1. 使用同盟 JupyterLab Proxy 開啟 JupyterLab。

2. 在 JupyterLab 中，依序選取 **File \> New \> Terminal**。

3. 使用無頭登入方式建立 Workforce Identity Federation [憑證檔案](https://docs.cloud.google.com/iam/docs/workforce-sign-in-okta.md.txt)。

4. 在終端機視窗中，執行下列指令：

   ```bash
   gcloud auth login --cred-file="CREDENTIAL_FILE"
   ```

   將 <var translate="no">CREDENTIAL_FILE</var> 替換為您建立的憑證檔案路徑與名稱。
5. 按照指示，透過第三方驗證入口網站進行驗證。

6. 使用下列指令，確認可透過執行個體存取您的憑證：

   ```bash
   gcloud auth list
   ```
