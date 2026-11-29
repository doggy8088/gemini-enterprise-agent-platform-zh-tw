---
title: "ExportDataResponse"
original_title: "ExportDataResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ExportDataResponse"
lastmod: "2026-06-09T17:56:50+00:00"
---

# ExportDataResponse

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/export#google.cloud.aiplatform.v1.DatasetService.ExportData` 的回應訊息。
欄位 `exportedFiles[]` `string` 在此次匯出作業中匯出的所有檔案。對於自訂程式碼訓練匯出，只有三個（訓練、驗證與測試）萬用字元格式的 Cloud Storage 路徑會被填入（例如 gs://.../training-\*）。
`dataStats` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DataStats`)`` 僅適用於自訂程式碼訓練匯出的使用案例。記錄資料統計資料，也就是在匯出作業期間計算的訓練／驗證／測試項目／註解數量。

| JSON 表示法 |
|---|
| ``` { "exportedFiles": [ string ], "dataStats": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.DataStats`) } } ``` |
