---
title: "方法：projects.locations.models.mergeVersionAliases"
original_title: "Method: projects.locations.models.mergeVersionAliases"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/mergeVersionAliases"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.mergeVersionAliases

合併一組模型版本的別名。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:mergeVersionAliases`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要合併別名的模型版本名稱，須明確包含版本 ID。

範例：`projects/{project}/locations/{location}/models/{model}@1234`

### 請求主體

請求主體包含的資料結構如下：
欄位 `versionAliases[]` `string` 必填。要合併的版本別名集合。別名長度上限為 128 個字元，且須符合 `[a-z][a-zA-Z0-9-]{0,126}[a-z-0-9]`。在別名前面加上 `-` 前置字元，表示從該版本移除該別名。`-` 不計入 128 個字元。範例：`-golden` 表示從該版本移除 `golden` 別名。

別名之間沒有順序，也就是說：1) models.get API 傳回的別名順序，可能與此 models.mergeVersionAliases API 傳回的順序不完全相同。2) 不建議在同一個請求中同時新增與刪除同一個別名，這兩項作業會互相抵銷。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
