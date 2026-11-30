---
title: "資源：Endpoint"
original_title: "Resource: Endpoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：Endpoint

模型會部署到其中，之後再呼叫 Endpoint 以取得預測與解釋。
欄位 `name` `string` 識別碼。Endpoint 的資源名稱。
`displayName` `string` 必填。Endpoint 的顯示名稱。名稱長度上限為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` Endpoint 的說明。
`deployedModels[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`)`` 僅供輸出。部署在此 Endpoint 中的模型。若要新增或移除 DeployedModels，請分別使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/undeployModel#google.cloud.aiplatform.v1beta1.EndpointService.UndeployModel`。
`trafficSplit` `map (key: string, value: integer)` 將 DeployedModel 的 ID 對應到應轉送至該 DeployedModel 的 Endpoint 流量百分比。

若 DeployedModel 的 ID 未列於此對應中，則不會收到任何流量。

流量百分比值加總必須為 100；若 Endpoint 在某個時刻不接受任何流量，則對應必須為空。
`etag` `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會進行盲目「overwrite」更新。
`labels` `map (key: string, value: string)` 用於整理您端點的使用者自訂中繼資料標籤。

label keys 和 values 長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線與連字號。允許使用國際字元。

如需更多關於標籤的資訊與範例，請參閱 <https://goo.gl/xmQnxf>。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 上次更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`)`` 客戶管理的 Endpoint 加密金鑰規格。若已設定，此 Endpoint 及其所有子資源都將由此金鑰保護。
`network` `string` 選填。Endpoint 應建立對等互連的 Google Compute Engine [network](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) 完整名稱。

必須已為該網路設定私人服務存取。若未指定，Endpoint 不會與任何網路建立對等互連。

只能設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.enable_private_service_connect` 其中一個欄位。

[Format](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert)：`projects/{project}/global/networks/{network}`。其中 `{project}` 為專案編號，例如 `12345`，`{network}` 為網路名稱。
`enablePrivateServiceConnect
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

已淘汰：若為 true，則透過私人服務連線公開 Endpoint。

只能設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.enable_private_service_connect` 其中一個欄位。
`privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`)`` 選填。私人服務連線的設定。

`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.private_service_connect_config` 互斥。
`modelDeploymentMonitoringJob` `string` 僅供輸出。若透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.modelDeploymentMonitoringJobs/create#google.cloud.aiplatform.v1beta1.JobService.CreateModelDeploymentMonitoringJob` 啟用監控，則為與此 Endpoint 相關聯的 Model Monitoring 作業資源名稱。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{modelDeploymentMonitoringJob}`
`predictRequestResponseLoggingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PredictRequestResponseLoggingConfig`)`` 設定線上預測的請求-回應記錄。
`dedicatedEndpointEnabled` `boolean` 若為 true，Endpoint 將透過專屬 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。您對專屬 DNS 的請求將與其他使用者的流量隔離，並享有更佳的效能與可靠性。注意：啟用專屬端點後，您將無法再向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。此限制將很快移除。
`dedicatedEndpointDns` `string` 僅供輸出。專屬端點的 DNS。僅在 dedicatedEndpointEnabled 為 true 時才會填入。視啟用的功能而定，uid 可能是隨機數字或字串。例如，若啟用了 fast_tryout，uid 將為 fasttryout。格式：`https://{endpointId}.{region}-{uid}.prediction.vertexai.goog`。
`gdcConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GdcConfig`)`` 設定線上預測的 Google Distributed Cloud (GDC) 環境。僅在 Endpoint 要部署於 GDC 環境時才設定此欄位。
`clientConnectionConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#ClientConnectionConfig`)`` 套用至端點以進行線上預測的設定。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。
`genAiAdvancedFeaturesConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GenAiAdvancedFeaturesConfig`)`` 選填。GenAiAdvancedFeatures 的設定。若端點提供 GenAI 模型，可設定原生 RAG 整合等進階功能。目前僅支援 Model Garden 模型。
`publisherModelConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PublisherModelConfig`)`` 選填。Publisher Model 的設定。此訊息包含與此 Endpoint 搭配使用的發布者模型的詳細資料，例如記錄設定或資料共用設定。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel`) } ], "trafficSplit": { string: integer, ... }, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/EncryptionSpec`) }, "network": string, "enablePrivateServiceConnect": boolean, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PrivateServiceConnectConfig`) }, "modelDeploymentMonitoringJob": string, "predictRequestResponseLoggingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PredictRequestResponseLoggingConfig`) }, "dedicatedEndpointEnabled": boolean, "dedicatedEndpointDns": string, "gdcConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GdcConfig`) }, "clientConnectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#ClientConnectionConfig`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "genAiAdvancedFeaturesConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#GenAiAdvancedFeaturesConfig`) }, "publisherModelConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PublisherModelConfig`) } } ``` |

