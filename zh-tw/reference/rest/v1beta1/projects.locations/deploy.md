---
title: "方法：projects.locations.deploy"
original_title: "Method: projects.locations.deploy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deploy"
lastmod: "2026-10-22T16:02:47+00:00"
---

**完整名稱**： projects.locations.deploy

將模型部署至新的端點。

### 端點

post `https://{service-endpoint}/v1beta1/{destination}:deploy`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`destination` `string` 必填。 要在其中部署模型的 Location 資源名稱。格式：`projects/{project}/locations/{location}`

### 請求主體

請求主體包含下列結構的資料：
欄位 `modelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deploy#ModelConfig`)`` 選填。 要用於部署的模型設定。若未指定，將使用預設模型設定。
`endpointConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deploy#EndpointConfig`)`` 選填。 要用於部署的端點設定。若未指定，將使用預設端點設定。
`deployConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deploy#DeployConfig`)`` 選填。 要用於部署的部署設定。若未指定，將使用預設部署設定。
`artifacts` `Union type` 要部署的成品。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `publisherModelName` `string` 要部署的 Model Garden 模型。格式：`publishers/{publisher}/models/{publisherModel}@{versionId}`，或 `publishers/hf-{hugging-face-author}/models/{hugging-face-model-name}@001`。
`huggingFaceModelId` `string` 要部署的 Hugging Face 模型。格式：Hugging Face 模型 ID，例如 `google/gemma-2-2b-it`。
`customModel` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations/deploy#CustomModel`)`` 要從 Google Cloud Storage URI 部署的自訂模型。
互斥欄位清單結束。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation`。

### IAM 權限

在 `destination` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.create`
- `aiplatform.endpoints.deploy`
- `aiplatform.models.upload`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs)。

## CustomModel

要從 Google Cloud Storage URI 中的模型權重或 Model Registry 模型部署的自訂模型。
欄位 `modelId
(deprecated)` `string`

> [!WARNING]
> 這個項目已淘汰！

選填。 已淘汰。請改用 ModelConfig.model_user_id。
`model_source` `Union type` 自訂模型的來源。 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `gcsUri` `string` 不可變更。 自訂模型的 Google Cloud Storage URI，儲存權重與設定檔（可用來推斷基礎模型）。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "modelId": string, // model_source "gcsUri": string // Union type } ``` |

## ModelConfig

要用於部署的模型設定。
欄位 `acceptEula` `boolean` 選填。 使用者是否接受該模型的最終使用者授權合約（EULA）。
`huggingFaceAccessToken` `string` 選填。 用於存取受管制模型之模型成品的 Hugging Face 讀取存取 token。
`huggingFaceCacheEnabled` `boolean` 選填。 若為 true，模型將使用快取版本進行部署，而非直接從 Hugging Face 下載模型成品。這適用於網際網路存取受限的 VPC-SC 使用者。
`modelDisplayName` `string` 選填。 使用者指定的已上傳模型顯示名稱。若未設定，將使用預設名稱。
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`)`` 選填。 部署時要使用的容器規格。若未設定，將使用預設容器規格。
`modelUserId` `string` 選填。 要用於已上傳 Model 的 ID，將成為模型資源名稱的最後一個組成部分。若未提供，Agent Platform 將為此 ID 產生一個值。若提供 Model Registry 模型，此欄位將被忽略。

此值最多可為 63 個字元，有效字元為 `[a-z0-9_-]`。第一個字元不得為數字或連字號。

| JSON 表示法 |
|---|
| ``` { "acceptEula": boolean, "huggingFaceAccessToken": string, "huggingFaceCacheEnabled": boolean, "modelDisplayName": string, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`) }, "modelUserId": string } ``` |

## EndpointConfig

要用於部署的端點設定。
欄位 `endpointDisplayName` `string` 選填。 使用者指定的端點顯示名稱。若未設定，將使用預設名稱。
`dedicatedEndpointEnabled
(deprecated)` `boolean`

> [!WARNING]
> 這個項目已淘汰！

選填。 已淘汰。請改用 dedicatedEndpointDisabled。 若為 true，端點將透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。 您對專用 DNS 的請求將與其他使用者的流量隔離，並具備更佳的效能與可靠性。 注意：一旦啟用專用端點，您將無法向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。這些限制很快就會移除。
`dedicatedEndpointDisabled` `boolean` 選填。 根據預設，若已啟用專用端點且未設定 Private Service Connect 設定，端點將透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。 若已設定 Private Service Connect 設定，端點將透過 Private Service Connect 公開。 您對專用 DNS 的請求將與其他使用者的流量隔離，並具備更佳的效能與可靠性。 注意：一旦啟用專用端點，您將無法向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。這些限制很快就會移除。

若將此欄位設為 true，專用端點將停用，且已部署的模型將透過共用 DNS {region}-aiplatform.googleapis.com 公開。
`privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。 Private Service Connect 的設定。若已設定，端點將透過 Private Service Connect 公開。
`labels` `map (key: string, value: string)` 選填。 使用者定義的中繼資料標籤，用於整理您的端點。

標籤鍵與值不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`endpointUserId` `string` 選填。 不可變更。 要用於端點的 ID，將成為端點資源名稱的最後一個組成部分。若未提供，Agent Platform 將為此 ID 產生一個值。

若第一個字元為字母，此值最多可為 63 個字元，有效字元為 `[a-z0-9-]`。最後一個字元必須為字母或數字。

若第一個字元為數字，此值最多可為 9 個字元，有效字元為 `[0-9]`，且不得有前導零。

使用 HTTP/JSON 時，此欄位會根據查詢字串引數填入，例如 `?endpointId=12345`。這是未包含在 URI 或主體中之欄位的備援機制。

| JSON 表示法 |
|---|
| ``` { "endpointDisplayName": string, "dedicatedEndpointEnabled": boolean, "dedicatedEndpointDisabled": boolean, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`) }, "labels": { string: string, ... }, "endpointUserId": string } ``` |

## DeployConfig

要用於部署的部署設定。
欄位 `dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 選填。 要用於端點的專用資源。若未設定，將使用預設資源。
`fastTryoutEnabled` `boolean` 選填。 若為 true，盡可能為此模型啟用 QMT 快速試用功能。
`systemLabels` `map (key: string, value: string)` 選填。 Model Garden 部署的系統標籤。這些標籤由 Google 管理，僅用於追蹤目的。

| JSON 表示法 |
|---|
| ``` { "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`) }, "fastTryoutEnabled": boolean, "systemLabels": { string: string, ... } } ``` |