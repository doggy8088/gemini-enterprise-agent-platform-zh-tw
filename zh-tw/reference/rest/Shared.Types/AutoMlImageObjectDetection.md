---
title: "AutoMlImageObjectDetection"
original_title: "AutoMlImageObjectDetection"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageObjectDetection"
lastmod: "2026-06-09T17:56:54+00:00"
---

# AutoMlImageObjectDetection

訓練並上傳 AutoML 圖片物件偵測模型的 TrainingJob。
欄位 `inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageObjectDetection#AutoMlImageObjectDetectionInputs`)`` 此 TrainingJob 的輸入參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageObjectDetection#AutoMlImageObjectDetectionMetadata`)`` 中繼資料資訊

| JSON 表示法 |
|---|
| ``` { "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageObjectDetection#AutoMlImageObjectDetectionInputs`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlImageObjectDetection#AutoMlImageObjectDetectionMetadata`) } } ``` |

## AutoMlImageObjectDetectionInputs

欄位 `modelType` ``enum (`ModelType`)`` `budgetMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的訓練預算，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。實際的 metadata.costMilliNodeHours 會等於或小於此值。如果進一步的模型訓練不再帶來任何改善，訓練會在未用完完整預算的情況下停止，且 metadata.successfulStopReason 會是 `model-converged`。請注意，node_hour = actual_hour \* number_of_nodes_involved。對於 modelType `cloud`（預設值），預算必須介於 20,000 至 900,000 毫節點小時之間（含）。預設值為 216,000，代表以 9 個節點計算的實際時間一天。對於模型類型 `mobile-tf-low-latency-1`、`mobile-tf-versatile-1`、`mobile-tf-high-accuracy-1` 訓練預算必須介於 1,000 至 100,000 毫節點小時之間（含）。預設值為 24,000，代表在單一節點上使用的實際時間一天。
`disableEarlyStopping` `boolean` 使用完整的訓練預算。這會停用提早停止功能。當值為 false 時，會啟用提早停止功能，也就是說，AutoML 圖片物件偵測可能會在完整訓練預算用完之前停止訓練。
`uptrainBaseModelId` `string` 用於 upTraining 的 `base` 模型 ID。如果指定了此欄位，新模型會以用於 upTraining 的 `base` 模型為基礎進行 upTraining。否則，新模型會從頭開始訓練。用於 upTraining 的 `base` 模型必須與要訓練的新模型位於相同的專案和位置，且具有相同的 modelType。

| JSON 表示法 |
|---|
| ``` { "modelType": enum (`ModelType`), "budgetMilliNodeHours": string, "disableEarlyStopping": boolean, "uptrainBaseModelId": string } ``` |

## AutoMlImageObjectDetectionMetadata

欄位 `costMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 建立此模型的實際訓練成本，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。保證不會超過 inputs.budgetMilliNodeHours。
`successfulStopReason` ``enum (`SuccessfulStopReason`)`` 對於成功完成的工作，這是工作完成的原因。

| JSON 表示法 |
|---|
| ``` { "costMilliNodeHours": string, "successfulStopReason": enum (`SuccessfulStopReason`) } ``` |