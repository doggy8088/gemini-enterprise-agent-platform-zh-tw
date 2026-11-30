---
title: "方法：projects.locations.tensorboards.patch"
original_title: "Method: projects.locations.tensorboards.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards/patch"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.tensorboards.patch

更新 Tensorboard。

### 端點

patch `https://{service-endpoint}/v1beta1/{tensorboard.name}`   
`PATCH https://{service-endpoint}/v1beta1/{tensorboard.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`tensorboard.name` `string` 僅供輸出。Tensorboard 的名稱。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}`

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。欄位遮罩用於指定更新時要在 Tensorboard 資源中覆寫的欄位。updateMask 中指定的欄位是相對於資源，而非完整請求。若某個欄位在遮罩中，就會被覆寫。如果使用者未提供遮罩，則在指定新值時會覆寫所有欄位。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tensorboards#Tensorboard` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tensorboards.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
