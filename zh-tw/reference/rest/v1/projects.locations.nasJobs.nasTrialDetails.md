---
title: "REST 資源：projects.locations.nasJobs.nasTrialDetails"
original_title: "REST Resource: projects.locations.nasJobs.nasTrialDetails"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails"
lastmod: "2026-06-09T17:57:20+00:00"
---

# REST 資源：projects.locations.nasJobs.nasTrialDetails

## 資源：NasTrialDetail

代表 NasTrial 的詳細資料及其參數。若有對應的訓練 NasTrial，也會一併傳回訓練 NasTrial。
欄位 `name` `string` 僅供輸出。NasTrialDetail 的資源名稱。
`parameters` `string` NasJob NasTrial 的參數。
`searchTrial` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` 請求的搜尋 NasTrial。
`trainTrial` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`)`` 對應於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail.FIELDS.search_trial` 的訓練 NasTrial。僅在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails#NasTrialDetail.FIELDS.search_trial` 用於訓練時才會填入。

| JSON 表示法 |
|---|
| ``` { "name": string, "parameters": string, "searchTrial": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) }, "trainTrial": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/NasTrial`) } } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/get` | 取得 NasTrialDetail。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.nasJobs.nasTrialDetails/list` | 列出 NasJob 的頂尖 NasTrialDetails。 |
