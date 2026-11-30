---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/get_endpoint"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `get_endpoint`

擷取特定 Agent Platform Endpoint 的完整中繼資料，包括其運作狀態、目前各模型間的流量分配，以及所有已部署模型版本的詳細資料。使用此項來檢查服務端點的健康狀態，或驗證模型部署是否已成功完成。格式：「projects/{project_id}/locations/{region}」。重要：對於 {region}，請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個。請勿使用「global」。重要：此參數需要 list 工具傳回的數值 ID 或 UUID，而非顯示名稱。

下列範例示範如何使用 `curl` 呼叫 `get_endpoint` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "get_endpoint", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`EndpointService.GetEndpoint` 的請求訊息。

### GetEndpointRequest

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 必填。端點資源的名稱。格式： `projects/{project}/locations/{location}/endpoints/{endpoint}` |

## 輸出結構描述

模型會部署至其中，之後會呼叫端點以取得預測與說明。

### Endpoint

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel`) } ], "trafficSplit": { string: integer, ... }, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`) }, "network": string, "enablePrivateServiceConnect": boolean, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateServiceConnectConfig`) }, "modelDeploymentMonitoringJob": string, "predictRequestResponseLoggingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PredictRequestResponseLoggingConfig`) }, "dedicatedEndpointEnabled": boolean, "dedicatedEndpointDns": string, "clientConnectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ClientConnectionConfig`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "genAiAdvancedFeaturesConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GenAiAdvancedFeaturesConfig`) } } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。Endpoint 的資源名稱。 |
| `displayName` | `string` 必填。端點的顯示名稱。名稱長度最多可達 128 個字元，且可包含任何 UTF-8 字元。 |
| `description` | `string` 端點的說明。 |
| `deployedModels[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel`)`` 僅供輸出。此端點中部署的模型。若要新增或移除 DeployedModels，請使用 `EndpointService.DeployModel` 與 `EndpointService.UndeployModel` 分別。|
| `trafficSplit` | `map (key: string, value: integer)` 從 DeployedModel 的 ID 對應到應轉送至該 DeployedModel 之此端點流量百分比的對應表。若此對應表中未列出某個 DeployedModel 的 ID，則該 DeployedModel 不會收到任何流量。流量百分比值必須加總為 100，或者若端點在某個時刻不接收任何流量，則對應表必須為空。包含下列清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。若未設定，則會發生盲目的「覆寫」更新。|
| `labels` | `map (key: string, value: string)` 用於組織您的 Endpoints 且帶有使用者定義中繼資料的標籤。標籤鍵與值長度不得超過 64 個字元（Unicode 碼點），只能包含小寫字母、數字字元、底線與連字號。允許國際字元。參閱 <https://goo.gl/xmQnxf> 如需標籤的更多資訊與範例。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此端點建立時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 上次更新時的時間戳記。使用 RFC 3339；其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的位移。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`)`` 端點的客戶管理加密金鑰規格。若設定，此端點及其所有子資源將受此金鑰保護。 |
| `network` | `string` 選填。Google Compute Engine 的完整名稱 [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks) Endpoint 應與其建立對等連線的對象。必須已為網路設定 Private services access。若未指定，Endpoint 不會與任何網路建立對等連線。這些欄位中只能有一個， `network` 或 `enable_private_service_connect`，即可設定。 [格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`。其中 `{project}` 是專案編號，例如 `12345`，和 `{network}` 為網路名稱。 |
| `enablePrivateServiceConnect (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！已淘汰：若為 true，則透過 Private Service Connect 公開端點。這些欄位中只能有一個， `network` 或 `enable_private_service_connect`，可以設定。 |
| `privateServiceConnectConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateServiceConnectConfig`)`` 選填。private service connect 的設定。 `network` 與 `private_service_connect_config` 互斥。 |
| `modelDeploymentMonitoringJob` | `string` 僅供輸出。與此端點關聯的 Model Monitoring 作業的資源名稱，若監控是由 `JobService.CreateModelDeploymentMonitoringJob`。格式： `projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `predictRequestResponseLoggingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PredictRequestResponseLoggingConfig`)`` 設定線上預測的請求與回應記錄。 |
| `dedicatedEndpointEnabled` | `boolean` 若為 true，端點將透過專用 DNS 公開 \[Endpoint.dedicated_endpoint_dns\]。您傳送至專用 DNS 的請求將與其他使用者的流量隔離，並享有更佳的效能與可靠性。注意：啟用專用端點後，您將無法將請求傳送至共用 DNS {region}-aiplatform.googleapis.com。此限制即將移除。 |
| `dedicatedEndpointDns` | `string` 僅供輸出。專用端點的 DNS。只有在 dedicated_endpoint_enabled 為 true 時才會填入。視啟用的功能而定，uid 可能是隨機數字或字串。例如，若啟用 fast_tryout，uid 會是 fasttryout。格式： `https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`. |
| `clientConnectionConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ClientConnectionConfig`)`` 套用至端點以進行線上預測的設定。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供未來使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供未來使用。 |
| `genAiAdvancedFeaturesConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GenAiAdvancedFeaturesConfig`)`` 選填。GenAiAdvancedFeatures 的設定。若端點正在提供 GenAI 模型，則可設定原生 RAG 整合等進階功能。目前僅支援 Model Garden 模型。 |

### DeployedModel

| JSON 表示法 |
|---|
| ``` { "id": string, "model": string, "gdcConnectedModel": string, "modelVersionId": string, "displayName": string, "createTime": string, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationSpec`) }, "disableExplanations": boolean, "serviceAccount": string, "enableContainerLogging": boolean, "disableContainerLogging": boolean, "enableAccessLogging": boolean, "privateEndpoints": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateEndpoints`) }, "fasterDeploymentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FasterDeploymentConfig`) }, "rolloutOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RolloutOptions`) }, "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Status`) }, "systemLabels": { string: string, ... }, "checkpointId": string, "speculativeDecodingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SpeculativeDecodingSpec`) }, // Union field `prediction_resources` can be only one of the following: "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DedicatedResources`) }, "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutomaticResources`) }, "sharedResources": string, "fullFineTunedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FullFineTunedResources`) } // End of list of possible types for union field `prediction_resources`. } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 不可變更。DeployedModel 的 ID。若部署時未提供，Agent Platform 會為此 ID 產生一個值。此值應為 1-10 個字元，有效字元為 `/[0-9]/`. |
| `model` | `string` 此部署所屬 Model 的資源名稱。請注意，Model 可能位於與 DeployedModel 的 Endpoint 不同的位置。資源名稱可能包含 version id 或 version alias 以指定版本。範例： `projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden` 若未指定版本，將會部署預設版本。 |
| `gdcConnectedModel` | `string` GDC 預訓練 / Gemini 模型名稱。模型名稱是一般模型名稱，例如 gemini-1.5-flash-002。 |
| `modelVersionId` | `string` 僅供輸出。已部署模型的版本 ID。 |
| `displayName` | `string` DeployedModel 的顯示名稱。若建立時未提供，則會使用 Model 的 display_name。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。DeployedModel 建立時的時間戳記。使用 RFC 3339，其中產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。除了「Z」以外的偏移量也可接受。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `explanationSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationSpec`)`` 此 DeployedModel 的解釋設定。使用……部署 Model 時 `EndpointService.DeployModel`，此值會覆寫……的值 `Model.explanation_spec`。 的所有欄位 `explanation_spec` 在請求中為選填。如果某個欄位屬於…… `explanation_spec` 若未填入，則同一欄位的值，其 `Model.explanation_spec` 會被繼承。如果對應的 `Model.explanation_spec` 未填入時，……的所有欄位 `explanation_spec` 將用於解釋設定。 |
| `disableExplanations` | `boolean` 若為 true，則部署模型時不包含可解釋功能，無論是否存在 `Model.explanation_spec` 或 `explanation_spec`. |
| `serviceAccount` | `string` DeployedModel 的容器執行時所採用的服務帳戶。指定此服務帳戶的電子郵件地址。如果未指定此服務帳戶，容器會以無權存取資源專案的服務帳戶執行。部署 Model 的使用者必須具備 `iam.serviceAccounts.actAs` 此服務帳戶的權限。 |
| `enableContainerLogging` | `boolean` 若為 true，DeployedModel 執行個體的容器將傳送 `stderr` 與 `stdout` 串流至 Cloud Logging。僅支援自訂訓練模型與 AutoML Tabular Models。 |
| `disableContainerLogging` | `boolean` 對於自訂訓練的模型與 AutoML Tabular Models，DeployedModel 執行個體的容器會傳送 `stderr` 與 `stdout` 預設會串流至 Cloud Logging。請注意，日誌會產生費用，相關費用取決於 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。使用者可以將此旗標設為 true 來停用容器記錄。 |
| `enableAccessLogging` | `boolean` 若為 true，線上預測存取日誌會傳送至 Cloud Logging。這些日誌類似標準伺服器存取日誌，包含每個預測請求的時間戳記與延遲等資訊。請注意，日誌可能會產生費用，特別是當您的專案以高每秒查詢率（QPS）接收預測請求時。啟用此選項前，請先估算您的成本。 |
| `privateEndpoints` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateEndpoints`)`` 僅供輸出。提供路徑讓使用者透過私有服務存取，將 predict/explain/health 請求直接傳送至在 Cloud 上執行之已部署的模型服務。若 `network` 已設定。 |
| `fasterDeploymentConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FasterDeploymentConfig`)`` 用於加速模型部署的設定。 |
| `rolloutOptions` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RolloutOptions`)`` 設定滾動部署的選項。 |
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Status`)`` 僅供輸出。已部署模型的執行階段狀態。 |
| `systemLabels` | `map (key: string, value: string)` 要套用至 Model Garden 部署的系統標籤。系統標籤由 Google 管理，僅供內部使用。包含清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `checkpointId` | `string` 模型的檢查點 ID。|
| `speculativeDecodingSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SpeculativeDecodingSpec`)`` 選填。用於設定推測解碼的規格。|
| Union field `prediction_resources`。DeployedModel 所使用的預測（例如機器）資源。即使 DeployedModel 未收到任何流量，使用者仍需就這些資源（至少其最低用量）付費。並非所有 Model 都支援所有資源類型。請參閱 `Model.supported_deployment_resources_types`。除了 Large Model Deploy 使用案例外，必填。 `prediction_resources` 只能是下列其中之一： ||
| `dedicatedResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DedicatedResources`)`` 專屬於 DeployedModel 且需要更高程度手動設定的資源描述。 |
| `automaticResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutomaticResources`)`` 資源的描述，這些資源在很大程度上由 Agent Platform 決定，且只需要少量額外設定。 |
| `sharedResources` | `string` 要部署至其中的共用 DeploymentResourcePool 資源名稱。格式： `projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `fullFineTunedResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FullFineTunedResources`)`` 選填。完整微調模型的資源。 |

