---
title: "方法：projects.locations.generateLossClusters"
original_title: "Method: projects.locations.generateLossClusters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateLossClusters"
lastmod: "2026-09-01T18:06:28+00:00"
---

**完整名稱**： projects.locations.generateLossClusters

根據評估結果產生損失叢集。這是無狀態 API 方法，不會修改 EvaluationSet 資源。

### 端點

post `https://{service-endpoint}/v1beta1/{location}:generateLossClusters`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。Location 的資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `configs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateLossClusters#LossAnalysisConfig`)`` 必填。分析演算法的設定。可指定多個指標與多個候選項的分析。
`source` `Union type` 要分析的評估資料來源。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `evaluationSet` `string` 參照已保存的 EvaluationSet。服務會從此集合讀取項目。
`inlineResults` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateLossClusters#EvaluationResultList`)`` 內嵌評估結果。適用於筆記本／SDK 中資料未保存的短暫分析。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

## EvaluationResultList

此型別沒有欄位。
以內嵌方式提供項目清單的包裝器。

## LossAnalysisConfig

損失分析工作的設定。
欄位 `metric` `string` 必填。要分析的指標（例如 "tool_use_quality"）。此設定會將 EvalSet 中的 EvaluationItems 篩選為僅保留 EvaluationResult.metric 符合此值的項目。
`candidate` `string` 必填。要分析的候選模型／代理（例如 "gemini-3.0-pro"）。此設定會指定 EvaluationResult 中的特定 CandidateResult。

| JSON 表示法 |
|---|
| ``` { "metric": string, "candidate": string } ``` |