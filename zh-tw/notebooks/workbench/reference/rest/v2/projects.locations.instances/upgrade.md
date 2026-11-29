---
title: "方法：projects.locations.instances.upgrade"
original_title: "Method: projects.locations.instances.upgrade"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/upgrade"
lastmod: "2026-10-05T21:18:37+00:00"
---

將筆記本執行個體升級至最新版本。

### HTTP 請求

`POST https://notebooks.googleapis.com/v2/{name}:upgrade`

### 路徑參數

| 參數 ||
|---|---|
| `name` | `string` 必填。格式：`projects/{projectId}/locations/{location}/instances/{instanceId}` 針對指定的資源 `name`，授權需要下列 [IAM](https://cloud.google.com/iam/docs/) 權限： - `notebooks.instances.upgrade` |

### 請求主體

請求主體包含下列結構的資料：

| JSON representation |
|---|
| ``` { "imageFamily": string } ``` |

| Fields ||
|---|---|
| `imageFamily` | `string` 選填。要升級至的 Compute Engine 映像檔系列資源名稱。格式：`projects/{projectId}/global/images/family/{imageFamily}` 若指定，執行個體將升級至指定映像檔系列中的最新映像檔，可跨映像檔系列升級。若未指定，執行個體將升級至目前映像檔系列中的最新映像檔。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的作業。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
