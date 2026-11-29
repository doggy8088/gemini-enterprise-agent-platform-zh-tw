---
title: "影像分類 AutoML"
original_title: "Image Classification AutoML"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl"
lastmod: "2026-11-20T00:25:30+00:00"
---

如果您打算使用 Agent Platform SDK for Python，請確認初始化用戶端的服務帳戶具備
[Vertex AI Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.serviceAgent)
（`roles/aiplatform.serviceAgent`）IAM 角色。

您將設定 Google Cloud 專案以使用 Gemini Enterprise Agent Platform。接著建立 Cloud Storage 值區，並複製要用於訓練 AutoML 影像分類模型的影像檔案。

本教學課程包含以下幾個頁面：

1. 設定您的專案與環境。

2. [建立影像分類資料集並匯入影像。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)

3. [訓練 AutoML 影像分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)

4. [評估並分析模型效能。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)

5. [將模型部署至端點並傳送預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)

6. [清理您的專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)

每個頁面都假設您已完成本教學課程前幾頁的操作說明。

## 開始之前

使用 Gemini Enterprise Agent Platform 功能之前，請完成下列步驟。

1. 在 Google Cloud 主控台中，前往專案選取器頁面。

   [前往專案選取器](https://console.cloud.google.com/projectselector2/home/dashboard)
2. 選取或建立 Google Cloud 專案。

   **選取或建立專案所需的角色**
   - **選取專案**：選取專案不需要特定的 IAM 角色，您可以選取任何已授予您角色的專案。
   - **建立專案**：建立專案需要 Project Creator 角色（`roles/resourcemanager.projectCreator`），該角色包含 `resourcemanager.projects.create` 權限。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access).

   > [!NOTE]
   > **Note**: 如果您不打算保留在此程序中建立的資源，請建立專案，而不要選取現有專案。完成這些步驟後，您可以刪除該專案，移除與專案相關的所有資源。

3.
   [確認已為您的 Google Cloud 專案啟用帳單](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project).

4. 開啟 [Cloud Shell](https://docs.cloud.google.com/shell/docs/launching-cloud-shell-editor.md.txt)。Cloud Shell 是 Google Cloud 的互動式殼層環境，可讓您透過網頁瀏覽器管理專案與資源。
[前往 Cloud Shell](https://ssh.cloud.google.com/cloudshell/editor)
5. 在 Cloud Shell 中，將目前的專案設為您的 Google Cloud 專案 ID，並將其儲存在 `projectid` 殼層變數中：

   ```
     gcloud config set project PROJECT_ID &&
     projectid=PROJECT_ID &&
     echo $projectid
   ```
   將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。您可以在 Google Cloud 主控台中找到專案 ID。詳情請參閱[尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id).
6.


   啟用 IAM、Compute Engine、Notebooks、Cloud Storage 和 Agent Platform API（如果尚未啟用）：


   **啟用 API 所需的角色**


   如要啟用 API，您需要 `serviceusage.services.enable` 權限。如果是您建立了專案，您可能已透過 Owner 角色（`roles/owner`）擁有這項權限。否則，您可以透過 Service Usage Admin 角色（`roles/serviceusage.serviceUsageAdmin`）取得這項權限。
   [瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt).

   ```bash
   gcloud services enable iam.googleapis.com  compute.googleapis.com notebooks.googleapis.com storage.googleapis.com aiplatform.googleapis.com
   ```
7.
   將角色授予您的使用者帳戶。針對下列每個 IAM 角色，各執行一次以下指令：
   `roles/aiplatform.user, roles/storage.admin`

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
   ```

   替換下列內容：
   - `PROJECT_ID`：您的專案 ID。
   - `USER_IDENTIFIER`：您的使用者帳戶識別碼。例如 `myemail@example.com`。
   - `ROLE`：您授予使用者帳戶的 IAM 角色。
Agent Platform User（`roles/aiplatform.user`）IAM 角色可讓您存取 Gemini Enterprise Agent Platform 中的所有資源。[Storage Admin](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt)（`roles/storage.admin`）角色，您將文件的訓練資料集儲存在 Cloud Storage。

## 後續步驟

請依循[本教學課程的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)，使用 Google Cloud 主控台建立影像分類資料集，並匯入公開 Cloud Storage 值區中代管的影像。