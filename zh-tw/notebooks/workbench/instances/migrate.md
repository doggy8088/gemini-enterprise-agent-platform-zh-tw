---
title: "遷移"
original_title: "Migrate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/migrate"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何將資料與檔案，從現有的 Agent Platform Workbench 執行個體遷移至新的執行個體。

## 遷移時機

如果您無法升級現有執行個體的環境，可能需要將資料遷移至新的 Agent Platform Workbench 執行個體。請參閱[升級 Agent Platform Workbench 執行個體環境的必要條件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade#requirements)。

## 遷移選項

如要將資料與檔案從一個 Agent Platform Workbench 執行個體遷移至另一個執行個體，請考慮使用下列方法：

- **使用 GitHub**：使用 JupyterLab 的 Git 擴充功能，將資料與檔案複製到 GitHub 存放區。

- **使用 Cloud Storage 與終端機**：使用終端機將資料與檔案複製到 Cloud Storage，再複製到另一個執行個體。

- **在 JupyterLab 筆記本中使用 Cloud Storage**：在各自執行個體的筆記本儲存格中執行指令，將資料與檔案複製到 Cloud Storage，再複製到另一個執行個體。

本指南說明如何使用 Cloud Storage 與終端機遷移資料與檔案。

## 必要條件

您必須擁有 Agent Platform Workbench 執行個體的終端機存取權。終端機存取權是在建立執行個體時手動設定。建立執行個體後，便無法變更終端機存取權設定。

## 開始之前

在 Agent Platform Workbench 執行個體所在的同一專案中[建立 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/creating-buckets.md.txt)。

## 將資料遷移至新的 Agent Platform Workbench 執行個體

如要使用 Cloud Storage 與終端機，將資料與檔案遷移至新的 Agent Platform Workbench 執行個體，請完成下列步驟。

1. 在 Agent Platform Workbench 執行個體的 JupyterLab 介面中，選取 **File \> New \> Terminal**，開啟終端機視窗。

2. 使用 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt) 將使用者資料複製到 Cloud Storage 值區。以下範例指令會將執行個體 `/home/jupyter/` 目錄中的所有檔案，複製到 Cloud Storage 值區中的目錄。

   ```bash
   gcloud storage cp /home/jupyter/* gs://BUCKET_NAMEPATH --recursive
   ```

   請替換下列內容：
   - `BUCKET_NAME`：Cloud Storage 值區的名稱
   - `PATH`：要將檔案複製到的目錄路徑，例如：`/copy/jupyter/`
3. 開啟 Agent Platform Workbench 執行個體的 JupyterLab 介面。

4. 在 Agent Platform Workbench 執行個體的 JupyterLab 介面中，選取 **File \> New \> Terminal**，開啟終端機視窗。

5. 使用 gcloud CLI 在新執行個體上還原資料。以下範例指令會將 Cloud Storage 目錄中的所有檔案，複製到您的新執行個體的 `/home/jupyter/` 目錄。

   ```bash
   gcloud storage cp gs://BUCKET_NAMEPATH* /home/jupyter/ --recursive
   ```

## 後續步驟

- 瞭解如何[升級 Agent Platform Workbench 執行個體的環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade)。

- 進一步瞭解如何[使用 SSH 存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/ssh-access)連線至您的 Agent Platform Workbench 執行個體。
