---
title: "方法：locations.generateInstanceRubrics"
original_title: "Method: locations.generateInstanceRubrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/generateInstanceRubrics"
lastmod: "2026-06-09T17:57:11+00:00"
---

# 方法：locations.generateInstanceRubrics

**完整名稱**： projects.locations.generateInstanceRubrics

為指定的提示詞產生評分標準。評分標準代表單一可測試的評估準則。一個輸入提示詞可能有多個評分標準 此 RPC 可讓使用者根據提供的提示詞取得建議的評分標準，之後可加以檢閱並用於後續評估。

### 端點

post `https://{service-endpoint}/v1beta1/{location}:generateInstanceRubrics`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。 要用來產生評分標準的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `contents[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 要用來產生評分標準的提示詞。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是包含對話記錄與最新請求的重複欄位。
`predefinedRubricGenerationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#PredefinedMetricSpec`)`` 選填。 使用預先定義指標之評分標準產生設定的規格，例如 "generic_quality_v1" 與 "instruction_following_v1"。部分設定可能僅用於產生評分標準而不支援評估，例如 "fully_customized_generic_quality_v1"。若已設定此欄位，將忽略 `rubricGenerationSpec` 欄位。
`rubricGenerationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric#RubricGenerationSpec`)`` 選填。 評分標準產生方式的規格。
`agentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DeprecatedAgentConfig`)`` 選填。 代理設定，代理型評分標準產生作業的必要設定。
`metricResourceName` `string` 選填。 已註冊指標的資源名稱。支援使用預先定義指標規格或 LLMBasedMetricSpec 產生評分標準。若已設定此欄位，將使用此欄位提供的設定來產生評分標準。將忽略 `predefinedRubricGenerationSpec` 與 `rubricGenerationSpec` 欄位。

### 回應主體

EvaluationService.GenerateInstanceRubrics 的回應訊息。

若成功，回應主體包含下列結構的資料：
欄位 `generatedRubrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`)`` 僅供輸出。 產生的評分標準清單。

| JSON 表示法 |
|---|
| ``` { "generatedRubrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Rubric`) } ] } ``` |