---
title: "PredictionResult"
original_title: "PredictionResult"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PredictionResult"
lastmod: "2026-09-01T18:06:28+00:00"
---

代表批次預測輸出檔案中的一行 JSONL。
欄位 `prediction` ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 預測結果。此處使用 value 而非 Any，讓 JsonFormat 在將 proto 轉換為 JSON 時不會附加額外的 "@type" 欄位，也讓我們可以表示物件陣列。若已設定此欄位，請勿設定 error。
`error` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PredictionResult#Error`)`` 錯誤結果。若已設定此欄位，請勿設定 prediction。
`input` `Union type` 來自輸入的某個識別碼，可將預測對應回輸入執行個體。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `instance` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 使用者的輸入執行個體。此處使用 Struct 而非 Any，讓 JsonFormat 在將 proto 轉換為 JSON 時不會附加額外的 "@type" 欄位。
`key` `string` 來自輸入執行個體的使用者提供金鑰（選用）。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { "prediction": value, "error": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PredictionResult#Error`) }, // input "instance": { object }, "key": string // Union type } ``` |

## Error

欄位 `status` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Code`)`` 錯誤狀態。此狀態會序列化為列舉名稱，例如 "NOT_FOUND"。
`message` `string` 錯誤訊息，包含其他詳細資訊。

| JSON 表示法 |
|---|
| ``` { "status": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Code`), "message": string } ``` |