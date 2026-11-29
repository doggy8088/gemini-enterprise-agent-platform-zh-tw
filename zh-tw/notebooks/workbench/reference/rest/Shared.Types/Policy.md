---
title: "Policy"
original_title: "Policy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy"
lastmod: "2026-06-09T17:57:11+00:00"
---

# Policy

身分識別與存取權管理 (IAM) 政策，用於指定 Google Cloud 資源的存取控制。

`Policy` 是 `bindings` 的集合。`binding` 會將一或多個 `members`（主體）繫結至單一 `role`。主體可以是使用者帳戶、服務帳戶、Google 群組與網域（例如 G Suite）。`role` 是具名的權限清單；每個 `role` 可以是 IAM 預先定義的角色，也可以是使用者建立的自訂角色。

對於某些類型的 Google Cloud 資源，`binding` 也可以指定 `condition`，這是一段邏輯運算式，僅在運算式評估結果為 `true` 時才允許存取資源。條件可以根據請求、資源或兩者的屬性新增限制條件。若要瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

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

| JSON representation |
|---|
| ``` { "version": integer, "bindings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Binding`) } ], "etag": string } ``` |

| Fields ||
|---|---|
| `version` | `integer` 指定政策的格式。有效值為 `0`、`1` 和 `3`。指定無效值的請求會遭到拒絕。任何會影響條件式角色繫結的作業，都必須指定版本 `3`。此要求適用於下列作業： - 取得包含條件式角色繫結的政策 - 將條件式角色繫結新增至政策 - 變更政策中的條件式角色繫結 - 從包含條件的政策中移除任何角色繫結（無論是否附帶條件） **Important:** 如果您使用 IAM Conditions，則每次呼叫 `setIamPolicy` 時都必須包含 `etag` 欄位。如果省略此欄位，IAM 會允許您以版本 `1` 的政策覆寫版本 `3` 的政策，版本 `3` 政策中的所有條件都會遺失。如果政策不包含任何條件，對該政策執行的作業可以指定任何有效版本，或不設定此欄位。若要瞭解哪些資源的 IAM 政策支援條件，請參閱 [IAM 說明文件](https://cloud.google.com/iam/help/conditions/resource-policies)。 |
| `bindings[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Binding`)`` 將 `members`（主體）清單與 `role` 建立關聯。也可以選擇性地指定 `condition`，用來決定 `bindings` 的套用方式與時機。每個 `bindings` 至少必須包含一個主體。`Policy` 中的 `bindings` 最多可參照 1,500 個主體；其中最多 250 個主體可以是 Google 群組。主體的每一次出現都會計入這些上限。例如，如果 `bindings` 將 50 種不同的角色授予 `user:alice@example.com`，且未授予任何其他主體，則您還可以在 `Policy` 的 `bindings` 中再新增 1,450 個主體。 |
| `etag` | `string (https://developers.google.com/discovery/v1/type-format format)` `etag` 用於樂觀併發控制，可協助防止政策的同步更新互相覆寫。強烈建議系統在讀取-修改-寫入週期中使用 `etag` 來執行政策更新，以避免競爭條件：`etag` 會在 `getIamPolicy` 的回應中傳回，系統應將該 etag 放入 `setIamPolicy` 的請求中，以確保變更會套用到相同版本的政策。**Important:** 如果您使用 IAM Conditions，則每次呼叫 `setIamPolicy` 時都必須包含 `etag` 欄位。如果省略此欄位，IAM 會允許您以版本 `1` 的政策覆寫版本 `3` 的政策，版本 `3` 政策中的所有條件都會遺失。Base64 編碼的字串。 |
