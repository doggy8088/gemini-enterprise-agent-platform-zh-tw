---
title: "RecordErrorType"
original_title: "RecordErrorType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RecordErrorType"
lastmod: "2026-06-09T17:57:34+00:00"
---


# RecordErrorType

| 列舉 ||
|---|---|
| `ERROR_TYPE_UNSPECIFIED` | 預設值，不得使用。 |
| `EMPTY_LINE` | 記錄為空。 |
| `INVALID_JSON_SYNTAX` | JSON 格式無效。 |
| `INVALID_CSV_SYNTAX` | CSV 格式無效。 |
| `INVALID_AVRO_SYNTAX` | Avro 格式無效。 |
| `INVALID_EMBEDDING_ID` | 嵌入 ID 無效。 |
| `EMBEDDING_SIZE_MISMATCH` | 密集嵌入向量的大小與指定的維度不符。 |
| `NAMESPACE_MISSING` | `namespace` 欄位缺失。 |
| `PARSING_ERROR` | 通用的萬用錯誤。僅用於無法輕易以程式方式取得根本原因的驗證失敗。 |
| `DUPLICATE_NAMESPACE` | 有多個限制條件具有相同的 `namespace` 值。 |
| `OP_IN_DATAPOINT` | 數值限制條件在資料點中指定了運算子。 |
| `MULTIPLE_VALUES` | 數值限制條件指定了多個值。 |
| `INVALID_NUMERIC_VALUE` | 數值限制條件指定了無效的數值。 |
| `INVALID_ENCODING` | 檔案不是 UTF_8 格式。 |
| `INVALID_SPARSE_DIMENSIONS` | 解析稀疏維度欄位時發生錯誤。 |
| `INVALID_TOKEN_VALUE` | token 限制值無效。 |
| `INVALID_SPARSE_EMBEDDING` | 稀疏嵌入無效。 |
| `INVALID_EMBEDDING` | 密集嵌入無效。 |
| `INVALID_EMBEDDING_METADATA` | 嵌入中繼資料無效。 |
| `EMBEDDING_METADATA_EXCEEDS_SIZE_LIMIT` | 嵌入中繼資料超出大小上限。 |