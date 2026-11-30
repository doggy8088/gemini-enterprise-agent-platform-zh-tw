---
title: "ModelContainerSpec"
original_title: "ModelContainerSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec"
lastmod: "2026-10-09T20:56:34+00:00"
---

提供預測服務的容器規格。此訊息中的部分欄位對應至 [Kubernetes Container v1 core specification](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 中的欄位。
欄位 `imageUri` `string` 必填。不可變更。要用於提供預測服務的自訂容器之 Docker 映像檔 URI。此 URI 必須指向 Artifact Registry 中的映像檔。進一步瞭解[容器發布要求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#publishing)，包括 Agent Platform 服務代理的權限要求。

容器映像檔會在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.models/upload#google.cloud.aiplatform.v1beta1.ModelService.UploadModel` 時匯入並於內部儲存，此原始路徑之後不再使用。

如需瞭解 Docker 映像檔本身的要求，請參閱[自訂容器要求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#)。

您可以在此欄位中使用 Agent Platform 其中一個[預建預測容器映像檔](https://cloud.google.com/vertex-ai/docs/predictions/pre-built-containers)的 URI。
`command[]` `string` 不可變更。指定容器啟動時執行的指令。此設定會覆寫容器的 [ENTRYPOINT](https://docs.docker.com/engine/reference/builder/#entrypoint)。請將此欄位指定為執行檔與引數組成的陣列，類似 Docker `ENTRYPOINT` 的「exec」形式，而非「shell」形式。

若未指定此欄位，則容器的 `ENTRYPOINT` 會搭配 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.args` 欄位或容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)（若其中之一存在）執行。若未指定此欄位且容器沒有 `ENTRYPOINT`，請參閱 Docker 文件中有關[`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)的說明。

若指定此欄位，也可以指定 `args` 欄位，為此指令提供額外引數。不過，若指定此欄位，容器的 `CMD` 會遭到忽略。請參閱 [Kubernetes 文件中有關 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)的說明。

在此欄位中，您可以參照 [Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)，以及在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.env` 欄位中設定的環境變數。您無法參照 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照：

`$(VARIABLE_NAME)`

請注意，這與不使用括號的 Bash 變數展開不同。若無法解析某個變數，輸入字串中的參照會原樣使用。若要避免變數展開，可以使用 `$$` 逸出此語法，例如：

`$$(VARIABLE_NAME)`

此欄位對應至 Kubernetes Containers [v1 core API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `command` 欄位。
`args[]` `string` 不可變更。指定容器啟動時執行的指令的引數。此設定會覆寫容器的 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd)。請將此欄位指定為執行檔與引數組成的陣列，類似 Docker `CMD` 的「預設參數」形式。

若未指定此欄位，但指定了 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.command` 欄位，則 `command` 欄位中的指令會在不附加任何引數的情況下執行。請參閱 [Kubernetes 文件中有關 `command` 與 `args` 欄位如何與容器的 `ENTRYPOINT` 和 `CMD` 互動](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes)的說明。

若既未指定此欄位也未指定 `command` 欄位，則容器的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#cmd) 與 `CMD` 會依其預設行為決定執行內容。請參閱 Docker 文件中有關[`CMD` 與 `ENTRYPOINT` 如何互動](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)的說明。

在此欄位中，您可以參照 [Agent Platform 設定的環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)，以及在 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.env` 欄位中設定的環境變數。您無法參照 Docker 映像檔中設定的環境變數。若要展開環境變數，請使用下列語法參照：

`$(VARIABLE_NAME)`

請注意，這與不使用括號的 Bash 變數展開不同。若無法解析某個變數，輸入字串中的參照會原樣使用。若要避免變數展開，可以使用 `$$` 逸出此語法，例如：

`$$(VARIABLE_NAME)`

此欄位對應至 Kubernetes Containers [v1 core API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `args` 欄位。
`env[]` ``object (`EnvVar`)`` 不可變更。要在容器中設定的環境變數清單。容器開始執行後，在容器中執行的程式碼可以讀取這些環境變數。

此外，`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.command` 與 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.args` 欄位可以參照這些變數。清單中較後面的項目也可以參照較前面的項目。例如，下列範例將變數 `VAR_2` 設定為值 `foo bar`：

    [
      {
        "name": "VAR_1",
        "value": "foo"
      },
      {
        "name": "VAR_2",
        "value": "$(VAR_1) bar"
      }
    ]

若調換範例中變數的順序，則不會進行展開。

此欄位對應至 Kubernetes Containers [v1 core API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `env` 欄位。

最多可指定 200 個環境變數。每個變數（`NAME=value`）必須小於 128 KiB，所有變數的總大小不得超過 512 KiB。
`ports[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Port`)`` 不可變更。要從容器公開的通訊埠清單。Agent Platform 會將收到的任何預測請求傳送至此清單中的第一個通訊埠，也會將[存活與健康狀態檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#liveness)傳送至此通訊埠。

若未指定此欄位，預設值如下：

    [
      {
        "containerPort": 8080
      }
    ]

Agent Platform 不會使用所列第一個以外的通訊埠。此欄位對應至 Kubernetes Containers [v1 core API](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.23/#container-v1-core) 的 `ports` 欄位。
`predictRoute` `string` 不可變更。要傳送預測請求的容器 HTTP 路徑。Agent Platform 會將使用 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1beta1.PredictionService.Predict` 傳送的請求轉送至容器 IP 位址與通訊埠上的此路徑，然後在 API 回應中回傳容器的回應。

例如，若將此欄位設定為 `/foo`，當 Agent Platform 收到預測請求時，會以 POST 請求將請求主體轉送至容器通訊埠上的 `/foo` 路徑，該通訊埠由這個 `ModelContainerSpec` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.ports` 欄位的第一個值指定。

若未指定此欄位，當您 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` 時，預設值如下：

`/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict`

此值中的預留位置替換方式如下：

- <var translate="no">ENDPOINT</var>：Endpoint.name\]\[\] 欄位中，部署此模型的 Endpoint 的最後一個區段（`endpoints/` 之後的部分）。（Agent Platform 會以 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)的形式，將此值提供給您的容器程式碼。）

- <var translate="no">DEPLOYED_MODEL</var>：`DeployedModel` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.id`。（Agent Platform 會以 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)的形式，將此值提供給您的容器程式碼。）

`healthRoute` `string` 不可變更。要傳送健康狀態檢查的容器 HTTP 路徑。Agent Platform 會定期傳送 GET 請求至容器 IP 位址與通訊埠上的此路徑，以檢查容器是否健康。進一步瞭解[健康狀態檢查](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#health)。

例如，若將此欄位設定為 `/bar`，Agent Platform 會定期傳送 GET 請求至容器通訊埠上的 `/bar` 路徑，該通訊埠由這個 `ModelContainerSpec` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#FIELDS.ports` 欄位的第一個值指定。

若未指定此欄位，當您 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel#google.cloud.aiplatform.v1beta1.EndpointService.DeployModel` 時，預設值如下：

`/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict`

此值中的預留位置替換方式如下：

- <var translate="no">ENDPOINT</var>：Endpoint.name\]\[\] 欄位中，部署此模型的 Endpoint 的最後一個區段（`endpoints/` 之後的部分）。（Agent Platform 會以 [`AIP_ENDPOINT_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)的形式，將此值提供給您的容器程式碼。）

- <var translate="no">DEPLOYED_MODEL</var>：`DeployedModel` 的 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints#DeployedModel.FIELDS.id`。（Agent Platform 會以 [`AIP_DEPLOYED_MODEL_ID` 環境變數](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements#aip-variables)的形式，將此值提供給您的容器程式碼。）

`invokeRoutePrefix` `string` 不可變更。自訂容器的叫用路由前置詞。目前唯一支援的值是 "/\*"。設定此欄位後，可透過叫用 HTTP 呼叫（例如："/invoke/foo/bar"）存取此模型上的任何非根路由，但目前尚不支援 \[PredictionService.Invoke\] RPC。

`predictRoute` 與 `invokeRoutePrefix` 只能設定其中一個；若未設定此欄位，預設會使用 `predictRoute`。若設定此欄位，模型只能部署至專用端點。
`grpcPorts[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Port`)`` 不可變更。要從容器公開的通訊埠清單。Agent Platform 會將收到的 gRPC 預測請求傳送至此清單中的第一個通訊埠，也會將存活與健康狀態檢查傳送至此通訊埠。

若未指定此欄位，系統會停用傳送至容器的 gRPC 請求。

Agent Platform 不會使用所列第一個以外的通訊埠。此欄位對應至 Kubernetes Containers v1 core API 的 `ports` 欄位。
`deploymentTimeout` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#duration` format)`` 不可變更。部署逾時。部署逾時的上限為 2 小時。

以秒為單位的持續時間，最多可有九位小數，以「`s`」結尾。例如：`"3.5s"`。
`sharedMemorySizeMb` `string (https://developers.google.com/discovery/v1/type-format format)` 不可變更。要為模型保留作為共用記憶體的 VM 記憶體量，以 MB 為單位。
`startupProbe` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`)`` 不可變更。Kubernetes 啟動探查的規格。
`healthProbe` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`)`` 不可變更。Kubernetes 就緒探查的規格。
`livenessProbe` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`)`` 不可變更。Kubernetes 存活探查的規格。

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "command": [ string ], "args": [ string ], "env": [ { object (`EnvVar`) } ], "ports": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Port`) } ], "predictRoute": string, "healthRoute": string, "invokeRoutePrefix": string, "grpcPorts": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Port`) } ], "deploymentTimeout": string, "sharedMemorySizeMb": string, "startupProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`) }, "healthProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`) }, "livenessProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#Probe`) } } ``` |

