---
title: "REST 資源：projects.locations.specialistPools"
original_title: "REST Resource: projects.locations.specialistPools"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools"
lastmod: "2026-06-09T17:57:34+00:00"
---

# REST 資源：projects.locations.specialistPools

## 資源：SpecialistPool

SpecialistPool 代表客戶自有的人力，負責處理其資料標註工作。其中包含一組專家管理員與工作人員。管理員負責管理此專家集區中的工作人員，以及與此專家集區相關的客戶資料標註工作。客戶會建立專家集區，並在 Cloud 上啟動資料標註工作，管理員與工作人員則使用 CrowdCompute 主控台處理這些工作。
欄位 `name` `string` 必填。SpecialistPool 的資源名稱。
`displayName` `string` 必填。使用者自訂的 SpecialistPool 名稱。名稱長度最多為 128 個字元，可由任意 UTF-8 字元組成。此欄位在專案層級應為唯一。
`specialistManagersCount` `integer` 僅供輸出。此 SpecialistPool 中的管理員人數。
`specialistManagerEmails[]` `string` 此 SpecialistPool 中管理員的電子郵件地址。
`pendingDataLabelingJobs[]` `string` 僅供輸出。待處理資料標註工作的資源名稱。
`specialistWorkerEmails[]` `string` 此 SpecialistPool 中工作人員的電子郵件地址。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "specialistManagersCount": integer, "specialistManagerEmails": [ string ], "pendingDataLabelingJobs": [ string ], "specialistWorkerEmails": [ string ] } ``` |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/create` | 建立 SpecialistPool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/delete` | 刪除 SpecialistPool 以及集區中的所有專家。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/get` | 取得 SpecialistPool。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/list` | 列出 Location 中的 SpecialistPools。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.specialistPools/patch` | 更新 SpecialistPool。 |