### DedicatedResources

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.MachineSpec`) }, "minReplicaCount": integer, "maxReplicaCount": integer, "requiredReplicaCount": integer, "initialReplicaCount": integer, "autoscalingMetricSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutoscalingMetricSpec`) } ], "spot": boolean, "flexStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FlexStart`) }, "scaleToZeroSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ScaleToZeroSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.MachineSpec`)`` 必填。不可變更。所使用單一機器的規格。 |
| `minReplicaCount` | `integer` 必填。不可變更。一律會部署的機器副本數量下限。此值必須大於或等於 1。若流量增加，可能會動態部署到更多副本；而當流量減少時，部分這些額外副本可能會被釋放。 |
| `maxReplicaCount` | `integer` 不可變更。當對其的流量增加時，可部署的副本數量上限。若請求的值過大，部署會發生錯誤；但若部署成功，則保證能擴充至該數量的副本（除非發生服務中斷）。若流量增加到超過其最大副本數量可處理的範圍，部分流量會被捨棄。若未提供此值，將使用 `min_replica_count` 作為預設值。此欄位的值會影響 Vertex CPU 與 GPU 配額的計費。具體而言，將針對（max_replica_count \* 所選機器類型中的核心數）與（max_replica_count \* 所選機器類型中每個副本的 GPU 數）向您收費。 |
| `requiredReplicaCount` | `integer` 選填。部署成功所需的可用副本數量。僅在需要部分部署/變更時才需要此欄位。若設定，當 available_replica_count 達到 required_replica_count 時，部署/變更作業就會成功，其餘副本將會重試。若未設定，預設 required_replica_count 會是 min_replica_count。 |
| `initialReplicaCount` | `integer` 不可變更。將工作負載從零擴充時，或建立工作負載時，所部署的初始副本數，若 `min_replica_count` = 0。當 `min_replica_count` \> 0（表示未啟用 scale-to-zero 功能）， `initial_replica_count` 不應設定。當 `min_replica_count` = 0（表示已啟用 scale-to-zero 功能）， `initial_replica_count` 應大於零，但不得大於 `max_replica_count`. |
| `autoscalingMetricSpecs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutoscalingMetricSpec`)`` 不可變更。覆寫資源使用率指標（CPU 使用率、加速器的工作週期等）目標值的指標規格（若未設定，預設為 60）。每個指標最多允許一筆項目。如果 `machine_spec.accelerator_count` 高於 0 時，自動調度將根據 CPU 使用率與加速器的工作週期指標，並在其中一個指標超過其目標值時擴充，而當兩個指標都低於其目標值時縮減。這兩個指標的預設目標值均為 60。如果 `machine_spec.accelerator_count` 為 0 時，自動調度將僅根據 CPU 使用率指標，且若未明確設定，預設目標值為 60。例如，在 Online Prediction 的情況下，如果您想將目標 CPU 使用率覆寫為 80，您應設定 `autoscaling_metric_specs.metric_name` 至 `aiplatform.googleapis.com/prediction/online/cpu/utilization` 與 `autoscaling_metric_specs.target` 至 `80`. |
| `spot` | `boolean` 選填。若為 true，將部署工作負載排程於 [Spot VM](https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms). |
| `flexStart` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FlexStart`)`` 選填。不可變更。若已設定，請使用 DWS 資源排程部署工作負載。參考： (<https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler>) |
| `scaleToZeroSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ScaleToZeroSpec`)`` 選填。scale-to-zero 功能的規格。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "multihostGpuNodeCount": integer, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ReservationAffinity`) }, "minGpuDriverVersion": string } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱 [支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱 [支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel` 此欄位為選填，且預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或做為 `WorkerPoolSpec` 此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可附加至機器的加速器類型，依照 `accelerator_count`. |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機型（<https://cloud.google.com/compute/docs/accelerator-optimized-machines>, 可以將具有 N 個 GPU 的機器的 accelerator_count 設為 1 到 N。若 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM 以節省成本。例如，若機器類型為 a3-highgpu-8g（具有 8 個 H100 GPU），可以將 accelerator_count 設為 1 到 8。若 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM 以節省成本。共同排程時，VM 上的 CPU、記憶體與儲存空間會分配給 VM 上的副本。例如，可以預期在 8-GPU VM 中請求 2 個 GPU 的共同排程副本，將獲得該 VM 25% 的 CPU、記憶體與儲存空間。請注意，此功能不相容於 `multihost_gpu_node_count`。設定 multihost_gpu_node_count 時，將不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，請求的加速器會分割成較小的 GPU 分割區。例如，若請求為 8 個 NVIDIA A100 GPU，且 gpu_partition_size="1g.10gb"，服務會建立 8 * 7 = 56 個分割後的 MIG 執行個體。分割區大小必須是請求的加速器所支援的值。請參閱 [Nvidia GPU 分割](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions) 以取得可用的分割區大小。若設定，accelerator_count 應設為 1。|
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 可用的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `multihostGpuNodeCount` | `integer` 選填。不可變更。多主機 GPU 部署中每個複本的節點數。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何取用預留項目的設定。 |
| `minGpuDriverVersion` | `string` 選填。不可變更。此機器所需的最低 GPU 驅動程式版本。例如「535.104.06」。若未指定，底層基礎架構將會使用預設的 GPU 驅動程式版本。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留項目親和性類型。 |
| `key` | `string` 選填。對應至預留資源的標籤鍵。若要依名稱將目標設為 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 作為鍵，並將您的預留項目名稱指定為其值。 |
| `values[]` | `string` 選填。對應至預留資源的標籤值。此必須是預留或預留區塊的完整資源名稱。 |

