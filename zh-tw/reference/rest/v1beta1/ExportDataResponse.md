---
title: "ExportDataResponse"
original_title: "ExportDataResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExportDataResponse"
lastmod: "2026-06-09T17:57:29+00:00"
---

# ExportDataResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.datasets/export#google.cloud.aiplatform.v1beta1.DatasetService.ExportData` 的回應訊息。
欄位 `exportedFiles[]` `string` 在此次匯出作業中匯出的所有檔案。對於自訂程式碼訓練匯出，只有三個（訓練、驗證與測試）萬用字元格式的 Cloud Storage 路徑會被填入（例如 gs://.../training-\*）。

| JSON 表示法 |
|---|
| ``` { "exportedFiles": [ string ] } ``` |
