---
title: "套件 google.cloud.common"
original_title: "Package google.cloud.common"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.common"
lastmod: "2026-06-09T17:56:26+00:00"
---

# 套件 google.cloud.common

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.cloud.common#google.cloud.common.OperationMetadata` （訊息）

## OperationMetadata

代表長時間執行作業的中繼資料。

| Fields ||
|---|---|
| `create_time` | `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` 僅供輸出。作業建立的時間。 |
| `end_time` | `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` 僅供輸出。作業完成執行的時間。 |
| `target` | `string` 僅供輸出。伺服器定義的作業目標資源路徑。 |
| `verb` | `string` 僅供輸出。作業所執行之動詞的名稱。 |
| `status_detail` | `string` 僅供輸出。作業的人類可讀狀態（如有）。 |
| `cancel_requested` | `bool` 僅供輸出。識別使用者是否已要求取消作業。已成功取消的作業，其 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.longrunning#google.longrunning.Operation.FIELDS.google.rpc.Status.google.longrunning.Operation.error` 值會帶有 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.rpc#google.rpc.Status.FIELDS.int32.google.rpc.Status.code` `1`，對應於 `Code.CANCELLED`。 |
| `api_version` | `string` 僅供輸出。用於啟動作業的 API 版本。 |