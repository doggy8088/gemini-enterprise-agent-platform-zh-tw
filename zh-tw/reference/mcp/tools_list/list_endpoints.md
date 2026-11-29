---
title: "MCP 工具參考：aiplatform.googleapis.com"
original_title: "MCP Tools Reference: aiplatform.googleapis.com"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/list_endpoints"
lastmod: "2026-07-30T18:17:57+00:00"
---

# MCP 工具參考：aiplatform.googleapis.com

## Tool: `list_endpoints`

列出指定 Google Cloud 位置中的所有服務中 Endpoint。使用此工具探索現有的代管資源，或避免建立重複的端點。格式：'projects/{project_id}/locations/{region}'。重要：{region} 請使用目前上下文視窗中指定的區域。如果未指定區域，請提示使用者提供一個區域。請勿使用 'global'。

下列範例示範如何使用 `curl` 呼叫 `list_endpoints` MCP 工具。

| Curl 請求 |
|---|
| ```bash curl --location 'https://aiplatform.googleapis.com/mcp/generate' \ --header 'content-type: application/json' \ --header 'accept: application/json, text/event-stream' \ --data '{ "method": "tools/call", "params": { "name": "list_endpoints", "arguments": { // provide these details according to the tool's MCP specification } }, "jsonrpc": "2.0", "id": 1 }' ``` |

## 輸入結構描述

`EndpointService.ListEndpoints` 的請求訊息。

### ListEndpointsRequest

| JSON 表示法 |
|---|
| ``` { "parent": string, "filter": string, "pageSize": integer, "pageToken": string, "readMask": string, "gdcZone": string } ``` |

| 欄位 ||
|---|---|
| `parent` | `string` 必填。要從中列出 Endpoint 的位置資源名稱。格式：`projects/{project}/locations/{location}` |
| `filter` | `string` 選填。用於篩選請求結果的運算式。欄位名稱同時支援 snake_case 與 camelCase。- `endpoint` 支援 = 與 !=。`endpoint` 代表 Endpoint ID，也就是 Endpoint `resource name` 的最後一段。- `display_name` 支援 = 與 !=。- `labels` 支援一般對應函式，也就是：- `labels.key=value` - key:value 相等 - `labels.key:*` 或 `labels:key` - key 存在與否 - 含有空格的鍵必須加上引號。`labels."a key"`。- `base_model_name` 僅支援 =。部分範例：- `endpoint=1` - `displayName="myDisplayName"` - `labels.myKey="myValue"` - `baseModelName="text-bison"` |
| `pageSize` | `integer` 選填。標準清單頁面大小。 |
| `pageToken` | `string` 選填。標準清單頁面 token。通常透過前一次 `EndpointService.ListEndpoints` 呼叫的 `ListEndpointsResponse.next_page_token` 取得。 |
| `readMask` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#field-mask` format)`` 選填。指定要讀取哪些欄位的遮罩。這是以逗號分隔的欄位完整名稱清單。範例：`"user.displayName,photo"`. |
| `gdcZone` | `string` 選填。設定用於線上預測的 Google Distributed Cloud（GDC）環境。只有在 Endpoint 要部署於 GDC 環境時，才設定此欄位。 |

### FieldMask

| JSON 表示法 |
|---|
| ``` { "paths": [ string ] } ``` |

| 欄位 ||
|---|---|
| `paths[]` | `string` 欄位遮罩路徑的集合。 |

## 輸出結構描述

`EndpointService.ListEndpoints` 的回應訊息。

### ListEndpointsResponse

