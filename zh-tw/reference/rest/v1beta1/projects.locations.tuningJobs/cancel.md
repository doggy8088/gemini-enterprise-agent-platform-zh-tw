---
title: "方法：projects.locations.tuningJobs.cancel"
original_title: "Method: projects.locations.tuningJobs.cancel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/cancel"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.tuningJobs.cancel

取消微調工作。

啟動非同步取消請求。伺服器會盡力取消工作，但不保證成功。用戶端可以使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/get#google.cloud.aiplatform.v1beta1.GenAiTuningService.GetTuningJob` 或其他方法，檢查取消是否成功，或工作是否在取消後仍完成。取消成功時，微調工作不會被刪除，而是將其狀態設為 `CANCELLED`，並將 `error` 設為 `google.rpc.Status.code` 為 1 的狀態，對應於 `code.CANCELLED`。

### 端點

post `https://{service-endpoint}/v1beta1/{name}:cancel`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要取消的微調工作的名稱。格式：`projects/{project}/locations/{location}/tuningJobs/{tuningJob}`

### 請求主體

請求主體必須為空。

### 回應主體

若成功，回應主體為空的 JSON 物件。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.tuningJobs.cancel`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
