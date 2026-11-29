---
title: "查看 DCGM 指標"
original_title: "View DCGM metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-dcgm-metrics"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何探索與您的 Vertex AI Inference 端點相關的 [NVIDIA Data Center GPU Manager (DCGM)](https://developer.nvidia.com/dcgm) 指標。

## 什麼是 DCGM

NVIDIA Data Center GPU Manager (DCGM) 是 NVIDIA 提供的一組工具，可讓您管理及監控 NVIDIA GPU。如果您的端點使用[支援的 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-dcgm-metrics.md.txt#supported_gpus)，Vertex AI Inference 會自動將 [Gemini Enterprise Agent Platform DCGM 指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-dcgm-metrics.md.txt#dcgm_metrics)匯出至 Cloud Monitoring。這些指標可全面呈現 GPU 使用率、效能與健康狀態。

## 必要條件

開始之前，請確認您的專案已啟用 Cloud Monitoring。詳情請參閱[啟用 Cloud Monitoring API](https://docs.cloud.google.com/monitoring/api/enable-api.md.txt)。

## 使用 DCGM 指標

如要在 Metrics Explorer 中查看 DCGM 指標，請執行下列操作：

1. 前往 Google Cloud 控制台中的 **Metrics Explorer** 頁面。

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Select a metric** 下方，選取 **Prometheus Target**。

3. 在 **Active metric categories** 下方，選取 **Vertex**。

4. 在 **Active metrics** 下方，選取所需的指標。

5. 按一下 **Apply**。

您也可以使用 [Grafana](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query.md.txt) 或 [Prometheus API or UI](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query-api-ui.md.txt) 查詢指標。

## 配額

DCGM 指標會耗用 Cloud Monitoring API 的 **Time series ingestion requests per minute** 配額。啟用指標套件之前，請[查看您最近的尖峰用量](https://console.cloud.google.com/iam-admin/quotas)。如果您已接近該配額上限，可以[要求提高配額上限](https://docs.cloud.google.com/compute/quotas#requesting_additional_quota)。

## Gemini Enterprise Agent Platform DCGM 指標


本表格中的 Cloud Monitoring 指標名稱必須加上 `prometheus.googleapis.com/` 前置詞。表格項目中已省略該前置詞。


除了 `prometheus_target` 受監控資源上的標籤之外，Gemini Enterprise Agent Platform 上收集的所有 DCGM 指標都會附加下列標籤：

GPU 標籤：

- `gpu_model`：GPU 裝置型號，例如 `NVIDIA L4`。
- `gpu_uuid`：GPU 裝置 UUID。
- `gpu_i_id`：NVIDIA Multi-Instance GPU (MIG) 執行個體 ID。

Gemini Enterprise Agent Platform 標籤：

- `deployed_model_id`：已部署模型的 ID，該模型負責處理推論請求。
- `model_display_name`：已部署模型的顯示名稱。
- `replica_id`：對應於已部署模型複本 (pod 名稱) 的唯一 ID。
- `endpoint_id`：模型端點的 ID。
- `endpoint_display_name`：模型端點的顯示名稱。
- `product`：Gemini Enterprise Agent Platform 下功能的名稱。一律為 `Online Inference`。

| PromQL 指標名稱 監控指標名稱 ||
| 類型、資料類型、單位 受監控的資源 | *說明* |
|---|---|
| `vertex_dcgm_fi_dev_fb_free` `vertex_dcgm_fi_dev_fb_free/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 可用訊框緩衝區，單位為 MB。 |
| `vertex_dcgm_fi_dev_fb_total` `vertex_dcgm_fi_dev_fb_total/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | GPU 的訊框緩衝區總量，單位為 MB。 |
| `vertex_dcgm_fi_dev_fb_used` `vertex_dcgm_fi_dev_fb_used/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 已使用的訊框緩衝區，單位為 MB。 |
| `vertex_dcgm_fi_dev_gpu_temp` `vertex_dcgm_fi_dev_gpu_temp/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 裝置目前的溫度讀數（單位為 °C）。 |
| `vertex_dcgm_fi_dev_gpu_util` `vertex_dcgm_fi_dev_gpu_util/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | GPU 使用率（單位為 %）。 |
| `vertex_dcgm_fi_dev_mem_copy_util` `vertex_dcgm_fi_dev_mem_copy_util/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 記憶體使用率（單位為 %）。 |
| `vertex_dcgm_fi_dev_memory_temp` `vertex_dcgm_fi_dev_memory_temp/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 裝置的記憶體溫度（單位為 °C）。 |
| `vertex_dcgm_fi_dev_power_usage` `vertex_dcgm_fi_dev_power_usage/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 裝置的耗電量（單位為瓦特）。 |
| `vertex_dcgm_fi_dev_sm_clock` `vertex_dcgm_fi_dev_sm_clock/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | SM 時脈頻率（單位為 MHz）。 |
| `vertex_dcgm_fi_dev_total_energy_consumption` `vertex_dcgm_fi_dev_total_energy_consumption/counter` ||
| `CUMULATIVE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 自驅動程式上次重新載入以來，GPU 的總耗電量，單位為 mJ。 |
| `vertex_dcgm_fi_prof_dram_active` `vertex_dcgm_fi_prof_dram_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 裝置記憶體介面處於傳送或接收資料活動狀態的週期比率。 |
| `vertex_dcgm_fi_prof_gr_engine_active` `vertex_dcgm_fi_prof_gr_engine_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 圖形引擎處於活動狀態的時間比率。 |
| `vertex_dcgm_fi_prof_nvlink_rx_bytes` `vertex_dcgm_fi_prof_nvlink_rx_bytes/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 作用中 NvLink rx（讀取）資料的速率，單位為位元組，包含標頭與承載。 |
| `vertex_dcgm_fi_prof_nvlink_tx_bytes` `vertex_dcgm_fi_prof_nvlink_tx_bytes/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 作用中 NvLink tx（傳輸）資料的速率，單位為位元組，包含標頭與承載。 |
| `vertex_dcgm_fi_prof_pcie_rx_bytes` `vertex_dcgm_fi_prof_pcie_rx_bytes/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 作用中 PCIe rx（讀取）資料的速率，單位為位元組，包含標頭與承載。 |
| `vertex_dcgm_fi_prof_pcie_tx_bytes` `vertex_dcgm_fi_prof_pcie_tx_bytes/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 作用中 PCIe tx（傳輸）資料的速率，單位為位元組，包含標頭與承載。 |
| `vertex_dcgm_fi_prof_pipe_fp16_active` `vertex_dcgm_fi_prof_pipe_fp16_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | fp16 管線處於活動狀態的週期比率。 |
| `vertex_dcgm_fi_prof_pipe_fp32_active` `vertex_dcgm_fi_prof_pipe_fp32_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | fp32 管線處於活動狀態的週期比率。 |
| `vertex_dcgm_fi_prof_pipe_fp64_active` `vertex_dcgm_fi_prof_pipe_fp64_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | fp64 管線處於活動狀態的週期比率。 |
| `vertex_dcgm_fi_prof_pipe_tensor_active` `vertex_dcgm_fi_prof_pipe_tensor_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | 任一張量管線處於活動狀態的週期比率。 |
| `vertex_dcgm_fi_prof_sm_active` `vertex_dcgm_fi_prof_sm_active/gauge` ||
| `GAUGE`, `DOUBLE`, `1` **[prometheus_target](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_prometheus_target)** | SM 至少指派了 1 個 warp 的週期比率。 |

## 支援的 GPU

基於資源限制，除了下列 GPU 之外，所有 NVIDIA GPU 均受支援：

1. [NVIDIA P100](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)
2. [NVIDIA V100](https://docs.cloud.google.com/compute/docs/gpus.md.txt#v100-gpus)
3. [NVIDIA P4](https://docs.cloud.google.com/compute/docs/gpus.md.txt#p4-gpus)
4. [NVIDIA T4](https://docs.cloud.google.com/compute/docs/gpus.md.txt#t4-gpus)

## 後續步驟

- 進一步瞭解 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-selector.md.txt)。
