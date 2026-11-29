---
title: "ModelType"
original_title: "ModelType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ModelType"
lastmod: "2026-06-09T17:57:15+00:00"
---

# ModelType

| 列舉 ||
|---|---|
| `MODEL_TYPE_UNSPECIFIED` | 不應設定。 |
| `CLOUD` | 最適合在 Google Cloud 內使用的模型，無法匯出。預設值。 |
| `CLOUD_1` | 最適合在 Google Cloud 內使用的模型類型，無法對外匯出。與上述 CLOUD 模型相比，預期預測準確度較高。 |
| `MOBILE_TF_LOW_LATENCY_1` | 除了可在 Google Cloud 內使用之外，還可匯出（參閱 ModelService.ExportModel）為 TensorFlow 或 Core ML 模型，之後用於行動裝置或邊緣裝置。預期延遲較低，但預測品質可能低於其他行動模型。 |
| `MOBILE_TF_VERSATILE_1` | 除了可在 Google Cloud 內使用之外，還可匯出（參閱 ModelService.ExportModel）為 TensorFlow 或 Core ML 模型，並在之後用於行動裝置或邊緣裝置上。 |
| `MOBILE_TF_HIGH_ACCURACY_1` | 除了可在 Google Cloud 內使用之外，還可匯出（參閱 ModelService.ExportModel）為 TensorFlow 或 Core ML 模型，之後用於行動裝置或邊緣裝置。預期延遲較高，但預測品質應高於其他行動模型。 |