## DeployedModel

Model 的部署。Endpoint 包含一或多個 DeployedModels。
欄位 `id` `string` 不可變更。DeployedModel 的 ID。若在部署時未提供，Agent Platform 會為此 ID 產生一個值。

此值長度應為 1-10 個字元，有效字元為 `/[0-9]/`。
`model` `string` 此部署所對應 Model 的資源名稱。請注意，Model 的位置可能與 DeployedModel 的 Endpoint 不同。

資源名稱可包含版本 ID 或版本別名，以指定版本。範例：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`；若未指定版本，將部署預設版本。
`gdcConnectedModel` `string` GDC 預先訓練／Gemini 模型名稱。模型名稱為單純的模型名稱，例如 gemini-1.5-flash-002。
`modelVersionId` `string` 僅供輸出。已部署模型的版本 ID。
`displayName` `string` DeployedModel 的顯示名稱。若在建立時未提供，則使用 Model 的 displayName。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。DeployedModel 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`explanationSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`)`` 此 DeployedModel 的解釋設定。

使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` 部署 Model 時，此值會覆寫 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 的值。`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec` 的所有欄位在請求中皆為選填。若 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec` 的某個欄位未填入，則會繼承 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 的對應欄位值。若對應的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 未填入，則 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec` 的所有欄位都會用於解釋設定。
`disableExplanations` `boolean` 若為 true，則部署模型時不提供可解釋的特徵，無論 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.explanation_spec` 或 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.explanation_spec` 是否存在。
`serviceAccount` `string` DeployedModel 容器執行時所用的服務帳戶。請指定服務帳戶的電子郵件地址。若未指定此服務帳戶，容器會以沒有存取資源專案權限的服務帳戶執行。

部署 Model 的使用者必須對此服務帳戶具備 `iam.serviceAccounts.actAs` 權限。
`enableContainerLogging` `boolean` 若為 true，DeployedModel 執行個體的容器會將 `stderr` 與 `stdout` 串流傳送至 Cloud Logging。

僅支援自訂訓練的 Model 與 AutoML 表格 Model。
`disableContainerLogging` `boolean` 對於自訂訓練的 Model 與 AutoML 表格 Model，DeployedModel 執行個體的容器預設會將 `stderr` 與 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，適用 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。

使用者可將此旗標設為 true，以停用容器記錄。
`enableAccessLogging` `boolean` 若為 true，線上預測存取記錄會傳送至 Cloud Logging。這些記錄類似標準伺服器存取記錄，包含每次預測請求的時間戳記與延遲等資訊。

