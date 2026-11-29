---
title: "排定筆記本執行"
original_title: "Schedule a notebook run"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart"
lastmod: "2026-11-20T00:24:58+00:00"
---

# 排定筆記本執行

本頁說明如何使用
Gemini Enterprise Agent Platform Workbench 執行器
以每小時排程執行 Python 筆記本檔案。

## 事前準備

### 必要角色


若要取得建立 Agent Platform Workbench 執行個體及開啟 JupyterLab 所需的權限，

請要求管理員授予您專案上的下列 IAM 角色：

- [Notebooks Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.admin) (`roles/notebooks.admin`)
- [Service Account User](https://docs.cloud.google.com/iam/docs/roles-permissions/iam.md.txt#iam.serviceAccountUser) (`roles/iam.serviceAccountUser`)


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得所需權限。

## 建立執行個體與範例筆記本檔案

1. [建立執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart#create-instance)。

   > [!NOTE]
   > **注意：** 如果您為執行個體選擇 JupyterLab 4 做為 JupyterLab 版本，執行個體會使用 Gemini Enterprise Agent Platform 排程器來排定筆記本執行作業。

2. [開啟 JupyterLab](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart.md.txt#open-jupyterlab)。

3. [開啟新的筆記本檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart#open-a-new-notebook-file)。

4. 在筆記本檔案的第一個儲存格中，輸入下列內容：

   ```python
   # Import datetime
   import datetime

   # Get the time and print it
   datetime.datetime.now()
   print(datetime.datetime.now())
   ```
5. 若要確認筆記本檔案已儲存，請選取
   **檔案 \> 儲存筆記本**。

## 授予執行個體服務帳戶權限


為確保執行個體的服務帳戶具備與 Agent Platform Workbench 執行器互動所需的
權限，

請要求管理員授予執行個體的服務帳戶專案上的下列 IAM 角色：

**重要事項：** 您必須將這些角色授予執行個體的服務帳戶，*而非*授予您的使用者帳戶。將角色授予錯誤的主體可能會導致權限錯誤。

- [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner) (`roles/notebooks.runner`)
- [Storage Admin](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.admin) (`roles/storage.admin`)


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


管理員也可能可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 授予執行個體的服務帳戶所需權限。

### 限制

在 JupyterLab 4 執行個體中排定筆記本執行時，請考量下列限制：

- 在 JupyterLab 4 中排定筆記本執行時，Agent Platform Workbench 會將筆記本目前狀態的副本儲存在 Cloud Storage 中，然後依照排程執行這份副本。如果您編輯原始筆記本，必須建立新的排程來執行更新後的版本。

## 排定執行作業

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。

   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在執行個體名稱旁邊，按一下 **開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。
3. 在 **檔案瀏覽器** 中，
   按兩下範例筆記本檔案將其開啟。

4. 按一下 ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **執行** 按鈕。

5. 在 **提交筆記本至執行器** 對話方塊的 **類型** 欄位中，
   選取 **以排程為準的定期執行作業**。

   根據預設，執行器會每小時在整點 `00` 分執行您的筆記本檔案。
6. 在 **進階選項** 中，
   於 **Cloud Storage 值區** 欄位中輸入值區名稱，
   然後按一下 **建立並選取**。
   執行器會將筆記本輸出內容
   儲存在 Cloud Storage 值區中。

7. 按一下 **提交**。

   您的筆記本檔案會依照您設定的排程
   自動執行。

> [!NOTE]
> **注意：** 即使執行個體已關閉，執行器仍會依照排程執行您的筆記本檔案。

完成本文件所述的任務後，您可以刪除建立的資源，避免
持續產生費用。如需瞭解詳情，請參閱
[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/schedule-notebook-run-quickstart.md.txt#clean-up)。

## 查看、分享及匯入已執行的筆記本檔案

使用執行個體的 JupyterLab 介面，
您可以查看筆記本輸出內容、與他人分享結果，
並將已執行的筆記本檔案匯入 JupyterLab。

> [!NOTE]
> **注意：** 若要使用 Google Cloud 主控台查看及分享執行結果，請前往 [**執行作業**](https://console.cloud.google.com/agent-platform/workbench/executions) 頁面，然後按一下 **查看結果**。

### 查看執行結果

1. 在 JupyterLab 的導覽選單中，按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **筆記本執行器** 按鈕。

2. 按一下 **執行作業** 分頁。

3. 在您要查看的執行作業下方，按一下 **查看結果**。

   執行器會在新的瀏覽器分頁中開啟您的結果。

### 分享執行結果

1. 在執行個體的
   JupyterLab 使用者介面中，
   於導覽選單中按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **筆記本執行器** 按鈕。

2. 按一下 **執行作業** 分頁。

3. 在您要分享的執行作業旁邊，
   按一下選項選單，
   然後選取 **分享執行結果**。

4. 依照對話方塊中的指示，
   授予使用者執行結果的存取權。

### 將已執行的筆記本匯入 JupyterLab

1. 在執行個體的
   JupyterLab 使用者介面中，
   於導覽選單中按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **筆記本執行器** 按鈕。

2. 按一下 **執行作業** 分頁。

3. 在您要匯入的執行作業旁邊，
   按一下選項選單，
   然後選取 **匯入已執行的筆記本**。

4. 如果出現 **選取核心** 對話方塊，
   請選取您要開啟筆記本的核心。

   執行器會在 JupyterLab 中開啟已執行的筆記本檔案，
   並將這個筆記本檔案儲存在
   JupyterLab 檔案瀏覽器中名為 **imported_notebook_jobs** 的資料夾內。

## 查看或刪除排程

您可以透過 Google Cloud 主控台或
執行個體的 JupyterLab 使用者介面查看及刪除排程。

### 查看排程

查看排程可以瞭解排程的頻率設定，
或查看筆記本檔案執行的最近五筆結果。

### 主控台

1. 在 Google Cloud 主控台中，前往 **排程** 頁面。

   [前往「排程」](https://console.cloud.google.com/agent-platform/workbench/schedules)
2. 針對您要查看的排程，
   按一下排程名稱。

   在 **排程詳細資料** 頁面上，您可以查看排程的最近
   五次執行作業。
3. 在執行作業名稱旁邊，按一下 **查看結果** 以開啟
   已執行的筆記本檔案。

   執行器會在新的瀏覽器分頁中開啟您的結果。

### JupyterLab

1. 在執行個體的
   JupyterLab 使用者介面中，
   於導覽選單中按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **筆記本執行器** 按鈕。

2. 按一下 **排程** 分頁。

3. 在您要查看的執行作業下方，按一下 **查看最新的執行結果**。

   執行器會在新的瀏覽器分頁中開啟您的結果。

### 刪除排程

刪除排程不會刪除該排程產生的執行作業。

### 主控台

1. 在 Google Cloud 主控台中，前往 **排程** 頁面。

   [前往「排程」](https://console.cloud.google.com/agent-platform/workbench/schedules)
2. 選取您要刪除的排程。

3. 按一下 **刪除**。

### JupyterLab

1. 在執行個體的
   JupyterLab 使用者介面中，
   於導覽選單中按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-executor.png) **筆記本執行器** 按鈕。

2. 按一下 **排程** 分頁。

3. 按一下排程名稱。該排程的 **排程詳細資料** 頁面
   會在 Google Cloud 主控台中開啟。

4. 按一下 **刪除**。

## 清理


為避免 Google Cloud 帳戶因本頁使用的資源而
產生費用，請按照下列步驟操作。

### 刪除執行個體

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。

   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 選取您要刪除的執行個體。

3. 按一下 **刪除**。

### 刪除專案

如果您在 Agent Platform Workbench 執行個體以外的地方使用了資源，
例如建立排程所需的 Cloud Storage 值區，
您可能想刪除專案，以避免產生額外費用。

> [!CAUTION]
> **注意** ：刪除專案會產生下列影響：
>
> - **專案中的所有內容都會遭到刪除。** 如果您為本文件的任務使用了現有專案，刪除專案時，也會刪除您在專案中完成的其他工作。
> - **自訂專案 ID 會遺失。** 建立這個專案時，您可能建立了日後想使用的自訂專案 ID。若要保留使用專案 ID 的網址（例如 `appspot.com` 網址），請刪除專案內的特定資源，而非刪除整個專案。
>
>
> 如果您打算探索多種架構、教學課程或快速入門，建議重複使用專案，
> 以免超出專案配額上限。

1. 在 Google Cloud 主控台中，前往 **管理資源** 頁面。

   [前往「管理資源」](https://console.cloud.google.com/iam-admin/projects)
2. 在專案清單中，選取您要刪除的專案，然後按一下 **刪除**。
3. 在對話方塊中輸入專案 ID，然後按一下 **關閉** 以刪除專案。

<br />

## 後續步驟

> [!NOTE]
> 如要查看將筆記本執行排定為更完整工作流程一環的範例，
> 請在下列其中一個環境中執行「Train a multi-class classification model for ads-targeting」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/ads_targetting/training-multi-class-classification-model-for-ads-targeting-usecase.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fworkbench%2Fads_targetting%2Ftraining-multi-class-classification-model-for-ads-targeting-usecase.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/workbench/ads_targetting/training-multi-class-classification-model-for-ads-targeting-usecase.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/ads_targetting/training-multi-class-classification-model-for-ads-targeting-usecase.ipynb)
