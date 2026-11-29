---
title: "GetIamPolicyRequest"
original_title: "GetIamPolicyRequest"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GetIamPolicyRequest"
lastmod: "2026-06-09T17:57:20+00:00"
---

# GetIamPolicyRequest

`featurestores.getIamPolicy` 方法的請求訊息。
Fields `resource` `string` 必填：要請求其政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)，瞭解此欄位的適當值。
`options` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`)`` 選填：用於指定 `featurestores.getIamPolicy` 選項的 `GetPolicyOptions` 物件。

| JSON 表示法 |
|---|
| ``` { "resource": string, "options": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`) } } ``` |

## GetPolicyOptions

封裝提供給 featurestores.getIamPolicy 的設定。
Fields `requestedPolicyVersion` `integer` 選填。將用於設定政策格式的政策版本上限。

有效值為 0、1 和 3。指定無效值的請求會遭到拒絕。

請求含有任何條件式角色繫結的政策時，必須指定版本 3。沒有條件式角色繫結的政策可以指定任何有效值，或不設定此欄位。

回應中的政策可能會使用您指定的政策版本，也可能使用較低的政策版本。舉例來說，如果您指定版本 3，但政策沒有條件式角色繫結，回應會使用版本 1。

如要瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

| JSON 表示法 |
|---|
| ``` { "requestedPolicyVersion": integer } ``` |
