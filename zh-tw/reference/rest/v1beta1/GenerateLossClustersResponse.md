---
title: "GenerateLossClustersResponse"
original_title: "GenerateLossClustersResponse"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse"
lastmod: "2026-09-01T18:06:28+00:00"
---

EvaluationAnalyticsService.GenerateLossClusters 的回應訊息。
欄位 `analysisTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 此分析完成的時間戳記。

採用 RFC 3339 格式，生成的輸出一定會以 Z 標準化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`results[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossAnalysisResult`)`` 分析結果，請求中提供的每個設定各有一筆。

| JSON 表示法 |
|---|
| ``` { "analysisTime": string, "results": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossAnalysisResult`) } ] } ``` |

## LossAnalysisResult

損失分析的最上層結果，儲存在 EvalSet 中。
欄位 `config` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateLossClusters#LossAnalysisConfig`)`` 用於產生此分析的設定。
`analysisTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 執行此分析的時間戳記。

採用 RFC 3339 格式，生成的輸出一定會以 Z 標準化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移量。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`clusters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossCluster`)`` 已識別的損失叢集清單。

| JSON 表示法 |
|---|
| ``` { "config": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateLossClusters#LossAnalysisConfig`) }, "analysisTime": string, "clusters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossCluster`) } ] } ``` |

## LossCluster

表示失敗的語意分組（例如 "Hallucination of Action"）。
欄位 `clusterId` `string` 在分析結果的範圍內，此損失叢集的唯一識別碼。
`taxonomyEntry` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossTaxonomyEntry`)`` 此叢集的損失分類法的結構化定義。
`itemCount` `integer` 屬於此叢集的 EvaluationItems 總數。
`examples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossExample`)`` 屬於此叢集的範例清單。此欄位將叢集連結回特定的 EvaluationItems 與評分標準。

| JSON 表示法 |
|---|
| ``` { "clusterId": string, "taxonomyEntry": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossTaxonomyEntry`) }, "itemCount": integer, "examples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/GenerateLossClustersResponse#LossExample`) } ] } ``` |

## LossTaxonomyEntry

定義損失模式分類法中的特定項目。
欄位 `l1Category` `string` 損失的主要類別（例如 "Hallucination"、"Tool Calling"）。此欄位通常為必填。
`l2Category` `string` 損失的次要類別（例如 "Hallucination of Action"、"Incorrect Tool Selection"）。
`description` `string` 此損失模式的詳細說明。範例："The agent verbally confirms an action without executing the tool."

| JSON 表示法 |
|---|
| ``` { "l1Category": string, "l2Category": string, "description": string } ``` |

## LossExample

表示損失模式的特定範例。
欄位 `failedRubrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FailedRubric`)`` 導致此範例被歸類於此的特定失敗評分標準。一個範例可能未通過多個評分標準，但只有特定的評分標準會觸發此損失模式。
`source` `Union type` 此範例的來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `evaluationItem` `string` 已保存的 EvalItem 資源名稱參照。格式：projects/.../locations/.../evaluationItems/{itemId} 當分析在 EvalSet 上執行時使用。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "failedRubrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/FailedRubric`) } ], // source "evaluationItem": string // Union type } ``` |
