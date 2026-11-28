---
title: "微調 Gemini 模型的脈絡快取"
original_title: "Context cache for tuned Gemini"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-for-tuned-gemini"
lastmod: "2026-11-20T00:25:16+00:00"
---

您可以為微調後的 Gemini 模型使用脈絡快取，藉此提升效能，並降低包含大量脈絡之提示詞的成本。將經常使用的脈絡快取起來，您就不必在每次向微調模型發出請求時，重新傳送大量資料。

微調 Gemini 模型的脈絡快取管理操作（`Read`、`Update`、`Delete`）與基礎模型相同。只有快取內容的建立與推論需要特別調整，詳情請見後續各節。

## 事前準備

**微調 Gemini 模型：**您需要一個已部署的微調
Gemini 模型，且其基礎模型須為受支援的模型（請參閱[脈絡快取
總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview#supported_models)）。
如需瞭解如何微調 Gemini 模型，請參閱[微調
Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use)。
如需取得已部署微調模型的端點，請參閱[部署微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy_a_tuned_model)。

請確認您已備妥下列資訊：

- 微調 Gemini 模型的 ID 與版本
- 已部署微調模型的端點資源名稱

## 支援的版本

微調 Gemini 模型在特定版本支援隱式快取。如需受支援模型及其功能的清單，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。

微調模型不支援顯式快取。