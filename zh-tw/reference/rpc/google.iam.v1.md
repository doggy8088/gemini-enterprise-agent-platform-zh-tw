---
title: "套件 google.iam.v1"
original_title: "Package google.iam.v1"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1"
lastmod: "2026-10-01T20:42:27+00:00"
---

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.IAMPolicy` （介面）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Binding` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.GetIamPolicyRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.GetPolicyOptions` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Policy` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.SetIamPolicyRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsRequest` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsResponse` （訊息）

## IAMPolicy

API 總覽

管理身分與存取管理 (IAM) 政策。

任何提供存取控制功能的 API 實作，都會實作 google.iam.v1.IAMPolicy 介面。

##### 資料模型

當主體（使用者或服務帳戶）對服務所暴露的資源執行某些動作時，就會套用存取控制。以類 URI 名稱識別的資源，是存取控制規格的單位。服務實作可選擇其資源的存取控制精細度及支援的權限。例如，某個資料庫服務可能只允許在 Table 層級指定存取控制，而另一個服務則可能也允許在 Column 層級指定存取控制。

##### 政策結構

請參閱 google.iam.v1.Policy

這刻意不是 CRUD 風格的 API，因為存取控制政策會隨著其所附加的資源隱含地建立與刪除。

| GetIamPolicy |
|---|
| `` rpc GetIamPolicy(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.GetIamPolicyRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Policy`) `` 取得資源的存取控制政策。如果資源存在但未設定政策，則傳回空政策。授權範圍：   需要下列 OAuth 範圍： - `https://www.googleapis.com/auth/cloud-platform` 如需詳細資訊，請參閱 [驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。IAM 權限：   視資源類型而定，在 `resource` 資源上需要下列 [IAM](https://cloud.google.com/iam/docs) 權限**其中之一**： - `aiplatform.agents.getIamPolicy` - `aiplatform.endpoints.getIamPolicy` - `aiplatform.entityTypes.getIamPolicy` - `aiplatform.featureGroups.getIamPolicy` - `aiplatform.featureOnlineStores.getIamPolicy` - `aiplatform.featureViews.getIamPolicy` - `aiplatform.featurestores.getIamPolicy` - `aiplatform.notebookRuntimeTemplates.getIamPolicy` - `aiplatform.reasoningEngines.getIamPolicy` 如需詳細資訊，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。 |

| SetIamPolicy |
|---|
| `` rpc SetIamPolicy(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.SetIamPolicyRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Policy`) `` 設定指定資源的存取權控管政策。會取代任何現有政策。可能傳回 `NOT_FOUND`、`INVALID_ARGUMENT` 和 `PERMISSION_DENIED` 錯誤。授權範圍：需要下列 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

| TestIamPermissions |
|---|
| `` rpc TestIamPermissions(`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsRequest`) returns (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.TestIamPermissionsResponse`) `` 傳回呼叫端在指定資源上擁有的權限。如果資源不存在，會傳回一組空的權限，而不是 `NOT_FOUND` 錯誤。注意：這項作業的設計用途是建構具權限感知的 UI 和命令列工具，並非用於授權檢查。這項作業可能會在無警告的情況下「失效開放」。授權範圍：需要下列 OAuth 範圍：- `https://www.googleapis.com/auth/cloud-platform` 如需詳細資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。 |

## Binding

將 `members`（即主體）與 `role` 建立關聯。

| Fields ||
|---|---|
| `role` | `string` 指派給 `members` 清單或主體的角色。例如 `roles/viewer`、`roles/editor` 或 `roles/owner`。如需 IAM 角色與權限的概覽，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs/roles-overview)。如需可用的預先定義角色清單，請參閱[這裡](https://cloud.google.com/iam/docs/understanding-roles)。 |
| `members[]` | `string` 指定要求存取 Google Cloud 資源的主體。`members` 可以有下列值： - `allUsers`：代表網際網路上任何人的特殊識別碼；無論是否擁有 Google 帳戶。 - `allAuthenticatedUsers`：代表已透過 Google 帳戶或服務帳戶驗證之任何人的特殊識別碼。不包含透過身分聯盟來自外部身分提供者 (IdP) 的身分。 - `user:{emailid}`：代表特定 Google 帳戶的電子郵件地址。例如，`alice@example.com` 。 <!-- --> - `serviceAccount:{emailid}`：代表 Google 服務帳戶的電子郵件地址。例如，`my-other-app@appspot.gserviceaccount.com`。 - `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`：[Kubernetes 服務帳戶](https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts)的識別碼。例如，`my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`。 - `group:{emailid}`：代表 Google 群組的電子郵件地址。例如，`admins@example.com`。 <!-- --> - `domain:{domain}`：代表該網域所有使用者的 G Suite 網域（主要）。例如，`google.com` 或 `example.com`。 <!-- --> - `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`：勞動力身分集區中的單一身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`：群組中的所有勞動力身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`：具有特定屬性值的所有勞動力身分。 - `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`：勞動力身分集區中的所有身分。 - `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`：工作負載身分集區中的單一身分。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`：工作負載身分集區中的群組。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`：工作負載身分集區中具有特定屬性的所有身分。 - `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`：工作負載身分集區中的所有身分。 - `deleted:user:{emailid}?uid={uniqueid}`：代表最近遭到刪除之使用者的電子郵件地址（加上唯一識別碼）。例如，`alice@example.com?uid=123456789012345678901`。如果使用者已還原，此值會還原為 `user:{emailid}`，且還原後的使用者會保留繫結中的角色。 - `deleted:serviceAccount:{emailid}?uid={uniqueid}`：代表最近遭到刪除之服務帳戶的電子郵件地址（加上唯一識別碼）。例如，`my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`。如果服務帳戶已取消刪除，此值會還原為 `serviceAccount:{emailid}`，且取消刪除後的服務帳戶會保留繫結中的角色。 - `deleted:group:{emailid}?uid={uniqueid}`：代表最近遭到刪除之 Google 群組的電子郵件地址（加上唯一識別碼）。例如，`admins@example.com?uid=123456789012345678901`。如果群組已還原，此值會還原為 `group:{emailid}`，且還原後的群組會保留繫結中的角色。 - `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`：勞動力身分集區中已刪除的單一身分。例如，`deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`。 |
| `condition` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.Expr` 與此繫結相關聯的條件。如果條件評估為 `true`，則此繫結會套用至目前的請求。如果條件評估為 `false`，則此繫結不會套用至目前的請求。不過，不同的角色繫結可能會將相同角色授予此繫結中的一或多個主體。如要瞭解哪些資源支援其 IAM 政策中的條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |

## GetIamPolicyRequest

`GetIamPolicy` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要為其請求政策的資源。如需此欄位的適當值，請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。 |
| `options` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.GetPolicyOptions` 選填：用來指定 `GetIamPolicy` 選項的 `GetPolicyOptions` 物件。 |

## GetPolicyOptions

封裝提供給 GetIamPolicy 的設定。

| Fields ||
|---|---|
| `requested_policy_version` | `int32` 選填。將用來格式化政策的政策版本上限。有效值為 0、1 和 3。指定無效值的請求將會遭到拒絕。含有任何條件式角色繫結的政策請求必須指定版本 3。沒有條件式角色繫結的政策可以指定任何有效值，或將此欄位保持未設定。回應中的政策可能會使用您指定的政策版本，或使用較低的政策版本。例如，如果您指定版本 3，但政策沒有條件式角色繫結，則回應會使用版本 1。如要瞭解哪些資源支援其 IAM 政策中的條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |

## Policy

Identity and Access Management (IAM) 政策，用於指定 Google Cloud 資源的存取控制。

`Policy` 是 `bindings` 的集合。`binding` 會將一或多個 `members`（或主體）繫結至單一 `role`。主體可以是使用者帳戶、服務帳戶、Google 群組和網域（例如 G Suite）。`role` 是具名的權限清單；每個 `role` 可以是 IAM 預先定義的角色，或使用者建立的自訂角色。

對於某些類型的 Google Cloud 資源，`binding` 也可以指定 `condition`，這是一種邏輯運算式，只有在運算式評估為 `true` 時，才允許存取資源。條件可以根據請求、資源或兩者的屬性新增限制。如要瞭解哪些資源支援其 IAM 政策中的條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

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

如需 IAM 及其功能的說明，請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs/)。

