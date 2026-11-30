---
title: "方法：projects.locations.studies.trials.addTrialMeasurement"
original_title: "Method: projects.locations.studies.trials.addTrialMeasurement"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials/addTrialMeasurement"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.studies.trials.addTrialMeasurement

為 Trial 新增目標指標的量測結果。假設此量測結果是在 Trial 完成前取得的。

### 端點

post `https://{service-endpoint}/v1beta1/{trialName}:addTrialMeasurement`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`trialName` `string` 必填。要新增量測結果的 Trial 名稱。格式： `projects/{project}/locations/{location}/studies/{study}/trials/{trial}`

### 請求主體

請求主體包含的資料結構如下：
欄位 `measurement` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial.Measurement`)`` 必填。要新增至 Trial 的量測結果。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.studies.trials#Trial` 的執行個體。

### IAM 權限

需要在 `trialName` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.trials.update`

詳情請參閱 [IAM 說明文件](https://cloud.google.com/iam/docs)。