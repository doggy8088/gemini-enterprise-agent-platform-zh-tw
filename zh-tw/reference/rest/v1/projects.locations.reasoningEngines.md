---
title: "資源：ReasoningEngine"
original_title: "Resource: ReasoningEngine"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines"
lastmod: "2026-11-19T19:06:59+00:00"
---

## 資源：ReasoningEngine

ReasoningEngine 提供可自訂的執行階段，讓模型決定要採取哪些動作以及採取的順序。
欄位 `name` `string` 識別碼。ReasoningEngine 的資源名稱。格式： `projects/{project}/locations/{location}/reasoningEngines/{reasoningEngine}`
`displayName` `string` 必填。 ReasoningEngine 的顯示名稱。
`description` `string` 選填。 ReasoningEngine 的說明。
`spec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ReasoningEngineSpec`)`` 選填。 ReasoningEngine 的設定
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 ReasoningEngine 建立的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。 此 ReasoningEngine 最近一次更新的時間。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 以外的位移也接受。範例：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。 用於執行一致的讀取-修改-寫入更新。若未設定，則會執行盲目 "overwrite" 更新。
`encryptionSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`)`` ReasoningEngine 的客戶自管加密金鑰規格。若設定此項目，此 ReasoningEngine 及其所有子資源都將由這個金鑰保護。
`labels` `map (key: string, value: string)` ReasoningEngine 的標籤。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "spec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ReasoningEngineSpec`) }, "createTime": string, "updateTime": string, "etag": string, "encryptionSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec`) }, "labels": { string: string, ... } } ``` |

## ReasoningEngineSpec

ReasoningEngine 的設定
欄位 `packageSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#PackageSpec`)`` 選填。 使用者提供的 ReasoningEngine 套件規格。當使用者透過 `deploymentSpec.first_party_image_override` 直接指定部署映像時會忽略此欄位，但仍保留 field_behavior 以避免引入破壞性變更。若已指定 `packageSpec`，就不應設定 `deployment_source` 欄位。
`deploymentSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeploymentSpec`)`` 選填。 Reasoning Engine 部署的規格。
`classMethods[]` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。 以 OpenAPI 規格格式撰寫的物件類別方法宣告。
`agentFramework` `string` 選填。 用於開發代理的 OSS 代理框架。目前支援的值："google-adk"、"langchain"、"langgraph"、"ag2"、"llama-index"、"custom"。
`identityType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#IdentityType`)`` 選填。 要用於 Reasoning Engine 的身分識別類型。若未指定，若已設定 `serviceAccount` 欄位則會使用該欄位，否則會使用專案中預設的 Agent Platform Reasoning Engine 服務代理。
`deployment_source` `Union type` 定義部署的來源。若已指定 `deployment_source`，就不應設定 `package_spec` 欄位。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `sourceCodeSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SourceCodeSpec`)`` 從具有已定義進入點的原始碼檔案進行部署。
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ContainerSpec`)`` 從具有已定義進入點與命令的容器映像進行部署。
互斥欄位到此結束。 `serviceAccount` `string` 選填。 Reasoning Engine 成品執行時所用的服務帳戶。該帳戶應具備 "roles/storage.objectViewer" 以讀取使用者專案的 Cloud Storage，以及 "roles/aiplatform.user" 以使用 Vertex 擴充功能。若未指定，會使用專案中預設的 Agent Platform Reasoning Engine 服務代理。

| JSON 表示法 |
|---|
| ``` { "packageSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#PackageSpec`) }, "deploymentSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeploymentSpec`) }, "classMethods": [ { object } ], "agentFramework": string, "identityType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#IdentityType`), // deployment_source "sourceCodeSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SourceCodeSpec`) }, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ContainerSpec`) } // Union type "serviceAccount": string } ``` |

## SourceCodeSpec

從原始碼部署的規格。
欄位 `source` `Union type` 指定原始碼所在的位置。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `inlineSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#InlineSource`)`` 原始碼直接在請求中提供。
`developerConnectSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeveloperConnectSource`)`` 原始碼位於由 Developer Connect 管理的 Git 存放區中。
`agentConfigSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#AgentConfigSource`)`` 原始碼是從代理設定產生的。
互斥欄位到此結束。 `language_spec` `Union type` 指定用於建置與執行程式碼的語言專屬設定。 以下是互斥欄位的清單。在回應中最多只會設定其中一個欄位： `pythonSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#PythonSpec`)`` Python 應用程式的設定。
`imageSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ImageSpec`)`` 選填。 使用自訂設定檔建置映像的設定。
互斥欄位到此結束。

| JSON 表示法 |
|---|
| ``` { // source "inlineSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#InlineSource`) }, "developerConnectSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeveloperConnectSource`) }, "agentConfigSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#AgentConfigSource`) } // Union type // language_spec "pythonSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#PythonSpec`) }, "imageSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#ImageSpec`) } // Union type } ``` |

## InlineSource

