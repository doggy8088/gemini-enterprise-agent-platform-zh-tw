---
title: "Policy"
original_title: "Policy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Policy"
lastmod: "2026-06-09T17:56:32+00:00"
---

# Policy

身分識別與存取權管理 (IAM) 政策，用於指定 Google Cloud 資源的存取控制。

`Policy` 是 `bindings` 的集合。`binding` 會將一或多個 `members`（即主體）繫結至單一 `role`。主體可以是使用者帳戶、服務帳戶、Google 群組和網域（例如 G Suite）。`role` 是具名的權限清單；每個 `role` 可以是 IAM 預先定義的角色，也可以是使用者建立的自訂角色。

對於某些類型的 Google Cloud 資源，`binding` 也可以指定 `condition`，這是一個邏輯運算式，只有在運算式評估為 `true` 時才允許存取資源。條件可以根據請求、資源或兩者的屬性新增限制條件。如需瞭解哪些資源在其 IAM 政策中支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。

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

如需瞭解 IAM 及其功能的說明，請參閱 [IAM 文件](https://cloud.google.com/iam/docs/)。
欄位 `version` `integer` 指定政策的格式。

有效值為 `0`、`1` 和 `3`。指定無效值的請求會遭到拒絕。

任何會影響條件式角色繫結的作業都必須指定版本 `3`。此要求適用於下列作業：

- 取得包含條件式角色繫結的政策
- 在政策中新增條件式角色繫結
- 變更政策中的條件式角色繫結
- 從包含條件的政策中移除任何角色繫結（無論是否附帶條件）

**重要事項：**如果您使用 IAM 條件，每次呼叫 `setIamPolicy` 時都必須包含 `etag` 欄位。如果您省略此欄位，IAM 會允許您以版本 `1` 的政策覆寫版本 `3` 的政策，導致版本 `3` 政策中的所有條件遺失。

如果政策不包含任何條件，針對該政策的作業可以指定任何有效版本，也可以不設定此欄位。

如需瞭解哪些資源在其 IAM 政策中支援條件，請參閱 [IAM 文件](https://cloud.google.com/iam/help/conditions/resource-policies)。
`bindings[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Binding`)`` 將 `members`（即主體）清單與 `role` 建立關聯。也可以選擇指定 `condition`，決定 `bindings` 的套用方式與時機。每個 `bindings` 都必須包含至少一個主體。

`Policy` 中的 `bindings` 最多可參照 1,500 個主體；其中最多 250 個主體可以是 Google 群組。主體每次出現都會計入這些限制。例如，如果 `bindings` 將 50 個不同的角色授予 `user:alice@example.com`，且未授予任何其他主體，那麼您還可以在 `Policy` 的 `bindings` 中再新增 1,450 個主體。
`etag` `string (https://developers.google.com/discovery/v1/type-format format)` `etag` 用於樂觀並行控制，可協助防止政策的同時更新互相覆寫。強烈建議系統在讀取-修改-寫入循環中使用 `etag` 來執行政策更新，以避免競爭條件：`getIamPolicy` 的回應中會傳回 `etag`，系統應將該 etag 放入 `setIamPolicy` 的請求中，以確保變更套用至同一版本的政策。

**重要事項：**如果您使用 IAM 條件，每次呼叫 `setIamPolicy` 時都必須包含 `etag` 欄位。如果您省略此欄位，IAM 會允許您以版本 `1` 的政策覆寫版本 `3` 的政策，導致版本 `3` 政策中的所有條件遺失。

base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "version": integer, "bindings": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Binding`) } ], "etag": string } ``` |