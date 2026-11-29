---
title: "TestIamPermissionsRequest"
original_title: "TestIamPermissionsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/TestIamPermissionsRequest"
lastmod: "2026-06-09T17:57:25+00:00"
---

# TestIamPermissionsRequest

`instances.testIamPermissions` 方法的請求訊息。

| JSON representation |
|---|
| ``` { "resource": string, "permissions": [ string ] } ``` |

| Fields ||
|---|---|
| `resource` | `string` 必要：要請求其政策詳細資料的資源。請參閱 [Resource names](https://cloud.google.com/apis/design/resource_names) 以瞭解此欄位的適當值。 |
| `permissions[]` | `string` 要檢查 `resource` 的權限集合。不允許使用萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。 |