### AutoscalingMetricSpec

| JSON 表示法 |
|---|
| ``` { "metricName": string, "target": integer, "monitoredResourceLabels": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `metricName` | `string` 必填。資源指標名稱。支援的指標：- 適用於 Online Prediction：- `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` - `aiplatform.googleapis.com/prediction/online/cpu/utilization` - `aiplatform.googleapis.com/prediction/online/request_count` - `pubsub.googleapis.com/subscription/num_undelivered_messages` - `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` - `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` - `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` |
| `target` | `integer` 指定指標的目標資源使用率（百分比，1% - 100%）；一旦實際使用量偏離目標達一定百分比，機器副本就會變更。若未提供，預設值為 60（代表 60%）。 |
| `monitoredResourceLabels` | `map (key: string, value: string)` 選填。作為用於指標篩選之鍵值對的 Cloud Monitoring 受監控資源標籤。請參閱 Cloud Monitoring Labels <https://cloud.google.com/monitoring/api/v3/metric-model#generic-label-info> 包含……清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### MonitoredResourceLabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### FlexStart

| JSON 表示法 |
|---|
| ``` { "maxRuntimeDuration": string } ``` |

| 欄位 ||
|---|---|
| `maxRuntimeDuration` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 部署的最長持續時間為 max_runtime_duration。部署將在該持續時間後終止。max_runtime_duration 最多可設定為 7 天。以秒為單位的持續時間，最多九位小數，結尾為 '`s`」。範例： `"3.5s"`. |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 到 +315,576,000,000（含）之間。附註：這些界限的計算方式為：60 秒/分 \* 60 分/小時 \* 24 小時/日 \* 365.25 日/年 \* 10000 年 |
| `nanos` | `integer` 時間範圍中以奈秒解析度表示、帶正負號的秒數分數。小於一秒的持續時間會以 0 表示 `seconds` 欄位，以及正或負的 `nanos` 欄位。對於一秒或更長的持續時間，非零值用於 `nanos` 欄位必須與該 `seconds` 欄位。必須介於 -999,999,999 到 +999,999,999（含）之間。 |

### ScaleToZeroSpec

| JSON 表示法 |
|---|
| ``` { "minScaleupPeriod": string, "idleScaledownPeriod": string } ``` |

| 欄位 ||
|---|---|
| `minScaleupPeriod` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。在評估流量是否可能縮減之前，部署會先擴增的最短持續時間。 \[MinValue=300\] （5 分鐘） \[MaxValue=28800\] （8 小時）以秒為單位、最多九位小數的持續時間，結尾為 '`s`」。範例： `"3.5s"`. |
| `idleScaledownPeriod` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。縮減至零前無流量的持續時間。 \[MinValue=300\] （5 分鐘） \[MaxValue=28800\] （8 小時）以秒為單位、最多九位小數的持續時間，結尾為 '`s`」。範例： `"3.5s"`. |

### AutomaticResources

| JSON 表示法 |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |

| 欄位 ||
|---|---|
| `minReplicaCount` | `integer` 不可變更。一律部署的副本數量下限。若對其的流量增加，可能會動態部署到更多副本，最多可達 `max_replica_count`，且隨著流量減少，這些額外副本中的部分可能會被釋放。若請求的值過大，部署將會發生錯誤。 |
| `maxReplicaCount` | `integer` 不可變更。當對其流量增加時，可部署的副本數量上限。若請求的值過大，部署將會發生錯誤；但若部署成功，則保證可擴充至該副本數量（除非發生服務中斷）。若流量增加超過其最大副本可處理的範圍，部分流量將會被捨棄。若未提供此值，則假設在大量流量下擴充沒有上限，儘管 Agent Platform 可能無法擴充超過特定副本數。 |

### FullFineTunedResources

| JSON 表示法 |
|---|
| ``` { "deploymentType": enum (`DeploymentType`), "modelInferenceUnitCount": integer } ``` |

| 欄位 ||
|---|---|
| `deploymentType` | ``enum (`DeploymentType`)`` 必填。部署的類型。 |
| `modelInferenceUnitCount` | `integer` 選填。此部署要使用的模型推論單位數量。僅能為 DEPLOYMENT_TYPE_PROD 指定此項。下表列出不同模型類型的模型推論單位數量：\* Gemini 2.5 Flash \* Foundation FMIU：25 \* Expansion FMIU：4 \* Gemini 2.5 Pro \* Foundation FMIU：32 \* Expansion FMIU：16 \* Veo 3.0（未蒸餾） \* Foundation FMIU：63 \* Expansion FMIU：7 \* Veo 3.0（蒸餾） \* Foundation FMIU：30 \* Expansion FMIU：10 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix epoch 1970-01-01T00:00:00Z 起的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含）（其對應於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的非負秒數小數部分。此欄位是持續時間的奈秒部分，並非 seconds 的替代表示。帶有小數的負秒數值，其 nanos 值仍必須為非負，並依時間向前計數。必須介於 0 與 999,999,999 之間（含）。 |

### ExplanationSpec

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationParameters`)`` 必填。用於設定 Model 預測說明的參數。 |
| `metadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationMetadata`)`` 選填。描述用於解釋的 Model 輸入與輸出的中繼資料。 |

