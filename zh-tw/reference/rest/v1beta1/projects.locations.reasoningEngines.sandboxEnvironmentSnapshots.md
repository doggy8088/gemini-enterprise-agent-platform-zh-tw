---
title: "資源：SandboxEnvironmentSnapshot"
original_title: "Resource: SandboxEnvironmentSnapshot"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots"
lastmod: "2026-09-02T20:34:10+00:00"
---

## 資源：SandboxEnvironmentSnapshot

SandboxEnvironmentSnapshot 是 SandboxEnvironment 的快照。
欄位 `name` `string` 識別碼。SandboxEnvironmentSnapshot 的資源名稱。格式：`projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshot}`
`displayName` `string` 必填。SandboxEnvironmentSnapshot 的顯示名稱。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。建立此 SandboxEnvironmentSnapshot 的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 SandboxEnvironment 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`sourceSandboxEnvironment` `string` 必填。拍攝此快照的來源 SandboxEnvironment 的資源名稱。
`parentSnapshot` `string` 僅供輸出。父層 SandboxEnvironmentSnapshot 的資源名稱。若為根快照（從新建立的沙箱拍攝的第一個快照），則為空值。可用於重建快照的完整祖先樹狀結構。
`sizeBytes` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。僅供輸出。快照資料的大小，以位元組為單位。
`owner` `string` 選填。此沙箱快照的擁有者資訊。不同的擁有者對快照儲存空間與身分會有隔離。若未設定，快照將建立為預設擁有者。
`postSnapshotAction` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#PostSnapshotAction`)`` 選填。僅供輸入。拍攝快照後要對來源 SandboxEnvironment 採取的動作。此欄位僅用於 CreateSandboxEnvironmentSnapshotRequest，不會儲存在資源中。
`useGkeTd` `boolean` 僅供輸出。來源 SandboxEnvironment 是否使用 GKE TD 集區。
`expiration` `Union type` SandboxEnvironmentSnapshot 的到期設定。若未設定，SandboxEnvironmentSnapshot 的預設 TTL 為 30 天。建議使用 `expire_time` 指定精確的到期時間。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `expireTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 選填。以 UTC 表示的此 SandboxEnvironmentSnapshot 視為到期的時間戳記。無論輸入時傳送的 `expiration` 為何，輸出時一定會提供此欄位。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`ttl` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。僅供輸入。沙箱環境快照的 TTL。到期時間的計算方式為：現在時間 + TTL。

持續時間以秒為單位，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "createTime": string, "updateTime": string, "sourceSandboxEnvironment": string, "parentSnapshot": string, "sizeBytes": string, "owner": string, "postSnapshotAction": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#PostSnapshotAction`), "useGkeTd": boolean, // expiration "expireTime": string, "ttl": string // Union type } ``` |

## PostSnapshotAction

拍攝快照後要對來源 SandboxEnvironment 採取的動作。

| Enums ||
|---|---|
| `POST_SNAPSHOT_ACTION_UNSPECIFIED` | 預設值。此值未使用。 |
| `RUNNING` | 拍攝快照後，沙箱環境將繼續執行。 |
| `PAUSE` | 拍攝快照後，沙箱環境將暫停。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/delete` | 刪除指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot`。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/get` | 取得指定的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot` 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots/list` | 列出指定推理引擎中的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.reasoningEngines.sandboxEnvironmentSnapshots#SandboxEnvironmentSnapshot`。 |