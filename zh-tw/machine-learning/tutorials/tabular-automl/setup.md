---
title: "設定"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/setup"
lastmod: "2026-11-20T00:25:38+00:00"
---

本教學將逐步引導您完成在 Google Cloud 控制台中訓練表格資料模型並取得預測結果所需的步驟。如果您打算使用 Agent Platform SDK for Python，請確認初始化用戶端的服務帳戶具備
[Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.serviceAgent)
(`roles/aiplatform.serviceAgent`) IAM 角色。

在本教學的這個部分，您將設定 Google Cloud 專案以使用
Gemini Enterprise Agent Platform，並設定一個含有訓練 AutoML 模型所需文件的 Cloud Storage 值區。

## 設定您的專案與環境

1. 在 Google Cloud 控制台中，前往專案選取器頁面。

   [前往專案選取器](https://console.cloud.google.com/projectselector2/home/dashboard)
2. 選取或建立 Google Cloud 專案。

   **選取或建立專案所需的角色**
   - **選取專案**：選取專案不需要特定的 IAM 角色——您可以選取任何已授予您角色的專案。
   - **建立專案**：如要建立專案，您需要 Project Creator 角色 (`roles/resourcemanager.projectCreator`)，其中包含 `resourcemanager.projects.create` 權限。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。

   > [!NOTE]
   > **注意**：如果您不打算保留在這個程序中建立的資源，請建立專案，而不要選取現有專案。完成這些步驟後，您可以刪除專案，移除與該專案相關的所有資源。

3.
   [確認已為您的 Google Cloud 專案啟用帳單](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

4. 開啟 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor.md.txt)。Cloud Shell 是 Google Cloud 的互動式殼層環境，可讓您透過網頁瀏覽器管理專案與資源。
[前往 Cloud Shell](https://ssh.cloud.google.com/cloudshell/editor)
5. 在 Cloud Shell 中，將目前的專案設為您的 Google Cloud 專案 ID，並將其儲存在 `projectid` 殼層變數中：

   ```
     gcloud config set project PROJECT_ID &&
     projectid=PROJECT_ID &&
     echo $projectid
   ```
   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。您可以在 Google Cloud 控制台中找到專案 ID。詳情請參閱[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。
6.


   如果尚未啟用，請啟用 IAM、Compute Engine、Notebooks、Cloud Storage 和 Agent Platform API：


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果您建立了專案，則您可能已透過 Owner 角色 (`roles/owner`) 取得這項權限。否則，您可以透過 Service Usage Admin 角色 (`roles/serviceusage.serviceUsageAdmin`) 取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

   ```bash
   gcloud services enable iam.googleapis.com  compute.googleapis.com notebooks.googleapis.com storage.googleapis.com aiplatform.googleapis.com
   ```
7. 
8.
   將角色授予您的使用者帳戶。請針對下列每一個 IAM 角色各執行一次下列指令：
   `roles/aiplatform.user, roles/storage.admin`

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替換下列項目：
   - `PROJECT_ID`：您的專案 ID。
   - `USER_IDENTIFIER`：您的使用者帳戶識別碼。例如 `myemail@example.com`。
   - `ROLE`：授予您使用者帳戶的 IAM 角色。
9. Agent Platform User (`roles/aiplatform.user`) IAM 角色可讓您存取使用 Gemini Enterprise Agent Platform 中的所有資源。[Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) (`roles/storage.admin`) 角色可讓您將文件的訓練資料集儲存在 Cloud Storage 中。

<br />

## 後續步驟

請依照[本教學的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/dataset-train.md.txt)建立表格資料集並訓練分類模型。