| Fields ||
|---|---|
| `version` | `int32` 指定政策的格式。有效值為 `0`、`1` 和 `3`。指定無效值的請求會遭到拒絕。任何會影響條件式角色繫結的作業都必須指定版本 `3`。此需求適用於下列作業： - 取得包含條件式角色繫結的政策 - 將條件式角色繫結新增至政策 - 變更政策中的條件式角色繫結 - 從包含條件的政策中移除任何角色繫結（無論是否帶有條件） **重要：** 如果您使用 IAM Conditions，每當呼叫 `setIamPolicy` 時，都必須包含 `etag` 欄位。如果省略此欄位，IAM 會允許您以版本 `1` 政策覆寫版本 `3` 政策，且版本 `3` 政策中的所有條件都會遺失。如果政策未包含任何條件，對該政策執行的作業可指定任何有效版本，或將此欄位留空不設定。如要瞭解哪些資源在其 IAM 政策中支援條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |
| `bindings[]` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Binding` 將一組 `members`（即主體）與 `role` 建立關聯。可選擇指定 `condition`，以決定 `bindings` 的套用方式與時機。每個 `bindings` 都必須包含至少一個主體。`Policy` 中的 `bindings` 最多可參照 1,500 個主體；這些主體中最多 250 個可以是 Google 群組。每個主體的出現次數都會計入這些限制。例如，若 `bindings` 將 50 個不同角色授予 `user:alice@example.com`，且未授予任何其他主體，則您可以在 `Policy` 的 `bindings` 中再新增 1,450 個主體。 |
| `etag` | `bytes` `etag` 用於樂觀並行控制，協助避免同時更新政策時互相覆寫。強烈建議系統在讀取-修改-寫入循環中使用 `etag` 來執行政策更新，以避免競爭條件：`getIamPolicy` 的回應會傳回 `etag`，系統應在 `setIamPolicy` 的請求中帶入該 etag，以確保其變更會套用到相同版本的政策。**重要：** 如果您使用 IAM Conditions，每次呼叫 `setIamPolicy` 時都必須包含 `etag` 欄位。若省略這個欄位，IAM 會允許您以版本 `1` 的政策覆寫版本 `3` 的政策，導致版本 `3` 政策中的所有條件遺失。 |

## SetIamPolicyRequest

`SetIamPolicy` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要為其指定政策的資源。此欄位的適當值請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。 |
| `policy` | `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.iam.v1#google.iam.v1.Policy` 必填：要套用到 `resource` 的完整政策。政策的大小限制為數十 KB。空政策是有效的政策，但某些 Google Cloud 服務（例如專案）可能會拒絕這類政策。 |

## TestIamPermissionsRequest

`TestIamPermissions` 方法的請求訊息。

| Fields ||
|---|---|
| `resource` | `string` 必填：要為其要求政策詳細資料的資源。此欄位的適當值請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。 |
| `permissions[]` | `string` 要針對 `resource` 檢查的權限集合。不允許使用具有萬用字元的權限（例如 `*` 或 `storage.*`）。如需更多資訊，請參閱 [IAM 總覽](https://cloud.google.com/iam/docs/overview#permissions)。 |

## TestIamPermissionsResponse

`TestIamPermissions` 方法的回應訊息。

| Fields ||
|---|---|
| `permissions[]` | `string` 呼叫端獲允許的 `TestPermissionsRequest.permissions` 子集。 |