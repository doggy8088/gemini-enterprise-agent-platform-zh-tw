---
title: "資源：ServingProfile"
original_title: "Resource: ServingProfile"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles"
lastmod: "2026-09-24T18:15:17+00:00"
---

## 資源：ServingProfile

為無資源的 GenAI 服務設定服務行為。
欄位 `name` `string` 識別碼。ServingProfile 的資源名稱。
`displayName` `string` 必填。ServingProfile 的顯示名稱。名稱長度最多 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` 選填。ServingProfile 的說明。
`scope` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfileScope`)`` 必填。此 ServingProfile 適用的特定 API。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ServingProfile 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 ServingProfile 上次更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`profile_spec` `Union type` ServingProfile 的設定檔規格。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `cmekConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#CmekConfig`)`` ServingProfile 的 CMEK 設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "scope": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#ServingProfileScope`), "createTime": string, "updateTime": string, // profile_spec "cmekConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles#CmekConfig`) } // Union type } ``` |

## CmekConfig

客戶自管加密金鑰 (CMEK) 的設定。
欄位 `encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 必填。Serving Profile 的客戶自管加密金鑰規格。

| JSON 表示法 |
|---|
| ``` { "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) } } ``` |

## ServingProfileScope

此 ServingProfile 適用的特定 API。

| 列舉 ||
|---|---|
| `SERVING_PROFILE_SCOPE_UNSPECIFIED` | 預設值。此值未使用。使用者建立 ServingProfile 時，必須選擇一個範圍。 |
| `GEMINI_LIVE` | Gemini Live 的範圍。 |
| `INTERACTIONS_API` | Interactions API 的範圍。 |
| `RESPONSE_API` | Response API 的範圍。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/create` | 建立 ServingProfile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/delete` | 刪除 ServingProfile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/get` | 取得 ServingProfile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/list` | 列出某個 Location 中的 ServingProfile。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.servingProfiles/patch` | 更新 ServingProfile。 |