請注意，記錄可能會產生費用，特別是當您的專案以高每秒查詢率 (QPS) 接收預測請求時。啟用此選項前，請先估算費用。
`privateEndpoints` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PrivateEndpoints`)`` 僅供輸出。提供路徑，讓使用者透過私人服務存取，直接向在 Cloud 上執行的已部署模型服務傳送 predict/explain/health 請求。若已設定 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Endpoint.FIELDS.network`，即會填入此欄位。
`fasterDeploymentConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#FasterDeploymentConfig`)`` 更快速模型部署的設定。
`rolloutOptions` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#RolloutOptions`)`` 設定滾動部署的選項。
`status` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Status`)`` 僅供輸出。已部署模型的執行階段狀態。
`systemLabels` `map (key: string, value: string)` 要套用至 Model Garden 部署的系統標籤。系統標籤由 Google 管理，僅供內部使用。
`checkpointId` `string` 模型的檢查點 ID。
`speculativeDecodingSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#SpeculativeDecodingSpec`)`` 選填。設定推測解碼的規格。
`prediction_resources` `Union type` DeployedModel 使用的預測（例如機器）資源。即使 DeployedModel 未收到任何流量，使用者仍須為這些資源付費（至少支付其最低數量）。並非所有 Model 都支援所有資源類型。請參閱 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models#Model.FIELDS.supported_deployment_resources_types`。大型模型部署使用案例除外，其他情況皆為必填。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 專屬於 DeployedModel 且需要較高程度手動設定的資源說明。
`automaticResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`)`` 在很大程度上由 Agent Platform 決定、僅需少量額外設定的資源說明。
`sharedResources` `string` 要部署的共用 DeploymentResourcePool 資源名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deploymentResourcePool}`
`fullFineTunedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#FullFineTunedResources`)`` 選填。完整微調模型的資源。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "id": string, "model": string, "gdcConnectedModel": string, "modelVersionId": string, "displayName": string, "createTime": string, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ExplanationSpec`) }, "disableExplanations": boolean, "serviceAccount": string, "enableContainerLogging": boolean, "disableContainerLogging": boolean, "enableAccessLogging": boolean, "privateEndpoints": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PrivateEndpoints`) }, "fasterDeploymentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#FasterDeploymentConfig`) }, "rolloutOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#RolloutOptions`) }, "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#Status`) }, "systemLabels": { string: string, ... }, "checkpointId": string, "speculativeDecodingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#SpeculativeDecodingSpec`) }, // prediction_resources "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`) }, "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`) }, "sharedResources": string, "fullFineTunedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#FullFineTunedResources`) } // Union type } ``` |

## FullFineTunedResources

fft 模型的資源。
欄位 `deploymentType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeploymentType`)`` 必填。部署的類型。
`modelInferenceUnitCount` `integer` 選填。此部署要使用的模型推論單位數量。僅可為 DEPLOYMENT_TYPE_PROD 指定此項目。下表列出不同模型類型的模型推論單位數量： \* Gemini 2.5 Flash \* Foundation FMIU: 25 \* Expansion FMIU: 4 \* Gemini 2.5 Pro \* Foundation FMIU: 32 \* Expansion FMIU: 16 \* Veo 3.0 (undistilled) \* Foundation FMIU: 63 \* Expansion FMIU: 7 \* Veo 3.0 (distilled) \* Foundation FMIU: 30 \* Expansion FMIU: 10

| JSON 表示法 |
|---|
| ``` { "deploymentType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeploymentType`), "modelInferenceUnitCount": integer } ``` |

## DeploymentType

部署的類型。

| 列舉 ||
|---|---|
| `DEPLOYMENT_TYPE_UNSPECIFIED` | 未指定的部署類型。 |
| `DEPLOYMENT_TYPE_EVAL` | Eval 部署類型。 |
| `DEPLOYMENT_TYPE_PROD` | Prod 部署類型。 |

## PrivateEndpoints

PrivateEndpoints proto 用於提供路徑，讓使用者以私人方式傳送請求。若要透過私人服務存取傳送請求，請使用 predictHttpUri、explainHttpUri 或 healthHttpUri。若要透過私人服務連線傳送請求，請使用 serviceAttachment。
欄位 `predictHttpUri` `string` 僅供輸出。傳送預測請求的 Http(s) 路徑。
`explainHttpUri` `string` 僅供輸出。傳送解釋請求的 Http(s) 路徑。
`healthHttpUri` `string` 僅供輸出。傳送健康狀態檢查請求的 Http(s) 路徑。
`serviceAttachment` `string` 僅供輸出。服務附件資源的名稱。若已啟用私人服務連線，即會填入。

| JSON 表示法 |
|---|
| ``` { "predictHttpUri": string, "explainHttpUri": string, "healthHttpUri": string, "serviceAttachment": string } ``` |

## FasterDeploymentConfig

更快速模型部署的設定。
欄位 `fastTryoutEnabled` `boolean` 若為 true，為此已部署模型啟用快速試用功能。

| JSON 表示法 |
|---|
| ``` { "fastTryoutEnabled": boolean } ``` |

## RolloutOptions

滾動部署的設定。
欄位 `previousDeployedModel` `string` 此部署應取代的 DeployedModel ID。
`revisionNumber` `integer` 僅供輸出。唯讀。修訂編號決定同一推出中 DeployedModels 的相對優先順序。修訂編號最大的 DeployedModel 會指定部署的預期狀態。
`max_unavailable` `Union type` 設定滾動部署期間允許有多少個副本無法使用。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `maxUnavailableReplicas` `integer` 允許無法使用的副本絕對數量。
`maxUnavailablePercentage` `integer` 允許無法使用的副本百分比。對於自動調整規模的部署，此數值是指目標副本數量。
互斥欄位清單結束。 `max_surge` `Union type` 設定滾動部署期間可佈建多少個額外副本。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `maxSurgeReplicas` `integer` 允許的額外副本絕對數量。
`maxSurgePercentage` `integer` 允許的額外副本百分比。對於自動調整規模的部署，此數值是指目標副本數量。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "previousDeployedModel": string, "revisionNumber": integer, // max_unavailable "maxUnavailableReplicas": integer, "maxUnavailablePercentage": integer // Union type // max_surge "maxSurgeReplicas": integer, "maxSurgePercentage": integer // Union type } ``` |

