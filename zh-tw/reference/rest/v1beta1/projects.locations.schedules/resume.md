---
title: "方法：projects.locations.schedules.resume"
original_title: "Method: projects.locations.schedules.resume"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/resume"
lastmod: "2026-10-22T16:02:42+00:00"
---

**完整名稱**：projects.locations.schedules.resume

恢復已暫停的 Schedule，以開始排定新的執行。會將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule.FIELDS.state` 標記為 'ACTIVE'。只有已暫停的 Schedule 才能恢復。

Schedule 恢復後，新的執行將依據 Schedule 中的 time_specification，從目前時間之後的下一次執行時間開始排定。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule.FIELDS.catch_up` 設為 true，所有遺漏的執行都會先排定回填。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:resume`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要恢復的 Schedule 資源的名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}`

### 請求主體

請求主體包含具有下列結構的資料：
欄位 `catchUp` `boolean` 選填。是否要在排程自 PAUSED 狀態恢復時回填遺漏的執行。若設為 true，所有遺漏的執行都會排定。新的執行將在回填完成後排定。這也會更新 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule.FIELDS.catch_up` 欄位。預設為 false。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.schedules.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
