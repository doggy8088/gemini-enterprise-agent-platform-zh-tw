---
title: "ReasoningEngineSpec"
original_title: "ReasoningEngineSpec"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ReasoningEngineSpec"
lastmod: "2026-12-01T21:37:31+00:00"
---

ReasoningEngine 設定
欄位 `packageSpec` ``object (`PackageSpec`)`` 選填。使用者提供的 ReasoningEngine 套件規格。 當使用者透過 `deploymentSpec.first_party_image_override` 直接指定部署映像時，會忽略此欄位，但仍保留 field_behavior 以避免引入破壞性變更。 若已指定 `packageSpec`，就不應設定 `deployment_source` 欄位。
`deploymentSpec` ``object (`DeploymentSpec`)`` 選填。Reasoning Engine 部署的規格。
`classMethods[]` ``object (`Struct` 格式)`` 選填。以 OpenAPI 規格格式撰寫的物件類別方法宣告。
`agentFramework` `string` 選填。用於開發代理程式的開放原始碼代理程式框架。目前支援的值："google-adk"、"langchain"、"langgraph"、"ag2"、"llama-index"、"custom"、"claude-sdk"、"openai-sdk"。
`identityType` ``enum (`IdentityType`)`` 選填。Reasoning Engine 要使用的身分識別類型。 若未指定，則會使用已設定的 `serviceAccount` 欄位，否則會使用專案中的預設 Agent Platform Reasoning Engine 服務代理程式。

警告：預設的 Agent Platform Reasoning Engine 服務代理程式（`service-{projectNumber}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）由專案中所有未指定獨立身分識別或自訂服務帳戶的 Reasoning Engine 共用。授予該服務代理程式的任何權限或密鑰，都可能遭到專案中任何獲准部署或更新代理程式的主體存取（即使未使用 `secretEnv`，也可以直接從代理程式程式碼呼叫 API）。在授予 Secret Manager 密鑰等敏感資源的存取權時，請優先使用 `AGENT_IDENTITY`（並限制該引擎的 `aiplatform.reasoningEngines.update` 權限）或專用的自訂 `serviceAccount`。
`deployment_source` `Union type` 定義部署的來源。 若已指定 `deployment_source`，就不應設定 `package_spec` 欄位。 以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `sourceCodeSpec` ``object (`SourceCodeSpec`)`` 使用已定義進入點的原始碼檔案進行部署。
`containerSpec` ``object (`ContainerSpec`)`` 使用已定義進入點與指令的容器映像進行部署。
互斥欄位結束。 `serviceAccount` `string` 選填。Reasoning Engine 成果以此服務帳戶的身分執行。 該帳戶應具備 "roles/storage.objectViewer" 以讀取使用者專案的 Cloud Storage，以及 "roles/aiplatform.user" 以使用 Vertex 擴充功能。 若未指定，且 `identityType` 不是 `AGENT_IDENTITY`，則會使用專案中的預設 Agent Platform Reasoning Engine 服務代理程式。

警告：預設的 Agent Platform Reasoning Engine 服務代理程式（`service-{projectNumber}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）由專案中所有未指定獨立身分識別或自訂服務帳戶的 Reasoning Engine 共用。授予該服務代理程式的任何權限或密鑰，都可能遭到專案中任何獲准部署或更新代理程式的主體存取（即使未使用 `secretEnv`，也可以直接從代理程式程式碼呼叫 API）。對於 Secret Manager 密鑰等敏感資源，請使用 `identityType = AGENT_IDENTITY`（限制該引擎的 `aiplatform.reasoningEngines.update` 存取權）或專用的自訂 `serviceAccount`。

| JSON 表示法 |
|---|
| ``` { "packageSpec": { object (`PackageSpec`) }, "deploymentSpec": { object (`DeploymentSpec`) }, "classMethods": [ { object } ], "agentFramework": string, "identityType": enum (`IdentityType`), // deployment_source "sourceCodeSpec": { object (`SourceCodeSpec`) }, "containerSpec": { object (`ContainerSpec`) } // Union type "serviceAccount": string } ``` |