### ExplanationParameters

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // Union field `method` can be only one of the following: "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Examples`) } // End of list of possible types for union field `method`. } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 若有填入，會傳回輸出前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的 Models（例如多類別 Models）。設為 -1 時，會傳回所有輸出的說明。 |
| `outputIndices` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 若有填值，僅傳回具有……的歸因 `output_index` 包含於 output_indices。它必須是整數的 ndarray，且形狀與其正在解釋的輸出相同。若未填入，則傳回歸因，針對 `top_k` 輸出的索引。若 top_k 與 output_indices 皆未填入，則傳回輸出的 argmax 索引。僅適用於會預測多個輸出的 Model（例如：會預測多個類別的多類別 Model）。 |
| Union field `method`. `method` 只能是下列其中之一： ||
| `sampledShapleyAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SampledShapleyAttribution`)`` 一種歸因方法，會針對有助於預測標籤的特徵近似 Shapley values。會使用取樣策略來近似該值，而不是考慮所有特徵子集。如需模型詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>. |
| `integratedGradientsAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.IntegratedGradientsAttribution`)`` 一種歸因方法，會利用模型完全可微的結構來計算 Aumann-Shapley 值。詳情請參閱此論文：<https://arxiv.org/abs/1703.01365> |
| `xraiAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.XraiAttribution`)`` 一種歸因方法，會將 Integrated Gradients 歸因重新分配到分割區域，並利用模型完全可微的結構。如需更多詳細資訊，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然影像上的表現較好，例如房屋或動物的圖片。若影像是在人工環境中拍攝，例如實驗室或生產線，或來自診斷設備，例如 X 光或品質控制攝影機，請改用 Integrated Gradients。 |
| `examples` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Examples`)`` 會從提供的資料集傳回最近鄰的範例式說明。 |

### SampledShapleyAttribution

| JSON 表示法 |
|---|
| ``` { "pathCount": integer } ``` |

| 欄位 ||
|---|---|
| `pathCount` | `integer` 必填。近似 Shapley 值時要考慮的特徵排列數。其值的有效範圍為 \[1, 50\]，包含在內。|

### IntegratedGradientsAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。用於近似路徑積分的步數。建議起始值為 50，並逐漸增加，直到 sum to diff 屬性落在所需的誤差範圍內。其值的有效範圍為 \[1, 100\]，包含在內。|
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用時，會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資料，請參閱此論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`)`` 使用模糊基準的 IG 設定。啟用時，會建立從最大模糊影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機，來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### SmoothGradConfig

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // Union field `GradientNoiseSigma` can be only one of the following: "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureNoiseSigma`) } // End of list of possible types for union field `GradientNoiseSigma`. } ``` |

