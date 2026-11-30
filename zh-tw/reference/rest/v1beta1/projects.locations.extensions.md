---
title: "資源：Extension"
original_title: "Resource: Extension"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：Extension

Extension 是供大型語言模型存取外部資料、執行運算等作業的工具。
欄位 `name` `string` 識別碼。此 Extension 的資源名稱。
`displayName` `string` 必填。此 Extension 的顯示名稱。名稱最多可為 128 個字元，可由任何 UTF-8 字元組成。
`description` `string` 選填。此 Extension 的說明。
`createTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Extension 建立時的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`updateTime` ``string (`https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` format)`` 僅供輸出。此 Extension 最近一次更新時的時間戳記。

使用 RFC 3339，產生的輸出一定會經過 Z 正規化，並使用 0、3、6 或 9 位小數。除了 "Z" 之外的偏移量也接受。例如：`"2014-10-02T15:01:23Z"`、`"2014-10-02T15:01:23.045123456Z"` 或 `"2014-10-02T15:01:23+05:30"`。
`etag` `string` 選填。用於執行一致的讀取-修改-寫入更新。若未設定，會執行盲目的「覆寫」更新。
`manifest` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionManifest`)`` 必填。此 Extension 的資訊清單。
`extensionOperations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionOperation`)`` 僅供輸出。支援的作業。
`runtimeConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#RuntimeConfig`)`` 選填。控制此 Extension 執行階段行為的執行階段設定。
`toolUseExamples[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ToolUseExample`)`` 選填。說明將此 Extension 用作工具的用法範例。
`privateServiceConnectConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionPrivateServiceConnectConfig`)`` 選填。此 Extension 的 PrivateServiceConnect 設定。若有指定，與此 Extension 相關聯的服務端點應[在提供的服務 Directory 中註冊私人網路存取權](https://cloud.google.com/service-directory/docs/configuring-private-network-access)。

若服務包含多個具有網路的端點，服務會任意選擇其中一個端點用於 Extension 執行。
`satisfiesPzs` `boolean` 僅供輸出。保留供日後使用。
`satisfiesPzi` `boolean` 僅供輸出。保留供日後使用。

| JSON 表示法 |
|---|
| ``` { "name": string, "displayName": string, "description": string, "createTime": string, "updateTime": string, "etag": string, "manifest": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionManifest`) }, "extensionOperations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionOperation`) } ], "runtimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#RuntimeConfig`) }, "toolUseExamples": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ToolUseExample`) } ], "privateServiceConnectConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionPrivateServiceConnectConfig`) }, "satisfiesPzs": boolean, "satisfiesPzi": boolean } ``` |

## ExtensionManifest

執行階段執行 Extension 所需的資訊清單規格。
欄位 `name` `string` 必填。向 LLM 顯示的 Extension 名稱。名稱最多可為 128 個字元。
`description` `string` 必填。向 LLM 顯示的自然語言說明。說明應描述此 Extension 的用法，且對 LLM 進行推理至關重要。例如，若此 Extension 是資料存放區，您可以讓 LLM 知道其中包含哪些資料。
`apiSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ApiSpec`)`` 必填。不可變更。向 LLM 顯示的 API 規格。
`authConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#AuthConfig`)`` 必填。不可變更。此 Extension 支援的驗證類型。

| JSON 表示法 |
|---|
| ``` { "name": string, "description": string, "apiSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ApiSpec`) }, "authConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#AuthConfig`) } } ``` |

## ApiSpec

向 LLM 顯示的 API 規格。
欄位 `api_spec` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `openApiYaml` `string` 以 Open API 標準與 YAML 格式撰寫的 API 規格。
`openApiGcsUri` `string` 指向 OpenAPI 規格的 Cloud Storage URI。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // api_spec "openApiYaml": string, "openApiGcsUri": string // Union type } ``` |

## AuthConfig

執行此 Extension 的驗證設定。
欄位 `authType` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#AuthType`)`` 驗證機制的類型。
`auth_config` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `apiKeyConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ApiKeyConfig`)`` API 金鑰驗證的設定。
`httpBasicAuthConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#HttpBasicAuthConfig`)`` HTTP Basic 驗證的設定。
`googleServiceAccountConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#GoogleServiceAccountConfig`)`` Google 服務帳戶驗證的設定。
`oauthConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#OauthConfig`)`` 使用者 OAuth 的設定。
`oidcConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#OidcConfig`)`` 使用者 OIDC 驗證的設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "authType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#AuthType`), // auth_config "apiKeyConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ApiKeyConfig`) }, "httpBasicAuthConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#HttpBasicAuthConfig`) }, "googleServiceAccountConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#GoogleServiceAccountConfig`) }, "oauthConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#OauthConfig`) }, "oidcConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#OidcConfig`) } // Union type } ``` |

## ApiKeyConfig

