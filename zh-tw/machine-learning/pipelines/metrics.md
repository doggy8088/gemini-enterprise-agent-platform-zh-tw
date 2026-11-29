---
title: "指標"
original_title: "Metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics"
lastmod: "2026-11-20T00:24:58+00:00"
---

定義、建置並執行管道後，您可以在 Metrics Explorer 中查看與管道工作或管道任務相關的指標。此外，您也可以使用 Cloud Logging 建立自訂記錄式指標與快訊，以監控管道失敗等事件。

本頁說明如何執行下列操作：

- [在 Metrics Explorer 中查看標準 Agent Platform Pipelines 指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#view_metrics_explorer)

- [在 Logs Explorer 中建立並查看自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#build-custom-metrics)（預覽版）

在 Cloud Logging 中建立及查看自訂指標會產生相關費用。如需進一步瞭解，請參閱 [Cloud Logging 定價](https://docs.cloud.google.com/logging#pricing)。

## 在 Metrics Explorer 中查看標準 Agent Platform Pipelines 指標

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

您可以在 Metrics Explorer 中查看下列與 Agent Platform Pipelines 相關的指標：

- **管道工作層級指標：**

  - 使用 `Vertex Pipelines Job - PipelineJob duration` 指標，[查看管道執行作業的執行時間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#pipelinejob_duration)。

  - 使用 `Location - Executing PipelineJobs` 指標，[查看管道執行作業的數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#pipelinejob_runs)。

- **管道任務層級指標：**

  - 使用 `Vertex Pipelines Job - Completed PipelineTasks`，[查看已完成的管道任務數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#pipelinetask_completed)。

  - 使用 `Location - Executing PipelineTasks`，[查看管道執行作業中已執行的管道任務數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#pipelinetask_executed)。

### 查看管道工作的執行時間

請依照下列指示，在 Google Cloud 控制台中查看 `Vertex Pipelines Job - PipelineJob duration` 指標：

1. 前往 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Metric** 清單中，選取 **Vertex Pipelines Job** \> **Pipelinejob** \> **PipelineJob duration**。

3. 按一下 **Apply**。

4. 選用：如要篩選查詢，請按一下 **Filter** 指定一或多個條件。例如：

   - 如要查看特定管道工作的執行時間，請使用 `pipeline_job_id` 篩選器。

   - 如要查看特定位置的管道工作執行時間，請使用 `location` 篩選器。

   - 如要查看處於 `PIPELINE_STATE_CANCELLED`、`PIPELINE_STATE_CANCELLING`、`PIPELINE_STATE_FAILED`、`PIPELINE_STATE_PENDING`、`PIPELINE_STATE_RUNNING` 或 `PIPELINE_STATE_SUCCEEDED` 狀態的管道工作執行時間，請使用 `run_state` 篩選器。

### 查看管道執行作業的數量

請依照下列指示，在 Google Cloud 控制台中查看 `Location - Executing PipelineJobs` 指標：

1. 前往 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Metric** 清單中，選取 **Location** \> **Executing_vertexai_pipeline_jobs** \> **Executing PipelineJobs**。

3. 按一下 **Apply**。

4. 選用：如要篩選查詢，請按一下 **Filter** 指定一或多個條件。例如，如要查看特定位置的管道工作數量，請使用 `location` 篩選器。

### 查看已完成的管道任務數量

請依照下列指示，在 Google Cloud 控制台中查看 `Vertex Pipelines Job - Completed PipelineTasks` 指標：

1. 前往 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Metric** 清單中，選取 **Vertex Pipelines Job** \> **Pipelinejob** \> **Completed PipelineTasks**。

3. 按一下 **Apply**。

4. 選用：如要篩選查詢，請按一下 **Filter** 指定一或多個條件。例如：

   - 如要查看特定管道執行作業中已完成的任務數量，請使用 `pipeline_job_id` 篩選器。

   - 如要查看特定位置的管道執行作業中已完成的任務數量，請使用 `location` 篩選器。

### 查看已執行的管道任務數量

請依照下列指示，在 Google Cloud 控制台中查看 `Location - Executing PipelineTasks` 指標：

1. 前往 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Metric** 清單中，選取 **Location** \> **Executing_vertexai_pipeline_tasks** \> **Executing PipelineTasks**。

3. 按一下 **Apply**。

4. 選用：如要篩選查詢，請按一下 **Filter** 指定一或多個條件。例如，如要查看特定位置已執行的管道任務數量，請使用 `location` 篩選器。

## 在 Logs Explorer 中建立並查看自訂指標

您可以在 Google Cloud 控制台中使用 [Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt)，建立自訂[記錄式指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt)，以追蹤並分析管道記錄中的模式。

### 自訂指標範例

本節舉例說明您可以建立的自訂指標，包括下列項目：

- [為失敗的管道工作建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#custom-metric-failed-jobs)

- [為最終管道狀態建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#custom-metric-final-state)

- [查看管道工作失敗率](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#pipeline-job-failure-rate)

#### 為失敗的管道工作建立自訂指標

如要建立自訂記錄式[計數器指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics/counter-metrics.md.txt#create_a_counter_metric)來監控失敗的管道工作，請執行下列操作：

1. 前往 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
2. 選取適當的 Google Cloud 專案。

3. 在 **Resource** 下拉式選單中，選取 **Vertex Pipelines Job**。

4. 在 **Location** 下拉式選單中，選取管道所在的位置。

5. 在 **All pipeline_job_id** 下拉式選單中，選取管道工作的 ID。

6. 按一下 **Apply**。

7. 按一下 **Create Metric**。

8. 在 **Create logs metric** 畫面中：

   1. 設定 **Metric type**：選取 **Counter**。

   2. 在 **Details** 區段中設定下列欄位：

      - **Log metric name**：為記錄指標輸入名稱，例如 `pipelinejob_failed`。請選擇在您的 Google Cloud 專案中，記錄式指標之間唯一的名稱。部分命名限制適用。如需進一步瞭解，請參閱[疑難排解](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting.md.txt#metric-name-restrictions)。
      - **Description**：為指標輸入說明。
      - **Units**：將這個欄位留空，或輸入數字 **1**。
   3. 在 **Filter selection** 區段中定義指標篩選器。請使用[記錄查詢語言](https://docs.cloud.google.com/logging/docs/view/logging-query-language.md.txt)建立篩選器，只收集您想在指標中計數的記錄項目，例如：

          resource.type="aiplatform.googleapis.com/PipelineJob"
          jsonPayload.state="PIPELINE_STATE_FAILED"

      您也可以使用規則運算式來建立指標的篩選器。

      如要開啟面板，查看符合篩選器的記錄項目，請按一下 **Preview logs**。
   4. 選用：在 **Labels** 區段中加入標籤。如需建立標籤的操作說明，請參閱[建立標籤](https://docs.cloud.google.com/logging/docs/logs-based-metrics/labels.md.txt#create-label)。

   5. 如要建立指標，請按一下 **Create metric**。

#### 為最終管道狀態建立自訂指標

如要建立自訂記錄式[計數器指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics/counter-metrics.md.txt#create_a_counter_metric)來監控管道工作的最終狀態，請執行下列操作：

1. 前往 Logs Explorer：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
2. 選取適當的 Google Cloud 專案。

3. 在 **Resource** 下拉式選單中，選取 **Vertex Pipelines Job**。

4. 在 **Location** 下拉式選單中，選取管道所在的位置。

5. 在 **All pipeline_job_id** 下拉式選單中，選取管道工作的 ID。

6. 按一下 **Apply**。

7. 按一下 **Create Metric**。

8. 在 **Create logs metric** 畫面中：

   1. 設定 **Metric type**：選取 **Counter**。

   2. 在 **Details** 區段中設定下列欄位：

      - **Log metric name**：為記錄指標輸入名稱，例如 `Pipeline_state_final`。請選擇在您的 Google Cloud 專案中，記錄式指標之間唯一的名稱。部分命名限制適用。如需進一步瞭解，請參閱[疑難排解](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting.md.txt#metric-name-restrictions)。
      - **Description**：為指標輸入說明。
      - **Units**：將這個欄位留空，或輸入數字 **1**。
   3. 在 **Filter selection** 區段中定義指標篩選器。請使用[記錄查詢語言](https://docs.cloud.google.com/logging/docs/view/logging-query-language.md.txt)建立篩選器，只收集您想在指標中計數的記錄項目，例如：

          resource.type="aiplatform.googleapis.com/PipelineJob"
          jsonPayload.state="PIPELINE_STATE_SUCCEEDED" OR
          "PIPELINE_STATE_FAILED" OR "PIPELINE_STATE_CANCELLED"

      您也可以使用規則運算式來建立指標的篩選器。

      如要開啟面板，查看符合篩選器的記錄項目，請按一下 **Preview logs**。
   4. 選用：在 **Labels** 區段中加入標籤。如需建立標籤的操作說明，請參閱[建立標籤](https://docs.cloud.google.com/logging/docs/logs-based-metrics/labels.md.txt#create-label)。

   5. 如要建立指標，請按一下 **Create metric**。

#### 查看管道工作失敗率

管道工作失敗率的計算方式，是處於最終狀態的管道工作數量與失敗的管道工作數量的比率。如要建立資訊主頁來監控管道工作失敗率，請執行下列操作：

1. 為處於最終狀態的管道工作建立一個監控指標。如需進一步瞭解，請參閱[為最終管道狀態建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#custom-metric-final-state)。

2. 為處於失敗狀態的管道工作建立一個監控指標。如需進一步瞭解，請參閱[為失敗的管道工作建立自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/metrics.md.txt#custom-metric-failed-jobs)。

3. 在 Google Cloud 控制台的 **Monitoring** 區段中，前往 Metrics Explorer 頁面。

   [前往 Metrics Explorer 頁面](https://console.cloud.google.com/monitoring/metrics-explorer)
4. 在 **Configuration** 分頁中，執行下列操作：

   1. 按一下 **Add another metric**。

   2. 選取 **Display metrics as ratio** 選項。選取此選項時：

      - **Time series A** 窗格會更名為 **Numerator**。

      - **Time series B** 窗格會更名為 **Denominator**。

   3. 在 **Numerator** 窗格中，按一下 **Select a metric**，選取為失敗的管道工作建立的指標。

   4. 在 **Denominator** 窗格中，按一下 **Select a metric**，選取為最終狀態的管道工作建立的指標。

   5. （選用）您可以加入篩選器，或更新分組欄位與對齊參數，來設定分子與分母。

      如需進一步瞭解如何加入篩選器，或更新分組欄位與對齊參數，請參閱[繪製指標比率圖表](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt#chart-ratio)。

      > [!NOTE]
      > **注意：** 選取做為分子與分母的兩個指標必須具有相同的資源類型。如果您將同一個指標同時選為分子與分母，請使用不同的篩選器或分組，讓分子與分母有所區別。

   選取分子與分母後，圖表中便會顯示管道工作失敗率。
   - 產生管道工作失敗率圖表後，您可以將它加入自訂資訊主頁。如需進一步瞭解，請參閱[儲存圖表以供日後參考](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt#save)。

   - 如要複製包含圖表設定的網址，請按一下圖表右上角的省略符號圖示，然後按一下 **Share by URL**。
