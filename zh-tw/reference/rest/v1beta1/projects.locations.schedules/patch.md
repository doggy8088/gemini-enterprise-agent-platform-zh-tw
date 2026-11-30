---
title: "方法：projects.locations.schedules.patch"
original_title: "Method: projects.locations.schedules.patch"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/patch"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.schedules.patch

更新啟用中或已暫停的 Schedule。

Schedule 更新後，新的執行將依據更新後 Schedule 中的 time_specification，從更新時間之後的更新後下一次執行時間開始排定。更新時間之前所有尚未開始的執行將會略過，而已建立的執行將不會暫停或取消。

### 端點

patch `https://{service-endpoint}/v1beta1/{schedule.name}`   
`PATCH https://{service-endpoint}/v1beta1/{schedule.name}`

其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`schedule.name` `string` 不可變更。Schedule 的資源名稱。

### 查詢參數

`updateMask` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 必填。更新遮罩適用於該資源。請參閱 `https://protobuf.dev/reference/protobuf/google.protobuf#field-mask`。

這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`。

### 請求主體

請求主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule` 的執行個體。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.schedules.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
