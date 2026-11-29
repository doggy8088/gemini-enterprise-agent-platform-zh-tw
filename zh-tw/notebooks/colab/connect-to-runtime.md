---
title: "連線至執行階段"
original_title: "Connect to Runtime"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明如何在 Colab Enterprise 中連線至執行階段。

若要在筆記本中執行程式碼，必須連線至執行階段。*執行階段* (runtime) 是執行程式碼的運算資源。

## 開始之前

## 使用不同方法連線

本頁說明如何使用以下方法連線至執行階段：

- [使用預設執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#default)
- [連線至現有執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#existing)
- [建立執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#create)

## 使用預設執行階段

本節說明如何連線至預設執行階段。

### 所需角色


若要取得在 Colab Enterprise 筆記本中連線至預設執行階段所需的權限，

請要求管理員在專案上授予您 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseUser)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

### 連線至預設執行階段

首次在筆記本中執行程式碼時，Colab Enterprise 會自動連線至預設執行階段，除非您[指定其他執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#connect-existing)。

若要在不執行程式碼的情況下連線至預設執行階段，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含筆記本的區域。

3. 按一下要開啟的筆記本。如果尚未建立筆記本，請[建立筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart.md.txt#create)。

4. 在筆記本中，按一下 **Connect**。

   ![](https://docs.cloud.google.com/static/colab/images/connect-button.png)

5. 如果這是您第一次使用已啟用終端使用者憑證的執行階段進行連線，系統會顯示 **Sign in** 對話方塊。

   預設執行階段預設已啟用終端使用者憑證。若要使用無法存取您使用者憑證的執行階段，請[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template.md.txt)，並停用終端使用者憑證。

   若要授予 Colab Enterprise 存取您使用者憑證的權限，請完成下列步驟：
   1. 在 **Sign in** 對話方塊中，按一下您的使用者帳戶。

   2. 選取 **See, edit, configure, and delete your Google Cloud data...**，授予 Colab Enterprise 存取您使用者憑證的權限。

      ![核取方塊位於陳述旁邊，該陳述為「See, edit, configure, and delete your Google Cloud data and see the email address for your Google Account.」](https://docs.cloud.google.com/static/colab/images/access-checkbox.png)
   3. 按一下 **Continue**。

Colab Enterprise 會連線至預設執行階段。如果預設執行階段未執行，Colab Enterprise 會先啟動預設執行階段，再連線至該執行階段。

## 連線至現有執行階段

本節說明如何使用 **Connect to Agent Platform runtime** 對話方塊連線至現有執行階段。

### 所需角色


若要取得在 Colab Enterprise 筆記本中連線至現有執行階段所需的權限，

請要求管理員在專案上授予您 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseUser)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

### 連線至現有執行階段

若要連線至現有執行階段：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含筆記本的區域。

3. 按一下要開啟的筆記本。如果尚未建立筆記本，請[建立筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart.md.txt#create)。

4. 在筆記本中，按一下 **Additional connection options** 展開器箭頭，然後選取 **Connect to a runtime**。

   ![](https://docs.cloud.google.com/static/colab/images/additional-connection-options.png)

   系統會開啟 **Connect to Agent Platform runtime** 對話方塊。
5. 在 **Select a runtime** 欄位中，選取 **Connect to an existing runtime**。

6. 在 **Select an existing runtime option** 欄位中，選取要連線的執行階段。如果清單中沒有任何執行階段，請[建立執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#create)或[連線至預設執行階段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/connect-to-runtime.md.txt#default)。

7. 按一下 **Connect**。

8. 如果執行階段已啟用終端使用者憑證，且這是您第一次使用已啟用終端使用者憑證的執行階段進行連線，系統會顯示 **Sign in** 對話方塊。

   若要使用無法存取您使用者憑證的執行階段，請[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template.md.txt)，並停用終端使用者憑證。

   若要授予 Colab Enterprise 存取您使用者憑證的權限，請完成下列步驟：
   1. 在 **Sign in** 對話方塊中，按一下您的使用者帳戶。

   2. 選取 **See, edit, configure, and delete your Google Cloud data...**，授予 Colab Enterprise 存取您使用者憑證的權限。

      ![核取方塊位於陳述旁邊，該陳述為「See, edit, configure, and delete your Google Cloud data and see the email address for your Google Account.」](https://docs.cloud.google.com/static/colab/images/access-checkbox.png)
   3. 按一下 **Continue**。

Colab Enterprise 會連線至執行階段。如果執行階段未執行，Colab Enterprise 會先啟動執行階段，再連線至該執行階段。

## 建立執行階段

本節說明如何使用 **Connect to Agent Platform runtime** 對話方塊建立執行階段並連線至該執行階段。或者，您也可以[從 **Runtimes** 分頁建立執行階段](https://docs.cloud.google.com/colab/docs/create-runtime)。

### 所需角色


若要取得在 Colab Enterprise 中建立執行階段所需的權限，

請要求管理員在專案上授予您 Colab Enterprise Admin ([`roles/aiplatform.colabEnterpriseAdmin`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseAdmin)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

### 建立執行階段並連線至該執行階段

若要使用 **Connect to Agent Platform runtime** 對話方塊建立執行階段並連線至該執行階段：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含筆記本的區域。

3. 按一下要開啟的筆記本。如果尚未建立筆記本，請[建立筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart.md.txt#create)。

4. 在筆記本中，按一下 **Additional connection options** 展開器箭頭，然後選取 **Connect to a runtime**。

   ![](https://docs.cloud.google.com/static/colab/images/additional-connection-options.png)

   系統會開啟 **Connect to Agent Platform runtime** 對話方塊。
5. 在 **Select a runtime** 欄位中，選取 **Create new runtime**。

6. 在 **Runtime template** 選單中，選取執行階段範本。如果未列出任何執行階段範本，請[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template)。

7. 在 **Runtime name** 欄位中，輸入執行階段的名稱。

8. 按一下 **Connect**。

9. 如果所選執行階段範本已啟用終端使用者憑證，且這是您第一次使用已啟用終端使用者憑證的執行階段進行連線，系統會顯示 **Sign in** 對話方塊。

   若要使用無法存取您使用者憑證的執行階段，請[建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template.md.txt)，並停用終端使用者憑證。

   若要授予 Colab Enterprise 存取您使用者憑證的權限，請完成下列步驟：
   1. 在 **Sign in** 對話方塊中，按一下您的使用者帳戶。

   2. 選取 **See, edit, configure, and delete your Google Cloud data...**，授予 Colab Enterprise 存取您使用者憑證的權限。

      ![核取方塊位於陳述旁邊，該陳述為「See, edit, configure, and delete your Google Cloud data and see the email address for your Google Account.」](https://docs.cloud.google.com/static/colab/images/access-checkbox.png)
   3. 按一下 **Continue**。

Colab Enterprise 會啟動預設執行階段，再連線至該執行階段。

## 執行階段管理

根據預設，建立執行階段時，您會自動取得刪除 (`aiplatform.googleapis.com/notebookRuntimes.delete`) 和啟動 (`aiplatform.googleapis.com/notebookRuntimes.start`) 該執行階段所需的權限。

如要瞭解如何管理執行階段，包括刪除、啟動或中斷與執行階段的連線，請參閱[管理執行階段](https://docs.cloud.google.com/colab/docs/manage-runtimes.md.txt)。

## 疑難排解

本節說明如何解決 Colab Enterprise 中連線至執行階段的問題。

### 無法連線至執行階段

這個問題可能由多種原因造成。最常見的原因如下：

#### 瀏覽器封鎖第三方 Cookie


您使用的瀏覽器封鎖了 Colab Enterprise 用來與執行階段建立 HTTPS 連線的第三方 Cookie。

若要解決這個問題，請設定瀏覽器設定，允許來自 `*.aiplatform-notebook.googleusercontent.com` 網域的 `DATALAB_TUNNEL_TOKEN` 第三方 Cookie。

<br />

#### 網路封鎖傳送至筆記本網域的輸出流量


網路的防火牆規則封鎖了傳送至 `*.aiplatform-notebook.cloud.google.com` 或 `*aiplatform.googleapis.com` 的輸出流量。

若要解決這個問題，請設定網路的防火牆規則，允許傳送至 `*.aiplatform-notebook.cloud.google.com` 和 `*aiplatform.googleapis.com` 的輸出流量。

<br />

## 後續步驟

- 進一步瞭解[執行階段與執行階段範本](https://docs.cloud.google.com/colab/docs/runtimes.md.txt)。
- [建立執行階段範本](https://docs.cloud.google.com/colab/docs/create-runtime-template.md.txt)。
- 若要尋找可協助您快速開始專案的筆記本，請參閱[筆記本圖庫](https://console.cloud.google.com/agent-platform/colab/notebook-gallery)。
