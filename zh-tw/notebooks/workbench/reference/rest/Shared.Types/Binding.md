---
title: "Binding"
original_title: "Binding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Binding"
lastmod: "2026-06-09T17:56:26+00:00"
---

# Binding

將 `members`（即主體）與 `role` 建立關聯。

| JSON 表示法 |
|---|
| ``` { "role": string, "members": [ string ], "condition": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Binding#Expr`) } } ``` |

| 欄位 ||
|---|---|
| `role` | `string` 指派給 `members`（即主體）清單的角色。例如 `roles/viewer`、`roles/editor` 或 `roles/owner`。如需瞭解 IAM 角色與權限的總覽，請參閱 [IAM 文件](https://cloud.google.com/iam/docs/roles-overview)。如需查看可用的預先定義角色清單，請參閱[此處](https://cloud.google.com/iam/docs/understanding-roles)。 |
| `members[]` | `string` 指定要求存取 Google Cloud 資源的主體。`members` 可具有下列值： - `allUsers`: 代表網際網路上的任何人（不論是否擁有 Google 帳戶）的特殊識別碼。 - `allAuthenticatedUsers`: 代表任何已使用 Google 帳戶或服務帳戶完成驗證的人的特殊識別碼。不包括透過身分聯盟來自外部身分識別提供者 (IdP) 的身分。 - `user:{emailid}`: 代表特定 Google 帳戶的電子郵件地址。 例如 `alice@example.com` . <!-- --> - `serviceAccount:{emailid}`: 代表 Google 服務帳戶的電子郵件地址。 例如 `my-other-app@appspot.gserviceaccount.com`. - `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: 用於 [Kubernetes 服務帳戶](https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts) 的識別碼。 例如 `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. - `group:{emailid}`: 代表 Google 群組的電子郵件地址。 例如 `admins@example.com`. <!-- --> - `domain:{domain}`: 代表該網域所有使用者的 G Suite 網域（主要網域）。 例如 `google.com` 或 `example.com`。 <!-- --> - `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: 人力資源身分集區中的單一身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{groupId}`: 群組中的所有人力資源身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: 具有特定屬性值的所有人力資源身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: 人力資源身分集區中的所有身分。 - `principal://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: 工作負載身分集區中的單一身分。 - `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{pool_id}/group/{groupId}`: 工作負載身分集區群組。 - `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: 工作負載身分集區中具有特定屬性的所有身分。 - `principalSet://iam.googleapis.com/projects/{projectNumber}/locations/global/workloadIdentityPools/{pool_id}/*`: 工作負載身分集區中的所有身分。 - `deleted:user:{emailid}?uid={uniqueid}`: 代表最近已刪除的使用者的電子郵件地址（加上專屬識別碼）。 例如 `alice@example.com?uid=123456789012345678901`. 如果使用者已復原，此值會回復為 `user:{emailid}`，且復原的使用者會保留此繫結中的角色。 - `deleted:serviceAccount:{emailid}?uid={uniqueid}`: 代表最近已刪除的服務帳戶的電子郵件地址（加上專屬識別碼）。 例如 `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. 如果服務帳戶已取消刪除，此值會回復為 `serviceAccount:{emailid}`，且取消刪除的服務帳戶會保留此繫結中的角色。 - `deleted:group:{emailid}?uid={uniqueid}`: 代表最近已刪除的 Google 群組的電子郵件地址（加上專屬識別碼）。 例如 `admins@example.com?uid=123456789012345678901`. 如果群組已復原，此值會回復為 `group:{emailid}`，且復原的群組會保留此繫結中的角色。 - `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: 人力資源身分集區中已刪除的單一身分。 例如 `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `condition` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Binding#Expr`)`` 與此繫結相關聯的條件。如果條件評估為 `true`，則此繫結適用於目前的請求。如果條件評估為 `false`，則此繫結不適用於目前的請求。不過，不同的角色繫結可能會將相同角色授予此繫結中的一或多個主體。如要瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |

## Expr

代表以 Common Expression Language (CEL) 語法撰寫的文字運算式。CEL 是一種類似 C 語言的運算式語言。CEL 的語法與語意記載於 <https://github.com/google/cel-spec>。

範例（比較）：

    title: "Summary size limit"
    description: "Determines if a summary is less than 100 chars"
    expression: "document.summary.size() < 100"

範例（相等性）：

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

運算式中可參照的確切變數與函式，由評估該運算式的服務決定。詳情請參閱服務文件。

| JSON 表示法 |
|---|
| ``` { "expression": string, "title": string, "description": string, "location": string } ``` |

| 欄位 ||
|---|---|
| `expression` | `string` 以 Common Expression Language 語法表示的運算式文字。 |
| `title` | `string` 選填。運算式的標題，即簡短描述其用途的字串。例如，可用於允許輸入運算式的使用者介面。 |
| `description` | `string` 選填。運算式的說明。這是一段較長的文字，用於描述運算式，例如在使用者介面中將滑鼠游標懸停在其上時顯示。 |
| `location` | `string` 選填。指出運算式位置的字串，用於錯誤回報，例如檔案名稱與檔案中的位置。 |