## SourceCodeSpec

從原始碼部署的規格。
欄位 `source` `Union type` 指定原始碼的位置。 以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `inlineSource` ``object (`InlineSource`)`` 原始碼直接在請求中提供。
`developerConnectSource` ``object (`DeveloperConnectSource`)`` 原始碼位於由 Developer Connect 管理的 Git 存放區中。
`agentConfigSource` ``object (`AgentConfigSource`)`` 原始碼由代理程式設定產生。
互斥欄位結束。 `language_spec` `Union type` 指定用於建置與執行程式碼的語言專屬設定。 以下是互斥欄位的清單。在回應中，最多只會設定其中一個欄位： `pythonSpec` ``object (`PythonSpec`)`` Python 應用程式的設定。
`imageSpec` ``object (`ImageSpec`)`` 選填。使用自訂設定檔建置映像的設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // source "inlineSource": { object (`InlineSource`) }, "developerConnectSource": { object (`DeveloperConnectSource`) }, "agentConfigSource": { object (`AgentConfigSource`) } // Union type // language_spec "pythonSpec": { object (`PythonSpec`) }, "imageSpec": { object (`ImageSpec`) } // Union type } ``` |

## InlineSource

指定以位元組串流形式提供的原始碼。
欄位 `sourceArchive` `string (bytes 格式)` 必填。僅供輸入。應用程式原始碼封存檔。必須是壓縮的 tarball（.tar.gz）檔案。

Base64 編碼的字串。

| JSON 表示法 |
|---|
| ``` { "sourceArchive": string } ``` |

## DeveloperConnectSource

指定要從透過 Developer Connect 服務管理的 Git 存放區擷取的原始碼。
欄位 `config` ``object (`DeveloperConnectConfig`)`` 必填。Developer Connect 設定，定義要做為原始碼根目錄使用的特定存放區、修訂版本與目錄。

| JSON 表示法 |
|---|
| ``` { "config": { object (`DeveloperConnectConfig`) } } ``` |

## DeveloperConnectConfig

指定從由 Developer Connect 管理的 Git 存放區擷取原始碼的設定，包括要使用的存放區、修訂版本與目錄。
欄位 `gitRepositoryLink` `string` 必填。Developer Connect Git 存放區連結，格式為 `projects/*/locations/*/connections/*/gitRepositoryLink/*`。
`dir` `string` 必填。相對於原始碼根目錄、用於執行建置的目錄。
`revision` `string` 必填。要從 Git 存放區擷取的修訂版本，例如分支、標籤、提交 SHA 或任何 Git 參照。

| JSON 表示法 |
|---|
| ``` { "gitRepositoryLink": string, "dir": string, "revision": string } ``` |

## AgentConfigSource

從代理程式設定部署的規格。
欄位 `adkConfig` ``object (`AdkConfig`)`` 必填。ADK 設定。
`inlineSource` ``object (`InlineSource`)`` 選填。解讀設定所需的任何其他檔案。 若 `inlineSource` 中有 `requirements.txt` 檔案，系統會安裝對應的套件。 若 `inlineSource` 中沒有 `requirements.txt` 檔案，系統會安裝最新版的 `google-adk` 來解讀 ADK 設定。

| JSON 表示法 |
|---|
| ``` { "adkConfig": { object (`AdkConfig`) }, "inlineSource": { object (`InlineSource`) } } ``` |

## AdkConfig

Agent Development Kit (ADK) 的設定。
欄位 `jsonConfig` ``object (`Struct` 格式)`` 必填。JSON 格式的 ADK 設定值。

| JSON 表示法 |
|---|
| ``` { "jsonConfig": { object } } ``` |

## PythonSpec

從原始碼執行 Python 應用程式的規格。
欄位 `version` `string` 選填。要使用的 Python 版本。支援的版本包括 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。
`entrypointModule` `string` 選填。要載入做為進入點的 Python 模組，以完整模組名稱指定。例如：path.to.agent。若未指定，預設為 "agent"。

專案根目錄會加入 Python sys.path，讓匯入作業可以相對於根目錄指定。

