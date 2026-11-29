---
title: "查看記錄"
original_title: "View Logs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何查看與您的 Ray 叢集相關的追蹤記錄，以及監控 Ray on Agent Platform 指標。此外也提供 Ray 叢集的偵錯指引。

## 查看記錄

當您在 Gemini Enterprise Agent Platform 上使用 Ray 叢集執行工作時，追蹤記錄會自動產生，並同時儲存在 Cloud Logging 與[開放原始碼 Ray 資訊主頁](https://docs.ray.io/en/latest/ray-observability/getting-started.html#logs-view)中。本節說明如何透過 Google Cloud 主控台存取產生的記錄。開始之前，請務必先閱讀 [Ray on Agent Platform 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray.md.txt)，並[設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/set-up.md.txt)好所有需要的前置工具。

### Ray OSS 資訊主頁

您可以透過 Ray OSS 資訊主頁查看開放原始碼 Ray 的記錄檔：

1. 在 Google Cloud 主控台中，前往 Ray on Agent Platform 頁面。

   [前往 Ray on Agent Platform 頁面](https://console.cloud.google.com/vertex-ai/ray)
2. 在您建立的叢集所在列中，選取
   **more actions** 選單。

3. 選取 Ray OSS 資訊主頁連結。
   資訊主頁會在另一個分頁中開啟。

4. 前往選單右上方的 **Logs** 檢視畫面：

   ![Ray 資訊主頁記錄](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/Ray-dashboard-logs.png)
5. 按一下每個節點，即可查看與該節點相關的記錄檔。

### Cloud Logging 主控台

1. 在 Google Cloud 主控台中，前往

   **Logs Explorer** 頁面：

   [前往 **Logs Explorer**](https://console.cloud.google.com/logs/query)

   <br />

   如果您使用搜尋列尋找這個頁面，請選取副標題為
   **Logging** 的結果。
2. 選取現有的 Google Cloud 專案、資料夾或機構。

3. 如要顯示所有 Ray 記錄，請在查詢編輯器欄位中輸入下列查詢，然後按一下 **Run query**：

   ```
   resource.labels.task_name="ray-cluster-logs"
   ```
4. 如要將記錄範圍縮小到特定的 Ray 叢集，請在查詢中加入下列這一行，然後按一下 **Run query**：

   ```
   labels."ml.googleapis.com/ray_cluster_id"=CLUSTER_NAME
   ```

   將 <var translate="no">CLUSTER_NAME</var> 替換為您的 Ray 叢集名稱。在 Google Cloud 主控台中，前往 **Gemini Enterprise Agent Platform** \> **Ray on Agent Platform**，即可在各區域中看到叢集名稱清單。
5. 如要進一步將記錄範圍縮小到特定的記錄檔（例如 `raylet.out`），請在 **Log fields** -\> **Log name** 下方按一下該記錄的名稱。

6. 您可以將相似的記錄項目歸為一組：

   1. 在 **Query results** 中，按一下某個記錄項目以展開該記錄。

   2. 在 `jsonPayload` 中，按一下 `tailed_path` 值。隨即會出現下拉式選單。

   3. 按一下 **Show matching entries**。

## 停用記錄

根據預設，Ray on Vertex AI 的 Cloud Logging 功能已啟用。

- 如要停用將 Ray 記錄匯出至 Cloud Logging，請使用下列
  Agent Platform SDK for Python 指令：

  ```python
  vertex_ray.create_ray_cluster(..., enable_logging=False, ...)
  ```

即使停用了 Ray on Agent Platform 的 Cloud Logging 功能，您仍可在 Ray 資訊主頁上查看 Ray 記錄檔。

## 監控指標

您可以使用
[Google Cloud Monitoring (GCM)](https://docs.cloud.google.com/monitoring)，以不同的方式查看 Ray on Agent Platform 指標。或者，您也可以將指標從 GCM 匯出到您自己的 Grafana 伺服器。

> [!NOTE]
> **注意：**如需 [Google Cloud Managed Service for Prometheus (GMP)](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus.md.txt) 的[定價](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/cost-controls.md.txt)與[資料儲存](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus.md.txt#gmp-data-storage)資訊，請參閱相關說明。

### 在 GCM 中監控指標

您可以在 GCM 中透過兩種方式查看 Ray on Agent Platform 指標。

- 在 **Metrics Explorer** 下使用直接檢視。
- 匯入 Grafana 資訊主頁。

### **Metrics Explorer**


如要在 **Metrics Explorer** 下使用直接檢視，請按照下列步驟操作：

1. 前往 Cloud Monitoring 主控台。
2. 在 [**Explore**](https://console.cloud.google.com/monitoring/metrics-explorer) 下選取 **Metrics explorer**。
3. 在 **Active Resources** 下選取 **Prometheus Target**。隨即會出現 **Active Metric Categories**。
4. 選取 **Ray**。

   隨即會列出指標：
   ![選取指標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/monitor-metrics-prometheus.png)
5. 選取您要監控的指標。例如：
   1. 選擇 CPU 使用率百分比做為要監控的指標：  
      ![使用率目標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-cpu-utilization-target.png)  
   2. 選取篩選器。例如，選取叢集：  
      ![新增必要的篩選器](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-add-filter.png) 使用叢集 ID，即可只監控特定叢集的上述指標。如要找到您的叢集 ID，請按照下列步驟操作：
      1. 在 Google Cloud 主控台中，前往 **Ray** 頁面。

         [前往 Ray](https://console.cloud.google.com/agent-platform/ray)
      2. 請確認您位於要建立實驗的專案中。  
         ![Agent Platform 選取專案](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/project-select.png)
      3. 在 **Name** 下方會顯示叢集 ID 清單。

      ![選取指標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-cluster-id.png)
   3. 選取 **Aggregation** 方法來查看指標。也就是說，您可以選擇查看未彙整的指標，這類指標會顯示每個 Ray 處理程序的 CPU 使用率：  
      ![未彙整的指標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-unaggregated-metrics.png)

<br />

### **GCM** 資訊主頁


如要為 Ray on Agent Platform 匯入 Grafana 資訊主頁，請按照
Cloud Monitoring 資訊主頁上的指引操作：
[匯入您自己的 Grafana 資訊主頁](https://cloud.google.com/monitoring/dashboards/import-grafana-dashboards)。
![監控資訊主頁](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/ray-cloud-monitoring-dashboard.png)


您只需要一個 Grafana 資訊主頁 JSON 檔案。開放原始碼 Ray 支援這項
[手動設定](https://docs.ray.io/en/releases-2.5.1/cluster/metrics.html?highlight=simplist#recommended-use-ray-dashboard-with-embedded-grafana-visualizations)，
並提供預設的資訊主頁 Grafana JSON 檔案。

<br />

### 監控指標

從使用者自有的 Grafana

如果您已經有正在執行的 Grafana 伺服器，也有辦法將
Gemini Enterprise Agent Platform 上所有 Ray 叢集的 Prometheus 指標匯出到
您現有的 Grafana 伺服器。請依照 GMP 的
[使用 Grafana 查詢](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query.md.txt#begin)
指引操作。這樣一來，您可以在現有的 Grafana
伺服器中新增 Grafana 資料來源，並使用資料來源同步器，將新的 Grafana Prometheus 資料
來源同步到 Ray on Agent Platform 指標。

請務必使用資料來源同步器，設定並驗證新加入的 Grafana
資料來源。請依照
[設定並驗證 Grafana 資料來源](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query.md.txt#grafana-oauth)提供的步驟操作。

同步完成後，您就可以根據
Ray on Agent Platform 指標，建立並新增任何所需的資訊主頁。

根據預設，Ray on Agent Platform 指標收集功能已啟用。
以下是使用 Agent Platform SDK for Python 停用這項功能的方法：

```python
vertex_ray.create_ray_cluster(..., enable_metrics_collection=False, ...)
```

## 偵錯 Ray 叢集

如要偵錯 Ray 叢集，請使用 **Head node interactive shell**：

> [!NOTE]
> **注意：**互動式殼層僅供偵錯用途，或用於其他方式不支援的進階操作。不建議將它用於執行工作負載等一般操作。

### Google Cloud 主控台


如要存取 **Head node interactive shell**，請執行下列操作：

1. 在 Google Cloud 主控台中，前往 **Ray on Agent Platform** 頁面。  
   [前往 Ray on Agent Platform](https://console.cloud.google.com/agent-platform/ray)
2. 請確認您位於正確的專案中。  
   ![Agent Platform 選取專案](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/open-source/images/project-select.png)
3. 選取您要檢查的叢集。隨即會出現 **Basic info** 區段。
4. 在 **Access links** 區段中，按一下 **Head node interactive shell** 的連結。隨即會出現頭節點互動式殼層。
5. 請依照 [使用互動式殼層監控及偵錯訓練作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/monitor-debug-interactive-shell.md.txt)中說明的指示操作。

## 後續步驟

- [刪除 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster.md.txt)
