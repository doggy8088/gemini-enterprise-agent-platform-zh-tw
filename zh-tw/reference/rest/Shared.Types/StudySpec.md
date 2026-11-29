---
title: "StudySpec"
original_title: "StudySpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec"
lastmod: "2026-09-01T18:06:28+00:00"
---

代表 Study 的規格。
欄位 `metrics[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#MetricSpec`)`` 必填。 Study 的指標規格。
`parameters[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ParameterSpec`)`` 必填。 要微調的參數集合。
`algorithm` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Algorithm`)`` 為 Study 指定的搜尋演算法。
`observationNoise` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ObservationNoise`)`` Study 的觀測雜訊等級。 目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。
`measurementSelectionType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MeasurementSelectionType`)`` 描述將使用哪種量測選取類型
`automated_stopping_spec` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `decayCurveStoppingSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DecayCurveAutomatedStoppingSpec`)`` 使用衰減曲線規則的自動提早停止規格。
`medianAutomatedStoppingSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#MedianAutomatedStoppingSpec`)`` 使用中位數規則的自動提早停止規格。
`convexAutomatedStoppingSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ConvexAutomatedStoppingSpec`)`` 使用凸形停止規則的自動提早停止規格。
互斥欄位結束。 `studyStoppingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyStoppingConfig`)`` Study 自動停止的條件。設定至少一個條件即可啟用自動停止。

| JSON 表示法 |
|---|
| ``` { "metrics": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#MetricSpec`) } ], "parameters": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ParameterSpec`) } ], "algorithm": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Algorithm`), "observationNoise": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ObservationNoise`), "measurementSelectionType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MeasurementSelectionType`), // automated_stopping_spec "decayCurveStoppingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DecayCurveAutomatedStoppingSpec`) }, "medianAutomatedStoppingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#MedianAutomatedStoppingSpec`) }, "convexAutomatedStoppingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ConvexAutomatedStoppingSpec`) } // Union type "studyStoppingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyStoppingConfig`) } } ``` |

## DecayCurveAutomatedStoppingSpec

衰減曲線自動停止規則會建立高斯過程迴歸器，根據已完成的 Trial 與目前 Trial 的中繼量測，預測 Trial 的最終目標值。如果超過目前為止找到的最佳值的機率非常低，就會對目前的 Trial 要求提早停止。
欄位 `useElapsedDuration` `boolean` 若將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement#FIELDS.elapsed_duration` 用作每個 Trial 衰減曲線的 x 軸，則為 true。否則會使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement#FIELDS.step_count` 作為 x 軸。

| JSON 表示法 |
|---|
| ``` { "useElapsedDuration": boolean } ``` |

## MedianAutomatedStoppingSpec

中位數自動停止規則會在待處理 Trial 的最佳 objectiveValue 嚴格低於截至該 Trial 最近一次量測為止、所有已完成 Trial 的中位數「效能」時，停止該 Trial。目前「效能」指的是 Trial 在每次量測中回報的目標值的移動平均值。
欄位 `useElapsedDuration` `boolean` 若中位數自動停止規則套用於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Measurement#FIELDS.elapsed_duration`，則為 true。也就是說，會使用目前 Trial 最近一次量測的 elapsedDuration 欄位，計算每個已完成 Trial 的中位數目標值。

| JSON 表示法 |
|---|
| ``` { "useElapsedDuration": boolean } ``` |

## ConvexAutomatedStoppingSpec

ConvexAutomatedStoppingSpec 的設定。當有足夠的已完成 Trial（由 minMeasurementCount 設定），且待處理 Trial 有足夠的量測與步數時，此政策會先根據未完成目標值曲線的斜率，計算 maxNumSteps 處目標值的高估值。如果曲線完全平坦，就無法做出預測。如果高估值比已完成 Trial 的最佳目標值還差，此待處理 Trial 就會提早停止，但會以 maxNumSteps 與自迴歸模型預測的目標值，為該待處理 Trial 新增最後一次量測。
欄位 `maxStepCount` `string (https://developers.google.com/discovery/v1/type-format format)` 用於預測提早停止之 Trial 最終目標值的步數。一般而言，會設為與訓練／微調中定義的步數相同。若未定義，則會從已完成的 Trial 學習。當 use_steps 為 false 時，此欄位會設為最大經過秒數。
`minStepCount` `string (https://developers.google.com/discovery/v1/type-format format)` Trial 完成所需的最小步數。沒有量測的 stepCount \> minStepCount 的 Trial 不會列入提早停止的考量。設為 0 也可以，Trial 可在任何階段提早停止。預設情況下，minStepCount 會設為 maxStepCount 的十分之一。當 useElapsedDuration 為 true 時，此欄位會設為最小經過秒數。
`minMeasurementCount` `string (https://developers.google.com/discovery/v1/type-format format)` Trial 中的最小量測次數。如果已完成的 Trial 少於 minMeasurementCount+1 個，或待處理 Trial 的量測次數少於 minMeasurementCount，就不會觸發提早停止檢查。若未定義，預設值為 5。
`learningRateParameterName` `string` 微調工作中代表學習速率的超參數名稱。如果學習速率不在微調的參數中，請留空。learningRate 用於估計進行中 Trial 的目標值。
`useElapsedDuration` `boolean` 這個布林值決定規則是依據 elapsed_secs 還是步數來套用。如果 useElapsedDuration==false，會根據目標步數的預測目標值做出提早停止決策。如果 useElapsedDuration==true，則改用 elapsed_secs。此外，在這種情況下，參數 maxNumSteps 與 minNumSteps 會被多載為包含 max_elapsed_seconds 與 min_elapsed_seconds。
`updateAllStoppedTrials` `boolean` 預設情況下，ConvexAutomatedStoppingSpec 只會使用新訓練的自迴歸模型，更新需要提早停止的 Trial。當此旗標設為 True 時，從一開始就已停止的所有 Trial 都可能就其 `finalMeasurement` 進行更新。另請注意，在這種情況下，自迴歸模型的訓練邏輯有所不同。啟用此選項已顯示出較好的結果，未來可能會成為預設選項。

| JSON 表示法 |
|---|
| ``` { "maxStepCount": string, "minStepCount": string, "minMeasurementCount": string, "learningRateParameterName": string, "useElapsedDuration": boolean, "updateAllStoppedTrials": boolean } ``` |

## MetricSpec

代表要最佳化的指標。
欄位 `metricId` `string` 必填。 指標的 ID。不得包含空白字元，且在所有 MetricSpec 中必須是唯一的。
`goal` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GoalType`)`` 必填。 指標的最佳化目標。
`safetyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#SafetyMetricConfig`)`` 用於安全搜尋。在此情況下，該指標會是安全性指標。您必須為目標指標另外提供一個指標。

| JSON 表示法 |
|---|
| ``` { "metricId": string, "goal": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/GoalType`), "safetyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#SafetyMetricConfig`) } } ``` |

## SafetyMetricConfig

用於在安全最佳化中指定閾值等級與風險容忍度。
欄位 `safetyThreshold` `number` 安全性閾值（安全與不安全之間的邊界值）。請注意，若未設定 SafetyMetricConfig，將使用預設值 0。
`desiredMinSafeTrialsFraction` `number` 在 Study 期間任何時刻，演算法應以最佳努力鎖定的安全 Trial 期望最小占比（占 Trial 總數）。此值應介於 0.0 與 1.0 之間；0.0 表示沒有最小值，演算法不鎖定任何特定占比繼續進行。1.0 表示演算法嘗試只建議安全的 Trial。

| JSON 表示法 |
|---|
| ``` { "safetyThreshold": number, "desiredMinSafeTrialsFraction": number } ``` |

## ParameterSpec

代表要最佳化的一個參數。
欄位 `parameterId` `string` 必填。 參數的 ID。不得包含空白字元，且在所有 ParameterSpec 中必須是唯一的。
`scaleType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ScaleType`)`` 參數應如何縮放。`CATEGORICAL` 參數請留空。
`conditionalParameterSpecs[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ConditionalParameterSpec`)`` 如果參數的值符合條件節點的 parent_value_condition，條件參數節點即為啟用狀態。

如果 conditionalParameterSpecs 中的兩個項目名稱相同，它們的 parent_value_condition 必須互不相交。
`parameter_value_spec` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `doubleValueSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DoubleValueSpec`)`` 「DOUBLE」參數的值規格。
`integerValueSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#IntegerValueSpec`)`` 「INTEGER」參數的值規格。
`categoricalValueSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#CategoricalValueSpec`)`` 「CATEGORICAL」參數的值規格。
`discreteValueSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DiscreteValueSpec`)`` 「DISCRETE」參數的值規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "parameterId": string, "scaleType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ScaleType`), "conditionalParameterSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ConditionalParameterSpec`) } ], // parameter_value_spec "doubleValueSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DoubleValueSpec`) }, "integerValueSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#IntegerValueSpec`) }, "categoricalValueSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#CategoricalValueSpec`) }, "discreteValueSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DiscreteValueSpec`) } // Union type } ``` |

## DoubleValueSpec

`DOUBLE` 類型參數的值規格。
欄位 `minValue` `number` 必填。 參數的內含最小值。
`maxValue` `number` 必填。 參數的內含最大值。
`defaultValue` `number` `DOUBLE` 參數的預設值，假定為相對良好的起始點。未設定值表示沒有提供起始點。

目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "defaultValue": number } ``` |

## IntegerValueSpec

`INTEGER` 類型參數的值規格。
欄位 `minValue` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。 參數的內含最小值。
`maxValue` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。 參數的內含最大值。
`defaultValue` `string (https://developers.google.com/discovery/v1/type-format format)` `INTEGER` 參數的預設值，假定為相對良好的起始點。未設定值表示沒有提供起始點。

目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。

| JSON 表示法 |
|---|
| ``` { "minValue": string, "maxValue": string, "defaultValue": string } ``` |

## CategoricalValueSpec

`CATEGORICAL` 類型參數的值規格。
欄位 `values[]` `string` 必填。 可能類別的清單。
`defaultValue` `string` `CATEGORICAL` 參數的預設值，假定為相對良好的起始點。未設定值表示沒有提供起始點。

目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。

| JSON 表示法 |
|---|
| ``` { "values": [ string ], "defaultValue": string } ``` |

## DiscreteValueSpec

`DISCRETE` 類型參數的值規格。
欄位 `values[]` `number` 必填。 可能值的清單。清單應按遞增順序排列，且彼此至少相差 1e-10。例如，此參數的可能設定可以是 1.5、2.5 與 4.0。此清單不得包含超過 1,000 個值。
`defaultValue` `number` `DISCRETE` 參數的預設值，假定為相對良好的起始點。未設定值表示沒有提供起始點。此值會自動四捨五入為最接近的可行離散點。

目前僅 Agent Platform Vizier 服務支援。HyperparameterTuningJob 或 TrainingPipeline 不支援。

| JSON 表示法 |
|---|
| ``` { "values": [ number ], "defaultValue": number } ``` |

## ConditionalParameterSpec

代表帶有父參數條件的參數規格。
欄位 `parameterSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ParameterSpec`)`` 必填。 條件參數的規格。
`parent_value_condition` `Union type` 父 ParameterSpec 可行空間中的一組參數值。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `parentDiscreteValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DiscreteValueCondition`)`` 用於比對父參數（`DISCRETE` 類型）值的規格。
`parentIntValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#IntValueCondition`)`` 用於比對父參數（`INTEGER` 類型）值的規格。
`parentCategoricalValues` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#CategoricalValueCondition`)`` 用於比對父參數（`CATEGORICAL` 類型）值的規格。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "parameterSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#ParameterSpec`) }, // parent_value_condition "parentDiscreteValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#DiscreteValueCondition`) }, "parentIntValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#IntValueCondition`) }, "parentCategoricalValues": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#CategoricalValueCondition`) } // Union type } ``` |

## DiscreteValueCondition

代表用於比對父參數離散值的規格。
欄位 `values[]` `number` 必填。 比對父參數（「DISCRETE」類型）的值。所有值都必須存在於父參數的 `discreteValueSpec` 中。

值比對的 Epsilon 為 1e-10。

| JSON 表示法 |
|---|
| ``` { "values": [ number ] } ``` |

## IntValueCondition

代表用於比對父參數整數值的規格。
欄位 `values[]` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。 比對父參數（「INTEGER」類型）的值。所有值都必須位於父參數的 `integerValueSpec` 範圍內。

| JSON 表示法 |
|---|
| ``` { "values": [ string ] } ``` |

## CategoricalValueCondition

代表用於比對父參數類別值的規格。
欄位 `values[]` `string` 必填。 比對父參數（「CATEGORICAL」類型）的值。所有值都必須存在於父參數的 `categoricalValueSpec` 中。

| JSON 表示法 |
|---|
| ``` { "values": [ string ] } ``` |

## StudyStoppingConfig

Study 自動停止的設定（停止條件）。條件包括 Trial 預算、時間預算與收斂偵測。
欄位 `shouldStopAsap` `boolean` 若為 true，Study 在通常會進入 STOPPING 狀態時，改為進入 STOPPING_ASAP 狀態。

重點是：如果您想在 Study 停止條件達成時，立即中斷正在進行的 Trial 評估，請設為 true。（請參閱 Study.State 文件，以取得權威說明）。
`minimumRuntimeConstraint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyTimeConstraint`)`` 此 proto 中的每個「停止規則」都會指定一個「if」條件。在 Vizier 產生新的建議之前，會先依清單由上而下檢查每個指定的停止規則。請注意，前幾個規則（例如 minimumRuntimeConstraint、minNumTrials）會阻止其他停止規則被評估，直到它們達成為止。例如，設定 `minNumTrials=5` 與 `always_stop_after= 1 hour` 表示 Study 只有在有 5 個已完成的 Trial 後才會停止，即使自建立以來已超過一小時。Vizier 會遵循第一個適用的規則（其「if」條件已滿足）來做出停止決策。如果沒有任何指定的規則適用，Vizier 會決定不停止 Study。如果 Vizier 決定停止 Study，Study 會進入 STOPPING 狀態（若 shouldStopAsap = true，則為 STOPPING_ASAP）。重要事項：自動 Study 狀態轉換完全如上所述發生；也就是說，刪除 Trial 或更新 StudyConfig 絕不會自動將 Study 狀態移回 ACTIVE。如果您想 *resume* 已停止的 Study，請 1）視需要變更停止條件，2）啟用 Study，然後 3）請求建議。如果指定的時間或持續時間尚未經過，請勿停止 Study。
`maximumRuntimeConstraint` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyTimeConstraint`)`` 如果指定的時間或持續時間已過，請停止 Study。
`minNumTrials` `integer` 如果已完成的 Trial 少於此數量，請勿停止 Study。
`maxNumTrials` `integer` 如果 Trial 多於此數量，請停止 Study。
`maxNumTrialsNoProgress` `integer` 如果目標值連續這麼多個 Trial 都未改善，請停止 Study。

警告：僅對單目標 Study 有效。
`maxDurationNoProgress` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 如果目標值在這麼長的時間內都未改善，請停止 Study。

警告：僅對單目標 Study 有效。

以秒為單位的持續時間，最多九位小數，以「`s`」結尾。範例：`"3.5s"`。

| JSON 表示法 |
|---|
| ``` { "shouldStopAsap": boolean, "minimumRuntimeConstraint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyTimeConstraint`) }, "maximumRuntimeConstraint": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec#StudyTimeConstraint`) }, "minNumTrials": integer, "maxNumTrials": integer, "maxNumTrialsNoProgress": integer, "maxDurationNoProgress": string } ``` |

## StudyTimeConstraint

Study 的時間型約束
欄位 `constraint` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `maxDuration` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 計算自此 Study 建立以來經過的實際時間。

以秒為單位的持續時間，最多九位小數，以「`s`」結尾。範例：`"3.5s"`。
`endTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 將實際時間與此時間比較。必須使用 UTC 時區。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的時區偏移量也可以接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // constraint "maxDuration": string, "endTime": string // Union type } ``` |