若來源為 `agentConfigSource`，就不應設定此欄位。
`entrypointObject` `string` 選填。`entrypointModule` 內要用做應用程式的可呼叫物件名稱。若未指定，預設為 "root_agent"。

若來源為 `agentConfigSource`，就不應設定此欄位。
`requirementsFile` `string` 選填。需求檔案的路徑，相對於原始碼根目錄。若未指定，預設為 "requirements.txt"。

| JSON 表示法 |
|---|
| ``` { "version": string, "entrypointModule": string, "entrypointObject": string, "requirementsFile": string } ``` |

## ImageSpec

根據原始碼目錄中設定檔（亦即 Dockerfile）建置映像（在單一步驟內完成）的映像規格。
欄位 `buildArgs` `map (key: string, value: string)` 選填。要使用的建置引數。這些引數會透過 --build-arg 旗標傳遞。

| JSON 表示法 |
|---|
| ``` { "buildArgs": { string: string, ... } } ``` |

## ContainerSpec

從容器映像部署的規格。
欄位 `imageUri` `string` 必填。要在每個工作站複本上執行的容器映像的 Artifact Registry Docker 映像 URI（例如 us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag）。
`port` `integer` 選填。容器接聽的通訊埠。若未設定，預設為 8080。

| JSON 表示法 |
|---|
| ``` { "imageUri": string, "port": integer } ``` |

## PackageSpec

使用者提供的套件規格，包含經 pickle 序列化的物件與套件需求。
欄位 `pickleObjectGcsUri` `string` 選填。經 pickle 序列化的 Python 物件的 Cloud Storage URI。
`dependencyFilesGcsUri` `string` 選填。tar.gz 格式相依性檔案的 Cloud Storage URI。
`requirementsGcsUri` `string` 選填。`requirements.txt` 檔案的 Cloud Storage URI
`pythonVersion` `string` 選填。Python 版本。支援的值為 3.10、3.11、3.12、3.13、3.14。若未指定，預設值為 3.10。

| JSON 表示法 |
|---|
| ``` { "pickleObjectGcsUri": string, "dependencyFilesGcsUri": string, "requirementsGcsUri": string, "pythonVersion": string } ``` |

## DeploymentSpec

Reasoning Engine 部署的規格。
欄位 `env[]` ``object (`EnvVar`)`` 選填。要隨 Reasoning Engine 部署設定的環境變數。可透過 UpdateReasoningEngine API 更新環境變數。
`secretEnv[]` ``object (`SecretEnvVar`)`` 選填。值為 Secret Manager 中密鑰的環境變數。密鑰必須是與 Reasoning Engine 位於同一專案中的全域密鑰。

在啟動時（以及在以服務帳戶為基礎的部署進行部署驗證期間），Reasoning Engine 會使用其設定的執行階段身分來存取參照的密鑰。請將 Secret Manager Secret Accessor 角色（`roles/secretmanager.secretAccessor`）授予特定密鑰上的獨立每代理身分（`identityType = AGENT_IDENTITY`）或專用的自訂 `serviceAccount`。使用 `AGENT_IDENTITY` 時，請先建立不含 `secretEnv` 的 Reasoning Engine，授予其佈建的代理身分存取權（在 SDK／CLI 傳回的 `effectiveIdentity` 值前方加上 `principal://`，例如 `principal://agents.global...`），然後再更新 Reasoning Engine 以加入 `secretEnv`。

警告：請勿將密鑰存取權授予預設的 Agent Platform Reasoning Engine 服務代理程式（`service-{projectNumber}@gcp-sa-aiplatform-re.iam.gserviceaccount.com`）。該服務代理程式由專案中所有未指定獨立身分識別或自訂服務帳戶的 Reasoning Engine 共用，因此專案中任何有權部署或更新代理程式的主體，都可以存取授予它的密鑰（包括未使用 `secretEnv` 的情況，可直接從代理程式程式碼呼叫 Secret Manager）。另請注意，任何在 `AGENT_IDENTITY` 引擎上擁有 `aiplatform.reasoningEngines.update` 權限的主體，都可以該代理的身分執行程式碼；請據此限制更新權限。
`pscInterfaceConfig` ``object (`PscInterfaceConfig`)`` 選填。PSC-I 的設定。
`agentGatewayConfig` ``object (`AgentGatewayConfig`)`` 選填。Reasoning Engine 部署的 Agent Gateway 設定。
`resourceLimits` `map (key: string, value: string)` 選填。每個容器的資源上限。僅支援 'cpu' 與 'memory' 索引鍵。預設為 {"cpu": "4", "memory": "4Gi"}。