| JSON 表示法 |
|---|
| ``` { "endpoints": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Endpoint`) } ], "nextPageToken": string } ``` |

| 欄位 ||
|---|---|
| `endpoints[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Endpoint`)`` 所要求頁面中的 Endpoint 清單。 |
| `nextPageToken` | `string` 用來擷取下一頁結果的 token。請傳遞至 `ListEndpointsRequest.page_token` 以取得該頁。 |

### Endpoint

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "deployedModels": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel`) } ], "trafficSplit": { string: integer, ... }, "etag": string, "labels": { string: string, ... }, "createTime": string, "updateTime": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`) }, "network": string, "enablePrivateServiceConnect": boolean, "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateServiceConnectConfig`) }, "modelDeploymentMonitoringJob": string, "predictRequestResponseLoggingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PredictRequestResponseLoggingConfig`) }, "dedicatedEndpointEnabled": boolean, "dedicatedEndpointDns": string, "clientConnectionConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ClientConnectionConfig`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean, "genAiAdvancedFeaturesConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GenAiAdvancedFeaturesConfig`) } } ``` |

| 欄位 ||
|---|---|
| `name` | `string` 識別碼。Endpoint 的資源名稱。 |
| `displayName` | `string` 必填。Endpoint 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。 |
| `description` | `string` Endpoint 的說明。 |
| `deployedModels[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel`)`` 僅供輸出。此 Endpoint 中已部署的模型。如要新增或移除 DeployedModel，請分別使用 `EndpointService.DeployModel` 和 `EndpointService.UndeployModel`。 |
| `trafficSplit` | `map (key: string, value: integer)` 從 DeployedModel 的 ID 對應至應轉送給該 DeployedModel 的 Endpoint 流量百分比。如果 DeployedModel 的 ID 未列於此對應表中，該模型不會收到流量。流量百分比值的總和必須為 100；如果 Endpoint 目前不接受任何流量，對應表必須為空。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `etag` | `string` 用於執行一致的讀取-修改-寫入更新。如果未設定，將進行盲目「覆寫」更新。 |
| `labels` | `map (key: string, value: string)` 含有使用者定義中繼資料的標籤，用於整理您的 Endpoint。標籤索引鍵與值的長度不得超過 64 個字元（Unicode 碼位），只能包含小寫字母、數字字元、底線和連字號。允許使用國際字元。如要進一步瞭解標籤與範例，請參閱 <https://goo.gl/xmQnxf>。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 的建立時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `updateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Endpoint 上次更新的時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `encryptionSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.EncryptionSpec`)`` 客戶管理的 Endpoint 加密金鑰規格。如果設定此欄位，此 Endpoint 及其所有子資源都會由此金鑰保護。 |
| `network` | `string` 選填。Google Compute Engine [網路](https://cloud.google.com//compute/docs/networks-and-firewalls#networks)，Endpoint 應與其對接。必須已為該網路設定私人服務存取權。如果未指定，Endpoint 不會與任何網路對接。`network` 或 `enable_private_service_connect` 這兩個欄位只能設定其中一個。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`。其中 `{project}` 是專案編號，例如 `12345`，`{network}` 是網路名稱。 |
| `enablePrivateServiceConnect (deprecated)` | `boolean` > [!WARNING] > 此項目已淘汰！已淘汰：如果為 true，Endpoint 會透過私人服務連線公開。`network` 或 `enable_private_service_connect` 這兩個欄位只能設定其中一個。 |
| `privateServiceConnectConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateServiceConnectConfig`)`` 選填。私人服務連線的設定。`network` 和 `private_service_connect_config` 互斥。 |
| `modelDeploymentMonitoringJob` | `string` 僅供輸出。與此 Endpoint 相關聯的模型監控工作資源名稱（如果已透過 `JobService.CreateModelDeploymentMonitoringJob` 啟用監控）。格式：`projects/{project}/locations/{location}/modelDeploymentMonitoringJobs/{model_deployment_monitoring_job}` |
| `predictRequestResponseLoggingConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PredictRequestResponseLoggingConfig`)`` 設定線上預測的請求-回應記錄。 |
| `dedicatedEndpointEnabled` | `boolean` 如果為 true，Endpoint 會透過專用 DNS \[Endpoint.dedicated_endpoint_dns\] 公開。您對專用 DNS 的請求會與其他使用者的流量隔離，並具有更佳的效能與可靠性。注意：啟用專用 Endpoint 後，您將無法再向共用 DNS {region}-aiplatform.googleapis.com 傳送請求。此限制不久後將會移除。 |
| `dedicatedEndpointDns` | `string` 僅供輸出。專用 Endpoint 的 DNS。只有在 dedicated_endpoint_enabled 為 true 時才會填入。視啟用的功能而定，uid 可能是隨機數字或字串。例如，如果啟用了 fast_tryout，uid 會是 fasttryout。格式：`https://{endpoint_id}.{region}-{uid}.prediction.vertexai.goog`。 |
| `clientConnectionConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ClientConnectionConfig`)`` 套用至 Endpoint 以進行線上預測的設定。 |
| `satisfiesPzs` | `boolean` 僅供輸出。保留供日後使用。 |
| `satisfiesPzi` | `boolean` 僅供輸出。保留供日後使用。 |
| `genAiAdvancedFeaturesConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GenAiAdvancedFeaturesConfig`)`` 選填。GenAiAdvancedFeatures 的設定。如果 Endpoint 正在為 GenAI 模型提供服務，可以設定進階功能，例如原生 RAG 整合。目前僅支援 Model Garden 模型。 |

### DeployedModel

| JSON 表示法 |
|---|
| ``` { "id": string, "model": string, "gdcConnectedModel": string, "modelVersionId": string, "displayName": string, "createTime": string, "explanationSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationSpec`) }, "disableExplanations": boolean, "serviceAccount": string, "enableContainerLogging": boolean, "disableContainerLogging": boolean, "enableAccessLogging": boolean, "privateEndpoints": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateEndpoints`) }, "fasterDeploymentConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FasterDeploymentConfig`) }, "rolloutOptions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RolloutOptions`) }, "status": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Status`) }, "systemLabels": { string: string, ... }, "checkpointId": string, "speculativeDecodingSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SpeculativeDecodingSpec`) }, // Union field `prediction_resources` can be only one of the following: "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DedicatedResources`) }, "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutomaticResources`) }, "sharedResources": string, "fullFineTunedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FullFineTunedResources`) } // End of list of possible types for union field `prediction_resources`. } ``` |

