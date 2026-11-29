---
title: "AutoMlForecasting"
original_title: "AutoMlForecasting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting"
lastmod: "2026-09-01T18:06:28+00:00"
---

訓練並上傳 AutoML 預測模型的 TrainingJob。
欄位 `inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoMlForecastingInputs`)`` 此 TrainingJob 的輸入參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoMlForecastingMetadata`)`` 中繼資料資訊。

| JSON 表示法 |
|---|
| ``` { "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoMlForecastingInputs`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoMlForecastingMetadata`) } } ``` |

## AutoMlForecastingInputs

欄位 `targetColumn` `string` 要讓模型預測值的資料行名稱。此資料行在預測時必須無法取得。
`timeSeriesIdentifierColumn` `string` 識別時間序列的資料行名稱。
`timeColumn` `string` 識別時間序列中時間順序的資料行名稱。此資料行在預測時必須可供取得。
`transformations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#Transformation`)`` 每個轉換會將轉換函式套用至指定的輸入資料行，結果將用於訓練。為 BigQuery Struct 資料行建立轉換時，應使用 "." 作為分隔符號，將資料行展平。
`optimizationObjective` `string` 模型要最佳化的目標函式。訓練程序會建立一個模型，在驗證集上最佳化目標函式的值。

支援的最佳化目標如下：

- "minimize-rmse" (default) - 最小化均方根誤差 (RMSE)。

- "minimize-mae" - 最小化平均絕對誤差 (MAE)。

- "minimize-rmsle" - 最小化均方根對數誤差 (RMSLE)。

- "minimize-rmspe" - 最小化均方根百分比誤差 (RMSPE)。

- "minimize-wape-mae" - 最小化加權絕對百分比誤差 (WAPE) 與平均絕對誤差 (MAE) 的組合。

- "minimize-quantile-loss" - 最小化 `quantiles` 中定義的分位數下的分位數損失。

- "minimize-mape" - 最小化平均絕對百分比誤差。
`trainBudgetMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。建立此模型的訓練預算，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。

模型的訓練成本不會超過此預算。最終成本會盡量接近預算，但最終可能會（甚至）明顯較小——由後端決定。當進一步的模型訓練不再帶來任何改善時，尤其可能發生這種情況。

如果預算設定的值已知不足以針對指定資料集訓練模型，系統將不會嘗試訓練，並會傳回錯誤。

訓練預算必須介於 1,000 至 72,000 毫節點小時之間（含）。
`weightColumn` `string` 應作為權重資料行使用的資料行名稱。此資料行中較高的值會讓該列在模型訓練期間更具重要性。此資料行的值必須為介於 0 到 10000 之間（含）的數值；0 表示該列在訓練時會被忽略。如果未設定權重資料行欄位，則假設所有列的權重均為 1。
`timeSeriesAttributeColumns[]` `string` 應作為屬性資料行使用的資料行名稱。這些資料行的值不會隨時間變化。例如商店 ID 或商品顏色。
`unavailableAtForecastColumns[]` `string` 請求預測時無法取得的資料行名稱。此資料行包含指定實體（由 timeSeriesIdentifierColumn 識別）在預測前未知的資訊。例如，指定日期的實際天氣。
`availableAtForecastColumns[]` `string` 請求預測時可供取得且會提供的資料行名稱。這些資料行包含指定實體（由 timeSeriesIdentifierColumn 資料行識別）在預測時已知的資訊。例如，特定日期的預測天氣。
`dataGranularity` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#Granularity`)`` 資料中各列之間的預期時間細微性差異。
`forecastHorizon` `string (https://developers.google.com/discovery/v1/type-format format)` 傳回目標預測值的未來時間長度。以 `dataGranularity` 欄位定義的單位數表示。
`contextWindow` `string (https://developers.google.com/discovery/v1/type-format format)` 分別用於模型訓練與預測的訓練資料與預測資料往前回溯的時間長度。以 `dataGranularity` 欄位定義的單位數表示。
`exportEvaluatedDataItemsConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ExportEvaluatedDataItemsConfig`)`` 將測試集預測匯出至 BigQuery 資料表的設定。如果沒有此設定，則不會執行匯出。
`quantiles[]` `number` 用於 minimize-quantile-loss `optimizationObjective` 或機率推論的分位數。最多允許 5 個分位數，值介於 0 到 1 之間（不含）。如果 optimizationObjective 的值為 minimize-quantile-loss，則為必填。代表該目標要使用的百分比分位數。分位數必須唯一。
`hierarchyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HierarchyConfig`)`` 定義時間序列階層關係與階層式預測策略參數的設定。
`windowConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/WindowConfig`)`` 包含產生滑動視窗策略的設定。
`holidayRegions[]` `string` 根據地理區域套用假日效應的建模方式，方式是加入假日類別陣列特徵，其中包含符合該日期的所有假日。此選項僅在 dataGranularity 為 day 時才允許。預設會停用假日效應建模。如要啟用，請使用此選項指定假日區域。
`enableProbabilisticInference` `boolean` 如果啟用機率推論，模型會擬合一個能捕捉預測不確定性的分布。在推論時，預測分布會用來進行點預測，以最小化最佳化目標。例如，預測分布的平均值是最小化 RMSE 損失的點預測。如果指定了分位數，也會傳回分布的分位數。最佳化目標不得為 minimize-quantile-loss。
`validationOptions` `string` 資料驗證元件的驗證選項。可用的選項如下：

