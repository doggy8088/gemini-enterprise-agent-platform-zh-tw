---
title: "使用 Cloud Storage 備份及還原檔案"
original_title: "Restore Cloud Storage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何使用 Cloud Storage 備份及還原
Gemini Enterprise Agent Platform Workbench 執行個體上的檔案。

## 總覽

本指南說明兩種使用 Cloud Storage 協助您
備份及還原 Agent Platform Workbench 執行個體上檔案的方法：

- [掛載 Cloud Storage 值區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage.md.txt#mount-bucket) 到
  您的 Agent Platform Workbench 執行個體。

- [將檔案匯出至 Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-cloud-storage.md.txt#export-to-storage)
  然後還原檔案。

## 事前準備

<br />

### 必要角色


若要取得將 Cloud Storage 值區掛載到 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您下列 IAM 角色：

- [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner) (`roles/notebooks.runner`)，套用於專案
- [Storage Object User](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectUser) (`roles/storage.objectUser`)，套用於 Agent Platform Workbench 執行個體的服務帳戶


如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您也可能可以透過 [自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles) 或其他 [預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined) 取得所需權限。

## 掛載 Cloud Storage 值區

Agent Platform Workbench 執行個體內含 Cloud Storage 整合功能，
可讓您掛載 Cloud Storage 值區。這表示您可以
從 JupyterLab 介面內瀏覽值區的內容，並使用相容的檔案。

您可以存取執行個體有權存取的任何 Cloud Storage 值區和檔案，
這些值區和檔案須與您的 Agent Platform Workbench 執行個體位於同一專案。

> [!NOTE]
> **注意：** 您的 Agent Platform Workbench 執行個體對 Cloud Storage 的存取權，取決於您用來授權執行個體存取的單一使用者或服務帳戶。例如，如果您授權某個特定服務帳戶存取您的執行個體，您也必須授權該服務帳戶存取您想在 JupyterLab 中使用的 Cloud Storage 值區。

### 啟用共用儲存空間掛載功能的必要權限

若要在 Agent Platform Workbench 執行個體中啟用共用儲存空間掛載功能，
請要求管理員授予執行個體的服務帳戶專案上的 `storage.buckets.list` 權限。

執行個體的 JupyterLab 介面中必須具備 `storage.buckets.list` 權限，
**掛載共用儲存空間** 按鈕才會顯示。

### 建立值區與 Agent Platform Workbench 執行個體

您必須至少能存取一個與 Agent Platform Workbench 執行個體位於同一專案的 Cloud Storage 值區。

1. 如果您需要建立 Cloud Storage 值區，請參閱 [建立值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。
2. 如果您尚未建立，請在與 Cloud Storage 值區相同的專案中 [建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)。

### 開啟 JupyterLab

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。


   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在 Agent Platform Workbench 執行個體名稱旁邊，
   按一下 **開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

### 掛載 Cloud Storage 值區

若要掛載並存取 Cloud Storage 值區，請執行下列步驟：

1. 在 JupyterLab 中，確認已選取
   **檔案瀏覽器** 分頁。

2. 在左側邊欄中，按一下
   ![掛載共用儲存空間按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-mount-shared-storage.png) **掛載
   共用儲存空間** 按鈕。如果您看不到這個按鈕，請拖曳邊欄右側
   以展開邊欄，直到看到按鈕為止。

   ![左側邊欄右上角的「掛載共用儲存空間」按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/mount-shared-storage-button.png)
3. 在 **值區名稱** 欄位中，輸入您要掛載的 Cloud Storage
   值區名稱。

4. 按一下 **掛載**。

5. 您的 Cloud Storage 值區會以資料夾的形式顯示在
   左側邊欄的 **檔案瀏覽器** 分頁中。按兩下該資料夾
   即可開啟並瀏覽內容。

## 從 Cloud Storage 匯出及還原檔案

本節說明如何將檔案匯出至 Cloud Storage，以及
還原位於 Cloud Storage 值區中的檔案。

### 匯出至 Cloud Storage

1. 在 Google Cloud 主控台中，前往 **執行個體** 頁面。


   [前往「執行個體」](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在 Agent Platform Workbench 執行個體名稱旁邊，
   按一下 **開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。
3. 在 JupyterLab 中，確認已選取
   **檔案瀏覽器** 分頁。

4. 在左側邊欄中，按一下
   ![匯出至 Cloud Storage 按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-export-to-gcs.png) **匯出
   至 Cloud Storage** 按鈕。如果您看不到這個按鈕，請拖曳邊欄右側
   以展開邊欄，直到看到按鈕為止。

5. 在 **提供匯出位置** 對話方塊中，輸入您要匯出檔案的
   Cloud Storage 值區名稱。
   如果您需要建立 Cloud Storage 值區，
   請參閱 [建立值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。

   Agent Platform Workbench 會開啟一個新的筆記本，其中包含
   將執行個體檔案匯出至 Cloud Storage 的程式碼。
6. 執行這個儲存格中的程式碼。

### 從 Cloud Storage 還原檔案

若要將檔案還原至 Agent Platform Workbench 執行個體，您可以使用
[gcloud storage cp](https://docs.cloud.google.com/sdk/gcloud/reference/storage/cp) 複製檔案。

在執行個體的其中一個筆記本的儲存格中執行下列程式碼：

```bash
!gcloud storage cp URI /home/jupyter/FILE_NAME
```

請替換下列內容：

- `URI`：您要複製的檔案的 gsutil URI，例如：gs://<var translate="no">BUCKET_NAME</var>/<var translate="no">ZONE</var>/<var translate="no">INSTANCE_ID</var>/<var translate="no">FILE_NAME</var>
- `FILE_NAME`：要複製的檔案名稱

如需瞭解詳情，請參閱 [從值區下載物件](https://docs.cloud.google.com/storage/docs/discover-object-storage-gcloud)。

## 後續步驟

- [使用快照備份及還原資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/restore-snapshot.md.txt)

- [將筆記本儲存至 GitHub](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/save-to-github.md.txt)