使用 API 金鑰進行驗證的設定。
欄位 `name` `string` 選填。API 金鑰的參數名稱。例如，若 API 請求為 "https://example.com/act?apiKey="，"apiKey" 即為參數名稱。
`apiKeySecret` `string` 選填。儲存 API 金鑰的 SecretManager 密鑰版本資源名稱。格式：`projects/{project}/secrets/{secrete}/versions/{version}`

- 若同時指定 `apiKeySecret` 與 `apiKeyString`，此欄位優先於 `apiKeyString`。

- 若有指定，應將 `secretmanager.versions.access` 權限授予指定資源上的 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。

`httpElementLocation` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#HttpElementLocation`)`` 選填。API 金鑰的位置。

| JSON 表示法 |
|---|
| ``` { "name": string, "apiKeySecret": string, "httpElementLocation": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#HttpElementLocation`) } ``` |

## HttpElementLocation

HTTP 元素所在位置的列舉。

| 列舉 ||
|---|---|
| `HTTP_IN_UNSPECIFIED` |   |
| `HTTP_IN_QUERY` | 元素位於 HTTP 請求查詢中。 |
| `HTTP_IN_HEADER` | 元素位於 HTTP 請求標頭中。 |
| `HTTP_IN_PATH` | 元素位於 HTTP 請求路徑中。 |
| `HTTP_IN_BODY` | 元素位於 HTTP 請求主體中。 |
| `HTTP_IN_COOKIE` | 元素位於 HTTP 請求 Cookie 中。 |

## HttpBasicAuthConfig

HTTP Basic 驗證的設定。
欄位 `credentialSecret` `string` 必填。儲存 base64 編碼憑證的 SecretManager 密鑰版本資源名稱。格式：`projects/{project}/secrets/{secrete}/versions/{version}`

- 若有指定，應將 `secretmanager.versions.access` 權限授予指定資源上的 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。

| JSON 表示法 |
|---|
| ``` { "credentialSecret": string } ``` |

## GoogleServiceAccountConfig

Google 服務帳戶驗證的設定。
欄位 `serviceAccount` `string` 選填。Extension 執行服務所使用的服務帳戶。

- 若有指定服務帳戶，應將 `iam.serviceAccounts.getAccessToken` 權限授予指定服務帳戶上的 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。

- 若未指定，將使用 Agent Platform Extension 服務代理來執行此 Extension。

| JSON 表示法 |
|---|
| ``` { "serviceAccount": string } ``` |

## OauthConfig

使用者 OAuth 的設定。
欄位 `oauth_config` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `accessToken` `string` Extension 端點的存取 token。僅用於在請求時從 \[\[ExecuteExtensionRequest.runtime_auth_config\]\] 傳播 token。
`serviceAccount` `string` 用於產生存取 token 以執行此 Extension 的服務帳戶。

- 若有指定服務帳戶，應將 `iam.serviceAccounts.getAccessToken` 權限授予所提供服務帳戶上的 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // oauth_config "accessToken": string, "serviceAccount": string // Union type } ``` |

## OidcConfig

