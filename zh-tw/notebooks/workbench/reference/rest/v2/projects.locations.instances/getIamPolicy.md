---
title: "方法：projects.locations.instances.getIamPolicy"
original_title: "Method: projects.locations.instances.getIamPolicy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v2/projects.locations.instances/getIamPolicy"
lastmod: "2026-10-05T21:19:49+00:00"
---

取得資源的存取控制政策。如果資源存在但未設定政策，則傳回空白政策。

### HTTP 請求

`GET https://notebooks.googleapis.com/v2/{resource}:getIamPolicy`

### 路徑參數

| 參數 ||
|---|---|
| `resource` | `string` 必填：要請求政策的資源。如需瞭解這個欄位的適當值，請參閱[資源名稱](https://cloud.google.com/apis/design/resource_names)。 |

### 查詢參數

| 參數 ||
|---|---|
| `options` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/GetIamPolicyRequest#GetPolicyOptions`)`` 選填：用於指定 `instances.getIamPolicy` 選項的 `GetPolicyOptions` 物件。 |

### 請求主體

請求主體必須為空白。

### 回應主體

若成功，回應主體將包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/Shared.Types/Policy` 的執行個體。

### 授權範圍

需要下列其中一個 OAuth 範圍：

- `https://www.googleapis.com/auth/cloud-platform`
- `
  https://www.googleapis.com/auth/notebooks`

詳情請參閱[驗證總覽](https://docs.cloud.google.com/docs/authentication#authorization-gcp)。
