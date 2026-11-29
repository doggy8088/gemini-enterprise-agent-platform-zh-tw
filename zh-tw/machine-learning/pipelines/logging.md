---
title: "記錄"
original_title: "Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/logging"
lastmod: "2026-11-20T00:25:30+00:00"
---

定義、建置並執行管道後，您可以查看及查詢管道工作和管道任務的記錄項目。進一步瞭解[Gemini Enterprise API 的記錄項目](https://docs.cloud.google.com/logging/docs/api/platform-logs.md.txt#vertex_ai_api)。

這項功能會產生相關費用。[進一步瞭解 Cloud Logging 定價](https://docs.cloud.google.com/logging#pricing)。

## 查看管道工作的 Gemini Enterprise 記錄

請依照下列指示，在 Google Cloud 控制台或 Google Cloud CLI 中查看 Agent Platform Pipelines 工作的記錄。

### 控制台

1. 啟用 Cloud Logging API：

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=logging)
2. 在 Google Cloud 控制台中，前往 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
3. 在頁面頂端選取現有的 Gemini Enterprise Agent Platform 專案。

4. 在 **Query builder** 中，加入下列項目：

   - **Resource**：選取 **Vertex Pipelines Job**。在對話方塊中，選取一個 Agent Platform Pipelines 工作。
   - **Log names**：在 Gemini Enterprise Agent Platform 區段中，選取 `aiplatform.googlapis.com/pipeline_job_events`。
   - **Severity**：選取記錄層級。
   - **Time range**：選取預設範圍或建立自訂範圍。

### gcloud

1. 執行下列指令以啟用 Cloud Logging API：

   ```bash
   gcloud services enable logging.googleapis.com
   ```
2.


   執行

   [gcloud logging read](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read.md.txt)

   指令：

   #### Linux、macOS 或 Cloud Shell

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" \
       --limit=LIMIT
   ```

   #### Windows (PowerShell)

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" `
       --limit=LIMIT
   ```

   #### Windows (cmd.exe)

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_events" ^
       --limit=LIMIT
   ```

   <br />

## 查看管道任務的 Gemini Enterprise API 記錄

請依照下列指示，在 Google Cloud 控制台或 Google Cloud CLI 中查看 Agent Platform Pipelines 任務的記錄。

### 控制台

1. 啟用 Cloud Logging API：

   [啟用 API](https://console.cloud.google.com/apis/enableflow?apiid=logging)
2. 在 Google Cloud 控制台中，前往 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
3. 在頁面頂端選取現有的 Gemini Enterprise Agent Platform 專案。

4. 在 **Query builder** 中，加入下列項目：

   - **Resource**：選取 **Vertex Pipelines Job**。在對話方塊中，選取一個 Agent Platform Pipelines 工作。
   - **Log names**：在 Gemini Enterprise Agent Platform 區段中，選取 `aiplatform.googlapis.com/pipeline_job_task_events`。
   - **Severity**：選取記錄層級。
   - **Time range**：選取預設範圍或建立自訂範圍。

### gcloud

1. 執行下列指令以啟用 Cloud Logging API：

   ```bash
   gcloud services enable logging.googleapis.com
   ```
2.


   執行

   [gcloud logging read](https://docs.cloud.google.com/sdk/gcloud/reference/logging/read.md.txt)

   指令：

   #### Linux、macOS 或 Cloud Shell

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" \
       --limit=LIMIT
   ```

   #### Windows (PowerShell)

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" `
       --limit=LIMIT
   ```

   #### Windows (cmd.exe)

   > [!NOTE]
   > **注意：** 請確認您已執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)；或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，以完成 Google Cloud CLI 的驗證初始化並設定專案。

   ```bash
   gcloud logging read "projects/PROJECT_ID/logs/aiplatform.googleapis.com/pipeline_job_task_events" ^
       --limit=LIMIT
   ```

   <br />

## 後續步驟

- 瞭解如何[查看管道指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt)。

- 瞭解如何[在 Logs Explorer 中建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#build-custom-metrics)，以監控管道工作失敗率。

- 瞭解如何[設定電子郵件通知](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/email-notifications.md.txt)。