| 欄位 ||
|---|---|
| `id` | `string` 不可變更。DeployedModel 的 ID。如果在部署時未提供，Agent Platform 會為此 ID 產生一個值。此值應為 1-10 個字元，有效字元為 `/[0-9]/`。 |
| `model` | `string` 此部署所屬模型的資源名稱。請注意，模型可能位於與 DeployedModel 的 Endpoint 不同的位置。資源名稱可能包含版本 ID 或版本別名，以指定版本。例如：`projects/{project}/locations/{location}/models/{model}@2` 或 `projects/{project}/locations/{location}/models/{model}@golden`；如果未指定版本，系統會部署預設版本。 |
| `gdcConnectedModel` | `string` GDC 預先訓練／Gemini 模型名稱。模型名稱是純模型名稱，例如 gemini-1.5-flash-002。 |
| `modelVersionId` | `string` 僅供輸出。已部署模型的版本 ID。 |
| `displayName` | `string` DeployedModel 的顯示名稱。如果在建立時未提供，系統會使用模型的 display_name。 |
| `createTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 DeployedModel 的建立時間戳記。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `explanationSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationSpec`)`` 此 DeployedModel 的解釋設定。使用 `EndpointService.DeployModel` 部署模型時，此值會覆寫 `Model.explanation_spec` 的值。`explanation_spec` 的所有欄位在請求中皆為選填。如果 `explanation_spec` 的某個欄位未填入，系統會沿用 `Model.explanation_spec` 中相同欄位的值。如果未填入對應的 `Model.explanation_spec`，`explanation_spec` 的所有欄位都會用於解釋設定。 |
| `disableExplanations` | `boolean` 如果為 true，部署模型時不使用可解釋功能，無論 `Model.explanation_spec` 或 `explanation_spec` 是否存在。 |
| `serviceAccount` | `string` DeployedModel 容器執行時所使用的服務帳戶。請指定服務帳戶的電子郵件地址。如果未指定此服務帳戶，容器會以無法存取資源專案的服務帳戶執行。部署模型的使用者必須具備此服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `enableContainerLogging` | `boolean` 如果為 true，DeployedModel 執行個體的容器會將 `stderr` 和 `stdout` 串流傳送至 Cloud Logging。僅支援自訂訓練模型和 AutoML 表格模型。 |
| `disableContainerLogging` | `boolean` 對於自訂訓練模型和 AutoML 表格模型，DeployedModel 執行個體的容器預設會將 `stderr` 和 `stdout` 串流傳送至 Cloud Logging。請注意，記錄會產生費用，相關費用請參閱 [Cloud Logging 定價](https://cloud.google.com/logging/pricing)。使用者可以將此旗標設為 true，以停用容器記錄。 |
| `enableAccessLogging` | `boolean` 如果為 true，線上預測存取記錄會傳送至 Cloud Logging。這些記錄類似標準伺服器存取記錄，包含每個預測請求的時間戳記和延遲等資訊。請注意，記錄可能會產生費用，特別是當您的專案以較高的每秒查詢率 (QPS) 接收預測請求時。啟用此選項之前，請先預估費用。 |
| `privateEndpoints` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PrivateEndpoints`)`` 僅供輸出。提供路徑，讓使用者透過私人服務存取，直接將預測／解釋／健康狀態請求傳送至在 Cloud 上執行的已部署模型服務。如果已設定 `network`，系統會填入此欄位。 |
| `fasterDeploymentConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FasterDeploymentConfig`)`` 更快速部署模型的設定。 |
| `rolloutOptions` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RolloutOptions`)`` 設定滾動式部署的選項。 |
| `status` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Status`)`` 僅供輸出。已部署模型的執行階段狀態。 |
| `systemLabels` | `map (key: string, value: string)` 要套用至 Model Garden 部署的系統標籤。系統標籤由 Google 管理，僅供內部使用。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `checkpointId` | `string` 模型的檢查點 ID。 |
| `speculativeDecodingSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SpeculativeDecodingSpec`)`` 選填。設定推測解碼的規格。 |
| Union field `prediction_resources`。 DeployedModel 使用的預測資源（例如機器）。即使 DeployedModel 未收到任何流量，使用者仍須為這些資源付費（至少須支付最低用量）。並非所有模型都支援所有資源類型。請參閱 `Model.supported_deployment_resources_types`。大型模型部署使用案例除外，其餘情況皆為必填。 `prediction_resources` 只能是下列其中之一：||
| `dedicatedResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DedicatedResources`)`` DeployedModel 專用的資源說明，需要較高程度的手動設定。 |
| `automaticResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutomaticResources`)`` DeployedModel 的資源說明，這些資源在很大程度上由 Agent Platform 決定，只需要適度的額外設定。 |
| `sharedResources` | `string` 要部署的共用 DeploymentResourcePool 的資源名稱。格式：`projects/{project}/locations/{location}/deploymentResourcePools/{deployment_resource_pool}` |
| `fullFineTunedResources` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FullFineTunedResources`)`` 選填。完整微調模型的資源。 |

### DedicatedResources

| JSON 表示法 |
|---|
| ``` { "machineSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.MachineSpec`) }, "minReplicaCount": integer, "maxReplicaCount": integer, "requiredReplicaCount": integer, "initialReplicaCount": integer, "autoscalingMetricSpecs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutoscalingMetricSpec`) } ], "spot": boolean, "flexStart": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FlexStart`) }, "scaleToZeroSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ScaleToZeroSpec`) } } ``` |

| 欄位 ||
|---|---|
| `machineSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.MachineSpec`)`` 必填。不可變更。正在使用的單一機器的規格。 |
| `minReplicaCount` | `integer` 必填。不可變更。一定會部署的機器副本最小數量。此值必須大於或等於 1。如果流量增加，系統可能會動態部署更多副本；流量減少時，其中一些額外副本可能會被釋放。 |
| `maxReplicaCount` | `integer` 不可變更。當流量增加時，可能部署的副本最大數量。如果請求的值過大，部署會發生錯誤；但如果部署成功，則保證能夠擴充至該數量的副本（服務中斷的情況除外）。如果流量增加到超過副本數量上限可處理的程度，部分流量將會被捨棄。如果未提供此值，系統會使用 `min_replica_count` 作為預設值。此欄位的值會影響 Vertex CPU 和 GPU 配額的計費。具體來說，系統會收取 (max_replica_count \* 所選機器類型的核心數) 和 (max_replica_count \* 每個副本的 GPU 數量) 的費用。 |
| `requiredReplicaCount` | `integer` 選填。部署成功所需的可用副本數量。只有在需要部分部署／變更時，才需要此欄位。如果設定此欄位，部署／變更作業會在 available_replica_count 達到 required_replica_count 後成功，其餘副本會重試。如果未設定，預設的 required_replica_count 為 min_replica_count。 |
| `initialReplicaCount` | `integer` 不可變更。從零開始擴充工作負載時，或在 `min_replica_count` = 0 的情況下建立工作負載時，部署的初始副本數量。當 `min_replica_count` \> 0（表示未啟用擴充至零功能）時，不應設定 `initial_replica_count`。當 `min_replica_count` = 0（表示已啟用擴充至零功能）時，`initial_replica_count` 應大於零，但不得大於 `max_replica_count`。 |
| `autoscalingMetricSpecs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.AutoscalingMetricSpec`)`` 不可變更。覆寫資源使用率指標（CPU 使用率、加速器工作週期等）目標值（如果未設定，預設為 60）的指標規格。每個指標最多允許一個項目。如果 `machine_spec.accelerator_count` 大於 0，自動擴充會同時依據 CPU 使用率和加速器工作週期指標進行：任一指標超過目標值時擴充，兩個指標都低於目標值時縮減。兩個指標的預設目標值皆為 60。如果 `machine_spec.accelerator_count` 為 0，自動擴充只會依據 CPU 使用率指標進行，如果未明確設定，預設目標值為 60。例如，在線上預測的情況下，如果您想將目標 CPU 使用率覆寫為 80，應將 `autoscaling_metric_specs.metric_name` 設為 `aiplatform.googleapis.com/prediction/online/cpu/utilization`，並將 `autoscaling_metric_specs.target` 設為 `80`。 |
| `spot` | `boolean` 選填。如果為 true，請在 [Spot VM](https://cloud.google.com/kubernetes-engine/docs/concepts/spot-vms) 上排程部署工作負載。 |
| `flexStart` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FlexStart`)`` 選填。不可變更。如果設定此欄位，請使用 DWS 資源來排程部署工作負載。參考資料：(<https://cloud.google.com/blog/products/compute/introducing-dynamic-workload-scheduler>) |
| `scaleToZeroSpec` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ScaleToZeroSpec`)`` 選填。擴充至零功能的規格。 |

