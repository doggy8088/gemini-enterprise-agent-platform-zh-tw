---
title: "TensorboardBlob"
original_title: "TensorboardBlob"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/TensorboardBlob"
lastmod: "2026-06-09T17:57:29+00:00"
---

# TensorboardBlob

可在 Blob 指標圖表上檢視的一個 Blob（例如圖片、圖表）。
欄位 `id` `string` 僅供輸出。可用來識別 Blob 的 URI 安全金鑰。可使用它來定位儲存在取用者專案的 Cloud Storage 值區中的 Blob。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。除非由 ReadTensorboardBlobData 端點傳回，否則 Blob 的位元組不會出現。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "id": string, "data": string } ``` |
