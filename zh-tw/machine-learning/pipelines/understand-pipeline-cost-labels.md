---
title: "瞭解管線成本標籤"
original_title: "Understand pipeline cost labels"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以使用 [Cloud Billing 匯出至 BigQuery](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery.md.txt) 來查看管線執行的成本。

您也可以使用管線執行的專屬管線執行計費 ID，查看該管線執行所建立資源的成本，做法如下：

1. Vertex AI Pipelines 會自動將 `vertex-ai-pipelines-run-billing-id` 標籤附加到您的管線執行上。這個標籤的值就是您專屬的管線執行計費 ID。

2. Vertex AI Pipelines 會將這個標籤傳播到管線執行期間由管線元件產生的 Google Cloud 資源。請注意，對於某些元件與資源，您需要升級 Google Cloud Pipeline Components SDK 或更新元件程式碼，才能傳播標籤。如需進一步瞭解如何為 Google Cloud 資源加上標籤，請參閱[透過 Vertex AI Pipelines 為資源加上標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-label-propagation.md.txt)。

3. `vertex-ai-pipelines-run-billing-id` 標籤會將管線執行所產生 Google Cloud 資源的使用量連結到計費報表。使用這個標籤的值，您可以透過 [Cloud Billing 匯出至 BigQuery](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery.md.txt) 查看管線執行中資源使用量的成本。

本頁說明如何執行下列操作：

- [列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)

- [使用管線執行計費 ID 找出管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#locate_pipeline_run)

- [透過 Cloud Billing 查詢管線執行中 Google Cloud 資源的成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#view_pipeline_resources_cost)

## 開始之前

在使用 Cloud Billing 瞭解管線執行的成本之前，請依照下列指示設定您的 Google Cloud 專案與開發環境：

- [設定 Cloud Billing 資料匯出至 BigQuery](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-setup.md.txt)。

- [安裝 1.0.31 以上版本的 Google Cloud Pipeline Components SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-quickstart.md.txt#install_latest_release)

如需進一步瞭解 Cloud Billing 標準用量成本資料的結構描述，請參閱[標準用量成本資料的結構描述](https://docs.cloud.google.com/billing/docs/how-to/export-data-bigquery-tables/standard-usage.md.txt#usage-cost-export-more-info)。

## 列出成本最高的十次管線執行

執行下列查詢，查看指定期間內成本最高的十次管線執行清單：

**Standard SQL**

```sql
SELECT
  project.id,
  location.region,
  L.value,
  SUM(cost) AS total_cost
FROM
  `project.dataset.gcp_billing_export_v1_XXXXXX_XXXXXX_XXXXXX` B,
  UNNEST (B.labels) L
WHERE
  DATE(_PARTITIONTIME) >= "START_DATE"
  AND DATE(_PARTITIONTIME) < "END_DATE"
  AND L.key = "vertex-ai-pipelines-run-billing-id"
GROUP BY
  project.id,
  location.region,
  L.value
ORDER BY
  total_cost DESC
LIMIT
  10;
```

請替換下列項目：

- <var translate="no">START_DATE</var>：期間的開始日期。

- <var translate="no">END_DATE</var>：期間的結束日期。

查詢結果中應會看到下列欄位：

- `project_id`

- `region`

- `pipeline_run_billing_id`

- `total_cost`

您現在可以使用查詢結果中 `pipeline_run_billing_id` 欄位的專屬管線執行計費 ID，執行下列操作：

- [找出或擷取管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#locate_pipeline_run)

- [查看管線執行中 Google Cloud 資源的成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#view_pipeline_resources_cost)

> [!TIP]
> **提示：**查詢結果會以成本遞減的順序顯示管線執行。第一列代表成本最高的管線執行。

## 使用計費 ID 找出管線執行

您可以使用查詢結果中的專屬管線執行計費 ID，參閱[列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)來找出管線執行。

### 控制台

請依照下列指示，在 Google Cloud 控制台中擷取管線執行。

1. 在 Google Cloud 控制台中，前往 Agent Platform 區段中的 **Pipelines** 頁面。

   [Go to Pipelines](https://console.cloud.google.com/agent-platform/pipelines)
2. 如要找出管線執行，請使用查詢結果中的專屬管線執行計費 ID 篩選清單，參閱[列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)。做法如下：

   1. 按一下 **Filter**，然後按一下 **Labels**。

   2. 以下列格式輸入專屬管線執行計費 ID，然後按下 **Enter**：

      `labels.vertex-ai-pipelines-run-billing-id=PIPELINE_RUN_BILLING_ID`

      其中 <var translate="no">PIPELINE_RUN_BILLING_ID</var> 是專屬的管線執行計費 ID。

### Agent Platform SDK for Python

使用下列程式碼範例擷取管線執行：

```python
runs = aip.PipelineJob.list(
  project=PROJECT_ID,
  location=LOCATION,
  filter="labels.vertex-ai-pipelines-run-billing-id=PIPELINE_RUN_BILLING_ID")
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：這條管線執行所在的 Google Cloud 專案。

- <var translate="no">LOCATION</var>：管線執行所在的區域。如需進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。

- <var translate="no">PIPELINE_RUN_BILLING_ID</var>：查詢結果中的專屬管線執行計費 ID，參閱[列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)。

## 查看管線執行中 Google Cloud 資源的成本

您可以使用查詢結果中的專屬管線執行計費 ID，參閱[列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)，查看管線執行所產生 Google Cloud 資源的成本。

執行下列查詢，查看管線執行中產生的 Google Cloud 資源清單，以及各項資源的成本：

**Standard SQL**

```sql
SELECT
  service,
  sku,
  cost
FROM
  `project.dataset.gcp_billing_export_v1_XXXXXX_XXXXXX_XXXXXX` B,
  UNNEST (B.labels) L
WHERE
  DATE(_PARTITIONTIME) >=  "START_DATE"
  AND DATE(_PARTITIONTIME) <  "END_DATE"
  AND L.key = "vertex-ai-pipelines-run-billing-id"
  AND L.value = "PIPELINE_RUN_BILLING_ID";
```

請替換下列項目：

- <var translate="no">START_DATE</var>：期間的開始日期。

- <var translate="no">END_DATE</var>：期間的結束日期。

- <var translate="no">PIPELINE_RUN_BILLING_ID</var>：查詢結果中的專屬管線執行計費 ID，參閱[列出成本最高的十次管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/understand-pipeline-cost-labels.md.txt#retrieve_ten_most_expensive_pipelines)。

查詢結果中應會看到下列欄位：

- `service.id`

- `service.description`

- `sku.id`

- `sku_description`

- `cost`

`cost` 欄位代表管線執行中對應於 `sku.id` 的資源成本。