## Port

表示容器中的網路通訊埠。
欄位 `containerPort` `integer` 要在 Pod IP 位址上公開的通訊埠號碼。必須是有效的通訊埠號碼，介於 1 到 65535 之間（含）。

| JSON 表示法 |
|---|
| ``` { "containerPort": integer } ``` |

## Probe

Probe 描述要對容器執行的健康狀態檢查，以判斷容器是否存活或已就緒可接收流量。
欄位 `periodSeconds` `integer` 執行探查的頻率（以秒為單位）。預設為 10 秒。最小值為 1。必須小於 timeoutSeconds。

對應至 Kubernetes 探查引數 'periodSeconds'。
`timeoutSeconds` `integer` 探查逾時前的秒數。預設為 1 秒。最小值為 1。必須大於或等於 periodSeconds。

對應至 Kubernetes 探查引數 'timeoutSeconds'。
`failureThreshold` `integer` 探查被視為失敗前的連續失敗次數。預設為 3。最小值為 1。

對應至 Kubernetes 探查引數 'failureThreshold'。
`successThreshold` `integer` 探查被視為成功前的連續成功次數。預設為 1。最小值為 1。

對應至 Kubernetes 探查引數 'successThreshold'。
`initialDelaySeconds` `integer` 開始探查前要等待的秒數。預設為 0。最小值為 0。

