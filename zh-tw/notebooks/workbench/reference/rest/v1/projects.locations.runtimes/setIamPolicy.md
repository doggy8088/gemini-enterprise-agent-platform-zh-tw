---
title: "方法：projects.locations.runtimes.setIamPolicy"
original_title: "Method: projects.locations.runtimes.setIamPolicy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/projects.locations.runtimes/setIamPolicy"
lastmod: "2026-10-05T21:30:53+00:00"
---

設定指定資源的存取控制政策，並取代任何現有政策。

可能會傳回 `NOT_FOUND`、`INVALID_ARGUMENT` 和 `PERMISSION_DENIED` 錯誤。

### HTTP 請求

`POST https://notebooks.googleapis.com/v1/{resource}:setIamPolicy`

### 路徑參數

| 參數 ||
|---|---|
| `resource` | `string` 必填：指定政策的資源。請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)，以瞭解此欄位的適當值。 |

### 請求主體

請求主體包含具有下列結構的資料：

| JSON representation |
|---|
| ``` { "policy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy`) } } ``` |

| Fields ||
|---|---|
| `policy` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy`)`` 必填：要套用至 `resource` 的完整政策。政策大小上限為數十 KB。空白政策是有效的政策，但某些 Google Cloud 服務（例如 Projects）可能會拒絕空白政策。 |

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。