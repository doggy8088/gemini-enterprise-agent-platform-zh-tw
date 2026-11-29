---
title: "使用 AI AutoMetrics"
original_title: "View AutoMetrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/view-autometrics"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何使用 AI AutoMetrics 監控您在 Gemini Enterprise Agent Platform 上的 AI 工作負載。

AI AutoMetrics 可讓您以最少的設定監控模型的效能與健康狀態。這項功能旨在讓您即時深入瞭解在 Vertex AI Inference 上執行的自訂容器與模型。

## 開始之前

1. 請確認您擁有 [Gemini Enterprise Agent Platform 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)，其中包含使用支援框架之容器的[已部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。
2. 請確認您的專案已啟用 Cloud Monitoring。請參閱詳情請參閱[啟用 Cloud Monitoring API](https://docs.cloud.google.com/monitoring/api/enable-api.md.txt)。

## 使用 AI AutoMetrics

如要在 Metrics Explorer 中查看 AI AutoMetrics，請執行下列操作：

1. 前往 Google Cloud 控制台中的 **Metrics Explorer** 頁面。

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
2. 在 **Select a metric** 下方，選取 **Prometheus Target**。

3. 在 **Active metric categories** 下方，選取 **Vertex**。

4. 在 **Active metrics** 下方，選取所需的指標。

5. 按一下 **Apply**。

您也可以使用 [Grafana](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query.md.txt) 或 [Prometheus API or UI](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus/query-api-ui.md.txt) 查詢指標。

## 支援的框架

AI AutoMetrics 支援下列框架：

| 框架 | 合格的端點 | 合格的指標 |
|---|---|---|
| [vLLM](https://docs.vllm.ai/en/latest/) | 與 Prometheus 相容的 `/metrics` 端點 | 具有 `vllm:` 前置詞的指標 |

## 運作方式

Gemini Enterprise Agent Platform 會以預先定義的間隔，自動擷取您容器的 `/metrics` 端點。所有合格的指標接著會匯出至 Google Cloud [Google Cloud Managed Service for Prometheus](https://docs.cloud.google.com/stackdriver/docs/managed-prometheus.md.txt)，您可以在其中分析這些指標並將其視覺化。

## 指標命名與標籤

AI AutoMetrics 收集的指標會以 `vertex_*` 命名慣例擷取至 Cloud Monitoring。

為方便篩選與分組，AI AutoMetrics 會自動將下列額外的 Gemini Enterprise Agent Platform 標籤附加至每項指標：

- `deployed_model_id`：已部署模型的 ID，該模型負責處理推論請求。
- `model_display_name`：已部署模型的顯示名稱。
- `replica_id`：對應於已部署模型複本 (pod 名稱) 的唯一 ID。
- `endpoint_id`：模型端點的 ID。
- `endpoint_display_name`：模型端點的顯示名稱。
- `product`：Gemini Enterprise Agent Platform 下功能的名稱。一律為 **Online Inference**。

## 後續步驟

- 進一步瞭解 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-selector.md.txt)。
