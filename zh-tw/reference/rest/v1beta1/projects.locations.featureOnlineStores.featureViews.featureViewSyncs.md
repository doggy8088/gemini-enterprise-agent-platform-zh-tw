---
title: "REST 資源：projects.locations.featureOnlineStores.featureViews.featureViewSyncs"
original_title: "REST Resource: projects.locations.featureOnlineStores.featureViews.featureViewSyncs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs"
lastmod: "2026-06-09T17:57:29+00:00"
---

# REST 資源：projects.locations.featureOnlineStores.featureViews.featureViewSyncs

## 資源：FeatureViewSync

FeatureViewSync 是同步作業的表示法，該作業會將資料從資料來源複製到線上存放區中的特徵檢視表。
欄位 `name` `string` 識別碼。FeatureViewSync 的名稱。 格式：`projects/{project}/locations/{location}/featureOnlineStores/{featureOnlineStore}/featureViews/{featureView}/featureViewSyncs/{featureViewSync}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 FeatureViewSync 建立的時間。建立 FeatureViewSync 表示作業處於待處理狀態／正在等待足夠的資源，但可能尚未開始實際傳輸資料。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`runTime` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`)`` 僅供輸出。 此 FeatureViewSync 完成的時間。
`finalStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。 FeatureViewSync 的最終狀態。
`syncSummary` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs#SyncSummary`)`` 僅供輸出。 同步作業的摘要。
`satisfiesPzs` `boolean` 僅供輸出。 保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。 保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "runTime": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Interval`) }, "finalStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "syncSummary": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs#SyncSummary`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## SyncSummary

同步作業的摘要。對於連續同步，摘要會定期更新。對於批次同步，摘要會在同步完成時更新。
欄位 `rowSynced` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 已同步的資料列總數。
`totalSlot` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。 同步作業所消耗的 BigQuery slot 毫秒數。
`systemWatermarkTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 同步作業之系統時間浮水印的下限。僅會針對持續同步的特徵檢視表設定此欄位。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。

| JSON 表示法 |
|---|
| ``` { "rowSynced": string, "totalSlot": string, "systemWatermarkTime": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/get` | 取得單一 FeatureViewSync 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews.featureViewSyncs/list` | 列出指定 FeatureView 中的 FeatureViewSync。 |