| 欄位 ||
|---|---|
| `noisySampleCount` | `integer` 要用於近似計算的梯度樣本數。此數值越高，梯度越準確，但執行階段複雜度也會依此因數增加。其值的有效範圍為 \[1, 50\]。預設為 3。 |
| Union field `GradientNoiseSigma`。代表高斯核的標準差，此標準差將用於在計算梯度之前對插值輸入加入雜訊。 `GradientNoiseSigma` 只能是下列其中之一： ||
| `noiseSigma` | `number` 這是單一 float 值，會用來將雜訊加入所有特徵。當所有特徵都正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\], \[-1, 1\] 或 z-scoring，其中特徵會經過正規化，使其平均值為 0、變異數為 1。進一步瞭解 [正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設為 0.1。如果各特徵的分布不同，請設定 `feature_noise_sigma` 改為針對每個特徵。 |
| `featureNoiseSigma` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureNoiseSigma`)`` 這類似於 `noise_sigma`，但提供額外的彈性。可為每個特徵提供個別的 noise sigma，這在其分佈不同時很有用。未設定的特徵不會加入雜訊。如果此欄位未設定， `noise_sigma` 將用於所有功能。 |

### FeatureNoiseSigma

| JSON 表示法 |
|---|
| ``` { "noiseSigma": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NoiseSigmaForFeature`) } ] } ``` |

| 欄位 ||
|---|---|
| `noiseSigma[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NoiseSigmaForFeature`)`` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。|

### NoiseSigmaForFeature

| JSON 表示法 |
|---|
| ``` { "name": string, "sigma": number } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 提供 noise sigma 的輸入特徵名稱。這些特徵定義於 `explanation metadata inputs`. |
| `sigma` | `number` 這代表 Gaussian 核心的標準差，該核心將用於在計算梯度前對特徵加入雜訊。類似於 `noise_sigma` 但代表加入目前特徵的雜訊。預設為 0.1。 |

### BlurBaselineConfig

| JSON 表示法 |
|---|
| ``` { "maxBlurSigma": number } ``` |

| 欄位 ||
|---|---|
| `maxBlurSigma` | `number` 模糊基準所用模糊核的標準差。高度與寬度維度會使用相同的模糊參數。若未設定，此方法會預設為零基準（亦即影像中的黑色）。 |

### XraiAttribution

| JSON 表示法 |
|---|
| ``` { "stepCount": integer, "smoothGradConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`) }, "blurBaselineConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`) } } ``` |

| 欄位 ||
|---|---|
| `stepCount` | `integer` 必填。用於近似路徑積分的步數。建議的起始值為 50，並逐漸增加，直到在所需誤差範圍內滿足 sum to diff 屬性。其有效值範圍為 \[1, 100\]，包含在內。|
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用時，會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如需更多詳細資料，請參閱此論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`)`` XRAI 搭配模糊基準的設定。啟用時，會建立從最大模糊影像到輸入影像的線性路徑。使用模糊基準而非零（黑色影像）的動機，來自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### 範例

| JSON 表示法 |
|---|
| ``` { "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`) }, "neighborCount": integer, // Union field `source` can be only one of the following: "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExampleGcsSource`) } // End of list of possible types for union field `source`. // Union field `config` can be only one of the following: "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Presets`) } // End of list of possible types for union field `config`. } ``` |

| 欄位 ||
|---|---|
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`)`` 包含要為近似最近鄰搜尋建立索引之執行個體的 Cloud Storage 位置。 |
| `neighborCount` | `integer` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`. `source` 只能是下列其中之一： ||
| `exampleGcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExampleGcsSource`)`` Cloud Storage 輸入執行個體。 |
| Union field `config`. `config` 只能是下列其中之一： ||
| `nearestNeighborSearchConfig` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 所產生索引的完整設定，其語意等同於 `metadata` 且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Presets`)`` 簡化的預設配置，會根據所需的查詢速度與精確度取捨及模態，自動設定配置值。 |

### ExampleGcsSource

| JSON 表示法 |
|---|
| ``` { "dataFormat": enum (`DataFormat`), "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`) } } ``` |

| 欄位 ||
|---|---|
| `dataFormat` | ``enum (`DataFormat`)`` 提供執行個體所用的格式；若未指定，假設為 JSONL 格式。目前僅支援 JSONL 格式。 |
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`)`` 輸入執行個體的 Cloud Storage 位置。 |

### GcsSource

| JSON 表示法 |
|---|
| ``` { "uris": [ string ] } ``` |

| 欄位 ||
|---|---|
| `uris[]` | `string` 必填。輸入檔案的 Google Cloud Storage URI(-s)。可包含萬用字元。如需萬用字元的詳細資訊，請參閱 <https://cloud.google.com/storage/docs/wildcards>. |

### Value

| JSON 表示法 |
|---|
| ``` { // Union field `kind` can be only one of the following: "nullValue": null, "numberValue": number, "stringValue": string, "boolValue": boolean, "structValue": { object }, "listValue": array // End of list of possible types for union field `kind`. } ``` |

| 欄位 ||
|---|---|
| Union field `kind`。值的種類。 `kind` 只能是下列其中之一： ||
| `nullValue` | `null` 代表 JSON `null`. |
| `numberValue` | `number` 代表 JSON 數字。不得為 `NaN`, `Infinity` 或 `-Infinity`，因為 JSON 不支援這些項目。這也無法表示大型 Int64 值，因為 JSON 格式的數字類型通常不支援這些值。 |
| `stringValue` | `string` 代表 JSON 字串。 |
| `boolValue` | `boolean` 代表 JSON 布林值（`true` 或 `false` JSON 中的常值）。 |
| `structValue` | ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 代表 JSON 物件。 |
| `listValue` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 代表 JSON 陣列。 |

### Struct

| JSON 表示法 |
|---|
| ``` { "fields": { string: value, ... } } ``` |

| 欄位 ||
|---|---|
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態型別值的無序映射。物件包含一列 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |

### FieldsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": value } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` |

### ListValue

| JSON 表示法 |
|---|
| ``` { "values": [ value ] } ``` |

| 欄位 ||
|---|---|
| `values[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 動態型別值的重複欄位。 |

### Presets

| JSON 表示法 |
|---|
| ``` { "modality": enum (`Modality`), // Union field `_query` can be only one of the following: "query": enum (`Query`) // End of list of possible types for union field `_query`. } ``` |

| 欄位 ||
|---|---|
| `modality` | ``enum (`Modality`)`` 所上傳模型的模態，會自動為底層的範例索引與查詢設定距離量測與特徵正規化。若您的模型未完全符合其中一種類型，可以選擇最接近的類型。 |
| Union field `_query`. `_query` 只能是下列其中之一： ||
| `query` | ``enum (`Query`)`` 預設選項，用於控制查詢範例時速度與精確度取捨的參數。若省略，預設為 `PRECISE`. |

### ExplanationMetadata

| JSON 表示法 |
|---|
| ``` { "inputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.InputMetadata`) }, ... }, "outputs": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.OutputMetadata`) }, ... }, "featureAttributionsSchemaUri": string, "latentSpaceSource": string } ``` |