### MachineSpec

| JSON 表示法 |
|---|
| ``` { "machineType": string, "acceleratorType": enum (`AcceleratorType`), "acceleratorCount": integer, "gpuPartitionSize": string, "tpuTopology": string, "multihostGpuNodeCount": integer, "reservationAffinity": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ReservationAffinity`) }, "minGpuDriverVersion": string } ``` |

| 欄位 ||
|---|---|
| `machineType` | `string` 不可變更。機器的類型。請參閱[支援預測的機器類型清單](https://cloud.google.com/vertex-ai/docs/predictions/configure-compute#machine-types) 請參閱[支援自訂訓練的機器類型清單](https://cloud.google.com/vertex-ai/docs/training/configure-compute#machine-types)。對於 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.DeployedModel`，此欄位為選填，預設值為 `n1-standard-2`。對於 `BatchPredictionJob` 或作為 `WorkerPoolSpec` 的一部分，此欄位為必填。 |
| `acceleratorType` | ``enum (`AcceleratorType`)`` 不可變更。可依 `accelerator_count` 附加至機器的加速器類型。 |
| `acceleratorCount` | `integer` 要附加至機器的加速器數量。對於加速器最佳化機器類型 (<https://cloud.google.com/compute/docs/accelerator-optimized-machines>，使用者可以將 accelerator_count 設為 1 至 N（機器具有 N 個 GPU）。如果 accelerator_count 小於或等於 N / 2，Vertex 會將模型的副本共同排程到同一部 VM，以節省成本。例如，如果機器類型為 a3-highgpu-8g，具有 8 個 H100 GPU，使用者可以將 accelerator_count 設為 1 至 8。如果 accelerator_count 為 1、2、3 或 4，Vertex 會將 8、4、2 或 2 個模型副本共同排程到同一部 VM，以節省成本。共同排程時，VM 上的 CPU、記憶體和儲存空間會分配給該 VM 上的副本。例如，假設一個共同排程的副本在 8 GPU 的 VM 中要求 2 個 GPU，預計可獲得該 VM 的 CPU、記憶體和儲存空間的 25%。請注意，此功能與 `multihost_gpu_node_count` 不相容。設定 multihost_gpu_node_count 後，不會啟用共同排程。 |
| `gpuPartitionSize` | `string` 選填。不可變更。Nvidia GPU 分割區大小。指定時，要求的加速器會分割成較小的 GPU 分割區。舉例來說，如果要求 8 個 NVIDIA A100 GPU 單元，且 gpu_partition_size="1g.10gb"，服務會建立 8 \* 7 = 56 個已分割的 MIG 執行個體。分割區大小必須是要求的加速器支援的值。如需可用的分割區大小，請參閱 [Nvidia GPU Partitioning](https://cloud.google.com/kubernetes-engine/docs/how-to/gpus-multi#multi-instance_gpu_partitions)。如果已設定，accelerator_count 應設為 1。 |
| `tpuTopology` | `string` 不可變更。TPU 的拓撲。對應於 GKE 提供的 TPU 拓撲。（範例：tpu_topology: "2x2x1"）。 |
| `multihostGpuNodeCount` | `integer` 選填。不可變更。每個副本的多主機 GPU 部署節點數量。 |
| `reservationAffinity` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ReservationAffinity`)`` 選填。不可變更。控制此資源集區如何取用預留資源的設定。 |
| `minGpuDriverVersion` | `string` 選填。不可變更。此機器所需的最低 GPU 驅動程式版本。例如："535.104.06"。如果未指定，基礎架構會使用預設 GPU 驅動程式版本。 |

### ReservationAffinity

| JSON 表示法 |
|---|
| ``` { "reservationAffinityType": enum (`Type`), "key": string, "values": [ string ] } ``` |

| 欄位 ||
|---|---|
| `reservationAffinityType` | ``enum (`Type`)`` 必填。指定預留親和性類型。 |
| `key` | `string` 選填。對應於預留資源的標籤鍵。若要依名稱指定 SPECIFIC_RESERVATION，請使用 `compute.googleapis.com/reservation-name` 做為鍵，並指定您的預留名稱做為其值。 |
| `values[]` | `string` 選填。對應於預留資源的標籤值。必須是預留或預留區塊的完整資源名稱。 |

### AutoscalingMetricSpec

| JSON 表示法 |
|---|
| ``` { "metricName": string, "target": integer, "monitoredResourceLabels": { string: string, ... } } ``` |

| 欄位 ||
|---|---|
| `metricName` | `string` 必填。資源指標名稱。支援的指標：- 線上預測：- `aiplatform.googleapis.com/prediction/online/accelerator/duty_cycle` - `aiplatform.googleapis.com/prediction/online/cpu/utilization` - `aiplatform.googleapis.com/prediction/online/request_count` - `pubsub.googleapis.com/subscription/num_undelivered_messages` - `prometheus.googleapis.com/vertex_dcgm_fi_dev_gpu_util` - `prometheus.googleapis.com/vertex_vllm_gpu_cache_usage_perc` - `prometheus.googleapis.com/vertex_vllm_num_requests_waiting` |
| `target` | `integer` 指定指標的目標資源使用率百分比（1% - 100%）；當實際用量與目標值的偏差達到特定百分比時，機器副本數量會改變。如果未提供，預設值為 60（代表 60%）。 |
| `monitoredResourceLabels` | `map (key: string, value: string)` 選填。用於指標篩選的 Cloud Monitoring 受監控資源標籤（以索引鍵值配對表示）。請參閱 Cloud Monitoring 標籤 <https://cloud.google.com/monitoring/api/v3/metric-model#generic-label-info>。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| `maxRuntimeDuration` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 部署的最長持續時間為 max_runtime_duration。部署會在該持續時間後終止。max_runtime_duration 最多可設為 7 天。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |

### Duration

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 時間跨度的帶正負號秒數。必須介於 -315,576,000,000 至 +315,576,000,000 之間（含兩端）。注意：這些界限是依下列方式計算：60 sec/min \* 60 min/hr \* 24 hr/day \* 365.25 days/year \* 10000 years |
| `nanos` | `integer` 時間跨度以奈秒解析度表示的帶正負號秒數小數部分。小於一秒的持續時間以 0 的 `seconds` 欄位與正數或負數的 `nanos` 欄位表示。持續時間為一秒或以上時，`nanos` 欄位的非零值必須與 `seconds` 欄位同號。必須介於 -999,999,999 至 +999,999,999 之間（含兩端）。 |

### ScaleToZeroSpec

| JSON 表示法 |
|---|
| ``` { "minScaleupPeriod": string, "idleScaledownPeriod": string } ``` |

| 欄位 ||
|---|---|
| `minScaleupPeriod` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。部署在評估流量以決定是否縮減之前，會維持擴充狀態的最短持續時間。\[MinValue=300\]（5 分鐘）\[MaxValue=28800\]（8 小時）以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |
| `idleScaledownPeriod` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 選填。縮減至零之前的無流量持續時間。\[MinValue=300\]（5 分鐘）\[MaxValue=28800\]（8 小時）以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |

### AutomaticResources

| JSON 表示法 |
|---|
| ``` { "minReplicaCount": integer, "maxReplicaCount": integer } ``` |

| 欄位 ||
|---|---|
| `minReplicaCount` | `integer` 不可變更。一定會部署的副本最小數量。如果流量增加，系統可能會動態部署更多副本，最多可達 `max_replica_count`；流量減少時，其中一些額外副本可能會被釋放。如果請求的值過大，部署會發生錯誤。 |
| `maxReplicaCount` | `integer` 不可變更。當流量增加時，可能部署的副本最大數量。如果請求的值過大，部署會發生錯誤；但如果部署成功，則保證能夠擴充至該數量的副本（服務中斷的情況除外）。如果流量增加到超過副本數量上限可處理的程度，部分流量將會被捨棄。如果未提供此值，系統會假設在流量龐大時沒有擴充上限，但 Agent Platform 可能無法擴充至超過特定副本數量。 |

### FullFineTunedResources

| JSON 表示法 |
|---|
| ``` { "deploymentType": enum (`DeploymentType`), "modelInferenceUnitCount": integer } ``` |

| 欄位 ||
|---|---|
| `deploymentType` | ``enum (`DeploymentType`)`` 必填。部署的種類。 |
| `modelInferenceUnitCount` | `integer` 選填。此部署要使用的模型推論單元數量。只有在 DEPLOYMENT_TYPE_PROD 的情況下才能指定。下表列出不同模型類型的模型推論單元數量：\* Gemini 2.5 Flash \* 基礎 FMIU：25 \* 擴充 FMIU：4 \* Gemini 2.5 Pro \* 基礎 FMIU：32 \* 擴充 FMIU：16 \* Veo 3.0（未蒸餾）\* 基礎 FMIU：63 \* 擴充 FMIU：7 \* Veo 3.0（已蒸餾）\* 基礎 FMIU：30 \* 擴充 FMIU：10 |

### Timestamp

| JSON 表示法 |
|---|
| ``` { "seconds": string, "nanos": integer } ``` |

| 欄位 ||
|---|---|
| `seconds` | `string (https://developers.google.com/discovery/v1/type-format format)` 代表自 Unix 紀元 1970-01-01T00:00:00Z 起算的 UTC 時間秒數。必須介於 -62135596800 與 253402300799 之間（含兩端，相當於 0001-01-01T00:00:00Z 至 9999-12-31T23:59:59Z）。 |
| `nanos` | `integer` 以奈秒解析度表示的秒數非負小數部分。此欄位是持續時間的奈秒部分，而非秒數的替代值。帶有小數的負秒數值，其 nanos 值仍須為非負數，且以時間向前的方向計數。必須介於 0 與 999,999,999 之間（含兩端）。 |

### ExplanationSpec

| JSON 表示法 |
|---|
| ``` { "parameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationParameters`) }, "metadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationMetadata`) } } ``` |

| 欄位 ||
|---|---|
| `parameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationParameters`)`` 必填。設定解釋模型預測方式的參數。 |
| `metadata` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExplanationMetadata`)`` 選填。描述模型輸入與輸出以供解釋的中繼資料。 |

### ExplanationParameters

| JSON 表示法 |
|---|
| ``` { "topK": integer, "outputIndices": array, // Union field `method` can be only one of the following: "sampledShapleyAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SampledShapleyAttribution`) }, "integratedGradientsAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.IntegratedGradientsAttribution`) }, "xraiAttribution": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.XraiAttribution`) }, "examples": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Examples`) } // End of list of possible types for union field `method`. } ``` |

| 欄位 ||
|---|---|
| `topK` | `integer` 若有填入，會傳回輸出前 K 個索引的歸因（預設為 1）。僅適用於預測多個輸出的 Models（例如多類別 Models）。設為 -1 時，會傳回所有輸出的說明。 |
| `outputIndices` | ``array (`https://protobuf.dev/reference/protobuf/google.protobuf#list-value` format)`` 若有填值，僅傳回具有……的歸因 `output_index` 包含於 output_indices。它必須是整數的 ndarray，且形狀與其正在解釋的輸出相同。若未填入，則傳回歸因，針對 `top_k` 輸出的索引。若 top_k 與 output_indices 皆未填入，則傳回輸出的 argmax 索引。僅適用於會預測多個輸出的 Model（例如：會預測多個類別的多類別 Model）。 |
| Union field `method`. `method` 只能是下列其中之一： ||
| `sampledShapleyAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SampledShapleyAttribution`)`` 一種歸因方法，可近似計算對預測標籤有貢獻之特徵的 Shapley 值。系統會使用取樣策略來近似該值，而不是考量特徵的所有子集。如要瞭解模型詳細資料，請參閱這篇論文：<https://arxiv.org/abs/1306.4265>。 |
| `integratedGradientsAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.IntegratedGradientsAttribution`)`` 一種歸因方法，可計算 Aumann-Shapley 值，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1703.01365> |
| `xraiAttribution` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.XraiAttribution`)`` 一種歸因方法，可將 Integrated Gradients 歸因重新分配至分割區域，並利用模型完全可微分的結構。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/abs/1906.02825> XRAI 目前在自然圖片（例如房屋或動物的照片）上的表現較佳。如果圖片是在人工環境（例如實驗室或製造產線）中拍攝，或來自診斷設備（例如 X 光或品質控管攝影機），請改用 Integrated Gradients。 |
| `examples` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Examples`)`` 範例式解釋，會傳回提供的資料集中最近的鄰近項目。 |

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
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`)`` 使用模糊基準線的 IG 設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### SmoothGradConfig

| JSON 表示法 |
|---|
| ``` { "noisySampleCount": integer, // Union field `GradientNoiseSigma` can be only one of the following: "noiseSigma": number, "featureNoiseSigma": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureNoiseSigma`) } // End of list of possible types for union field `GradientNoiseSigma`. } ``` |

| 欄位 ||
|---|---|
| `noisySampleCount` | `integer` 要用於近似計算的梯度樣本數。此數值越高，梯度越準確，但執行階段複雜度也會依此因數增加。其值的有效範圍為 \[1, 50\]。預設為 3。 |
| Union field `GradientNoiseSigma`。代表高斯核的標準差，此標準差將用於在計算梯度之前對插值輸入加入雜訊。 `GradientNoiseSigma` 只能是下列其中之一： ||
| `noiseSigma` | `number` 這是單一 float 值，會用來將雜訊加入所有特徵。當所有特徵都正規化為具有相同分佈時，請使用此欄位：縮放至範圍 \[0, 1\], \[-1, 1\] 或 z-scoring，其中特徵會經過正規化，使其平均值為 0、變異數為 1。進一步瞭解 [正規化](https://developers.google.com/machine-learning/data-prep/transform/normalization)。為獲得最佳結果，建議值約為輸入特徵標準差的 10% - 20%。請參閱 SmoothGrad 論文第 3.2 節：<https://arxiv.org/pdf/1706.03825.pdf>。預設為 0.1。如果各特徵的分布不同，請設定 `feature_noise_sigma` 改為針對每個特徵。 |
| `featureNoiseSigma` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureNoiseSigma`)`` 這與 `noise_sigma` 類似，但提供更大的彈性。可以為每個特徵提供不同的雜訊 sigma，這在各特徵分佈不同時很有用。未設定的特徵不會加入雜訊。如果未設定此欄位，`noise_sigma` 會套用至所有特徵。 |

### FeatureNoiseSigma

| JSON 表示法 |
|---|
| ``` { "noiseSigma": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NoiseSigmaForFeature`) } ] } ``` |

| 欄位 ||
|---|---|
| `noiseSigma[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.NoiseSigmaForFeature`)`` 每個特徵的雜訊 sigma。未設定的特徵不會加入雜訊。 |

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
| `smoothGradConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.SmoothGradConfig`)`` SmoothGrad 梯度近似的設定。啟用後，系統會透過平均輸入附近雜訊樣本的梯度來近似梯度。加入雜訊有助於改善計算出的梯度。如要進一步瞭解，請參閱這篇論文：<https://arxiv.org/pdf/1706.03825.pdf> |
| `blurBaselineConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BlurBaselineConfig`)`` XRAI 模糊基準線的設定。啟用後，系統會建立一條從最大程度模糊的圖片到輸入圖片的線性路徑。使用模糊基準線而非零值（黑色圖片）的動機，源自此處說明的 BlurIG 方法：<https://arxiv.org/abs/2004.03383> |

