---
title: "套件 google.iam.v1"
original_title: "Package google.iam.v1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1"
lastmod: "2026-10-05T21:22:55+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Binding` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.GetIamPolicyRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.GetPolicyOptions` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Policy` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.SetIamPolicyRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsResponse` （訊息）

## IAMPolicy

API 總覽

管理身分與存取權管理 (IAM) 政策。

任何提供存取權控管功能的 API 實作，都會實作 google.iam.v1.IAMPolicy 介面。

##### 資料模型

當主體（使用者或服務帳戶）對服務公開的資源採取某項動作時，就會套用存取權控管。資源以類似 URI 的名稱識別，是存取權控管規格的單位。服務實作可以選擇存取權控管的精細度，以及資源支援的權限。舉例來說，某個資料庫服務可能只允許在資料表層級指定存取權控管，另一個服務則可能也允許在資料欄層級指定存取權控管。

##### 政策結構

請參閱 google.iam.v1.Policy

這刻意不是 CRUD 風格的 API，因為存取權控管政策會隨著其附加的資源隱含建立與刪除。

| GetIamPolicy |
|---|
| `` rpc GetIamPolicy(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.GetIamPolicyRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Policy`) `` 取得資源的存取權控管政策。如果資源存在且未設定政策，會傳回空政策。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| SetIamPolicy |
|---|
| `` rpc SetIamPolicy(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.SetIamPolicyRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Policy`) `` 設定指定資源的存取權控管政策。會取代任何現有政策。可能會傳回 `NOT_FOUND`、`INVALID_ARGUMENT` 和 `PERMISSION_DENIED` 錯誤。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| TestIamPermissions |
|---|
| `` rpc TestIamPermissions(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsResponse`) `` 傳回呼叫者在指定資源上擁有的權限。如果資源不存在，會傳回空的權限集合，而非 `NOT_FOUND` 錯誤。注意：這個作業是設計用來建置具權限感知能力的 UI 與命令列工具，而非用於授權檢查。這個作業可能會在未發出警告的情況下「開放失敗」(fail open)。 授權範圍：需要下列其中一個 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` - ` https://www.googleapis.com/auth/notebooks` 詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

## Binding

將 `members`（主體）與 `role` 建立關聯。

| Fields ||
|---|---|
| `role` | `string` 指派給 `members`（主體）清單的角色。例如 `roles/viewer`、`roles/editor` 或 `roles/owner`。如需 IAM 角色與權限的總覽，請參閱 [IAM 文件](https://cloud.google.com/iam/docs/roles-overview)。如需可用的預先定義角色清單，請參閱[這裡](https://cloud.google.com/iam/docs/understanding-roles)。 |
| `members[]` | `string` 指定要求存取 Google Cloud 資源的主體。`members` 可以有下列值： - `allUsers`：代表網際網路上任何人的特殊識別碼，無論是否有 Google 帳戶。 - `allAuthenticatedUsers`：代表任何以 Google 帳戶或服務帳戶通過驗證者的特殊識別碼。不包含透過身分聯盟來自外部身分提供者 (IdP) 的身分。 - `user:{emailid}`：代表特定 Google 帳戶的電子郵件地址。例如 `alice@example.com` 。 <!-- --> - `serviceAccount:{emailid}`：代表 Google 服務帳戶的電子郵件地址。例如 `my-other-app@appspot.gserviceaccount.com`。 - `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`：[Kubernetes 服務帳戶](https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts)的識別碼。例如 `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`。 - `group:{emailid}`：代表 Google 群組的電子郵件地址。例如 `admins@example.com`。 <!-- --> - `domain:{domain}`：代表該網域所有使用者的 G Suite 網域（主要）。例如 `google.com` 或 `example.com`。 <!-- --> - `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`：工作人力身分集區中的單一身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`：群組中的所有工作人力身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`：具有特定屬性值的所有工作人力身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`：工作人力身分集區中的所有身分。 - `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`：工作負載身分集區中的單一身分。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`：工作負載身分集區群組。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`：工作負載身分集區中具有特定屬性的所有身分。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`：工作負載身分集區中的所有身分。 - `deleted:user:{emailid}?uid={uniqueid}`：代表最近已刪除的使用者之電子郵件地址（加上專屬識別碼）。例如 `alice@example.com?uid=123456789012345678901`。如果該使用者已復原，此值會還原為 `user:{emailid}`，且復原的使用者會保留繫結中的角色。 - `deleted:serviceAccount:{emailid}?uid={uniqueid}`：代表最近已刪除的服務帳戶之電子郵件地址（加上專屬識別碼）。例如 `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`。如果該服務帳戶已取消刪除，此值會還原為 `serviceAccount:{emailid}`，且取消刪除的服務帳戶會保留繫結中的角色。 - `deleted:group:{emailid}?uid={uniqueid}`：代表最近已刪除的 Google 群組之電子郵件地址（加上專屬識別碼）。例如 `admins@example.com?uid=123456789012345678901`。如果該群組已復原，此值會還原為 `group:{emailid}`，且復原的群組會保留繫結中的角色。 - `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`：工作人力身分集區中已刪除的單一身分。例如 `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`。 |
| `condition` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.type#google.type.Expr` 與此繫結相關聯的條件。如果條件評估為 `true`，則此繫結適用於目前的請求。如果條件評估為 `false`，則此繫結不適用於目前的請求。不過，不同的角色繫結可能會將相同角色授予此繫結中的一或多個主體。如需瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |

## GetIamPolicyRequest

`GetIamPolicy` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要請求政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。 |
| `options` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.GetPolicyOptions` 選填：用於指定 `GetIamPolicy` 選項的 `GetPolicyOptions` 物件。 |

## GetPolicyOptions

封裝提供給 GetIamPolicy 的設定。

| Fields ||
|---|---|
| `requested_policy_version` | `int32` 選填。將用來格式化政策的最高政策版本。有效值為 0、1 和 3。指定無效值的要求會遭到拒絕。要求含有任何條件式角色繫結的政策時，必須指定版本 3。沒有條件式角色繫結的政策可以指定任何有效值，或不設定此欄位。回應中的政策可能會使用您指定的政策版本，也可能使用較低的政策版本。舉例來說，如果您指定版本 3，但政策沒有條件式角色繫結，回應會使用版本 1。如需瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |

## Policy

身分與存取權管理 (IAM) 政策，用於指定 Google Cloud 資源的存取權控管。

`Policy` 是 `bindings` 的集合。`binding` 會將一或多個 `members`（主體）繫結至單一 `role`。主體可以是使用者帳戶、服務帳戶、Google 群組和網域（例如 G Suite）。`role` 是具名的權限清單；每個 `role` 可以是 IAM 預先定義角色或使用者建立的自訂角色。

對於某些類型的 Google Cloud 資源，`binding` 也可以指定 `condition`，這是邏輯運算式，只有在運算式評估為 `true` 時才允許存取資源。條件可以根據請求、資源或兩者的屬性加入限制。如需瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

**JSON 範例：**

        {
          "bindings": [
            {
              "role": "roles/resourcemanager.organizationAdmin",
              "members": [
                "user:mike@example.com",
                "group:admins@example.com",
                "domain:google.com",
                "serviceAccount:my-project-id@appspot.gserviceaccount.com"
              ]
            },
            {
              "role": "roles/resourcemanager.organizationViewer",
              "members": [
                "user:eve@example.com"
              ],
              "condition": {
                "title": "expirable access",
                "description": "Does not grant access after Sep 2020",
                "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')",
              }
            }
          ],
          "etag": "BwWWja0YfJA=",
          "version": 3
        }

**YAML 範例：**

        bindings:
        - members:
          - user:mike@example.com
          - group:admins@example.com
          - domain:google.com
          - serviceAccount:my-project-id@appspot.gserviceaccount.com
          role: roles/resourcemanager.organizationAdmin
        - members:
          - user:eve@example.com
          role: roles/resourcemanager.organizationViewer
          condition:
            title: expirable access
            description: Does not grant access after Sep 2020
            expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
        etag: BwWWja0YfJA=
        version: 3

如需 IAM 及其功能的說明，請參閱 [IAM 文件](https://cloud.google.com/iam/docs/)。

| Fields ||
|---|---|
| `version` | `int32` 指定政策的格式。有效值為 `0`、`1` 和 `3`。指定無效值的要求會遭到拒絕。任何影響條件式角色繫結的作業都必須指定版本 `3`。此要求適用於下列作業： - 取得含有條件式角色繫結的政策 - 將條件式角色繫結新增至政策 - 變更政策中的條件式角色繫結 - 從含有條件的政策中移除任何角色繫結（無論有無條件） **重要：** 如果您使用 IAM 條件，每次呼叫 `setIamPolicy` 時都必須加入 `etag` 欄位。如果省略此欄位，IAM 會允許您以版本 `1` 政策覆寫版本 `3` 政策，且版本 `3` 政策中的所有條件都會遺失。如果政策不含任何條件，對該政策的作業可以指定任何有效版本或不設定此欄位。如需瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |
| `bindings[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Binding` 將 `members`（主體）清單與 `role` 建立關聯。可以選擇指定 `condition`，決定如何及何時套用 `bindings`。每個 `bindings` 都必須包含至少一個主體。`Policy` 中的 `bindings` 最多可參照 1,500 個主體；其中最多 250 個主體可以是 Google 群組。主體的每次出現都會計入這些限制。舉例來說，如果 `bindings` 將 50 種不同的角色授予 `user:alice@example.com`，且未授予任何其他主體，則您可以再將 1,450 個主體加入 `Policy` 中的 `bindings`。 |
| `etag` | `bytes` `etag` 用於樂觀並行控制，協助防止政策的同時更新互相覆寫。強烈建議系統在讀取-修改-寫入週期中使用 `etag` 來執行政策更新，以避免競爭條件：`getIamPolicy` 的回應中會傳回 `etag`，系統應將該 etag 放入 `setIamPolicy` 的請求中，確保變更會套用至相同版本的政策。 **重要：** 如果您使用 IAM 條件，每次呼叫 `setIamPolicy` 時都必須加入 `etag` 欄位。如果省略此欄位，IAM 會允許您以版本 `1` 政策覆寫版本 `3` 政策，且版本 `3` 政策中的所有條件都會遺失。 |

## SetIamPolicyRequest

`SetIamPolicy` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要指定政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。 |
| `policy` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rpc/google.iam.v1#google.iam.v1.Policy` 必填：要套用至 `resource` 的完整政策。政策的大小限制為數十 KB。空政策是有效的政策，但某些 Google Cloud 服務（例如 Projects）可能會拒絕。 |

## TestIamPermissionsRequest

`TestIamPermissions` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要請求政策詳細資料的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)以瞭解此欄位的適當值。 |
| `permissions[]` | `string` 要檢查 `resource` 的權限集合。不允許使用萬用字元的權限（例如 `*` 或 `storage.*`）。詳情請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。 |

## TestIamPermissionsResponse

`TestIamPermissions` 方法的回應訊息。

| Fields ||
|---|---|
| `permissions[]` | `string` 呼叫者獲准的 `TestPermissionsRequest.permissions` 子集。 |