## Status

已部署模型的執行階段狀態。
欄位 `message` `string` 僅供輸出。最新已部署模型的狀態訊息（若有）。
`lastUpdateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。狀態上次更新的時間。

使用 RFC 3339，產生的輸出一定會以 Z 為準進行正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的偏移量也可以接受。範例："2014-10-02T15:01:23Z"、"2014-10-02T15:01:23.045123456Z" 或 "2014-10-02T15:01:23+05:30"。
`availableReplicaCount` `integer` 僅供輸出。已部署模型的可用副本數量。

| JSON 表示法 |
|---|
| ``` { "message": string, "lastUpdateTime": string, "availableReplicaCount": integer } ``` |

## SpeculativeDecodingSpec

推測解碼的設定。
欄位 `speculativeTokenCount` `integer` 每個步驟要產生的推測 token 數量。
`speculation` `Union type` 要使用的推測方法類型。以下為互斥欄位清單。在回應中，最多只會設定其中一個欄位： `draftModelSpeculation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DraftModelSpeculation`)`` 草稿模型推測。
`ngramSpeculation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#NgramSpeculation`)`` N-Gram 推測。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "speculativeTokenCount": integer, // speculation "draftModelSpeculation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DraftModelSpeculation`) }, "ngramSpeculation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#NgramSpeculation`) } // Union type } ``` |

## DraftModelSpeculation

草稿模型推測會使用較小的模型來產生候選 token，以進行推測解碼。
欄位 `draftModel` `string` 必填。草稿模型的資源名稱。

| JSON 表示法 |
|---|
| ``` { "draftModel": string } ``` |

## NgramSpeculation

N-Gram 推測會嘗試在先前的提示詞序列中尋找相符的 token，並將其做為產生新 token 的推測。
欄位 `ngramSize` `integer` 用做 ngram 以搜尋／比對先前提示詞序列的最後 N 個輸入 token 數量。這等於 N-Gram 中的 N。若未指定，預設值為 3。

| JSON 表示法 |
|---|
| ``` { "ngramSize": integer } ``` |

## PredictRequestResponseLoggingConfig

將請求-回應記錄至 BigQuery 資料表的設定。
欄位 `enabled` `boolean` 是否啟用記錄。
`samplingRate` `number` 要記錄的請求百分比，以 range(0,1\] 範圍內的小數表示。
`errorSamplingRate` `number` 選填。要記錄的失敗請求百分比，以 range \[0,1\] 範圍內的小數表示。僅會記錄非暫時性錯誤（目前為 `500/Internal` 錯誤）。
`bigqueryDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`)`` 記錄用的 BigQuery 資料表。若僅提供專案，將建立名為 `logging_<endpoint-display-name>_<endpoint-id>` 的新資料集，其中名稱將改為符合 BigQuery 資料集名稱的格式（例如大多數特殊字元將變為底線）。若未提供資料表名稱，將建立名為 `request_response_logging` 的新資料表。
`requestResponseLoggingSchemaVersion` `string` 僅供輸出。用於建立請求回應記錄 BigQuery 資料表的結構描述版本。版本有 "v1" 與 "v2"。目前的預設版本為 "v1"。
`enableOtelLogging` `boolean` 此欄位用於大型模型。若為 true，除了原始大型模型記錄外，記錄將轉換為 OTel 結構描述格式，並儲存在 otel_log 資料欄中。預設值為 false。

