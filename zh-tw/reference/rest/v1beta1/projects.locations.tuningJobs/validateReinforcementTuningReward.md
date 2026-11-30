---
title: "方法：projects.locations.tuningJobs.validateReinforcementTuningReward"
original_title: "Method: projects.locations.tuningJobs.validateReinforcementTuningReward"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.tuningJobs.validateReinforcementTuningReward

驗證指定範例的獎勵。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/tuningJobs:validateReinforcementTuningReward`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 要在其中驗證獎勵的位置的資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `sampleResponse` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Content`)`` 必填。 用於驗證獎勵設定的範例回應。
`example` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningExample`)`` 必填。 要驗證獎勵設定的範例。
`reward_config` `Union type` 要驗證的獎勵設定。可以是單一獎勵設定或複合獎勵設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `singleRewardConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`)`` 選填。 強化微調的單一獎勵函數設定。
`compositeRewardConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CompositeReinforcementTuningRewardConfig`)`` 選填。 強化微調的複合獎勵函數設定。
互斥欄位清單結束。

### 回應主體

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#google.cloud.aiplatform.v1beta1.GenAiTuningService.ValidateReinforcementTuningReward` 的回應訊息

若成功，回應主體包含下列結構的資料：
欄位 `rewardDetails
(deprecated)` `map (key: string, value: number)`

> [!WARNING]
> 這個項目已淘汰！

僅供輸出。 已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#body.ValidateReinforcementTuningRewardResponse.FIELDS.reward_info_details`。將獎勵名稱對應到獎勵函數計算出的獎勵。此欄位僅會在請求中提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CompositeReinforcementTuningRewardConfig` 時填入。若提供 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`，則不會設定此欄位。
`errorStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。 發生錯誤時，此欄位將填入整體獎勵的詳細錯誤訊息，以協助偵錯。
`rewardInfoDetails` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#ReinforcementTuningRewardInfo`))`` 將獎勵名稱對應到獎勵資訊。
`overallReward` `number` 僅供輸出。 整體加權獎勵。對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#CompositeReinforcementTuningRewardConfig`，這是所有獎勵的加權平均值。對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#SingleReinforcementTuningRewardConfig`，這將是單一獎勵的值。
`error
(deprecated)` `string`

> [!WARNING]
> 這個項目已淘汰！

僅供輸出。 已淘汰。請改用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#body.ValidateReinforcementTuningRewardResponse.FIELDS.error_status`。發生錯誤時，此欄位將填入詳細的錯誤訊息，以協助偵錯。

| JSON 表示法 |
|---|
| ``` { "rewardDetails": { string: number, ... }, "errorStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "rewardInfoDetails": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/validateReinforcementTuningReward#ReinforcementTuningRewardInfo`) }, ... }, "overallReward": number, "error": string } ``` |

### IAM 權限

在 `parent` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tuningJobs.validateReinforcementTuningReward`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## ReinforcementTuningRewardInfo

獎勵函數的獎勵資訊。
欄位 `userRequestedAuxInfo` `string` 僅供輸出。 獎勵函數的使用者要求輔助資訊。此欄位僅會在使用者設定的 Cloud Run 獎勵函數傳回 "user_requested_aux_info" 時設定。詳情請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs#ReinforcementTuningCloudRunRewardScorer`。
`errorStatus` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`)`` 僅供輸出。 若此獎勵發生錯誤，此欄位將填入詳細的錯誤狀態。
`reward` `number` 僅供輸出。 獎勵函數計算出的獎勵。

| JSON 表示法 |
|---|
| ``` { "userRequestedAuxInfo": string, "errorStatus": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Status`) }, "reward": number } ``` |