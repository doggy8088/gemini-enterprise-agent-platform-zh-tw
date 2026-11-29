---
title: "監控彈性儀表板"
original_title: "Monitor Resilience Dashboard"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/monitor-resilience-dashboard"
lastmod: "2026-11-20T00:25:16+00:00"
---

如果您對 Gemini Enterprise Agent Platform 訓練叢集感興趣，請聯絡您的業務代表以取得存取權。

訓練叢集會對您的節點執行[自動健康檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/cluster-resiliency.md.txt#auto-health-recovery)，並在檢查失敗時介入處理。舉例來說，在發現致命的 XID 錯誤後，系統可能會排空該節點、重新排入受影響的 Slurm 工作，並重新建立該節點。每一次這類介入都會以*彈性事件*的形式寫入您專案的記錄。

本頁說明如何建立自訂的 [Cloud Monitoring 資訊主頁](https://docs.cloud.google.com/monitoring/charts/dashboards.md.txt)，將這些彈性事件與計算節點的 Slurm 狀態並列繪製成圖表，讓您瞭解服務採取了哪些復原動作，以及這些動作與叢集狀態之間的關聯。這個資訊主頁有兩張圖表：

- **Slurm 節點狀態**：各 Slurm 狀態下的節點數量隨時間的變化，取自 `hypercomputecluster.googleapis.com/slurm/node_state` 指標。
- **彈性事件**：彈性事件的計數，依事件類型細分，取自您在下一節建立的記錄指標。

![一個包含兩張圖表的資訊主頁：各 Slurm 狀態下的節點數量隨時間的變化，以及依事件類型計數彈性事件的堆疊長條圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/training-clusters-resilience-dashboard.png) **圖 1。**同時閱讀這兩張圖表，可以看出復原動作的效果：當服務更換一個未通過 prolog 健康檢查的節點時，閒置節點的數量會下降，而造成此情況的事件則會顯示在下方。

## 開始之前

安裝並初始化 Google Cloud CLI，然後設定包含訓練叢集的專案：

```bash
gcloud auth login
gcloud config set project PROJECT_ID
```

請將 <var translate="no">PROJECT_ID</var> 替換為您專案的 ID。

### 必要角色


如要取得建立記錄指標和資訊主頁所需的權限，

請要求管理員授予您專案上的下列 IAM 角色：

- 建立記錄指標：[Logs Configuration Writer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.configWriter)（`roles/logging.configWriter`）
- 建立資訊主頁：[Monitoring Dashboard Configuration Editor](https://docs.cloud.google.com/iam/docs/roles-permissions/monitoring.md.txt#monitoring.dashboardEditor)（`roles/monitoring.dashboardEditor`）


如需瞭解授予角色的詳細資訊，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。


這些預先定義的角色包含

建立記錄指標和資訊主頁所需的權限。如要查看確切的必要權限，請展開 **必要權限** 一節：


#### 必要權限

建立記錄指標和資訊主頁需要下列權限：

- 建立記錄指標：`logging.logMetrics.create`
- 建立資訊主頁：`monitoring.dashboards.create`


您也可以透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles.md.txt)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview.md.txt#predefined)取得這些權限。

## 建立記錄指標

彈性事件會記錄在您專案的記錄中，每個事件都帶有一個以 `RESILIENCE_EVENT_TYPE_` 為前置字元的 `event_type` 標籤。如要在 Logs Explorer 中查看原始事件，請使用下列查詢：

    labels.event_type=~"RESILIENCE_EVENT_TYPE_.*"

Cloud Monitoring 無法直接繪製記錄項目圖表，因此您需要先將這個查詢轉換為[記錄指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt)。

1. 將下列設定儲存到名為 `resilience_metric.yaml` 的檔案中：

       name: training_cluster_resilience_events
       description: "Resilience events on training cluster nodes (VM instances)."
       filter: 'resource.type="gce_instance" AND labels.event_type=~"RESILIENCE_EVENT_TYPE_.*"'
       metricDescriptor:
         metricKind: DELTA
         valueType: INT64
         unit: "1"
         labels:
           - key: cluster_id
             valueType: STRING
             description: "The ID of the training cluster."
           - key: event_type
             valueType: STRING
             description: "The type of resilience event."
           - key: slurm_job_name
             valueType: STRING
             description: "The name of the Slurm job that triggered the resilience event, if applicable."
           - key: slurm_job_id
             valueType: STRING
             description: "The ID of the Slurm job that triggered the resilience event, if applicable."
           - key: slurm_job_partition
             valueType: STRING
             description: "The partition that the resilience event acts on."
       labelExtractors:
         cluster_id: "EXTRACT(labels.cluster_id)"
         event_type: "EXTRACT(labels.event_type)"
         slurm_job_name: "EXTRACT(labels.slurm_job_name)"
         slurm_job_id: "EXTRACT(labels.slurm_job_id)"
         slurm_job_partition: "EXTRACT(labels.slurm_job_partition)"

   `labelExtractors` 欄位會將每個記錄項目的標籤複製到指標上，讓您可以依事件類型、叢集或 Slurm 工作來細分圖表。
2. 建立指標：

       gcloud logging metrics create training_cluster_resilience_events \
           --config-from-file=resilience_metric.yaml

3. 確認指標存在：

       gcloud logging metrics describe training_cluster_resilience_events

   您也可以在 Google Cloud 控制台的 [**Log-based metrics**](https://console.cloud.google.com/logs/metrics) 頁面中確認指標。

## 建立資訊主頁

1. 將下列設定儲存到名為 `resilience_dashboard.json` 的檔案中：

       {
         "displayName": "Training Clusters Resilience Dashboard",
         "mosaicLayout": {
           "columns": 48,
           "tiles": [
             {
               "height": 16,
               "width": 24,
               "widget": {
                 "title": "Slurm node states",
                 "xyChart": {
                   "chartOptions": {
                     "mode": "COLOR"
                   },
                   "dataSets": [
                     {
                       "minAlignmentPeriod": "60s",
                       "plotType": "LINE",
                       "targetAxis": "Y1",
                       "timeSeriesQuery": {
                         "timeSeriesFilter": {
                           "aggregation": {
                             "alignmentPeriod": "60s",
                             "crossSeriesReducer": "REDUCE_SUM",
                             "groupByFields": [
                               "metric.label.\"state\""
                             ],
                             "perSeriesAligner": "ALIGN_MEAN"
                           },
                           "filter": "metric.type=\"hypercomputecluster.googleapis.com/slurm/node_state\" resource.type=\"gce_instance\""
                         }
                       }
                     }
                   ],
                   "yAxis": {
                     "scale": "LINEAR"
                   }
                 }
               }
             },
             {
               "yPos": 16,
               "height": 16,
               "width": 24,
               "widget": {
                 "title": "Resilience events",
                 "xyChart": {
                   "chartOptions": {
                     "mode": "COLOR"
                   },
                   "dataSets": [
                     {
                       "minAlignmentPeriod": "60s",
                       "plotType": "STACKED_BAR",
                       "targetAxis": "Y1",
                       "timeSeriesQuery": {
                         "timeSeriesFilter": {
                           "aggregation": {
                             "alignmentPeriod": "60s",
                             "crossSeriesReducer": "REDUCE_COUNT",
                             "groupByFields": [
                               "metric.label.\"event_type\""
                             ],
                             "perSeriesAligner": "ALIGN_COUNT"
                           },
                           "filter": "metric.type=\"logging.googleapis.com/user/training_cluster_resilience_events\" resource.type=\"gce_instance\""
                         }
                       }
                     }
                   ],
                   "yAxis": {
                     "scale": "LINEAR"
                   }
                 }
               }
             }
           ]
         }
       }

   如果您在上一節為記錄指標取了不同的名稱，請相應地變更 `logging.googleapis.com/user/` 篩選器。
2. 建立資訊主頁：

       gcloud monitoring dashboards create \
           --config-from-file=resilience_dashboard.json

3. 在 Google Cloud 控制台中，前往 [**Dashboards**](https://console.cloud.google.com/monitoring/dashboards) 頁面，然後在 **My Dashboards** 下方開啟 **Training Clusters Resilience Dashboard**。資訊主頁可能需要約一分鐘才會顯示。

## 疑難排解

以下各節說明建立指標和資訊主頁後最可能遇到的問題。

### 「Resilience events」圖表是空白的

記錄指標不會回填資料。它只會計算在您建立指標*之後*送達的記錄項目。如[記錄指標總覽](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt#metric-types)所述，指標不會以 Cloud Logging 中已有的記錄項目資料回溯填入。

如果自從建立指標以來已經發生彈性事件，但圖表仍然是空白的，請執行[建立記錄指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/monitor-resilience-dashboard.md.txt#create-metric)中的查詢，確認事件確實出現在 Logs Explorer 中。

### 「Slurm node states」圖表缺少某些叢集

`hypercomputecluster.googleapis.com/slurm/node_state` 指標僅由執行版本夠新的叢集軟體的叢集回報。如果圖表中缺少某個叢集，請先[更新叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster.md.txt)，再重新查看圖表。

### 「Slurm node states」圖表未顯示登入節點

這是預期行為。登入節點沒有 Slurm 狀態（例如 `idle` 或 `mixed`），因此不會回報 `slurm/node_state` 指標。

### 「Resilience events」圖表重複計算事件

Cloud Logging 會對每個記錄項目至少處理一次，因此短暫的內部錯誤可能導致某個項目被計算多次。詳情請參閱[記錄指標疑難排解](https://docs.cloud.google.com/logging/docs/logs-based-metrics/troubleshooting.md.txt)。

記錄項目本身才是可信的資料來源。如要取得某個時間範圍內的確切計數，請在 Logs Explorer 中查詢事件，而不是從圖表上讀取。

## 後續步驟

- [瞭解叢集彈性運作方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/cluster-resiliency.md.txt)
- [查看叢集的預建可觀測性資訊主頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/view-clusters.md.txt#describe)
- [在 Gemini Enterprise Agent Platform 上監控訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics.md.txt)