### 範例

| JSON 表示法 |
|---|
| ``` { "gcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`) }, "neighborCount": integer, // Union field `source` can be only one of the following: "exampleGcsSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExampleGcsSource`) } // End of list of possible types for union field `source`. // Union field `config` can be only one of the following: "nearestNeighborSearchConfig": value, "presets": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Presets`) } // End of list of possible types for union field `config`. } ``` |

| 欄位 ||
|---|---|
| `gcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.GcsSource`)`` 包含要建立索引之執行個體的 Cloud Storage 位置，供近似最近鄰搜尋使用。 |
| `neighborCount` | `integer` 查詢範例時要傳回的鄰近項目數量。 |
| Union field `source`. `source` 只能是下列其中之一： ||
| `exampleGcsSource` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.ExampleGcsSource`)`` Cloud Storage 輸入執行個體。 |
| Union field `config`. `config` 只能是下列其中之一： ||
| `nearestNeighborSearchConfig` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 所產生索引的完整設定，其語意等同於 `metadata` 且應符合 [NearestNeighborSearchConfig](https://cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-example-based#nearest-neighbor-search-config). |
| `presets` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Presets`)`` 簡化的預設設定，會根據查詢時期望的速度與精確度取捨以及模態，自動設定設定值。 |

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
| Union field `kind`。值的種類。`kind` 只能是下列其中一項： ||
| `nullValue` | `null` 代表 JSON `null`。 |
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
| `fields` | ``map (key: string, value: value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format))`` 動態類型值的無序對應表。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |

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
| `inputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.InputMetadata`))`` 必填。從特徵名稱對應至特徵輸入中繼資料。索引鍵是特徵的名稱。值是特徵的規格。空白的 InputMetadata 是有效的。它描述一個文字特徵，其名稱即為 `ExplanationMetadata.inputs` 中指定的索引鍵。空白特徵的基準線由 Agent Platform 選擇。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是特徵的任何友善名稱。指定後，`featureAttributions` 會以此索引鍵作為鍵（如果未與另一個特徵分組）。對於自訂圖片，索引鍵必須與 `instance` 中的索引鍵相符。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `outputs` | ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.OutputMetadata`))`` 必填。從輸出名稱對應至輸出中繼資料。對於 Agent Platform 提供的 Tensorflow 圖片，索引鍵可以是任何由 UTF-8 字元組成的使用者定義字串。對於自訂圖片，索引鍵是要解釋的預測中輸出欄位的名稱。目前僅允許一個索引鍵。包含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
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
| `featureValueDomain` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.FeatureValueDomain`)`` 輸入特徵值的網域詳細資料。例如最小值／最大值、如果已正規化則為原始平均值或標準差。 |
| `indicesTensorName` | `string` 指定輸入張量值的索引。當輸入張量為稀疏表示法時，此項為必填。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `denseShapeTensorName` | `string` 若輸入為稀疏表示法，指定輸入值的形狀。如需更多詳細資訊，請參閱 Tensorflow 文件：<https://www.tensorflow.org/api_docs/python/tf/sparse/SparseTensor>. |
| `indexFeatureMapping[]` | `string` 輸入 tensor 中每個索引的特徵名稱清單。必填，當輸入 `InputMetadata.encoding` 為 BAG_OF_FEATURES、BAG_OF_FEATURES_SPARSE、INDICATOR。 |
| `encodedTensorName` | `string` 編碼後的張量是輸入張量的轉換。若選擇時必須提供 `Integrated Gradients attribution` 或 `XRAI attribution` 且輸入張量不可微。若輸入張量是透過查閱表編碼，則會產生編碼後的張量。 |
| `encodedBaselines[]` | ``value (`https://protobuf.dev/reference/protobuf/google.protobuf#value` format)`` 編碼張量的基準值清單。每個基準值的形狀應與編碼張量的形狀相符。如果提供純量，Agent Platform 會廣播成與編碼張量相同的形狀。 |
| `visualization` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.Visualization`)`` 圖片解釋的視覺化設定。 |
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
| `predictHttpUri` | `string` 僅供輸出。用來傳送預測請求的 Http(s) 路徑。 |
| `explainHttpUri` | `string` 僅供輸出。用來傳送解釋請求的 Http(s) 路徑。 |
| `healthHttpUri` | `string` 僅供輸出。用來傳送健康狀態檢查請求的 Http(s) 路徑。 |
| `serviceAttachment` | `string` 僅供輸出。服務附件資源的名稱。如果已啟用私人服務連線，系統會填入此欄位。 |

### FasterDeploymentConfig

| JSON 表示法 |
|---|
| ``` { "fastTryoutEnabled": boolean } ``` |

| 欄位 ||
|---|---|
| `fastTryoutEnabled` | `boolean` 如果為 true，為此已部署的模型啟用快速試用功能。 |

### RolloutOptions

| JSON 表示法 |
|---|
| ``` { "previousDeployedModel": string, "revisionNumber": integer, // Union field `max_unavailable` can be only one of the following: "maxUnavailableReplicas": integer, "maxUnavailablePercentage": integer // End of list of possible types for union field `max_unavailable`. // Union field `max_surge` can be only one of the following: "maxSurgeReplicas": integer, "maxSurgePercentage": integer // End of list of possible types for union field `max_surge`. } ``` |

| 欄位 ||
|---|---|
| `previousDeployedModel` | `string` 此部署應取代的 DeployedModel 的 ID。 |
| `revisionNumber` | `integer` 僅供輸出。唯讀。修訂編號決定同一推出中 DeployedModel 的相對優先順序。修訂編號最大的 DeployedModel 會指定部署的預期狀態。 |
| Union field `max_unavailable`。 設定在滾動式部署期間，允許有多少個副本處於無法使用的狀態。 `max_unavailable` 只能是下列其中之一：||
| `maxUnavailableReplicas` | `integer` 允許無法使用的副本絕對數量。 |
| `maxUnavailablePercentage` | `integer` 允許無法使用的副本百分比。對於自動擴充部署，此值是指目標副本數量。 |
| Union field `max_surge`。 設定在滾動式部署期間，可以額外佈建多少個副本。 `max_surge` 只能是下列其中之一：||
| `maxSurgeReplicas` | `integer` 允許額外副本的絕對數量。 |
| `maxSurgePercentage` | `integer` 允許額外副本的百分比。對於自動擴充部署，此值是指目標副本數量。 |

### Status

| JSON 表示法 |
|---|
| ``` { "message": string, "lastUpdateTime": string, "availableReplicaCount": integer } ``` |

| 欄位 ||
|---|---|
| `message` | `string` 僅供輸出。最新已部署模型的狀態訊息（如有）。 |
| `lastUpdateTime` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。狀態上次更新的時間。 使用 RFC 3339，產生的輸出一律會經過 Z 正規化，並使用 0、3、6 或 9 位小數位數。也接受 "Z" 以外的偏移。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。 |
| `availableReplicaCount` | `integer` 僅供輸出。已部署模型可用副本的數量。 |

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
| `speculativeTokenCount` | `integer` 每個步驟要產生的推測 token 數量。 |
| Union field `speculation`。 要使用的推測方法類型。 `speculation` 只能是下列其中之一：||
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
| `ngramSize` | `integer` 用作 ngram 的最後 N 個輸入 token 數量，用於搜尋／比對先前的提示詞序列。這等於 N-Gram 中的 N。如果未指定，預設值為 3。 |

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
| `kmsKeyName` | `string` 必填。用來保護資源的 Cloud KMS 金鑰資源名稱。Cloud KMS 金鑰必須與資源位於同一區域。格式必須為 `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`。 |

### PrivateServiceConnectConfig

| JSON 表示法 |
|---|
| ``` { "enablePrivateServiceConnect": boolean, "projectAllowlist": [ string ], "pscAutomationConfigs": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PSCAutomationConfig`) } ], "enableSecurePrivateServiceConnect": boolean, "serviceAttachment": string } ``` |

| 欄位 ||
|---|---|
| `enablePrivateServiceConnect` | `boolean` 必填。如果為 true，透過私人服務連線公開 IndexEndpoint。 |
| `projectAllowlist[]` | `string` 轉送規則將以服務附件為目標的專案清單。 |
| `pscAutomationConfigs[]` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.PSCAutomationConfig`)`` 選填。將建立 PSC 端點的專案與網路清單。此欄位僅用於線上推論（預測）。 |
| `enableSecurePrivateServiceConnect` | `boolean` 選填。如果設為 true，啟用具有 IAM 授權的安全私人服務連線。否則，私人服務連線將在未授權的情況下完成。請注意，如果啟用授權，延遲會略微增加。 |
| `serviceAttachment` | `string` 僅供輸出。產生的服務附件資源名稱。只有在 Endpoint 部署時使用 PrivateServiceConnect，才會填入此欄位。 |