使用者 OIDC 驗證的設定。
欄位 `oidc_config` `Union type` 以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `idToken` `string` Extension 端點的 OpenID Connect 格式 id token。僅用於在請求時從 \[\[ExecuteExtensionRequest.runtime_auth_config\]\] 傳播 token。
`serviceAccount` `string` 用於產生由 Google OIDC 提供者 (accounts.google.com) 簽署、與 OpenID Connect (OIDC) 相容的 JWT token，以供 Extension 端點使用的服務帳戶 (<https://cloud.google.com/iam/docs/create-short-lived-credentials-direct#sa-credentials-oidc>)。

- token 的對象將設為 OpenApi 規格中定義的伺服器網址中的 URL。

- 若有提供服務帳戶，服務帳戶應將 `iam.serviceAccounts.getOpenIdToken` 權限授予 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。

互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { // oidc_config "idToken": string, "serviceAccount": string // Union type } ``` |

## AuthType

驗證的類型。

| 列舉 ||
|---|---|
| `AUTH_TYPE_UNSPECIFIED` |   |
| `NO_AUTH` | 無驗證。 |
| `API_KEY_AUTH` | API 金鑰驗證。 |
| `HTTP_BASIC_AUTH` | HTTP Basic 驗證。 |
| `GOOGLE_SERVICE_ACCOUNT_AUTH` | Google 服務帳戶驗證。 |
| `OAUTH` | OAuth 驗證。 |
| `OIDC_AUTH` | OpenID Connect (OIDC) 驗證。 |

## ExtensionOperation

Extension 的作業。
欄位 `operationId` `string` 可在 Extension 中唯一識別各項作業的作業 ID。請參閱 <https://swagger.io/specification/> 中的「Operation Object」。

此欄位是從 OpenAPI 規格剖析而來。對於 HTTP Extension，若規格中不存在此欄位，我們會根據 HTTP 方法與路徑產生一個。
`functionDeclaration` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionDeclaration`)`` 僅供輸出。依 OpenAPI 規格定義的函式宣告結構化表示法。

| JSON 表示法 |
|---|
| ``` { "operationId": string, "functionDeclaration": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/FunctionDeclaration`) } } ``` |

## RuntimeConfig

執行此 Extension 的執行階段設定。
欄位 `defaultParams` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 選填。將為此 Extension 的所有執行作業設定的預設參數。若有指定，參數值可在請求時由 \[\[ExecuteExtensionRequest.operation_params\]\] 中的值覆寫。

結構應為對應表的形式，以參數名稱為鍵、實際參數值為值。例如，若此作業要求將參數 "name" 設為 "abc"，您可以將其設為類似 {"name": "abc"} 的值。
`GoogleFirstPartyExtensionConfig` `Union type` Google 第一方 Extension 的執行階段設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `codeInterpreterRuntimeConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#CodeInterpreterRuntimeConfig`)`` 程式碼解譯器 Extension 的程式碼執行執行階段設定。
`vertexAiSearchRuntimeConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#VertexAISearchRuntimeConfig`)`` Agent Platform Search Extension 的執行階段設定。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "defaultParams": { object }, // GoogleFirstPartyExtensionConfig "codeInterpreterRuntimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#CodeInterpreterRuntimeConfig`) }, "vertexAiSearchRuntimeConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#VertexAISearchRuntimeConfig`) } // Union type } ``` |

## CodeInterpreterRuntimeConfig

欄位 `fileInputGcsBucket` `string` 選填。此 Extension 檔案輸入用的 Cloud Storage 值區。若有指定，支援來自 Cloud Storage 值區的輸入。應將此值區的檔案讀取權授予 Vertex Extension Custom code 服務代理。若未指定，此 Extension 只會接受請求主體中的檔案內容，並拒絕 Cloud Storage 檔案輸入。
`fileOutputGcsBucket` `string` 選填。此 Extension 檔案輸出用的 Cloud Storage 值區。若有指定，將所有輸出檔案寫入 Cloud Storage 值區。應將此值區的檔案寫入權授予 Vertex Extension Custom code 服務代理。若未指定，檔案內容將在回應主體中輸出。

| JSON 表示法 |
|---|
| ``` { "fileInputGcsBucket": string, "fileOutputGcsBucket": string } ``` |

## VertexAISearchRuntimeConfig

欄位 `servingConfigName` `string` 選填。Agent Platform Search 服務設定名稱。格式：`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{servingConfig}`
`engineId` `string` 選填。Agent Platform Search 引擎 ID。此 ID 用於建構搜尋請求。設定此 engineId 後，API 會使用預設值建構服務設定，以代使用者呼叫搜尋 API。engineId 與 servingConfigName 不可同時為空。

| JSON 表示法 |
|---|
| ``` { "servingConfigName": string, "engineId": string } ``` |

## ToolUseExample

工具用法的單一範例。
欄位 `displayName` `string` 必填。此範例的顯示名稱。
`query` `string` 必填。應路由至此工具的查詢。
`requestParams` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 執行此工具所用的請求參數。
`responseParams` ``object (`https://protobuf.dev/reference/protobuf/google.protobuf#struct` format)`` 此工具產生的回應參數。
`responseSummary` `string` 針對使用者查詢的工具回應摘要。
`Target` `Union type` 要使用的目標工具。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `extensionOperation` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionOperation_1`)`` 要呼叫的 Extension 作業。
`functionName` `string` 要呼叫的函式名稱。
互斥欄位結束。

| JSON 表示法 |
|---|
| ``` { "displayName": string, "query": string, "requestParams": { object }, "responseParams": { object }, "responseSummary": string, // Target "extensionOperation": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions#ExtensionOperation_1`) }, "functionName": string // Union type } ``` |

## ExtensionOperation

識別 Extension 的一項作業。
欄位 `extension` `string` 此 Extension 的資源名稱。
`operationId` `string` 必填。此 Extension 的作業 ID。

| JSON 表示法 |
|---|
| ``` { "extension": string, "operationId": string } ``` |

## ExtensionPrivateServiceConnectConfig

此 Extension 的 PrivateExtensionConfig 設定。
欄位 `serviceDirectory` `string` 必填。已註冊與此 Extension 相關聯之服務端點的服務 Directory 資源名稱。格式：`projects/{projectId}/locations/{locationId}/namespaces/{namespaceId}/services/{serviceId}`

- 應將資源上的 `servicedirectory.viewer` 與 `servicedirectory.pscAuthorizedService` 角色授予 Agent Platform Extension 服務代理 (<https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents>)。

| JSON 表示法 |
|---|
| ``` { "serviceDirectory": string } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/delete` | 刪除 Extension。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/execute` | 針對指定 Extension 執行請求。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/get` | 取得 Extension。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/import` | 匯入 Extension。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/list` | 列出某個位置中的 Extension。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/patch` | 更新 Extension。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.extensions/query` | 使用預設控制器查詢 Extension。 |
