---
title: "GetIamPolicyRequest"
original_title: "GetIamPolicyRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/GetIamPolicyRequest"
lastmod: "2026-06-09T17:57:02+00:00"
---

# GetIamPolicyRequest

`instances.getIamPolicy` 方法的請求訊息。

| JSON 表示法 |
|---|
| ``` { "resource": string, "options": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`) } } ``` |

| 欄位 ||
|---|---|
| `resource` | `string` 必填：要請求其政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。 |
| `options` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`)`` 選填：用於指定 `instances.getIamPolicy` 選項的 `GetPolicyOptions` 物件。 |

## GetPolicyOptions

封裝提供給 instances.getIamPolicy 的設定。

| JSON 表示法 |
|---|
| ``` { "requestedPolicyVersion": integer } ``` |

| 欄位 ||
|---|---|
| `requestedPolicyVersion` | `integer` 選填。用於格式化政策的最高政策版本。有效值為 0、1 和 3。指定無效值的請求將遭到拒絕。任何含有條件式角色繫結的政策請求都必須指定版本 3。沒有條件式角色繫結的政策可以指定任何有效值，或不設定此欄位。回應中的政策可能會使用您指定的政策版本，也可能使用較低的政策版本。例如，如果您指定版本 3，但該政策沒有條件式角色繫結，回應會使用版本 1。如要瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |