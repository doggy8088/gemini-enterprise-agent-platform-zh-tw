---
title: "TestIamPermissionsRequest"
original_title: "TestIamPermissionsRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/TestIamPermissionsRequest"
lastmod: "2026-06-09T17:56:58+00:00"
---

# TestIamPermissionsRequest

`featurestores.testIamPermissions` 方法的請求訊息。
欄位 `resource` `string` 必要：要求政策詳細資訊的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)，瞭解此欄位的適當值。
`permissions[]` `string` 要檢查 `resource` 的權限集合。不允許使用萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。

| JSON 表示法 |
|---|
| ``` { "resource": string, "permissions": [ string ] } ``` |
