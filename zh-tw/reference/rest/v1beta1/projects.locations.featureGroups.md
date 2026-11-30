---
title: "資源：FeatureGroup"
original_title: "Resource: FeatureGroup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：FeatureGroup

Agent Platform 特徵群組。
欄位 `name` `string` 識別碼。FeatureGroup 的名稱。格式：`projects/{project}/locations/{location}/featureGroups/{featureGroup}`
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureGroup 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 FeatureGroup 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`labels` `map (key: string, value: string)` 選填。含有使用者定義中繼資料的標籤，用於整理您的 FeatureGroup。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。最多可將 64 個使用者標籤與一個 FeatureGroup 建立關聯（系統標籤除外）。" 系統保留的標籤鍵字首為 "aiplatform.googleapis.com/"，且不可變更。
`description` `string` 選填。FeatureGroup 的說明。
`serviceAgentType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#ServiceAgentType`)`` 選填。在 FeatureGroup 下的作業期間使用的服務代理類型。預設使用 Agent Platform 服務代理。使用 IAM 政策將此 FeatureGroup 隔離於專案內時，應將此欄位設為 `SERVICE_AGENT_TYPE_FEATURE_GROUP` 以佈建獨立的服務帳戶。如此將產生獨立的服務帳戶，以存取 BigQuery 來源資料表。
`serviceAccountEmail` `string` 僅供輸出。此 FeatureGroup 專屬的服務帳戶。應將 bigquery.dataViewer 角色授予此服務帳戶，以便 Agent Platform 特徵存放區在執行此 FeatureGroup 下的作業時存取來源資料。
`source` `Union type` 以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `bigQuery` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#BigQuery`)`` 表示此群組的特徵來自 BigQuery 資料表／檢視表。預設將來源視為稀疏時間序列來源。BigQuery 來源資料表或檢視表必須至少有一個實體 ID 資料欄，以及一個名為 `feature_timestamp` 的資料欄。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "name": string, "createTime": string, "updateTime": string, "etag": string, "labels": { string: string, ... }, "description": string, "serviceAgentType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#ServiceAgentType`), "serviceAccountEmail": string, // source "bigQuery": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#BigQuery`) } // Union type } ``` |

## BigQuery

BigQuery 資料表與檢視表的輸入來源類型。
欄位 `bigQuerySource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`)`` 必填。不可變更。指向 BigQuery 資料表或檢視表的 BigQuery 來源 URI。
`entityIdColumns[]` `string` 選填。用來建構 entityId／列鍵的資料欄。若未提供，預設為 `entityId`。
`staticDataSource` `boolean` 選填。若資料來源不是時間序列，請設定此欄位。
`timeSeries` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#TimeSeries`)`` 選填。若來源是時間序列來源，可設定此欄位來控管下游來源（例如：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureOnlineStores.featureViews#FeatureView` ）處理時間序列來源的方式。若未設定，會將來源視為時間序列來源，以 `feature_timestamp` 作為時間戳記資料欄，且不設掃描邊界。
`dense` `boolean` 選填。若已設定，將從每個不重複 entityId 的單一列中擷取所有特徵值，包括空值。若未設定，會將每個不重複 entityId 的所有列合併為單一列，取其中任何非空值（若有的話）；若沒有任何非空值，則同步空值。例如：若來源的結構描述為 `(entityId, feature_timestamp, f0, f1)`，且有以下資料列：`(e1, 2020-01-01T10:00:00.123Z, 10, 15)` `(e1, 2020-02-01T10:00:00.123Z, 20, null)` 若已設定 dense，會將 `(e1, 20, null)` 同步至線上存放區。若未設定 dense，會將 `(e1, 20, 15)` 同步至線上存放區。

| JSON 表示法 |
|---|
| ``` { "bigQuerySource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQuerySource`) }, "entityIdColumns": [ string ], "staticDataSource": boolean, "timeSeries": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups#TimeSeries`) }, "dense": boolean } ``` |

## TimeSeries

欄位 `timestampColumn` `string` 選填。存放時間序列來源時間戳記值的資料欄。用來判斷每個實體最新的 `featureValues`。選填。若未提供，將使用名為 `feature_timestamp`、類型為 `TIMESTAMP` 的資料欄。

| JSON 表示法 |
|---|
| ``` { "timestampColumn": string } ``` |

## ServiceAgentType

在 FeatureGroup 下的作業期間使用的服務代理類型。

| 列舉 ||
|---|---|
| `SERVICE_AGENT_TYPE_UNSPECIFIED` | 預設會啟用專案層級的 Agent Platform 服務代理。 |
| `SERVICE_AGENT_TYPE_PROJECT` | 指定專案層級的 Agent Platform 服務代理（<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)>。 |
| `SERVICE_AGENT_TYPE_FEATURE_GROUP` | 讓 Agent Platform 建立 FeatureGroup 服務帳戶，並在 `serviceAccountEmail` 欄位中輸出。此服務帳戶將用於在 FeatureGroup 下的作業期間讀取來源 BigQuery 資料表。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/create` | 在指定的專案與位置建立新的 FeatureGroup。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/delete` | 刪除單一 FeatureGroup。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/get` | 取得單一 FeatureGroup 的詳細資料。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/getIamPolicy` | 取得資源的存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/list` | 列出指定專案與位置中的 FeatureGroup。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/patch` | 更新單一 FeatureGroup 的參數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/setIamPolicy` | 在指定資源上設定存取控管政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.featureGroups/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |