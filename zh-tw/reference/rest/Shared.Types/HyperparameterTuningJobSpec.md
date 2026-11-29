---
title: "HyperparameterTuningJobSpec"
original_title: "HyperparameterTuningJobSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HyperparameterTuningJobSpec"
lastmod: "2026-06-09T17:57:11+00:00"
---

# HyperparameterTuningJobSpec

欄位 `studySpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`)`` HyperparameterTuningJob 的研究設定。
`trialJobSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`)`` Trial 作業的規格。同一規格適用於所有 Trial 中建立的 CustomJob。
`maxTrialCount` `integer` 預期的 Trial 總數。
`parallelTrialCount` `integer` 預期要平行執行的 Trial 數量。
`maxFailedTrialCount` `integer` 在 HyperparameterTuningJob 失敗之前，必須看到的失敗 Trial 數量。

如果設為 0，Agent Platform 會決定在整個作業失敗之前，必須有多少個 Trial 失敗。

| JSON 表示法 |
|---|
| ``` { "studySpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec`) }, "trialJobSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec`) }, "maxTrialCount": integer, "parallelTrialCount": integer, "maxFailedTrialCount": integer } ``` |
