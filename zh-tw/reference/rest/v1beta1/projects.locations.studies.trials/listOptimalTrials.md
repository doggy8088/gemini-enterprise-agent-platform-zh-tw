---
title: "方法：projects.locations.studies.trials.listOptimalTrials"
original_title: "Method: projects.locations.studies.trials.listOptimalTrials"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/listOptimalTrials"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.studies.trials.listOptimalTrials

列出多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。Pareto 最佳的定義可參閱 wiki 頁面。 <https://en.wikipedia.org/wiki/Pareto_efficiency>

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/trials:listOptimalTrials`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。最佳 Trial 所屬的 Study 名稱。

### 請求主體

請求主體必須為空。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/listOptimalTrials#google.cloud.aiplatform.v1beta1.VizierService.ListOptimalTrials` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `optimalTrials[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial`)`` 多目標 Study 的 Pareto 最佳 Trial，或單目標 Study 的最佳 Trial。Pareto 最佳的定義可參閱 wiki 頁面。 <https://en.wikipedia.org/wiki/Pareto_efficiency>

| JSON 表示法 |
|---|
| ``` { "optimalTrials": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial`) } ] } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trials.list`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。