### PSCAutomationConfig

| JSON 表示法 |
|---|
| ``` { "projectId": string, "network": string, "ipAddress": string, "forwardingRule": string, "state": enum (`PSCAutomationState`), "errorMessage": string } ``` |

| 欄位 ||
|---|---|
| `projectId` | `string` 必填。用來建立轉送規則的專案 ID。 |
| `network` | `string` 必填。Google Compute Engine [網路](https://cloud.google.com/compute/docs/networks-and-firewalls#networks)。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/get): `projects/{project}/global/networks/{network}`. |
| `ipAddress` | `string` 僅供輸出。由 PSC 服務自動化建立的 IP 位址規則。 |
| `forwardingRule` | `string` 僅供輸出。由 PSC 服務自動化建立的轉送規則。 |
| `state` | ``enum (`PSCAutomationState`)`` 僅供輸出。PSC 服務自動化的狀態。 |
| `errorMessage` | `string` 僅供輸出。如果 PSC 服務自動化失敗，顯示錯誤訊息。 |

### PredictRequestResponseLoggingConfig

| JSON 表示法 |
|---|
| ``` { "enabled": boolean, "samplingRate": number, "errorSamplingRate": number, "bigqueryDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BigQueryDestination`) }, "requestResponseLoggingSchemaVersion": string, "enableOtelLogging": boolean } ``` |

| 欄位 ||
|---|---|
| `enabled` | `boolean` 是否啟用記錄。 |
| `samplingRate` | `number` 要記錄的請求百分比，以範圍 (0,1\] 內的小數表示。 |
| `errorSamplingRate` | `number` 選填。要記錄的失敗請求百分比，以範圍 \[0,1\] 內的小數表示。只有非暫時性錯誤會被記錄（目前為 `500/Internal` 錯誤）。 |
| `bigqueryDestination` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.BigQueryDestination`)`` 用於記錄的 BigQuery 資料表。如果僅提供專案，系統會建立一個新的資料集，名稱為 `logging_<endpoint-display-name>_<endpoint-id>`，其中名稱會改為與 BigQuery 資料集名稱相容（例如大多數特殊字元會變成底線）。如果未提供資料表名稱，系統會建立一個名為 `request_response_logging` 的新資料表 |
| `requestResponseLoggingSchemaVersion` | `string` 僅供輸出。用於建立 BigQuery 資料表的請求回應記錄結構描述版本。版本有 "v1" 和 "v2"。目前的預設版本為 "v1"。 |
| `enableOtelLogging` | `boolean` 此欄位用於大型模型。如果為 true，除了原始大型模型記錄之外，記錄會轉換為 OTel 結構描述格式，並儲存在 otel_log 資料欄中。預設值為 false。 |

