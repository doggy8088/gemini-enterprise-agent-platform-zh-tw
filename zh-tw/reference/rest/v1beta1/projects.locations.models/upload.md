---
title: "方法：projects.locations.models.upload"
original_title: "Method: projects.locations.models.upload"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/upload"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.models.upload

將 Model 構件上傳至 Agent Platform。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/models:upload`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。 Location 的資源名稱，Model 將上傳至該 Location。 格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含以下結構的資料：
欄位 `parentModel` `string` 選填。 要上傳版本的 Model 的資源名稱。 僅在上傳新版本時指定此欄位。
`modelId` `string` 選填。 要為上傳的 Model 使用的 ID，將成為模型資源名稱的最後一個組成部分。

此值最長可為 63 個字元，有效字元為 `[a-z0-9_-]`。 第一個字元不得為數字或連字號。
`model` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model`)`` 必填。 要建立的 Model。
`serviceAccount` `string` 選填。 使用者提供的自訂服務帳戶，用於執行模型上傳。 若為空值，將使用 [Agent Platform service Agent](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) 存取上傳模型所需的資源。 此帳戶必須屬於模型上傳的目標專案，即此請求 `parent` 欄位中指定的專案，並具備必要的讀取權限（例如 Google Cloud Storage、Artifact Registry 等）。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。
