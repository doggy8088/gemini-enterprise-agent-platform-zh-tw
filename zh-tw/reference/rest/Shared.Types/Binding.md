---
title: "Binding"
original_title: "Binding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Binding"
lastmod: "2026-06-09T17:56:36+00:00"
---

# Binding

將 `members`（或主體）與 `role` 建立關聯。
欄位 `role` `string` 指派給 `members`（或主體）清單的 role。例如 `roles/viewer`、`roles/editor` 或 `roles/owner`。

如需 IAM 角色與權限的總覽，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs/roles-overview)。如需可用的預先定義角色清單，請參閱[這裡](https://cloud.google.com/iam/docs/understanding-roles)。
`members[]` `string` 指定要求存取 Google Cloud 資源的主體。`members` 可以有以下值：

- `allUsers`: 特殊識別碼，代表網際網路上的任何人，無論是否擁有 Google 帳戶。

- `allAuthenticatedUsers`: 特殊識別碼，代表任何已使用 Google 帳戶或服務帳戶完成驗證的人。不包含透過身分聯盟來自外部身分識別提供者 (IdP) 的身分。

- `user:{emailid}`: 代表特定 Google 帳戶的電子郵件地址。例如 `alice@example.com`。

<!-- -->

- `serviceAccount:{emailid}`: 代表 Google 服務帳戶的電子郵件地址。例如 `my-other-app@appspot.gserviceaccount.com`。

- `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: [Kubernetes 服務帳戶](https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts)的識別碼。例如 `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`。

- `group:{emailid}`: 代表 Google 群組的電子郵件地址。例如 `admins@example.com`。

<!-- -->

- `domain:{domain}`: 代表該網域所有使用者的 G Suite 網域（主要）。例如 `google.com` 或 `example.com`。

<!-- -->

- `principal://iam.googleapis.com/locations/global/workforcePools/{poolId}/subject/{subject_attribute_value}`: 人力身分集區中的單一身分。

- `principalSet://iam.googleapis.com/locations/global/workforcePools/{poolId}/group/{groupId}`: 群組中的所有人力身分。

- `principalSet://iam.googleapis.com/locations/global/workforcePools/{poolId}/attribute.{attribute_name}/{attributeValue}`: 具有特定屬性值的所有人力身分。

- `principalSet://iam.googleapis.com/locations/global/workforcePools/{poolId}/*`: 人力身分集區中的所有身分。

- `principal://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{poolId}/subject/{subject_attribute_value}`: 工作負載身分集區中的單一身分。

- `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{poolId}/group/{groupId}`: 工作負載身分集區群組。

- `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{poolId}/attribute.{attribute_name}/{attributeValue}`: 工作負載身分集區中具有特定屬性的所有身分。

- `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{poolId}/*`: 工作負載身分集區中的所有身分。

- `deleted:user:{emailid}?uid={uniqueid}`: 代表最近遭到刪除的使用者的電子郵件地址（加上唯一識別碼）。例如 `alice@example.com?uid=123456789012345678901`。如果使用者遭到復原，此值會還原為 `user:{emailid}`，且復原後的使用者會保留此繫結中的角色。

- `deleted:serviceAccount:{emailid}?uid={uniqueid}`: 代表最近遭到刪除的服務帳戶的電子郵件地址（加上唯一識別碼）。例如 `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`。如果服務帳戶遭到還原，此值會還原為 `serviceAccount:{emailid}`，且還原後的服務帳戶會保留此繫結中的角色。

- `deleted:group:{emailid}?uid={uniqueid}`: 代表最近遭到刪除的 Google 群組的電子郵件地址（加上唯一識別碼）。例如 `admins@example.com?uid=123456789012345678901`。如果群組遭到復原，此值會還原為 `group:{emailid}`，且復原後的群組會保留此繫結中的角色。

- `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{poolId}/subject/{subject_attribute_value}`: 人力身分集區中已刪除的單一身分。例如 `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`。

`condition` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Binding#Expr`)`` 與此繫結相關聯的條件。

如果條件評估結果為 `true`，則此繫結適用於目前的請求。

如果條件評估結果為 `false`，則此繫結不適用於目前的請求。不過，不同的角色繫結可能會將相同角色授予此繫結中的一或多個主體。

如要瞭解哪些資源在其 IAM 政策中支援條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

| JSON 表示法 |
|---|
| ``` { "role": string, "members": [ string ], "condition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Binding#Expr`) } } ``` |

## Expr

代表以通用運算式語言 (Common Expression Language, CEL) 語法撰寫的文字運算式。CEL 是一種類似 C 的運算式語言。CEL 的語法和語意記載於 <https://github.com/google/cel-spec>。

範例（比較）：

    title: "Summary size limit"
    description: "Determines if a summary is less than 100 chars"
    expression: "document.summary.size() < 100"

範例（相等）：

    title: "Requestor is owner"
    description: "Determines if requestor is the document owner"
    expression: "document.owner == request.auth.claims.email"

範例（邏輯）：

    title: "Public documents"
    description: "Determine whether the document should be publicly visible"
    expression: "document.type != 'private' && document.type != 'internal'"

範例（資料操作）：

    title: "Notification string"
    description: "Create a notification string with a timestamp."
    expression: "'New message received at ' + string(document.create_time)"

運算式中可參照的確切變數和函式由評估運算式的服務決定。詳情請參閱服務說明文件。
欄位 `expression` `string` 以通用運算式語言語法表示的運算式文字形式。
`title` `string` 選填。運算式的 title，也就是描述其用途的簡短字串。例如，可用於允許輸入運算式的 UI 中。
`description` `string` 選填。運算式的 description。這是一段較長的文字，用於描述運算式，例如在 UI 中將滑鼠懸停於其上時顯示。
`location` `string` 選填。指出運算式位置的字串，用於錯誤回報，例如檔案名稱和檔案中的位置。

| JSON 表示法 |
|---|
| ``` { "expression": string, "title": string, "description": string, "location": string } ``` |