| 欄位 ||
|---|---|
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.InputMetadata`))`` 必填。從特徵名稱到特徵輸入中繼資料的對應。鍵是特徵的名稱。值是特徵的規格。空的 InputMetadata 是有效的。它描述一個文字特徵，其名稱在 `ExplanationMetadata.inputs`。空白特徵的基準值由 Agent Platform 選擇。對於 Agent Platform 提供的 TensorFlow 映像，鍵可以是該特徵的任何易記名稱。一旦指定， `featureAttributions` 會以此鍵作為索引鍵（若未與其他特徵分組）。對於自訂圖片，此鍵必須與……中的鍵相符 `instance`。包含……清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.OutputMetadata`))`` 必填。從輸出名稱到輸出中繼資料的對應。對於 Agent Platform 提供的 Tensorflow 映像，鍵可以是任何使用者定義且由任意 UTF-8 字元組成的字串。對於自訂映像，鍵是預測中要解釋的輸出欄位名稱。目前僅允許一個鍵。一個包含下列清單的物件 `"key": value` 配對。範例： `{ "name": "wrench", "mass": "1.3kg", "count": "3" }`. |
| `featureAttributionsSchemaUri` | `string` 指向儲存在 Google Cloud Storage 上的 YAML 檔案，該檔案描述……的格式 `feature attributions`. 結構定義為 OpenAPI 3.0.2 [結構描述物件](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.2.md#schemaObject)AutoML 表格模型一律會由 Agent Platform 填入此欄位。注意：輸出時提供的 URI 可能與輸入時提供的 URI 不同，包括 URI scheme 在內。輸出 URI 將指向使用者僅具有讀取存取權的位置。 |
| `latentSpaceSource` | `string` 要為以範例為基礎的說明產生 embeddings 的來源名稱。 |

### InputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.InputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.InputMetadata`)`` |

### InputMetadata

| JSON 表示法 |
|---|
| ``` { "inputBaselines": [ value ], "inputTensorName": string, "encoding": enum (`Encoding`), "modality": string, "featureValueDomain": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureValueDomain`) }, "indicesTensorName": string, "denseShapeTensorName": string, "indexFeatureMapping": [ string ], "encodedTensorName": string, "encodedBaselines": [ value ], "visualization": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Visualization`) }, "groupName": string } ``` |

| 欄位 ||
|---|---|
| `inputBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 此功能的基準輸入。如果未指定基準，Agent Platform 會為此功能選擇基準。如果指定多個基準，Agent Platform 會傳回跨這些基準的平均歸因，於 `Attribution.feature_attributions`。對於 Agent Platform 提供的 Tensorflow 映像（1.x 和 2.x 兩者），每個 baseline 的 shape 必須符合輸入 tensor 的 shape。若提供純量，我們會廣播成與輸入 tensor 相同的 shape。對於自訂映像，baselines 的元素格式必須與特徵在……中的輸入相同 `instance`\[\]。任何單一執行個體的結構定義可經由 Endpoint 的 DeployedModels 的 `Model's` `PredictSchemata's` `instance_schema_uri`. |
| `inputTensorName` | `string` 此特徵的輸入張量名稱。必填，且僅適用於 Agent Platform 提供的 TensorFlow 映像檔。 |
| `encoding` | ``enum (`Encoding`)`` 定義特徵如何編碼至輸入張量。預設為 IDENTITY。 |
| `modality` | `string` 特徵的模態。有效值為：numeric、image。預設為 numeric。 |
| `featureValueDomain` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureValueDomain`)`` 輸入特徵值的定義域詳細資料。例如最小值/最大值、原始平均值，或正規化後的標準差。 |
| `indicesTensorName` | `string` 指定輸入張量值的索引。當輸入張量為稀疏表示法時，此項為必填。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `denseShapeTensorName` | `string` 若輸入為稀疏表示法，指定輸入值的形狀。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `indexFeatureMapping[]` | `string` 輸入 tensor 中每個索引的特徵名稱清單。必填，當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR。 |
| `encodedTensorName` | `string` 編碼後的張量是輸入張量的轉換。若選擇時必須提供 `Integrated Gradients attribution` 或 `XRAI attribution` 且輸入張量不可微。若輸入張量是透過查閱表編碼，則會產生編碼後的張量。 |
| `encodedBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準值清單。每個基準值的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播成與編碼張量相同的形狀。 |
| `visualization` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Visualization`)`` 用於圖片說明的視覺化設定。 |
| `groupName` | `string` 輸入所屬群組的名稱。在計算歸因時，具有相同群組名稱的特徵會視為同一個特徵。群組在一起的特徵在值上可以有不同的形狀。若提供，將會有單一歸因產生於 `Attribution.feature_attributions`，以群組名稱為鍵。 |

### FeatureValueDomain

| JSON 表示法 |
|---|
| ``` { "minValue": number, "maxValue": number, "originalMean": number, "originalStddev": number } ``` |

| 欄位 ||
|---|---|
| `minValue` | `number` 此功能允許的最小值。 |
| `maxValue` | `number` 此功能允許的最大值。 |
| `originalMean` | `number` 如果此輸入特徵已正規化為平均值 0，則 original_mean 會指定正規化前領域的平均值。 |
| `originalStddev` | `number` 如果此輸入特徵已正規化為標準差 1.0，則 original_stddev 會指定正規化前領域的標準差。 |

### Visualization

| JSON 表示法 |
|---|
| ``` { "type": enum (`Type`), "polarity": enum (`Polarity`), "colorMap": enum (`ColorMap`), "clipPercentUpperbound": number, "clipPercentLowerbound": number, "overlayType": enum (`OverlayType`) } ``` |

| 欄位 ||
|---|---|
| `type` | ``enum (`Type`)`` 圖片視覺化的類型。僅適用於 `Integrated Gradients attribution`。OUTLINES 會顯示歸因區域，而 PIXELS 會顯示逐像素歸因。預設為 OUTLINES。 |
| `polarity` | ``enum (`Polarity`)`` 是否僅醒目顯示具正向貢獻、負向貢獻或兩者的像素。預設為 POSITIVE。 |
| `colorMap` | ``enum (`ColorMap`)`` 用於醒目提示區域的配色方案。預設為 PINK_GREEN，用於 `Integrated Gradients attribution`，其會以綠色顯示正向歸因，並以粉紅色顯示負向歸因。預設為 VIRIDIS，用於 `XRAI attribution`，其會以黃色標示影響最大的區域，並以藍色標示影響最小的區域。 |
| `clipPercentUpperbound` | `number` 從醒目顯示區域中排除高於指定百分位數的歸因。同時使用 clip_percent_upperbound 與 clip_percent_lowerbound 有助於濾除雜訊，並讓強烈歸因的區域更容易看出。預設值為 99.9。 |
| `clipPercentLowerbound` | `number` 從醒目顯示區域排除低於指定百分位數的歸因。預設為 62。 |
| `overlayType` | ``enum (`OverlayType`)`` 原始影像在視覺化中的顯示方式。如果原始影像導致視覺化難以檢視，調整疊加層有助於提高視覺清晰度。預設為 NONE。 |

### OutputsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.OutputMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.OutputMetadata`)`` |

### OutputMetadata

| JSON 表示法 |
|---|
| ``` { "outputTensorName": string, // Union field `display_name_mapping` can be only one of the following: "indexDisplayNameMapping": value, "displayNameMappingKey": string // End of list of possible types for union field `display_name_mapping`. } ``` |

| 欄位 ||
|---|---|
| `outputTensorName` | `string` 輸出張量的名稱。必填，且僅適用於 Agent Platform 提供的 TensorFlow 映像。 |
| Union field `display_name_mapping`。定義如何對應 `Attribution.output_index` 至 `Attribution.output_display_name`。若這些欄位皆未指定， `Attribution.output_display_name` 不會填入。 `display_name_mapping` 只能是下列其中之一： ||
| `indexDisplayNameMapping` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 索引與顯示名稱之間的靜態對應。若輸出是確定性的 n 維陣列，例如多分類 Model 中依預先定義順序排列的所有類別分數清單，請使用此項。若輸出為非確定性，例如 Model 產生 top-k 類別，或依值排序輸出，則不可行。值的形狀必須是字串的 n 維陣列。維度數量必須與要說明的輸出之維度數量相符。此 `Attribution.output_display_name` 會藉由在對應中定位來填入，使用 `Attribution.output_index`. |
| `displayNameMappingKey` | `string` 在 prediction 中指定欄位名稱，以尋找顯示名稱。若 prediction 包含 outputs 的顯示名稱，請使用此項。prediction 中的顯示名稱必須與 outputs 具有相同的形狀，以便可由 `Attribution.output_index` 用於特定輸出。 |

### PrivateEndpoints

| JSON 表示法 |
|---|
| ``` { "predictHttpUri": string, "explainHttpUri": string, "healthHttpUri": string, "serviceAttachment": string } ``` |

| 欄位 ||
|---|---|
| `predictHttpUri` | `string` 僅供輸出。傳送預測請求的 Http(s) 路徑。 |
| `explainHttpUri` | `string` 僅供輸出。傳送解譯請求的 Http(s) 路徑。 |
| `healthHttpUri` | `string` 僅供輸出。用於傳送健康檢查請求的 Http(s) 路徑。 |
| `serviceAttachment` | `string` 僅供輸出。service attachment 資源的名稱。若已啟用 private service connect，則會填入此欄位。 |

### FasterDeploymentConfig

| JSON 表示法 |
|---|
| ``` { "fastTryoutEnabled": boolean } ``` |

| 欄位 ||
|---|---|
| `fastTryoutEnabled` | `boolean` 若為 true，為此已部署模型啟用快速試用功能。 |

### RolloutOptions

| JSON 表示法 |
|---|
| ``` { "previousDeployedModel": string, "revisionNumber": integer, // Union field `max_unavailable` can be only one of the following: "maxUnavailableReplicas": integer, "maxUnavailablePercentage": integer // End of list of possible types for union field `max_unavailable`. // Union field `max_surge` can be only one of the following: "maxSurgeReplicas": integer, "maxSurgePercentage": integer // End of list of possible types for union field `max_surge`. } ``` |

| 欄位 ||
|---|---|
| `previousDeployedModel` | `string` 此部署應取代的 DeployedModel ID。 |
| `revisionNumber` | `integer` 僅供輸出。唯讀。修訂版本號碼會決定同一 rollout 中 DeployedModels 的相對優先順序。具有最大修訂版本號碼的 DeployedModel 會指定部署的預期狀態。 |
| Union field `max_unavailable`。設定在輪流部署期間允許多少個副本無法使用。 `max_unavailable` 只能是下列其中之一： ||
| `maxUnavailableReplicas` | `integer` 允許不可用的複本絕對數量。 |
| `maxUnavailablePercentage` | `integer` 允許不可用的副本百分比。對於自動擴縮部署，這是指目標副本數。 |
| Union field `max_surge`。設定在輪流部署期間可佈建多少個額外複本。 `max_surge` 只能是下列其中之一： ||
| `maxSurgeReplicas` | `integer` 允許的額外副本絕對數量。|
| `maxSurgePercentage` | `integer` 允許的額外複本百分比。對於自動調度部署，這是指目標複本計數。 |

### Status

| JSON 表示法 |
|---|
| ``` { "message": string, "lastUpdateTime": string, "availableReplicaCount": integer } ``` |

| 欄位 ||
|---|---|
| `message` | `string` 僅供輸出。最新已部署模型的狀態訊息（若有）。 |
| `lastUpdateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。狀態最後更新時的時間戳記。使用 RFC 3339，產生的輸出一律會進行 Z 正規化，並使用 0、3、6 或 9 位小數。也接受「Z」以外的偏移量。範例： `"2014-10-02T15:01:23Z"`, `"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`. |
| `availableReplicaCount` | `integer` 僅供輸出。已部署模型的可用副本數量。 |

### SystemLabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### SpeculativeDecodingSpec

| JSON 表示法 |
|---|
| ``` { "speculativeTokenCount": integer, // Union field `speculation` can be only one of the following: "draftModelSpeculation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DraftModelSpeculation`) }, "ngramSpeculation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NgramSpeculation`) } // End of list of possible types for union field `speculation`. } ``` |

| 欄位 ||
|---|---|
| `speculativeTokenCount` | `integer` 每一步要生成的推測 tokens 數量。 |
| Union field `speculation`。要使用的推測方法類型。 `speculation` 只能是下列其中之一： ||
| `draftModelSpeculation` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DraftModelSpeculation`)`` 草稿模型推測。 |
| `ngramSpeculation` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NgramSpeculation`)`` N-Gram 推測。 |

### DraftModelSpeculation

