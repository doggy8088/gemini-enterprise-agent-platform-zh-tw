---
title: "SuggestTrialsMetadata"
original_title: "SuggestTrialsMetadata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/SuggestTrialsMetadata"
lastmod: "2026-06-09T17:56:22+00:00"
---

# SuggestTrialsMetadata

執行 Trial 建議的作業的詳細資料。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 建議 Trial 的作業中繼資料。
`clientId` `string` 請求建議的用戶端識別碼。

如果多個 SuggestTrialsRequests 具有相同的 `clientId`，在 Trial 待處理時，服務會傳回相同的建議 Trial；若上一個建議的 Trial 已完成，則會提供新的 Trial。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "clientId": string } ``` |