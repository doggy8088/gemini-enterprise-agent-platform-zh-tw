---
title: "TextEmbeddingPredictionParams"
original_title: "TextEmbeddingPredictionParams"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TextEmbeddingPredictionParams"
lastmod: "2026-06-09T17:57:11+00:00"
---

# TextEmbeddingPredictionParams

文字嵌入的預測模型參數。文字嵌入是文字的數值表示法，可捕捉語義，用於語義搜尋、分類與叢集等任務。
欄位 `autoTruncate` `boolean` 選填。是否靜默截斷超過輸入 token 上限的輸入。此行為預設為啟用。如果將此選項設為 false，超過上限的輸入會導致 `INVALID_ARGUMENT` 錯誤。
`outputDimensionality` `integer` 用來降低輸出嵌入維度的參數。部分模型支援此功能，可降低儲存與運算成本。如果指定此參數，必須使用模型支援的值。如果模型不支援，或您指定了不支援的維度，請求會失敗並回傳 `INVALID_ARGUMENT` 錯誤。

| JSON 表示法 |
|---|
| ``` { "autoTruncate": boolean, "outputDimensionality": integer } ``` |