| JSON 表示法 |
|---|
| ``` { "enabled": boolean, "samplingRate": number, "errorSamplingRate": number, "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/BigQueryDestination`) }, "requestResponseLoggingSchemaVersion": string, "enableOtelLogging": boolean } ``` |

## GdcConfig

Google Distributed Cloud (GDC) 的設定。
欄位 `zone` `string` GDC 區域。將為此區域的 Agent Platform 工作負載指定一個叢集。

| JSON 表示法 |
|---|
| ``` { "zone": string } ``` |

## ClientConnectionConfig

套用於端點的設定（例如推論逾時）。
欄位 `inferenceTimeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 可自訂的線上預測請求逾時。

以秒為單位的持續時間，最多可有九位小數，並以 '`s`' 結尾。範例："3.5s"。

| JSON 表示法 |
|---|
| ``` { "inferenceTimeout": string } ``` |

## GenAiAdvancedFeaturesConfig

GenAiAdvancedFeatures 的設定。
欄位 `ragConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#RagConfig`)`` 檢索增強生成功能的設定。

| JSON 表示法 |
|---|
| ``` { "ragConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#RagConfig`) } } ``` |

## RagConfig

檢索增強生成功能的設定。
欄位 `enableRag` `boolean` 若為 true，在 ChatCompletion 請求中啟用檢索增強生成。啟用後，端點將被識別為 GenAI 端點，並使用 Arthedain 路由器。

| JSON 表示法 |
|---|
| ``` { "enableRag": boolean } ``` |

## PublisherModelConfig

此訊息包含發布者模型的設定。
欄位 `loggingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PredictRequestResponseLoggingConfig`)`` 選填。預測請求／回應記錄設定。
`dataSharingEnabledProvider` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#ModelProvider`)`` 選填。客戶已啟用資料共用的模型提供者（發布者）。對於設定為需要資料共用的發布者模型，僅當模型的發布者與此提供者相符時，才允許預測請求。否則，請求會遭到拒絕。

| JSON 表示法 |
|---|
| ``` { "loggingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#PredictRequestResponseLoggingConfig`) }, "dataSharingEnabledProvider": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#ModelProvider`) } ``` |

## ModelProvider

可與其共用預測資料的模型提供者（發布者）。

| 列舉 ||
|---|---|
| `MODEL_PROVIDER_UNSPECIFIED` | 未指定的模型提供者。 |
| `ANTHROPIC` | Anthropic. |
| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/computeTokens` | 根據輸入文字傳回 token 清單。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/countTokens` | 執行 token 計數。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/create` | 建立 Endpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/delete` | 刪除 Endpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel` | 將 Model 部署至此 Endpoint，並在其中建立 DeployedModel。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directPredict` | 對 Vertex 第一方產品與架構的 gRPC 模型伺服器執行單一線上預測請求。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/directRawPredict` | 對自訂容器的 gRPC 模型伺服器執行單一線上預測請求。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/explain` | 執行線上解釋。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/generateContent` | 使用多模態輸入產生內容。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/get` | 取得 Endpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/list` | 列出 Location 中的 Endpoints。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/mutateDeployedModel` | 更新現有的已部署模型。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/patch` | 更新 Endpoint。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/predict` | 執行線上推論。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/predictLongRunning` |   |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/rawPredict` | 使用任意 HTTP 承載執行線上預測。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/serverStreamingPredict` | 針對 Vertex LLM 串流執行伺服器端串流線上預測請求。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/setIamPolicy` | 在指定資源上設定存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/streamGenerateContent` | 使用多模態輸入產生內容，並支援串流。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/streamRawPredict` | 使用任意 HTTP 承載執行串流線上預測。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/undeployModel` | 從 Endpoint 取消部署 Model，移除 DeployedModel，並釋放其使用的所有資源。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/update` | 使用長時間執行的作業更新 Endpoint。 |
