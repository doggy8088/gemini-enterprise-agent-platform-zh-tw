---
title: "SetIamPolicyRequest"
original_title: "SetIamPolicyRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/SetIamPolicyRequest"
lastmod: "2026-06-09T17:57:07+00:00"
---

# SetIamPolicyRequest

`instances.setIamPolicy` 方法的請求訊息。

| JSON representation |
|---|
| ``` { "resource": string, "policy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy`) } } ``` |

| Fields ||
|---|---|
| `resource` | `string` 必要：指定政策適用的資源。請參閱 [Resource names](https://cloud.google.com/apis/design/resource_names) 以瞭解此欄位的適當值。 |
| `policy` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy`)`` 必要：要套用到 `resource` 的完整政策。政策的大小限制為數十 KB。空的政策是有效的政策，但某些 Google Cloud 服務（例如 Projects）可能會拒絕空的政策。 |
