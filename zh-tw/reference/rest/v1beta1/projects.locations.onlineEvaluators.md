---
title: "資源：OnlineEvaluator"
original_title: "Resource: OnlineEvaluator"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators"
lastmod: "2026-11-07T05:27:57+00:00"
---

## 資源：OnlineEvaluator

OnlineEvaluator 包含線上評估的設定。
欄位 `name` `string` 識別碼。OnlineEvaluator 的資源名稱。格式：projects/{project}/locations/{location}/onlineEvaluators/{id}.
`agentResource` `string` 必填。不可變更。OnlineEvaluator 定期評估的代理名稱。此值用於篩選 cloud.resource_id 相符的追蹤，並將評估結果連結至相關資訊主頁／UI。

此欄位不可變更。設定之後即無法變更。
`metricSources[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#MetricSource`)`` 必填。要用於評估樣本的指標來源清單。必須提供至少一個 MetricSource。目前僅支援預先定義的指標與已註冊的指標。

每個已註冊的指標都必須定義 `displayName`（或 `title`）與 `scoreRange`。否則評估將會失敗。

`metricSources` 的數量上限為 25。
`config` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#Config`)`` 必填。OnlineEvaluator 的設定。
`state` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#State`)`` 僅供輸出。OnlineEvaluator 的狀態。
`stateDetails[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#StateDetails`)`` 僅供輸出。包含 OnlineEvaluator 狀態的額外資訊。可用於在發生失敗時提供更多詳細資訊。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。OnlineEvaluator 建立時間的時間戳記。

採用 RFC 3339，產生的輸出一定會以 Z 標準化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。OnlineEvaluator 上次更新時間的時間戳記。

採用 RFC 3339，產生的輸出一定會以 Z 標準化，並使用 0、3、6 或 9 位小數位數。除了 "Z" 以外的偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`displayName` `string` 選填。OnlineEvaluator 的人類可讀名稱。

名稱不必是唯一的。

名稱可由任意 UTF-8 字元組成。長度上限為 `63` 個字元。若顯示名稱超過字元上限，將會傳回 `INVALID_ARGUMENT` 錯誤。
`data_source` `Union type` 必填。用於查詢評估樣本的資料來源。未來將會支援更多資料來源。

資料來源類型設定之後即不可變更。在 `cloud_observability` 內，`log_view` 與 `trace_view` 可以更新；`eval_scope` 與 `convention` 不可變更。在 `bigquery_agent_analytics` 內，`result_table` 可以更新；`source_table`、`scope` 與 `multi_turn_config` 不可變更。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：
`cloudObservability` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#CloudObservability`)`` OnlineEvaluator 的資料來源，以 Google Cloud Observability 堆疊（Cloud Trace \& Cloud Logging）為基礎。
互斥欄位清單結束。

| JSON representation |
|---|
| ``` { "name": string, "agentResource": string, "metricSources": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#MetricSource`) } ], "config": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#Config`) }, "state": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#State`), "stateDetails": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#StateDetails`) } ], "createTime": string, "updateTime": string, "displayName": string, // data_source "cloudObservability": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#CloudObservability`) } // Union type } ``` |

## CloudObservability

OnlineEvaluator 的資料來源，以 Google Cloud Observability 堆疊（Cloud Trace \& Cloud Logging）為基礎。
欄位 `logView` `string` 選填。選用的記錄檔檢視，將用於查詢記錄檔。若為空值，將使用專案的預設檢視（`projects/{projectId}`）。
`traceView` `string` 選填。選用的追蹤檢視，將用於查詢追蹤。若為空值，將使用 `_Trace` US 值區中的 `_AllSpans` 檢視，亦即 `projects/{projectId}/locations/us/buckets/_Trace/datasets/Spans/views/_AllSpans`。
`eval_scope` `Union type` 必填。定義要評估的資料範圍。

此欄位不可變更。設定之後即無法變更。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：
`traceScope` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#TraceScope`)`` 將線上評估的範圍限定為單一追蹤。
互斥欄位清單結束。`convention` `Union type` 必填。定義資料來源遵循的慣例。

此欄位不可變更。設定之後即無法變更。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：
`openTelemetry` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#OpenTelemetry`)`` 資料來源遵循 OpenTelemetry 慣例。
互斥欄位清單結束。

| JSON representation |
|---|
| ``` { "logView": string, "traceView": string, // eval_scope "traceScope": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#TraceScope`) } // Union type // convention "openTelemetry": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#OpenTelemetry`) } // Union type } ``` |

## TraceScope

若選擇此項，線上評估器將會評估符合指定 `filter` 的單一追蹤。
欄位 `filter[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#Predicate`)`` 選填。用於篩選追蹤的述詞清單。多個述詞以 AND 組合。