對應至 Kubernetes 探查引數 'initialDelaySeconds'。
`probe_type` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位：`exec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#ExecAction`)`` ExecAction 會透過執行指令來探查容器的健康狀態。
`httpGet` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#HttpGetAction`)`` HttpGetAction 會透過傳送 HTTP GET 請求來探查容器的健康狀態。
`grpc` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#GrpcAction`)`` GrpcAction 會透過傳送 gRPC 請求來探查容器的健康狀態。
`tcpSocket` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#TcpSocketAction`)`` TcpSocketAction 會透過開啟 TCP 通訊端連線來探查容器的健康狀態。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "periodSeconds": integer, "timeoutSeconds": integer, "failureThreshold": integer, "successThreshold": integer, "initialDelaySeconds": integer, // probe_type "exec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#ExecAction`) }, "httpGet": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#HttpGetAction`) }, "grpc": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#GrpcAction`) }, "tcpSocket": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#TcpSocketAction`) } // Union type } ``` |

## ExecAction

ExecAction 會指定要執行的指令。
欄位 `command[]` `string` Command 是要在容器內執行的指令列，指令的工作目錄是容器檔案系統中的根目錄（'/'）。此指令僅會直接 exec 執行，不會在殼層內執行，因此傳統殼層指令（'\|' 等）無法運作。若要使用殼層，您必須明確呼叫該殼層。結束狀態為 0 視為存活／健康，非零則視為不健康。

| JSON 表示法 |
|---|
| ``` { "command": [ string ] } ``` |

## HttpGetAction

HttpGetAction 描述以 HTTP Get 請求為基礎的動作。
欄位 `path` `string` 要存取的 HTTP 伺服器路徑。
`port` `integer` 要存取的容器通訊埠號碼。號碼必須介於 1 到 65535 之間。
`host` `string` 要連線的主機名稱，預設為模型服務容器的 IP。您可能想改在 httpHeaders 中設定 "host"。
`scheme` `string` 用於連線至主機的配置。預設為 HTTP。可接受的值為 "HTTP" 或 "HTTPS"。
`httpHeaders[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#HttpHeader`)`` 要在請求中設定的自訂標頭。HTTP 允許重複的標頭。

| JSON 表示法 |
|---|
| ``` { "path": string, "port": integer, "host": string, "scheme": string, "httpHeaders": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec#HttpHeader`) } ] } ``` |

## HttpHeader

HttpHeader 描述要在 HTTP 探查中使用的自訂標頭
欄位 `name` `string` 標頭欄位名稱。輸出時會將其正規化，因此大小寫不同的名稱會被視為相同的標頭。
`value` `string` 標頭欄位值

| JSON 表示法 |
|---|
| ``` { "name": string, "value": string } ``` |

## GrpcAction

GrpcAction 會使用 gRPC 服務檢查容器的健康狀態。
欄位 `port` `integer` gRPC 服務的通訊埠號碼。號碼必須介於 1 到 65535 之間。
`service` `string` service 是要放入 gRPC HealthCheckRequest 的服務名稱。請參閱 <https://github.com/grpc/grpc/blob/master/doc/health-checking.md>。

若未指定，預設行為由 gRPC 定義。

| JSON 表示法 |
|---|
| ``` { "port": integer, "service": string } ``` |

## TcpSocketAction

TcpSocketAction 會透過開啟 TCP 通訊端連線來探查容器的健康狀態。
欄位 `port` `integer` 要存取的容器通訊埠號碼。號碼必須介於 1 到 65535 之間。
`host` `string` 選填：要連線的主機名稱，預設為模型服務容器的 IP。

| JSON 表示法 |
|---|
| ``` { "port": integer, "host": string } ``` |
