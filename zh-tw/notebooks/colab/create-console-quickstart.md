---
title: "使用 Google Cloud 控制台建立 Colab Enterprise 筆記本"
original_title: "Create a Colab Enterprise notebook by using the Google Cloud console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-console-quickstart"
lastmod: "2026-11-11T17:56:52+00:00"
---

# 使用 Google Cloud 控制台建立 Colab Enterprise 筆記本

瞭解如何使用 Google Cloud 控制台建立 Colab Enterprise 筆記本，並在預設執行階段上執行其程式碼。本頁也說明如何重新命名、匯入及刪除筆記本。

## 開始之前

### 所需角色


若要取得建立 Colab Enterprise 筆記本並在執行階段上執行筆記本程式碼所需的權限，

請要求管理員在專案上授予您 Colab Enterprise User ([`roles/aiplatform.colabEnterpriseUser`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.colabEnterpriseUser)) IAM 角色。


如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。其中一個或多個所需角色包含 `dataform.repositories.list` 權限。在專案中獲授 `dataform.repositories.list` 權限或 [Code Creator (`roles/dataform.codeCreator`)](https://docs.cloud.google.com/dataform/docs/access-control#dataform.codeCreator) 角色的使用者，可以使用 Dataform API 或 Dataform 命令列介面 (CLI) 列出該專案中程式碼資產的名稱。使用 BigQuery Studio 的非管理員只能看到自己建立或與自己共用的程式碼資產。

## 建立筆記本

若要使用 Google Cloud 控制台建立 Colab Enterprise 筆記本：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取要建立筆記本的區域。

3. 按一下 **New notebook**。

   Agent Platform 會建立並開啟您的筆記本。

完成本文件所述工作後，您可以刪除所建立的資源，避免繼續產生費用。詳情請參閱[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-console-quickstart.md.txt#clean-up)。

## 在預設執行階段中執行程式碼

若要在預設執行階段上執行 Colab Enterprise 筆記本的程式碼，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含筆記本的區域。

3. 按一下要開啟的筆記本。

4. 將指標停留在要執行的程式碼儲存格上，然後按一下 ![](https://docs.cloud.google.com/static/colab/images/icon-run-cell.png) **Run cell** 按鈕。

5. 如果這是您第一次使用已啟用終端使用者憑證的執行階段進行連線，系統會顯示 **Sign in** 對話方塊。

   預設執行階段已啟用終端使用者憑證，方便您[執行與 Google Cloud 互動的程式碼](https://docs.cloud.google.com/colab/docs/run-code-adc)。

   若要授予 Colab Enterprise 存取您使用者憑證的權限，請完成下列步驟：
   1. 在 **Sign in** 對話方塊中，按一下您的使用者帳戶。

   2. 選取 **See, edit, configure, and delete your Google Cloud data...**，授予 Colab Enterprise 存取您使用者憑證的權限。

      ![核取方塊位於陳述旁邊，該陳述為「See, edit, configure, and delete your Google Cloud data and see the email address for your Google Account.」](https://docs.cloud.google.com/static/colab/images/access-checkbox.png)
   3. 按一下 **Continue**。

執行階段啟動後，Colab Enterprise 會連線至執行階段，並執行儲存格中的程式碼。

## 重新命名筆記本

若要重新命名 Colab Enterprise 筆記本：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含筆記本的區域。

3. 在要重新命名的筆記本旁邊，按一下 **Actions** 選單，然後選取 **Rename**。

4. 在 **Rename notebook** 對話方塊中，變更筆記本名稱，然後按一下 **Rename**。

## 匯入筆記本

若要將筆記本匯入 Colab Enterprise：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取要匯入筆記本的區域。

3. 按一下 **Import**。

4. 在 **Import notebooks** 對話方塊中，選取 **Import source**。

5. 如果您選取：

   - **Your computer**：前往並選取要匯入的筆記本檔案。
   - **Cloud Storage**：前往並選取 Cloud Storage 中的筆記本。
   - **URL**：輸入要匯入的筆記本檔案的網址。

   筆記本必須小於 20 MB。
6. 若要新增其他筆記本，請按一下 **Add notebook**。

7. 新增要匯入的筆記本後，按一下 **Import**。

   Colab Enterprise 會匯入您的筆記本檔案。

## 清理


若要避免 Google Cloud 帳戶因本頁使用的資源而產生費用，請按照下列步驟操作。

若要避免 Google Cloud 帳戶因本教學課程使用的資源而產生費用，請刪除包含資源的專案，或保留專案並刪除個別資源。

### 刪除專案

> [!CAUTION]
> **警告**：刪除專案會產生下列影響：
>
> - **專案中的所有內容都會遭到刪除。** 如果您使用現有專案執行本文件中的工作，刪除專案時也會刪除您在專案中完成的其他工作。
> - **自訂專案 ID 會遺失。** 建立這個專案時，您可能建立了日後想使用的自訂專案 ID。若要保留使用專案 ID 的網址 (例如 `appspot.com` 網址)，請刪除專案內的特定資源，而不要刪除整個專案。
>
>
> 如果您打算探索多種架構、教學課程或快速入門導覽課程，重複使用專案有助於避免超出專案配額限制。

1. 在 Google Cloud 控制台中，前往 **Manage resources** 頁面。

   [前往 Manage resources](https://console.cloud.google.com/iam-admin/projects)
2. 在專案清單中，選取要刪除的專案，然後按一下 **Delete**。
3. 在對話方塊中，輸入專案 ID，然後按一下 **Shut down** 以刪除專案。

### 刪除筆記本

若要刪除 Colab Enterprise 筆記本：

1. 在 Google Cloud 控制台中，前往 Colab Enterprise **My notebooks** 頁面。

   [前往 My notebooks](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. 在 **Region** 選單中，選取包含要刪除的筆記本的區域。

3. 在要刪除的筆記本旁邊，按一下 **Actions** 選單，然後選取 **Delete notebook**。

4. 在 **Delete notebook** 對話方塊中，按一下 **Confirm**。

## 後續步驟

- 閱讀 [Colab Enterprise 簡介](https://docs.cloud.google.com/colab/docs/introduction)。

- 若要尋找可協助您快速開始專案的筆記本，請參閱[筆記本圖庫](https://console.cloud.google.com/agent-platform/colab/notebook-gallery)。

- [連線至執行階段](https://docs.cloud.google.com/colab/docs/connect-to-runtime.md.txt)。
