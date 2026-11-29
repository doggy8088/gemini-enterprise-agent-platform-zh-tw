---
title: "AutoMlTables"
original_title: "AutoMlTables"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables"
lastmod: "2026-09-01T18:06:28+00:00"
---

訓練並上傳 AutoML Tables 模型的 TrainingJob。
欄位 `inputs` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoMlTablesInputs`)`` 此 TrainingJob 的輸入參數。
`metadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoMlTablesMetadata`)`` 中繼資料資訊。

| JSON 表示法 |
|---|
| ``` { "inputs": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoMlTablesInputs`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoMlTablesMetadata`) } } ``` |

## AutoMlTablesInputs

欄位 `predictionType` `string` 模型要產生的預測類型。「classification」：為每一列預測多個目標值中的一個。「regression」：根據與其他值的關係預測一個值。此類型僅適用於包含語意上為數值的資料欄，也就是整數或浮點數，即使以字串等形式儲存亦然。
`targetColumn` `string` 模型要預測的目標資料欄的資料欄名稱。
`transformations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#Transformation`)`` 每項轉換會將轉換函式套用至指定的輸入資料欄，結果會用於訓練。為 BigQuery Struct 資料欄建立轉換時，應使用「.」作為分隔符號將資料欄攤平。
`optimizationObjective` `string` 模型要最佳化的目標函式。訓練程序會建立一個模型，在驗證集上最大化／最小化目標函式的值。

支援的最佳化目標取決於預測類型。如果未設定此欄位，則使用預設目標函式。

分類（二元）：「maximize-au-roc」（預設值）— 最大化接收者操作特徵（ROC）曲線下的面積。「minimize-log-loss」— 最小化對數損失。「maximize-au-prc」— 最大化精確率-召回率曲線下的面積。「maximize-precision-at-recall」— 在指定的召回率值下最大化精確率。「maximize-recall-at-precision」— 在指定的精確率值下最大化召回率。

分類（多類別）：「minimize-log-loss」（預設值）— 最小化對數損失。

迴歸：「minimize-rmse」（預設值）— 最小化均方根誤差 (RMSE)。「minimize-mae」— 最小化平均絕對誤差 (MAE)。「minimize-rmsle」— 最小化均方根對數誤差 (RMSLE)。
`trainBudgetMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。建立此模型的訓練預算，以毫節點小時表示，也就是說，此欄位的值 1,000 代表 1 個節點小時。

模型的訓練成本不會超過此預算。最終成本會盡量接近預算，但可能（甚至）明顯較小，視後端而定。當進一步的模型訓練不再帶來任何改善時，尤其可能發生這種情況。

如果預算設定的值已知不足以針對指定資料集訓練模型，將不會嘗試訓練並會發生錯誤。

訓練預算必須介於 1,000 到 72,000 毫節點小時之間（含兩端）。
`disableEarlyStopping` `boolean` 使用全部訓練預算。這會停用提早停止功能。根據預設，提早停止功能為啟用狀態，這表示 AutoML Tables 可能在用完完整訓練預算之前就停止訓練。
`weightColumnName` `string` 應作為權重資料欄使用的資料欄名稱。此資料欄中的值愈高，該列在模型訓練期間的重要性愈高。此資料欄的數值必須介於 0 到 10000 之間（含兩端）；0 表示訓練時會忽略該列。如果未設定權重資料欄欄位，則假設所有列的權重皆為 1。
`exportEvaluatedDataItemsConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ExportEvaluatedDataItemsConfig`)`` 將測試集預測匯出至 BigQuery 資料表的設定。如果缺少此設定，則不會執行匯出。
`additionalExperiments[]` `string` Tables 訓練管道的額外實驗旗標。
`additional_optimization_objective_config` `Union type` 額外的最佳化目標設定。`maximize-precision-at-recall` 和 `maximize-recall-at-precision` 需要此設定，其他情況不會使用。 以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `optimizationObjectiveRecallValue` `number` 當 optimizationObjective 為「maximize-precision-at-recall」時為必填。必須介於 0 到 1 之間（含兩端）。
`optimizationObjectivePrecisionValue` `number` 當 optimizationObjective 為「maximize-recall-at-precision」時為必填。必須介於 0 到 1 之間（含兩端）。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "predictionType": string, "targetColumn": string, "transformations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#Transformation`) } ], "optimizationObjective": string, "trainBudgetMilliNodeHours": string, "disableEarlyStopping": boolean, "weightColumnName": string, "exportEvaluatedDataItemsConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ExportEvaluatedDataItemsConfig`) }, "additionalExperiments": [ string ], // additional_optimization_objective_config "optimizationObjectiveRecallValue": number, "optimizationObjectivePrecisionValue": number // Union type } ``` |

## Transformation

欄位 `transformation_detail` `Union type` 訓練管道將套用至輸入資料欄的轉換。 以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `auto` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoTransformation`)`` `numeric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#NumericTransformation`)`` `categorical` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#CategoricalTransformation`)`` `timestamp` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TimestampTransformation`)`` `text` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TextTransformation`)`` `repeatedNumeric` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#NumericArrayTransformation`)`` `repeatedCategorical` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#CategoricalArrayTransformation`)`` `repeatedText` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TextArrayTransformation`)`` 互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // transformation_detail "auto": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#AutoTransformation`) }, "numeric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#NumericTransformation`) }, "categorical": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#CategoricalTransformation`) }, "timestamp": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TimestampTransformation`) }, "text": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TextTransformation`) }, "repeatedNumeric": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#NumericArrayTransformation`) }, "repeatedCategorical": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#CategoricalArrayTransformation`) }, "repeatedText": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AutoMlTables#TextArrayTransformation`) } // Union type } ``` |