指定以位元組串流形式提供的原始碼。
欄位 `sourceArchive` `string (https://developers.google.com/discovery/v1/type-format format)` 必填。 僅供輸入。 應用程式原始碼封存檔。必須是壓縮的 tarball（.tar.gz）檔案。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "sourceArchive": string } ``` |

## DeveloperConnectSource

指定要從透過 Developer Connect 服務管理的 Git 存放區擷取的原始碼。
欄位 `config` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeveloperConnectConfig`)`` 必填。 Developer Connect 設定，用於定義要做為原始碼根目錄的特定存放區、修訂版本與目錄。

| JSON 表示法 |
|---|
| ``` { "config": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#DeveloperConnectConfig`) } } ``` |

## DeveloperConnectConfig

指定從由 Developer Connect 管理的 Git 存放區擷取原始碼的設定。包括要使用的存放區、修訂版本與目錄。
欄位 `gitRepositoryLink` `string` 必填。 Developer Connect Git 存放區連結，格式為 `projects/*/locations/*/connections/*/gitRepositoryLink/*`.
`dir` `string` 必填。 相對於原始碼根目錄、用於執行建置的目錄。
`revision` `string` 必填。 要從 Git 存放區擷取的修訂版本，例如分支、標籤、提交 SHA 或任何 Git 參照。

| JSON 表示法 |
|---|
| ``` { "gitRepositoryLink": string, "dir": string, "revision": string } ``` |

## AgentConfigSource

從代理設定部署的規格。
欄位 `adkConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#AdkConfig`)`` 必填。 ADK 設定。
`inlineSource` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#InlineSource`)`` 選填。 解讀設定所需的任何其他檔案。若 `inlineSource` 中有 `requirements.txt` 檔案，則會安裝對應的套件。若 `inlineSource` 中沒有 `requirements.txt` 檔案，則會安裝最新版本的 `google-adk` 以解讀 ADK 設定。

| JSON 表示法 |
|---|
| ``` { "adkConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#AdkConfig`) }, "inlineSource": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#InlineSource`) } } ``` |

## AdkConfig

Agent Development Kit (ADK) 的設定。
欄位 `jsonConfig` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 必填。 JSON 格式的 ADK 設定值。

| JSON 表示法 |
|---|
| ``` { "jsonConfig": { object } } ``` |

## PythonSpec

從原始碼執行 Python 應用程式的規格。
欄位 `version` `string` 選填。 要使用的 Python 版本。支援的版本包括 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。
`entrypointModule` `string` 選填。 要載入做為進入點的 Python 模組，以完整合格的模組名稱指定。例如：path.to.agent。若未指定，預設為 "agent"。

專案根目錄將會加入 Python sys.path，讓匯入可以相對於根目錄指定。

若來源為 `agentConfigSource`，就不應設定此欄位。
`entrypointObject` `string` 選填。 在 `entrypointModule` 中要用做應用程式的可呼叫物件名稱。若未指定，預設為 "root_agent"。

若來源為 `agentConfigSource`，就不應設定此欄位。
`requirementsFile` `string` 選填。 需求檔案的路徑，相對於原始碼根目錄。若未指定，預設為 "requirements.txt"。

| JSON 表示法 |
|---|
| ``` { "version": string, "entrypointModule": string, "entrypointObject": string, "requirementsFile": string } ``` |

## ImageSpec

根據原始碼目錄中的設定檔（亦即 Dockerfile）建置映像（在單一建置步驟內）的映像規格。
欄位 `buildArgs` `map (key: string, value: string)` 選填。 要使用的建置引數。這些引數會透過 --build-arg 旗標傳遞。

| JSON 表示法 |
|---|
| ``` { "buildArgs": { string: string, ... } } ``` |

## ContainerSpec

從容器映像部署的規格。
欄位 `imageUri` `string` 必填。 要在每個工作站複本上執行的容器映像的 Artifact Registry Docker 映像 URI（例如 us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag）。
`port` `integer` 選填。 容器接聽的通訊埠。若未設定，預設為 8080。

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "port": integer } ``` |

## PackageSpec

使用者提供的套件規格，包含 pickled 物件與套件需求。
欄位 `pickleObjectGcsUri` `string` 選填。 pickled Python 物件的 Cloud Storage URI。
`dependencyFilesGcsUri` `string` 選填。 tar.gz 格式相依性檔案的 Cloud Storage URI。
`requirementsGcsUri` `string` 選填。 `requirements.txt` 檔案的 Cloud Storage URI
`pythonVersion` `string` 選填。 Python 版本。支援的值為 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。

| JSON 表示法 |
|---|
| ``` { "pickleObjectGcsUri": string, "dependencyFilesGcsUri": string, "requirementsGcsUri": string, "pythonVersion": string } ``` |

## DeploymentSpec

Reasoning Engine 部署的規格。
欄位 `env[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`)`` 選填。 要隨 Reasoning Engine 部署一起設定的環境變數。環境變數可透過 reasoningEngines.patch API 更新。
`secretEnv[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SecretEnvVar`)`` 選填。 值為 Cloud Secret Manager 中密鑰的環境變數。若要使用此功能，請將 'Secret Manager Secret Accessor' 角色 (roles/secretmanager.secretAccessor) 加入 AI Platform Reasoning Engine 服務代理。
`pscInterfaceConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`)`` 選填。 PSC-I 的設定。
`resourceLimits` `map (key: string, value: string)` 選填。 每個容器的資源限制。僅支援 'cpu' 與 'memory' 鍵。預設為 {"cpu": "4", "memory": "4Gi"}。

- CPU 僅支援下列值：'1'、'2'、'4'、'6' 與 '8'。如需更多資訊，請前往 <https://cloud.google.com/run/docs/configuring/cpu>.
- 記憶體僅支援下列值：'1Gi'、'2Gi'、... '32 Gi'。
- 如需不同記憶體值所需的 CPU，請前往 <https://cloud.google.com/run/docs/configuring/memory-limits>
`keepAliveProbe` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#KeepAliveProbe`)`` 選填。 指定 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器運作的指定端點相關設定。
`minInstances` `integer` 選填。 任何時候都會保持執行狀態的應用程式執行個體數量下限。預設為 1。範圍：\[0, 75\]。
`maxInstances` `integer` 選填。 可啟動以處理增加流量的應用程式執行個體數量上限。預設為 100。範圍：\[1, 1000\]。

若已啟用 VPC-SC 或 PSC-I，可接受的範圍為 \[1, 100\]。
`containerConcurrency` `integer` 選填。 每個容器與代理伺服器的並行數。建議值：2 \* cpu + 1。預設為 9。

| JSON 表示法 |
|---|
| ``` { "env": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/EnvVar`) } ], "secretEnv": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SecretEnvVar`) } ], "pscInterfaceConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PscInterfaceConfig`) }, "resourceLimits": { string: string, ... }, "keepAliveProbe": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#KeepAliveProbe`) }, "minInstances": integer, "maxInstances": integer, "containerConcurrency": integer } ``` |

## SecretEnvVar

代表值為 Cloud Secret Manager 中密鑰的環境變數。
欄位 `name` `string` 必填。 密鑰環境變數的名稱。
`secretRef` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SecretRef`)`` 必填。 儲存在 Cloud Secret Manager 中的密鑰參照，將為此環境變數提供值。

| JSON 表示法 |
|---|
| ``` { "name": string, "secretRef": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#SecretRef`) } } ``` |

## SecretRef

儲存在 Cloud Secret Manager 中的密鑰參照，將為此環境變數提供值。
欄位 `secret` `string` 必填。 Cloud Secret Manager 中密鑰的名稱。格式：{secret_name}。
`version` `string` Cloud Secret Manager 密鑰版本。可為 'latest'（最新版本）、代表特定版本的整數，或版本別名。

| JSON 表示法 |
|---|
| ``` { "secret": string, "version": string } ``` |

## KeepAliveProbe

代表 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器運作的指定端點相關設定。
欄位 `httpGet` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#HttpGet`)`` 選填。 指定探查的 HTTP GET 設定。
`maxSeconds` `integer` 選填。 指定透過此探查保持執行個體運作的最長持續時間（以秒為單位）。最長可為 3600 秒（1 小時）。

| JSON 表示法 |
|---|
| ``` { "httpGet": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines#HttpGet`) }, "maxSeconds": integer } ``` |

## HttpGet

指定探查的 HTTP GET 設定。
欄位 `path` `string` 必填。 指定 HTTP GET 請求的路徑（例如 `"/is_busy"`）。
`port` `integer` 選填。 指定要將請求傳送至的容器通訊埠編號。

| JSON 表示法 |
|---|
| ``` { "path": string, "port": integer } ``` |

## IdentityType

要用於 Reasoning Engine 的身分識別類型。

| 列舉 ||
|---|---|
| `IDENTITY_TYPE_UNSPECIFIED` | 預設值。若已設定 `serviceAccount` 欄位，則使用自訂服務帳戶，否則使用專案中預設的 Agent Platform Reasoning Engine 服務代理。與 SERVICE_ACCOUNT 的行為相同。 |
| `SERVICE_ACCOUNT` | 若已設定 `serviceAccount` 欄位，則使用自訂服務帳戶，否則使用專案中預設的 Agent Platform Reasoning Engine 服務代理。 |
| `AGENT_IDENTITY` | 使用 Agent Identity。不得設定 `serviceAccount` 欄位。 |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/asyncQuery` | 使用推理引擎進行非同步查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/cancelAsyncQuery` | 取消 AsyncQueryReasoningEngine 作業。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/create` | 建立推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/delete` | 刪除推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/executeCode` | 以無狀態方式執行程式碼。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/get` | 取得推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/getIamPolicy` | 取得資源的存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/list` | 列出 Location 中的推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/patch` | 更新推理引擎。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/query` | 使用推理引擎進行查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/setIamPolicy` | 在指定資源上設定存取控制政策。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/streamQuery` | 使用推理引擎串流查詢。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines/testIamPermissions` | 傳回呼叫者在指定資源上擁有的權限。 |