- CPU 僅支援 '1'、'2'、'4'、'6' 與 '8'。如需更多資訊，請前往 <https://cloud.google.com/run/docs/configuring/cpu>。
- 記憶體僅支援 '1Gi'、'2Gi'、... '32 Gi'。
- 如需瞭解不同記憶體值所需的 CPU，請前往 <https://cloud.google.com/run/docs/configuring/memory-limits>
`keepAliveProbe` ``object (`KeepAliveProbe`)`` 選填。指定 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器存活的指定端點相關設定。

傳入空訊息 (`{}`) 即可使用預設的 keep-alive 探查 (`maxSeconds = 3600`)，適用於 `AdkApp` (`agentFramework = "google-adk"`) 部署。自訂 `httpGet` 與 `maxSeconds` 設定僅支援透過 `ContainerSpec` 或 `SourceCodeSpec.ImageSpec` 部署時使用。
`minInstances` `integer` 選填。隨時保持執行狀態的應用程式執行個體數量下限。 預設為 1。範圍：\[0, 75\].
`maxInstances` `integer` 選填。可啟動以處理增加流量的應用程式執行個體數量上限。 預設為 100。範圍：\[1, 1000\].

若已啟用 VPC-SC 或 PSC-I，可接受的範圍為 \[1, 100\].
`containerConcurrency` `integer` 選填。每個容器與代理程式伺服器的並行處理數。建議值：2 \* cpu + 1。預設為 9。

| JSON 表示法 |
|---|
| ``` { "env": [ { object (`EnvVar`) } ], "secretEnv": [ { object (`SecretEnvVar`) } ], "pscInterfaceConfig": { object (`PscInterfaceConfig`) }, "agentGatewayConfig": { object (`AgentGatewayConfig`) }, "resourceLimits": { string: string, ... }, "keepAliveProbe": { object (`KeepAliveProbe`) }, "minInstances": integer, "maxInstances": integer, "containerConcurrency": integer } ``` |

## SecretEnvVar

代表值為 Cloud Secret Manager 中密鑰的環境變數。
欄位 `name` `string` 必填。密鑰環境變數的名稱。
`secretRef` ``object (`SecretRef`)`` 必填。對儲存在 Cloud Secret Manager 中、將為此環境變數提供值的密鑰的參照。

| JSON 表示法 |
|---|
| ``` { "name": string, "secretRef": { object (`SecretRef`) } } ``` |

## SecretRef

對儲存在 Cloud Secret Manager 中、將為此環境變數提供值的密鑰的參照。
欄位 `secret` `string` 必填。Cloud Secret Manager 中密鑰的名稱。格式：{secret_name}。
`version` `string` Cloud Secret Manager 密鑰版本。可以是 'latest'（最新版本）、代表特定版本的整數，或版本別名。

| JSON 表示法 |
|---|
| ``` { "secret": string, "version": string } ``` |

## AgentGatewayConfig

Reasoning Engine 部署的 Agent Gateway 設定。
欄位 `clientToAgentConfig` ``object (`ClientToAgentConfig`)`` 選填。針對 Reasoning Engine 的流量的設定。

未設定時，傳入流量不會透過 Agent Gateway 轉送。
`agentToAnywhereConfig` ``object (`AgentToAnywhereConfig`)`` 選填。源自 Reasoning Engine 的流量的設定。

未設定時，傳出流量不會透過 Agent Gateway 轉送。

