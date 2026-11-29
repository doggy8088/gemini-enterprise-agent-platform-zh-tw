---
title: "取得位置"
original_title: "get"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations/get"
lastmod: "2026-10-05T21:27:11+00:00"
---

取得位置的相關資訊。

### HTTP 請求

`GET https://notebooks.googleapis.com/v2/{name}`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 位置的資源名稱。 |

### 請求主體

請求主體必須為空。

### 回應主體

如果成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListLocationsResponse#Location` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

如需更多資訊，請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp).
