---
title: "方法：projects.locations.models/copy"
original_title: "Method: projects.locations.models/copy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/copy"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**：projects.locations.models.copy

將已存在的 Agent Platform Model 複製到指定的 Location。來源 Model 必須存在於同一個 Project。複製自訂 Model 時，使用者須自行負責 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.metadata` 內容與區域無關，並確保其相依的任何資源（例如檔案）仍可存取。

### 端點

post `https://{service-endpoint}/v1beta1/{parent}/models:copy`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`parent` `string` 必填。要將 Model 複製到的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `sourceModel` `string` 必填。要複製的 Model 資源名稱。該 Model 必須位於同一個 Project。格式：`projects/{project}/locations/{location}/models/{model}`
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 客戶管理的加密金鑰選項。若設定此欄位，Model 複本會使用提供的加密金鑰進行加密。
`customServiceAccount` `string` 選填。使用者提供的自訂服務帳戶，用於執行 Model 複製作業。若為空，[Agent Platform 服務代理](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)將用於存取上傳模型所需的資源。此帳戶必須屬於模型複製到的目標專案，亦即此請求 `parent` 欄位中指定的專案，並在來源專案中具備 Agent Platform 服務代理角色。

複製 Model 的使用者須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。
`destination_model` `Union type` 若兩個欄位皆未設定，系統會以產生的 ID 建立新的 Model。以下為互斥欄位清單。回應中最多只會設定其中一個欄位： `modelId` `string` 選填。使用此 ID 將 sourceModel 複製到新的 Model。此 ID 將成為模型資源名稱的最後一個組成部分。

此值最多可為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。
`parentModel` `string` 選填。指定此欄位可將 sourceModel 複製到此現有 Model，作為新版本。格式：`projects/{project}/locations/{location}/models/{model}`
互斥欄位結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `parent` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).