| JSON 表示法 |
|---|
| ``` { "clientToAgentConfig": { object (`ClientToAgentConfig`) }, "agentToAnywhereConfig": { object (`AgentToAnywhereConfig`) } } ``` |

## ClientToAgentConfig

針對 Reasoning Engine 的流量的設定。
欄位 `agentGateway` `string` 必填。要用於傳入流量的 Agent Gateway 資源名稱。

必須設定為由 Google 代管的閘道，其 `governed_access_path` 為 `CLIENT_TO_AGENT`。

格式：`projects/{project}/locations/{location}/agentGateways/{agentGateway}`

| JSON 表示法 |
|---|
| ``` { "agentGateway": string } ``` |

## AgentToAnywhereConfig

源自 Reasoning Engine 的流量的設定。
欄位 `agentGateway` `string` 必填。要用於傳出流量的 Agent Gateway 資源名稱。

必須設定為由 Google 代管的閘道，其 `governed_access_path` 為 `AGENT_TO_ANYWHERE`。

格式：`projects/{project}/locations/{location}/agentGateways/{agentGateway}`

| JSON 表示法 |
|---|
| ``` { "agentGateway": string } ``` |

## KeepAliveProbe

代表 keep-alive 探查的設定。包含部署主機應根據探查設定用來保持容器存活的指定端點相關設定。

對於 `ContainerSpec` 或 Dockerfile (`SourceCodeSpec.ImageSpec`) 部署，請指定 `httpGet`（並可選擇性指定 `maxSeconds`，預設為 900 秒）。對於代管的 `AdkApp` (`agentFramework = "google-adk"`) 部署（或執行 `AdkApp` 的 `SourceCodeSpec.ImageSpec` 部署），請傳入空的 `KeepAliveProbe` (`{}`) 以啟用預設的 keep-alive 探查，其 `maxSeconds = 3600`（其他代管框架不支援預設探查）。
欄位 `httpGet` ``object (`HttpGet`)`` 選填。指定探查的 HTTP GET 設定。
`maxSeconds` `integer` 選填。指定透過此探查保持執行個體存活的最長持續時間（以秒為單位），計算起點為上一個請求完成之後。可介於 900 到 3600 秒之間（15 分鐘到 1 小時）。指定 `httpGet` 時預設為 900 秒，使用空的 `KeepAliveProbe` (`{}`) 時則為 3600 秒。

| JSON 表示法 |
|---|
| ``` { "httpGet": { object (`HttpGet`) }, "maxSeconds": integer } ``` |

## HttpGet

指定探查的 HTTP GET 設定。
欄位 `path` `string` 必填。指定 HTTP GET 請求的路徑（例如 `"/is_busy"`）。
`port` `integer` 選填。指定要將請求傳送至的容器通訊埠號碼。

| JSON 表示法 |
|---|
| ``` { "path": string, "port": integer } ``` |

## IdentityType

Reasoning Engine 要使用的身分識別類型。

| 列舉 ||
|---|---|
| `IDENTITY_TYPE_UNSPECIFIED` | 預設值。若已設定 `serviceAccount` 欄位，請使用自訂服務帳戶，否則使用專案中的預設 Agent Platform Reasoning Engine 服務代理程式。與 `SERVICE_ACCOUNT` 的行為相同。警告：預設服務代理程式由專案中所有未指定獨立身分識別或自訂服務帳戶的 Reasoning Engine 共用；安全性指引請參閱 `identityType`。 |
| `SERVICE_ACCOUNT` | 若已設定 `serviceAccount` 欄位，請使用自訂服務帳戶，否則使用專案中的預設 Agent Platform Reasoning Engine 服務代理程式。警告：預設服務代理程式由專案中所有未指定獨立身分識別或自訂服務帳戶的 Reasoning Engine 共用；安全性指引請參閱 `identityType`。 |
| `AGENT_IDENTITY` | 使用 Agent Identity。不得設定 `serviceAccount` 欄位。請限制引擎的 `aiplatform.reasoningEngines.update` 權限，因為任何獲准更新引擎的主體都可以該代理的身分執行程式碼。 |