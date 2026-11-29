---
title: "AutoMlImageClassification"
original_title: "AutoMlImageClassification"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageClassification"
lastmod: "2026-06-09T17:56:32+00:00"
---

# AutoMlImageClassification

訓練並上傳 AutoML 圖片分類模型的 TrainingJob。
欄位 `inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageClassification#AutoMlImageClassificationInputs`)`` 此 TrainingJob 的輸入參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageClassification#AutoMlImageClassificationMetadata`)`` 中繼資料資訊。

| JSON 表示法 |
|---|
| ``` { "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageClassification#AutoMlImageClassificationInputs`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageClassification#AutoMlImageClassificationMetadata`) } } ``` |

## AutoMlImageClassificationInputs

欄位 `modelType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ModelType`)`` `baseModelId` `string` `base` 模型的 ID。如果指定了此欄位，新模型會以 `base` 模型為基礎進行訓練。否則，新模型會從頭開始訓練。`base` 模型必須與要訓練的新模型位於相同的專案和位置，且具有相同的 modelType。
`budgetMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的訓練預算，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。實際的 metadata.costMilliNodeHours 會等於或小於此值。如果進一步的模型訓練不再帶來任何改善，訓練會在未用完完整預算的情況下停止，且 metadata.successfulStopReason 會是 `model-converged`。請注意，node_hour = actual_hour \* number_of_nodes_involved。對於 modelType `cloud`（預設值），預算必須介於 8,000 至 800,000 毫節點小時之間（含）。預設值為 192,000，代表以 8 個節點計算的實際時間一天。對於模型類型 `mobile-tf-low-latency-1`、`mobile-tf-versatile-1`、`mobile-tf-high-accuracy-1`，訓練預算必須介於 1,000 至 100,000 毫節點小時之間（含）。預設值為 24,000，代表在單一節點上使用的實際時間一天。
`disableEarlyStopping` `boolean` 使用完整的訓練預算。這會停用提早停止功能。當值為 false 時，會啟用提早停止功能，也就是說，AutoML 圖片分類可能會在完整訓練預算用完之前停止訓練。
`multiLabel` `boolean` 如果為 false，會訓練單一標籤（多類別）模型（也就是說，假設每張圖片最多只適用一個標註）。如果為 true，會訓練多標籤模型（也就是說，假設每張圖片可能適用多個標註）。
`uptrainBaseModelId` `string` 用於 upTraining 的 `base` 模型 ID。如果指定了此欄位，新模型會以用於 upTraining 的 `base` 模型為基礎進行 upTraining。否則，新模型會從頭開始訓練。用於 upTraining 的 `base` 模型必須與要訓練的新模型位於相同的專案和位置，且具有相同的 modelType。

| JSON 表示法 |
|---|
| ``` { "modelType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ModelType`), "baseModelId": string, "budgetMilliNodeHours": string, "disableEarlyStopping": boolean, "multiLabel": boolean, "uptrainBaseModelId": string } ``` |

## AutoMlImageClassificationMetadata

欄位 `costMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的實際訓練成本，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。保證不會超過 inputs.budgetMilliNodeHours。
`successfulStopReason` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/SuccessfulStopReason`)`` 對於成功完成的工作，這是工作完成的原因。

| JSON 表示法 |
|---|
| ``` { "costMilliNodeHours": string, "successfulStopReason": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/SuccessfulStopReason`) } ``` |