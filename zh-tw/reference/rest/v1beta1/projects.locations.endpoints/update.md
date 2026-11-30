---
title: "方法：projects.locations.endpoints.update"
original_title: "Method: projects.locations.endpoints.update"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/update"
lastmod: "2026-10-22T16:02:37+00:00"
---

**完整名稱**：projects.locations.endpoints.update

以長時間執行的作業更新 Endpoint。

### 端點

post `https://{service-endpoint}/v1beta1/{endpoint.name}:update`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`endpoint.name` `string` 識別碼。Endpoint 的資源名稱。

### 請求主體

請求主體包含以下結構的資料：
欄位 `endpoint.displayName` `string` 必填。Endpoint 的顯示名稱。名稱長度最多可為 128 個字元，可由任何 UTF-8 字元組成。
`endpoint.description` `string` Endpoint 的說明。
`endpoint.deployedModels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`)`` 僅供輸出。此 Endpoint 中已部署的模型。若要新增或移除 DeployedModel，請分別使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/undeployModel#google.cloud.aiplatform.v1beta1.EndpointService.UndeployModel`。
`endpoint.trafficSplit` `map (key: string, value: integer)` 將 DeployedModel ID 對應至應轉送給該 DeployedModel 的此 Endpoint 流量百分比。

若 DeployedModel 的 ID 未列於此對應表中，該模型不會收到任何流量。

流量百分比值加總必須為 100；若 Endpoint 在某個時刻不應接受任何流量，對應表必須為空。
`endpoint.etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，會發生盲目「覆寫」更新。
`endpoint.labels` `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的端點。

標籤鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

詳情與標籤範例請參閱 <https://goo.gl/xmQnxf>。
`endpoint.createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 建立的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`endpoint.updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 最近一次更新的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`endpoint.encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` Endpoint 的客戶代管加密金鑰規格。若已設定，此 Endpoint 及其所有子資源都將由此金鑰保護。
`endpoint.network` `string` 選填。Endpoint 應對接的 Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks)完整名稱。

必須已為該網路設定私人服務存取。若未指定，Endpoint 不會與任何網路對接。

下列兩個欄位中只能設定其中一個：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.enable_private_service_connect`。

[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert)：`projects/{project}/global/networks/{network}`。其中 `{project}` 是專案編號，例如 `12345`，`{network}` 是網路名稱。
`endpoint.enablePrivateServiceConnect
(deprecated)` `boolean` 已淘汰：若為 true，透過私人服務連線公開 Endpoint。

下列兩個欄位中只能設定其中一個：`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.enable_private_service_connect`。
`endpoint.privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。私人服務連線的設定。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.private_service_connect_config` 互斥。
`endpoint.modelDeploymentMonitoringJob` `string` 僅供輸出。若已為此 Endpoint 啟用監控，與此 Endpoint 相關聯的模型監控工作資源名稱，監控由 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/create#google.cloud.aiplatform.v1beta1.JobService.CreateModelDeploymentMonitoringJob` 啟用。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{modelDeploymentMonitoringJob}`
`endpoint.predictRequestResponseLoggingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PredictRequestResponseLoggingConfig`)`` 設定線上預測的請求-回應記錄。
`endpoint.dedicatedEndpointEnabled` `boolean` 若為 true，端點將透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。您向專用 DNS 提出的請求將與其他使用者的流量隔離，並享有更佳的效能與可靠性。注意：一旦啟用專用端點，您將無法再向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。此限制不久後將移除。
`endpoint.dedicatedEndpointDns` `string` 僅供輸出。專用端點的 DNS。只有在 dedicatedEndpointEnabled 為 true 時才會填入。視啟用的功能而定，uid 可能是隨機數字或字串。例如，若已啟用 fast_tryout，uid 將為 fasttryout。格式：`https://{endpointId}.{region}-{uid}.prediction.vertexai.goog`。
`endpoint.gdcConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GdcConfig`)`` 設定線上預測的 Google Distributed Cloud (GDC) 環境。只有在 Endpoint 要部署於 GDC 環境時，才設定此欄位。
`endpoint.clientConnectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#ClientConnectionConfig`)`` 套用至端點以進行線上預測的設定。
`endpoint.satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`endpoint.satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`endpoint.genAiAdvancedFeaturesConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GenAiAdvancedFeaturesConfig`)`` 選填。GenAiAdvancedFeatures 的設定。若端點提供 GenAI 模型服務，可設定原生 RAG 整合等進階功能。目前僅支援 Model Garden 模型。
`endpoint.publisherModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PublisherModelConfig`)`` 選填。發布者模型的設定。此訊息包含與此 Endpoint 搭配使用的發布者模型詳細資訊，例如記錄設定或資料共用設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

在 `name` 資源上需要具備下列 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.endpoints.update`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).