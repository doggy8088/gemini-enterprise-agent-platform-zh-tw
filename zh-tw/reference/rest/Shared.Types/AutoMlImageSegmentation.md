---
title: "AutoMlImageSegmentation"
original_title: "AutoMlImageSegmentation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageSegmentation"
lastmod: "2026-06-09T17:56:17+00:00"
---

# AutoMlImageSegmentation

訓練並上傳 AutoML 圖片分割模型的 TrainingJob。
欄位 `inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageSegmentation#AutoMlImageSegmentationInputs`)`` 此 TrainingJob 的輸入參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageSegmentation#AutoMlImageSegmentationMetadata`)`` 中繼資料資訊。

| JSON 表示法 |
|---|
| ``` { "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageSegmentation#AutoMlImageSegmentationInputs`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageSegmentation#AutoMlImageSegmentationMetadata`) } } ``` |

## AutoMlImageSegmentationInputs

欄位 `modelType` ``enum (`ModelType`)`` `budgetMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的訓練預算，以毫節點小時表示，也就是說，此欄位的值 1,000 代表 1 個節點小時。實際的 metadata.costMilliNodeHours 會等於或小於此值。如果進一步的模型訓練不再帶來任何改善，訓練會在未用完完整預算的情況下停止，且 metadata.successfulStopReason 會是 `model-converged`。注意，node_hour = actual_hour \* number_of_nodes_involved。或者 actual_wall_clock_hours = trainBudgetMilliNodeHours / (number_of_nodes_involved \* 1000)。對於 modelType `cloud-high-accuracy-1`（預設值），預算必須介於 20,000 到 2,000,000 毫節點小時之間（含兩端）。預設值為 192,000，代表以實際時間計算的一天（1000 毫 \* 24 小時 \* 8 個節點）。
`baseModelId` `string` `base` 模型的 ID。如果指定了此欄位，新模型會以 `base` 模型為基礎進行訓練。否則，新模型會從頭開始訓練。`base` 模型必須與要訓練的新模型位於相同的專案和位置，且具有相同的 modelType。

| JSON 表示法 |
|---|
| ``` { "modelType": enum (`ModelType`), "budgetMilliNodeHours": string, "baseModelId": string } ``` |

## AutoMlImageSegmentationMetadata

欄位 `costMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的實際訓練成本，以毫節點小時表示，也就是說，此欄位的值 1,000 代表 1 個節點小時。保證不超過 inputs.budgetMilliNodeHours。
`successfulStopReason` ``enum (`SuccessfulStopReason`)`` 對於成功完成的作業，這是作業結束的原因。

| JSON 表示法 |
|---|
| ``` { "costMilliNodeHours": string, "successfulStopReason": enum (`SuccessfulStopReason`) } ``` |