### BigQueryDestination

| JSON 表示法 |
|---|
| ``` { "outputUri": string } ``` |

| 欄位 ||
|---|---|
| `outputUri` | `string` 必填。指向專案或資料表的 BigQuery URI，最多 2000 個字元。當僅指定專案時，系統會建立資料集和資料表。當指定完整資料表參照時，資料集必須存在，且資料表不得存在。接受的格式：- BigQuery 路徑。例如：`bq://projectId` 或 `bq://projectId.bqDatasetId` 或 `bq://projectId.bqDatasetId.bqTableId`。 |

### ClientConnectionConfig

| JSON 表示法 |
|---|
| ``` { "inferenceTimeout": string } ``` |

| 欄位 ||
|---|---|
| `inferenceTimeout` | ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 可自訂的線上預測請求逾時。以秒為單位的持續時間，最多九位小數，以 '`s`' 結尾。範例：`"3.5s"`. |

### GenAiAdvancedFeaturesConfig

| JSON 表示法 |
|---|
| ``` { "ragConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RagConfig`) } } ``` |

| 欄位 ||
|---|---|
| `ragConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/mcp/tools_list/create_endpoint#Input.Schema.RagConfig`)`` 擷取增強生成功能的設定。 |

### RagConfig

| JSON 表示法 |
|---|
| ``` { "enableRag": boolean } ``` |

| 欄位 ||
|---|---|
| `enableRag` | `boolean` 如果為 true，在 ChatCompletion 請求中啟用擷取增強生成。啟用後，Endpoint 會被識別為 GenAI Endpoint，並使用 Arthedain 路由器。 |

### 工具註解

破壞性提示：❌ \| 冪等提示：✅ \| 唯讀提示：✅ \| 開放世界提示：❌