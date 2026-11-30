---
title: "方法：projects.locations.schedules.pause"
original_title: "Method: projects.locations.schedules.pause"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules/pause"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.schedules.pause

暫停 Schedule。會將 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.schedules#Schedule.FIELDS.state` 標記為 'PAUSED'。若排程已暫停，將不會建立新的執行。已建立的執行將不會暫停或取消。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:pause`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要暫停的 Schedule 資源的名稱。格式：`projects/{project}/locations/{location}/schedules/{schedule}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.schedules.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
