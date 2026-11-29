---
title: "Cloud Storage"
original_title: "Cloud Storage"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cloud-storage"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何將 Cloud Storage 值區掛載到 Gemini Enterprise Agent Platform Workbench 執行個體的 JupyterLab 介面，以便瀏覽儲存在 Cloud Storage 中的檔案。您也可以開啟並編輯與 JupyterLab 相容的檔案，例如文字檔和筆記本（IPYNB）檔案。

## 總覽

Agent Platform Workbench 執行個體內含 Cloud Storage 整合功能，可讓您掛載 Cloud Storage 值區。這表示您可以從 JupyterLab 介面內瀏覽值區的內容，並使用相容的檔案。

您可以存取執行個體有權存取的任何 Cloud Storage 值區和檔案，這些值區和檔案須與您的 Agent Platform Workbench 執行個體位於同一專案。

> [!NOTE]
> **注意：** 您的 Agent Platform Workbench 執行個體對 Cloud Storage 的存取權，取決於您用來授權執行個體存取的單一使用者或服務帳戶。例如，如果您授權某個特定服務帳戶存取您的執行個體，您也必須授權該服務帳戶存取您想在 JupyterLab 中使用的 Cloud Storage 值區。

## 事前準備

<br />

### 必要角色


若要取得將 Cloud Storage 值區掛載到 Agent Platform Workbench 執行個體所需的權限，

請要求管理員授予您以下 IAM 角色：

- [Notebooks Runner](https://docs.cloud.google.com/iam/docs/roles-permissions/notebooks.md.txt#notebooks.runner)（`roles/notebooks.runner`），套用於專案
- [Storage Object User](https://docs.cloud.google.com/iam/docs/roles-permissions/storage.md.txt#storage.objectUser)（`roles/storage.objectUser`），套用於 Agent Platform Workbench 執行個體的服務帳戶


如需瞭解授予角色的相關資訊，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


您或許也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)取得所需權限。

### 啟用共用儲存空間掛載的必要權限

若要在 Agent Platform Workbench 執行個體中啟用共用儲存空間掛載，請要求管理員授予您的 Agent Platform Workbench 執行個體服務帳戶專案層級的 `storage.buckets.list` 權限。

**掛載共用儲存空間**按鈕要出現在 Agent Platform Workbench 執行個體的 JupyterLab 介面中，必須具備 `storage.buckets.list` 權限。

## 建立值區和 Agent Platform Workbench 執行個體

您必須至少能存取一個與 Agent Platform Workbench 執行個體位於同一專案的 Cloud Storage 值區。

1. 如果您需要建立 Cloud Storage 值區，請參閱[建立值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。
2. 如果您尚未建立，請在與 Cloud Storage 值區相同的專案中[建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create.md.txt)。

## 開啟 JupyterLab

1. 在 Google Cloud 主控台中，前往**執行個體**頁面。


   [前往執行個體](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在 Agent Platform Workbench 執行個體名稱旁邊，按一下**開啟 JupyterLab**。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

## 掛載 Cloud Storage 值區

若要掛載並存取 Cloud Storage 值區，請執行下列步驟：

1. 在 JupyterLab 中，確認已選取**檔案瀏覽器**分頁。

2. 在左側邊欄中，按一下 ![掛載共用儲存空間按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-mount-shared-storage.png)**掛載共用儲存空間**按鈕。如果您看不到這個按鈕，請拖曳邊欄右側以展開邊欄，直到看到按鈕為止。

   ![左側邊欄右上角的「掛載共用儲存空間」按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/instances/images/mount-shared-storage-button.png)
3. 在**值區名稱**欄位中，輸入您要掛載的 Cloud Storage 值區名稱。

4. 按一下**掛載**。

5. 您的 Cloud Storage 值區會以資料夾的形式出現在左側邊欄的**檔案瀏覽器**分頁中。按兩下該資料夾即可開啟並瀏覽內容。

## 疑難排解

如需診斷並解決將 Cloud Storage 值區掛載到執行個體時發生的問題，請參閱[疑難排解 Agent Platform Workbench](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/troubleshooting-workbench#instances)。

## 後續步驟

- 進一步瞭解 [Cloud Storage](https://docs.cloud.google.com/storage/docs/introduction.md.txt)。

- 瞭解如何[在 JupyterLab 中查詢 BigQuery 資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery)。