| JSON 表示法 |
|---|
| ``` { "draftModel": string } ``` |

| 欄位 ||
|---|---|
| `draftModel` | `string` 必填。草稿模型的資源名稱。 |

### NgramSpeculation

| JSON 表示法 |
|---|
| ``` { "ngramSize": integer } ``` |

| 欄位 ||
|---|---|
| `ngramSize` | `integer` 用作 ngram 以搜尋／比對先前提示詞序列的最後 N 個輸入 token 數量。這等於 N-Gram 中的 N。若未指定，預設值為 3。 |

### TrafficSplitEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": integer } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `integer` |

### LabelsEntry

| JSON 表示法 |
|---|
| ``` { "key": string, "value": string } ``` |

| 欄位 ||
|---|---|
| `key` | `string` |
| `value` | `string` |

### EncryptionSpec

| JSON 表示法 |
|---|
| ``` { "kmsKeyName": string } ``` |

| 欄位 ||
|---|---|
| `kmsKeyName` | `string` 必填。用來保護資源之 Cloud KMS 金鑰的資源名稱。Cloud KMS 金鑰必須與資源位於相同區域。其格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |

### PrivateServiceConnectConfig

| JSON 表示法 |
|---|
| ``` { "enablePrivateServiceConnect": boolean, "projectAllowlist": [ string ], "pscAutomationConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PSCAutomationConfig`) } ], "enableSecurePrivateServiceConnect": boolean, "serviceAttachment": string } ``` |

| 欄位 ||
|---|---|
| `enablePrivateServiceConnect` | `boolean` 必填。若為 true，透過 private service connect 公開 IndexEndpoint。 |
| `projectAllowlist[]` | `string` 專案清單，轉送規則會從這些專案將目標指向服務連結。 |
| `pscAutomationConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PSCAutomationConfig`)`` 選填。將建立 PSC 端點的專案與網路清單。此欄位僅供 Online Inference(Prediction) 使用。 |
| `enableSecurePrivateServiceConnect` | `boolean` 選填。若設為 true，則啟用搭配 IAM 授權的安全 private service connect。否則，private service connect 將在未授權的情況下執行。請注意，若啟用授權，延遲會略微增加。 |
| `serviceAttachment` | `string` 僅供輸出。所產生 service attachment 資源的名稱。僅當端點以 PrivateServiceConnect 部署時，才會填入此值。 |

### PSCAutomationConfig

| JSON 表示法 |
|---|
| ``` { "projectId": string, "network": string, "ipAddress": string, "forwardingRule": string, "state": enum (`PSCAutomationState`), "errorMessage": string } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。用於建立轉送規則的專案 ID。 |
| `network` | `string` 必填。Google Compute Engine 的完整名稱 [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks). [格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/get): `projects/{project}/global/networks/{network}`. |
| `ipAddress` | `string` 僅供輸出。由 PSC 服務自動化建立的 IP 位址規則。 |
| `forwardingRule` | `string` 僅供輸出。由 PSC 服務自動化建立的轉送規則。 |
| `state` | ``enum (`PSCAutomationState`)`` 僅供輸出。PSC 服務自動化的狀態。 |
| `errorMessage` | `string` 僅供輸出。若 PSC 服務自動化失敗時的錯誤訊息。 |

### PredictRequestResponseLoggingConfig

| JSON 表示法 |
|---|
| ``` { "enabled": boolean, "samplingRate": number, "errorSamplingRate": number, "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BigQueryDestination`) }, "requestResponseLoggingSchemaVersion": string, "enableOtelLogging": boolean } ``` |

| 欄位 ||
|---|---|
| `enabled` | `boolean` 是否啟用記錄。|
| `samplingRate` | `number` 要記錄的請求百分比，以 range(0,1] 中的分數表示。 |
| `errorSamplingRate` | `number` 選填。要記錄的失敗請求百分比，以範圍內的分數表示 \[0,1\]。只會記錄非暫時性錯誤（目前 `500/Internal` 錯誤)。|
| `bigqueryDestination` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BigQueryDestination`)`` 用於日誌記錄的 BigQuery 資料表。若僅提供專案，則會建立新的資料集，名稱為 `logging_<endpoint-display-name>_<endpoint-id>` 其中將使其與 BigQuery-dataset-name 相容（例如大多數特殊字元會變成底線）。若未提供資料表名稱，將建立新的資料表，名稱為 `request_response_logging` |
| `requestResponseLoggingSchemaVersion` | `string` 僅供輸出。用於請求回應記錄建立 BigQuery 資料表時所使用的結構定義版本。版本為「v1」和「v2」。目前的預設版本為「v1」。 |
| `enableOtelLogging` | `boolean` 此欄位用於大型模型。若為 true，除了原始大型模型日誌外，日誌將轉換為 OTel schema 格式，並儲存於 otel_log 欄位。預設值為 false。 |

### BigQueryDestination

| JSON 表示法 |
|---|
| ``` { "outputUri": string } ``` |

| 欄位 ||
|---|---|
| `outputUri` | `string` 必填。指向專案或資料表的 BigQuery URI，長度最多 2000 個字元。僅指定專案時，會建立資料集和資料表。指定完整資料表參照時，資料集必須存在，且資料表不得存在。可接受的格式：- BigQuery 路徑。例如： `bq://projectId` 或 `bq://projectId.bqDatasetId` 或 `bq://projectId.bqDatasetId.bqTableId`. |

### ClientConnectionConfig

| JSON 表示法 |
|---|
| ``` { "inferenceTimeout": string } ``` |

| 欄位 ||
|---|---|
| `inferenceTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 可自訂的線上預測請求逾時。以秒為單位、最多九位小數的持續時間，結尾為 '`s`」。範例： `"3.5s"`. |

### GenAiAdvancedFeaturesConfig

| JSON 表示法 |
|---|
| ``` { "ragConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RagConfig`) } } ``` |

| 欄位 ||
|---|---|
| `ragConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RagConfig`)`` 檢索增強生成功能的設定。|

### RagConfig

| JSON 表示法 |
|---|
| ``` { "enableRag": boolean } ``` |

| 欄位 ||
|---|---|
| `enableRag` | `boolean` 若為 true，請在 ChatCompletion 請求中啟用檢索增強生成。啟用後，該端點將識別為 GenAI 端點，並將使用 Arthedain router。 |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