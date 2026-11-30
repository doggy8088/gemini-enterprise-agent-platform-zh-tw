---
title: "資源：CachedContent"
original_title: "Resource: CachedContent"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：CachedContent

一種用於 LLM 查詢的資源，讓使用者明確指定要快取的內容與快取方式。
欄位 `name` `string` 不可變更。識別碼。伺服器產生的快取內容資源名稱 格式：projects/{project}/locations/{location}/cachedContents/{cachedContent}
`displayName` `string` 選填。不可變更。使用者為快取內容產生的有意義顯示名稱。
`model` `string` 不可變更。快取內容要使用的 `Model` 名稱。目前僅支援已發布的 Gemini 基礎模型，格式為 projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}
`systemInstruction` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。僅供輸入。不可變更。開發人員設定的系統指令。目前僅支援文字
`contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 選填。僅供輸入。不可變更。要快取的內容
`tools[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`)`` 選填。僅供輸入。不可變更。模型可用來產生下一個回應的 `Tools` 清單
`toolConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#ToolConfig`)`` 選填。僅供輸入。不可變更。工具設定。此設定適用於所有工具
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。快取項目的建立時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。快取項目上次更新的時間（UTC 時間）。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`usageMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#UsageMetadata`)`` 僅供輸出。快取內容的使用情形中繼資料。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 僅供輸入。不可變更。`CachedContent` 的客戶自控加密金鑰規格。如果已設定，這個 `CachedContent` 及其所有子資源都將由這個金鑰保護。
`expiration` `Union type` 快取內容的到期時間。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 此資源視為到期的時間戳記。無論輸入傳送了什麼內容，輸出時*一律*會提供此欄位。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` or `"2014-10-02T15:01:23+05:30"`.
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 僅供輸入。此資源的 TTL。到期時間的計算方式為：現在時間 + TTL。

以秒為單位的持續時間，最多九位小數位數，以 '`s`' 結尾。範例：`"3.5s"`.
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "model": string, "systemInstruction": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) }, "contents": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`) } ], "tools": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#Tool`) } ], "toolConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GeminiExample#ToolConfig`) }, "createTime": string, "updateTime": string, "usageMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents#UsageMetadata`) }, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, // expiration "expireTime": string, "ttl": string // Union type } ``` |

## UsageMetadata

快取內容的使用情形中繼資料。
欄位 `totalTokenCount` `integer` 快取內容耗用的 token 總數。
`textCount` `integer` 文字字元數。
`imageCount` `integer` 圖片數量。
`videoDurationSeconds` `integer` 影片長度（以秒為單位）。
`audioDurationSeconds` `integer` 音訊長度（以秒為單位）。

| JSON 表示法 |
|---|
| ``` { "totalTokenCount": integer, "textCount": integer, "imageCount": integer, "videoDurationSeconds": integer, "audioDurationSeconds": integer } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/create` | 建立快取內容，此呼叫會在資料儲存空間中初始化快取內容，使用者須支付快取資料儲存空間的費用。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/delete` | 刪除快取內容 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/get` | 取得快取內容設定 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/list` | 列出專案中的快取內容 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.cachedContents/patch` | 更新快取內容設定 |