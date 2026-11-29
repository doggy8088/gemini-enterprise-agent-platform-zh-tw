---
title: "查看端點指標"
original_title: "View endpoint metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-endpoint-metrics"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何查看與您的 Vertex AI Inference 端點相關的 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs/monitoring-overview.md.txt) 資訊主頁，以及如何使用 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt) 探索端點指標資料。

如需 Gemini Enterprise Agent Platform 指標的說明，請參閱 [Google Cloud 指標](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)中的 `aiplatform`。

## 查看預先定義的 Gemini Enterprise Agent Platform 端點總覽資訊主頁

如要查看 Vertex AI Inference 端點的預先定義資訊主頁，請執行下列操作：

1. 前往 Google Cloud 控制台中的 **Dashboards** 頁面。

   [前往 Dashboards](https://console.cloud.google.com/monitoring/dashboards)

   如果您使用搜尋列尋找這個頁面，請選取副標題為 **Monitoring** 的結果。
2. 在 Google Cloud 控制台的工具列中，選取您的 Google Cloud 專案。

3. 在資訊主頁清單中，選取 **Gemini Enterprise Agent Platform Endpoint Overview** 資訊主頁。

## 在 Metrics Explorer 中查看端點指標

如要在 Metrics Explorer 中查看端點的指標，請執行下列操作：

1. 前往 Google Cloud 控制台中的 **Metrics explorer** 頁面。

   [前往 Metrics explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Select a metric** 下方，選取 **Gemini Enterprise Agent Platform Endpoint**。

3. 在 **Active metric categories** 下方，選取 **Log-based metrics** 或 **Prediction**。

4. 在 **Active metrics** 下方，選取所需的指標。

5. 按一下 **Apply**。

## 後續步驟

- 瞭解如何[查看及自訂 Google Cloud 資訊主頁](https://docs.cloud.google.com/monitoring/charts/predefined-dashboards.md.txt)。
- 瞭解如何[建立及管理自訂資訊主頁](https://docs.cloud.google.com/monitoring/charts/dashboards.md.txt)。
- 進一步瞭解 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-selector.md.txt)。
- 進一步瞭解[記錄式指標](https://docs.cloud.google.com/stackdriver/docs/solutions/slo-monitoring/sli-metrics/logs-based-metrics.md.txt)。