述詞的數量上限為 10。

| JSON representation |
|---|
| ``` { "filter": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#Predicate`) } ] } ``` |

## Predicate

定義單一篩選述詞。
欄位 `predicate` `Union type` 述詞的類型。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`duration` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#NumericPredicate`)`` 依追蹤的持續時間（以秒為單位）篩選。
`totalTokenUsage` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#NumericPredicate`)`` 依追蹤內的 token 總用量篩選。
互斥欄位清單結束。

| JSON representation |
|---|
| ``` { // predicate "duration": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#NumericPredicate`) }, "totalTokenUsage": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#NumericPredicate`) } // Union type } ``` |

## NumericPredicate

定義用於依數值篩選的述詞。
欄位 `comparisonOperator` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#ComparisonOperator`)`` 必填。要套用的比較運算子。
`value` `number` 必填。要比較的數值。

| JSON representation |
|---|
| ``` { "comparisonOperator": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#ComparisonOperator`), "value": number } ``` |

## ComparisonOperator

數值述詞的比較運算子。

| Enums ||
|---|---|
| `COMPARISON_OPERATOR_UNSPECIFIED` | 未指定的比較運算子。不應使用此值。 |
| `LESS` | 小於。 |
| `LESS_OR_EQUAL` | 小於或等於。 |
| `EQUAL` | 等於。 |
| `NOT_EQUAL` | 不等於。 |
| `GREATER_OR_EQUAL` | 大於或等於。 |
| `GREATER` | 大於。 |

## OpenTelemetry

遵循 OpenTelemetry 的資料來源設定。
欄位 `semconvVersion` `string` 必填。定義資料遵循的 OTel 語意慣例版本。可以是 "1.39.0" 或更新版本。

| JSON representation |
|---|
| ``` { "semconvVersion": string } ``` |

## MetricSource

用於評估的指標來源。
欄位 `metric_source` `Union type` 指標的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`metric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`)`` 內嵌指標設定。
`metricResourceName` `string` 選填。已註冊指標的資源名稱。
互斥欄位清單結束。

| JSON representation |
|---|
| ``` { // metric_source "metric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`) }, "metricResourceName": string // Union type } ``` |

## Config

OnlineEvaluator 取樣行為的設定。OnlineEvaluator 以固定間隔 10 分鐘執行。
欄位 `maxEvaluatedSamplesPerRun` `string (https://developers.google.com/discovery/v1/type-format format)` 選填。每次執行要執行的評估數量上限。若設為 0，則數量無上限。
`sampling_method` `Union type` 必填。用於選取要評估之追蹤的取樣方法。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`randomSampling` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#RandomSampling`)`` 隨機取樣方法。
互斥欄位清單結束。

| JSON representation |
|---|
| ``` { "maxEvaluatedSamplesPerRun": string, // sampling_method "randomSampling": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators#RandomSampling`) } // Union type } ``` |

## RandomSampling

隨機取樣的設定。
欄位 `percentage` `integer` 必填。要取樣以進行評估的追蹤百分比。必須是介於 `1` 與 `100` 之間的整數。

| JSON representation |
|---|
| ``` { "percentage": integer } ``` |

## State

OnlineEvaluator 的狀態。

| Enums ||
|---|---|
| `STATE_UNSPECIFIED` | 預設值。 |
| `ACTIVE` | 表示 OnlineEvaluator 為啟用狀態。 |
| `SUSPENDED` | 表示 OnlineEvaluator 為暫停狀態。在此狀態下，OnlineEvaluator 不會評估任何樣本。 |
| `FAILED` | 表示 OnlineEvaluator 處於失敗狀態。例如，若 `CloudObservability` 上設定的 `logView` 或 `traceView` 不存在，便可能發生這種情況。 |
| `WARNING` | 表示 OnlineEvaluator 處於警告狀態。例如，若 `metricSources` 中的某些指標無效，便可能發生這種情況。評估仍會以其餘有效的指標繼續執行。 |

## StateDetails

包含 OnlineEvaluator 狀態的額外資訊。
欄位 `message` `string` 僅供輸出。描述 OnlineEvaluator 狀態的人類可讀訊息。

| JSON representation |
|---|
| ``` { "message": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/activate` | 啟用 OnlineEvaluator。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/create` | 在指定的專案與位置中建立 OnlineEvaluator。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/delete` | 刪除 OnlineEvaluator。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/get` | 取得 OnlineEvaluator 的詳細資訊。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/list` | 列出指定專案與位置的 OnlineEvaluators。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/patch` | 更新 OnlineEvaluator 的欄位。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.onlineEvaluators/suspend` | 暫停 OnlineEvaluator。 |
