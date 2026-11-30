---
title: "方法：projects.locations.studies.trials.complete"
original_title: "Method: projects.locations.studies.trials.complete"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/complete"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.studies.trials.complete

將 Trial 標示為完成。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:complete`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。Trial 的名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `finalMeasurement` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`)`` 選填。若有提供，會用作已完成 Trial 的 finalMeasurement；否則，服務會自動從先前回報的量測結果中選取一個作為 final-measurement
`trialInfeasible` `boolean` 選填。若 Trial 無法以指定的 Parameter 執行，則為 True，且 finalMeasurement 會被忽略。
`infeasibleReason` `string` 選填。說明 Trial 為何不可行的人類可讀原因。僅在 `trialInfeasible` 為 true 時才應提供。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trials.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。