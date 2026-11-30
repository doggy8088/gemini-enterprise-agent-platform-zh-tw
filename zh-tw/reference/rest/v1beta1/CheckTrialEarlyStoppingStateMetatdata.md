---
title: "CheckTrialEarlyStoppingStateMetatdata"
original_title: "CheckTrialEarlyStoppingStateMetatdata"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/CheckTrialEarlyStoppingStateMetatdata"
lastmod: "2026-06-09T17:56:32+00:00"
---

# CheckTrialEarlyStoppingStateMetatdata

此訊息會置於與 CheckTrialEarlyStoppingState 請求相關聯的 google.longrunning.Operation 的 metadata 欄位中。
欄位 `genericMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`)`` 用於建議 Trial 的作業中繼資料。
`study` `string` Trial 所屬 Study 的名稱。
`trial` `string` Trial 的名稱。

| JSON 表示法 |
|---|
| ``` { "genericMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenericOperationMetadata`) }, "study": string, "trial": string } ``` |
