---
title: "SetIamPolicyRequest"
original_title: "SetIamPolicyRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/SetIamPolicyRequest"
lastmod: "2026-06-09T17:56:32+00:00"
---

# SetIamPolicyRequest

`featurestores.setIamPolicy` 方法的請求訊息。
欄位 `resource` `string` 必填：要為其指定政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)，瞭解此欄位的適當值。
`policy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy`)`` 必填：要套用至 `resource` 的完整政策。政策的大小限制為數十 KB。空白政策是有效的政策，但某些 Google Cloud 服務（例如 Projects）可能會拒絕這類政策。

| JSON 表示法 |
|---|
| ``` { "resource": string, "policy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy`) } } ``` |