- "fail-pipeline" - 預設，會執行驗證；若驗證失敗，管線將失敗。

- "ignore-validation" - 忽略驗證結果並繼續執行

`additionalExperiments[]` `string` 時間序列預測訓練的其他實驗旗標。

| JSON 表示法 |
|---|
| ``` { "targetColumn": string, "timeSeriesIdentifierColumn": string, "timeColumn": string, "transformations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#Transformation`) } ], "optimizationObjective": string, "trainBudgetMilliNodeHours": string, "weightColumn": string, "timeSeriesAttributeColumns": [ string ], "unavailableAtForecastColumns": [ string ], "availableAtForecastColumns": [ string ], "dataGranularity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#Granularity`) }, "forecastHorizon": string, "contextWindow": string, "exportEvaluatedDataItemsConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ExportEvaluatedDataItemsConfig`) }, "quantiles": [ number ], "hierarchyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HierarchyConfig`) }, "windowConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/WindowConfig`) }, "holidayRegions": [ string ], "enableProbabilisticInference": boolean, "validationOptions": string, "additionalExperiments": [ string ] } ``` |

## Transformation

欄位 `transformation_detail` `Union type` 訓練管線將套用至輸入資料行的轉換。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `auto` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoTransformation`)`` `numeric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#NumericTransformation`)`` `categorical` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#CategoricalTransformation`)`` `timestamp` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#TimestampTransformation`)`` `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#TextTransformation`)`` 互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // transformation_detail "auto": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#AutoTransformation`) }, "numeric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#NumericTransformation`) }, "categorical": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#CategoricalTransformation`) }, "timestamp": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#TimestampTransformation`) }, "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlForecasting#TextTransformation`) } // Union type } ``` |

## AutoTransformation

訓練管線會根據資料集的統計資料推斷適當的轉換。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## NumericTransformation

訓練管線會執行下列轉換函式。

- 將值轉換為 float32。

- 值的 z_score。

- 當值大於或等於 0 時，取 log(value+1)。否則不套用此轉換，且該值會被視為遺漏值。

- 當值大於或等於 0 時，取 log(value+1) 的 z_score。否則不套用此轉換，且該值會被視為遺漏值。

- 指出值是否有效的布林值。

欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## CategoricalTransformation

訓練管線會執行下列轉換函式。

- 類別字串保持原樣--不變更大小寫、標點符號、拼字、時態等。

- 將類別名稱轉換為字典查詢索引，並為每個索引產生嵌入向量。

- 在訓練資料集中出現次數少於 5 次的類別會被視為 "unknown" 類別。"unknown" 類別會有自己的特殊查詢索引與產生的嵌入向量。

欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## TimestampTransformation

訓練管線會執行下列轉換函式。

- 套用數值資料行的轉換函式。

- 判斷年、月、日和星期。將時間戳記中的每個值視為類別資料行。

- 無效的數值（例如超出一般時間戳記範圍的值或極端值）不會獲得特殊處理，也不會被移除。

欄位 `columnName` `string` `timeFormat` `string` 該時間欄位的表示格式。timeFormat 必須是下列其中之一：

- `unix-seconds`

- `unix-milliseconds`

- `unix-microseconds`

- `unix-nanoseconds`

（分別代表自 Unix 紀元開始以來的秒數、毫秒數、微秒數和奈秒數）；

或以 `strftime` 語法撰寫。

如果未設定 timeFormat，預設格式為 RFC 3339 `date-time` 格式，其中 `time-offset` = `"Z"`（例如 1985-04-12T23:20:50.52Z）

| JSON 表示法 |
|---|
| ``` { "columnName": string, "timeFormat": string } ``` |

## TextTransformation

訓練管線會執行下列轉換函式。

- 文字保持原樣--不變更大小寫、標點符號、拼字、時態等。

- 將類別名稱轉換為字典查詢索引，並為每個索引產生嵌入向量。

欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## Granularity

以時間細微性單位表示的一段時間長度。
欄位 `unit` `string` 此時間週期的時間細微性單位。支援的單位如下：

- "minute"

- "hour"

- "day"

- "week"

- "month"

- "year"

`quantity` `string (https://developers.google.com/discovery/v1/type-format format)` 訓練資料中資料點之間的 granularity_units 數量。如果 `granularity_unit` 是 `minute`，可以是 1、5、10、15 或 30。對於 `granularity_unit` 的其他所有值，必須為 1。

| JSON 表示法 |
|---|
| ``` { "unit": string, "quantity": string } ``` |

## AutoMlForecastingMetadata

AutoML 預測專用的模型中繼資料。
欄位 `trainCostMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。模型的實際訓練成本，以毫節點小時表示，即此欄位的值 1,000 代表 1 個節點小時。保證不會超過訓練預算。
`evaluatedDataItemsBigqueryUri` `string` 匯出的已評估範例的 BigQuery 目的地 uri。

| JSON 表示法 |
|---|
| ``` { "trainCostMilliNodeHours": string, "evaluatedDataItemsBigqueryUri": string } ``` |