## AutoTransformation

訓練管道會根據資料集的統計資料推斷適當的轉換。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## NumericTransformation

訓練管道會執行以下轉換函式。 \* 將值轉換為 float32。\* 值的 z_score。\* 當值大於或等於 0 時，計算 log(value+1)。否則，不套用此轉換，且該值會被視為遺漏值。\* 當值大於或等於 0 時，計算 log(value+1) 的 z_score。否則，不套用此轉換，且該值會被視為遺漏值。\* 一個布林值，表示該值是否有效。
欄位 `columnName` `string` `invalidValuesAllowed` `boolean` 如果允許無效值，訓練管道會建立一個布林特徵，表示該值是否有效。否則，訓練管道會從訓練資料中捨棄該輸入列。

| JSON 表示法 |
|---|
| ``` { "columnName": string, "invalidValuesAllowed": boolean } ``` |

## CategoricalTransformation

訓練管道會執行以下轉換函式。 \* 類別字串保持原樣，不更改大小寫、標點符號、拼字、時態等。\* 將類別名稱轉換為字典查詢索引，並為每個索引產生嵌入向量。\* 在訓練資料集中出現次數少於 5 次的類別會被視為「unknown」類別。「unknown」類別有自己專屬的查詢索引和產生的嵌入向量。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## TimestampTransformation

訓練管道會執行以下轉換函式。 \* 套用數值資料欄的轉換函式。\* 判斷年、月、日和星期。將來自 \* 時間戳記的每個值視為類別資料欄。\* 無效的數值（例如超出一般時間戳記範圍的值或極端值）不會獲得特殊處理，也不會被移除。
欄位 `columnName` `string` `timeFormat` `string` 該時間欄位的表示格式。timeFormat 必須是以下其中一種：\* `unix-seconds` \* `unix-milliseconds` \* `unix-microseconds` \* `unix-nanoseconds`（分別代表自 Unix 紀元開始以來的秒數、毫秒數、微秒數和奈秒數）；或是使用 `strftime` 語法撰寫。如果未設定 timeFormat，則預設格式為 RFC 3339 `date-time` 格式，其中 `time-offset` = `"Z"`（例如 1985-04-12T23:20:50.52Z）
`invalidValuesAllowed` `boolean` 如果允許無效值，訓練管道會建立一個布林特徵，表示該值是否有效。否則，訓練管道會從訓練資料中捨棄該輸入列。

| JSON 表示法 |
|---|
| ``` { "columnName": string, "timeFormat": string, "invalidValuesAllowed": boolean } ``` |

## TextTransformation

訓練管道會執行以下轉換函式。 \* 文字保持原樣，不更改大小寫、標點符號、拼字、時態等。\* 將文字斷詞為單詞。將每個單詞轉換為字典查詢索引，並為每個索引產生嵌入向量。使用平均值將所有元素的嵌入向量合併為單一嵌入向量。\* 斷詞是根據 Unicode 文字邊界進行。\* 遺漏值有自己專屬的查詢索引和產生的嵌入向量。\* 停用詞不會獲得特殊處理，也不會被移除。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## NumericArrayTransformation

將資料欄視為數值陣列，並執行以下轉換函式。\* 將所有數值類型的轉換套用至所有元素的平均值。\* 空陣列的平均值會被視為零。
欄位 `columnName` `string` `invalidValuesAllowed` `boolean` 如果允許無效值，訓練管道會建立一個布林特徵，表示該值是否有效。否則，訓練管道會從訓練資料中捨棄該輸入列。

| JSON 表示法 |
|---|
| ``` { "columnName": string, "invalidValuesAllowed": boolean } ``` |

## CategoricalArrayTransformation

將資料欄視為類別陣列，並執行以下轉換函式。\* 針對陣列中的每個元素，將類別名稱轉換為字典查詢索引，並為每個索引產生嵌入向量。使用平均值將所有元素的嵌入向量合併為單一嵌入向量。\* 空陣列會被視為全零的嵌入向量。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## TextArrayTransformation

將資料欄視為文字陣列，並執行以下轉換函式。\* 使用空格（" "）作為分隔符號，將陣列中的所有文字值串連成單一文字值，然後將結果視為單一文字值。套用文字資料欄的轉換。\* 空陣列會被視為空文字。
欄位 `columnName` `string`

| JSON 表示法 |
|---|
| ``` { "columnName": string } ``` |

## AutoMlTablesMetadata

AutoML Tables 專屬的模型中繼資料。
欄位 `trainCostMilliNodeHours` `string (https://developers.google.com/discovery/v1/type-format format)` 僅供輸出。模型的實際訓練成本，以毫節點小時表示，也就是說，此欄位的值 1,000 代表 1 個節點小時。保證不超過訓練預算。
`evaluatedDataItemsBigqueryUri` `string` 已匯出評估範例的 BigQuery 目的地 URI。

| JSON 表示法 |
|---|
| ``` { "trainCostMilliNodeHours": string, "evaluatedDataItemsBigqueryUri": string } ``` |