---
title: "方法：projects.locations.tuningJobs.rebaseTunedModel"
original_title: "Method: projects.locations.tuningJobs.rebaseTunedModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/rebaseTunedModel"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.tuningJobs.rebaseTunedModel

重新建立已微調模型的基準。

重新建立基準的作業會取用先前已根據某個基礎模型版本進行微調的模型，並根據新的基礎模型版本重新微調。重新建立基準的作業會建立新的微調工作與新的已微調模型。

### 端點

post `https://{service-endpoint}/v1/{parent}/tuningJobs:rebaseTunedModel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要在其中為模型重新建立基準的位置的資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `tunedModelRef` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/rebaseTunedModel#TunedModelRef`)`` 必填。要重新建立基準的已微調模型的參照。
`tuningJob` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs#TuningJob`)`` 選填。要更新的微調工作。使用者可以使用這個欄位覆寫微調設定。
`artifactDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 選填。要寫入成品的 Google Cloud Storage 位置。
`deployToSameEndpoint` `boolean` 選填。根據預設，重新建立模型基準會為新模型建立新的端點。若將此旗標設為 true，新模型會部署至與原始模型相同的端點。

警告：如果部署至相同的端點，原始模型將會取消部署，並由新模型取代。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tuningJobs.create`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## TunedModelRef

用於舊版模型移轉的 TunedModel 參照。
欄位 `tuned_model_ref` `Union type` 模型的 Tuned Model Reference。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`tunedModel` `string` 支援從模型登錄檔移轉。
`tuningJob` `string` 支援從微調工作清單頁面移轉，從 gemini-1.0-pro-002 移轉至 1.5 以上版本。
`pipelineJob` `string` 支援從微調工作清單頁面移轉，從 bison 模型移轉至 gemini 模型。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // tuned_model_ref "tunedModel": string, "tuningJob": string, "pipelineJob": string // Union type } ``` |
