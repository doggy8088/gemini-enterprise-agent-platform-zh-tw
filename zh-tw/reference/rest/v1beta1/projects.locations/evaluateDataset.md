---
title: "方法：locations.evaluateDataset"
original_title: "Method: locations.evaluateDataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/evaluateDataset"
lastmod: "2026-06-09T17:56:45+00:00"
---

# 方法：locations.evaluateDataset

**完整名稱**： projects.locations.evaluateDataset

根據一組指定的指標評估資料集。

### 端點

post `https://{service-endpoint}/v1beta1/{location}:evaluateDataset`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`location` `string` 必填。 要評估資料集的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `dataset` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#EvaluationDataset`)`` 必填。 用於評估的資料集。
`metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/Metric`)`` 必填。 用於評估的指標。
`outputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#OutputConfig`)`` 必填。 評估輸出的設定。
`autoraterConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutoraterConfig`)`` 選填。 用於評估的 Autorater 設定。目前僅支援發布商 Gemini 模型。格式：`projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}.`

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`。