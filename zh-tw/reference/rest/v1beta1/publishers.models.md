---
title: "資源：PublisherModel"
original_title: "Resource: PublisherModel"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models"
lastmod: "2026-09-01T18:06:28+00:00"
---

## 資源：PublisherModel

Model Garden 發布者模型。
欄位 `name` `string` 僅供輸出。 識別碼。PublisherModel 的資源名稱。
`versionId` `string` 僅供輸出。 不可變更。 PublisherModel 的版本 ID。當新的模型版本上傳至既有的模型 ID 之下時，就會提交一個新版本。它是以字串表示的自動遞增十進位數字。
`openSourceCategory` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenSourceCategory`)`` 必填。 表示發布者模型的開放原始碼類別。
`parent` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Parent`)`` 選填。 此模型客製化所依據的父模型。例如：Vision API、Natural Language API、LaMDA、T5 等。基礎模型沒有父模型。
`supportedActions` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#CallToAction`)`` 選填。 支援的行動呼籲選項。
`frameworks[]` `string` 選填。 關於模型 Frameworks 的額外資訊。
`launchStage` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#LaunchStage`)`` 選填。 表示模型的發布階段。
`versionState` ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#VersionState`)`` 選填。 表示模型版本的狀態。
`publisherModelTemplate` `string` 選填。 僅供輸出。 不可變更。 用於表示此模型具有發布者模型，並提供發布者模型資源名稱的範本。
`predictSchemata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata`)`` 選填。 描述 PublisherModel 預測與說明格式的結構描述，透過 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/predict#google.cloud.aiplatform.v1beta1.PredictionService.Predict` 提供與傳回。

| JSON 表示法 |
|---|
| ``` { "name": string, "versionId": string, "openSourceCategory": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenSourceCategory`), "parent": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Parent`) }, "supportedActions": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#CallToAction`) }, "frameworks": [ string ], "launchStage": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#LaunchStage`), "versionState": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#VersionState`), "publisherModelTemplate": string, "predictSchemata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/PredictSchemata`) } } ``` |

## OpenSourceCategory

代表 PublisherModel 開放原始碼類別的列舉。

| Enums ||
|---|---|
| `OPEN_SOURCE_CATEGORY_UNSPECIFIED` | 開放原始碼類別未指定，不應使用。 |
| `PROPRIETARY` | 用於表示 PublisherModel 並非開放原始碼。 |
| `GOOGLE_OWNED_OSS_WITH_GOOGLE_CHECKPOINT` | 用於表示 PublisherModel 是 Google 擁有的開放原始碼模型，並附 Google 檢查點。 |
| `THIRD_PARTY_OWNED_OSS_WITH_GOOGLE_CHECKPOINT` | 用於表示 PublisherModel 是第三方擁有的開放原始碼模型，並附 Google 檢查點。 |
| `GOOGLE_OWNED_OSS` | 用於表示 PublisherModel 是 Google 擁有的純開放原始碼模型。 |
| `THIRD_PARTY_OWNED_OSS` | 用於表示 PublisherModel 是第三方擁有的純開放原始碼模型。 |

## Parent

關於模型父模型的資訊。
欄位 `displayName` `string` 必填。 父模型的顯示名稱。例如：LaMDA、T5、Vision API、Natural Language API。
`reference` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ResourceReference`)`` 選填。 Google Cloud 資源名稱或 URI 參照。

| JSON 表示法 |
|---|
| ``` { "displayName": string, "reference": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ResourceReference`) } } ``` |

## ResourceReference

對資源的參照。
欄位 `reference` `Union type` 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `uri` `string` 資源的 URI。
`resourceName` `string` Google Cloud 資源的資源名稱。
`useCase
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

資源的使用案例（CUJ）。
`description
(deprecated)` `string`

> [!WARNING]
> This item is deprecated!

資源的說明。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // reference "uri": string, "resourceName": string, "useCase": string, "description": string // Union type } ``` |

## CallToAction

可對此 Publisher Model 採取的動作。
欄位 `viewRestApi` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ViewRestApi`)`` 選填。 用於查看 REST API 文件。
`openNotebook` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 開啟 PublisherModel 的筆記本。
`createApplication` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 使用 PublisherModel 建立應用程式。
`openFineTuningPipeline` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 開啟 PublisherModel 的微調管線。
`openPromptTuningPipeline` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 開啟 PublisherModel 的提示詞微調管線。
`openGenie` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 開啟 Genie／Playground。
`deploy` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Deploy`)`` 選填。 將 PublisherModel 部署至 Vertex 端點。
`multiDeployVertex` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployVertex`)`` 選填。 將 PublisherModel 部署至 Vertex 端點的多組設定。
`deployGke` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployGke`)`` 選填。 將 PublisherModel 部署至 Google Kubernetes Engine。
`openGenerationAiStudio` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 在 Generation AI Studio 中開啟。
`requestAccess` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 請求存取權。
`openEvaluationPipeline` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 選填。 開啟 PublisherModel 的評估管線。
`openNotebooks` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenNotebooks`)`` 選填。 開啟 PublisherModel 的筆記本。
`openFineTuningPipelines` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenFineTuningPipelines`)`` 選填。 開啟 PublisherModel 的微調管線。

| JSON 表示法 |
|---|
| ``` { "viewRestApi": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ViewRestApi`) }, "openNotebook": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "createApplication": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "openFineTuningPipeline": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "openPromptTuningPipeline": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "openGenie": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "deploy": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Deploy`) }, "multiDeployVertex": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployVertex`) }, "deployGke": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployGke`) }, "openGenerationAiStudio": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "requestAccess": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "openEvaluationPipeline": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) }, "openNotebooks": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenNotebooks`) }, "openFineTuningPipelines": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#OpenFineTuningPipelines`) } } ``` |

## ViewRestApi

REST API 文件。
欄位 `documentations[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Documentation`)`` 必填。
`title` `string` 必填。 查看 REST API 的標題。

| JSON 表示法 |
|---|
| ``` { "documentations": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Documentation`) } ], "title": string } ``` |

## Documentation

一份具名的文件。
欄位 `title` `string` 必填。 例如：OVERVIEW、USE CASES、DOCUMENTATION、SDK \& SAMPLES、JAVA、NODE.JS 等。
`content` `string` 必填。 此份文件的內容（Markdown 格式）。

| JSON 表示法 |
|---|
| ``` { "title": string, "content": string } ``` |

## RegionalResourceReferences

區域性資源名稱或 URI。鍵為區域，例如：us-central1、europe-west2、global 等。
欄位 `references` ``map (key: string, value: object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ResourceReference`))`` 必填。
`title` `string` 必填。
`resourceTitle` `string` 選填。 資源的標題。
`resourceUseCase` `string` 選填。 資源的使用案例（CUJ）。
`resourceDescription` `string` 選填。 資源的說明。

| JSON 表示法 |
|---|
| ``` { "references": { string: { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#ResourceReference`) }, ... }, "title": string, "resourceTitle": string, "resourceUseCase": string, "resourceDescription": string } ``` |

## OpenNotebooks

開啟筆記本。
欄位 `notebooks[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 必填。 指向筆記本的區域性資源參照。

| JSON 表示法 |
|---|
| ``` { "notebooks": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) } ] } ``` |

## OpenFineTuningPipelines

開啟微調管線。
欄位 `fineTuningPipelines[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`)`` 必填。 指向微調管線的區域性資源參照。

| JSON 表示法 |
|---|
| ``` { "fineTuningPipelines": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#RegionalResourceReferences`) } ] } ``` |

## Deploy

上傳模型（UploadModel）或部署模型／建立端點（DeployModel/CreateEndpoint）請求所需的模型中繼資料。
欄位 `modelDisplayName` `string` 選填。 預設的模型顯示名稱。
`largeModelReference` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#LargeModelReference`)`` 選填。 大型模型參照。設定此欄位時，不需要 modelArtifactSpec。
`containerSpec` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`)`` 選填。 在 Agent Platform 中部署此模型時要使用的容器規格。大型模型不具備此欄位。
`artifactUri` `string` 選填。 包含模型成品及其所有支援檔案的目錄路徑。
`title` `string` 必填。 區域性資源參照的標題。
`publicArtifactUri` `string` 選填。 用於暫時存取 Cloud Storage 中模型成品的已簽署 URI。
`prediction_resources` `Union type` DeployedModel 使用的預測（例如機器）資源。 以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： `dedicatedResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`)`` 專屬於 DeployedModel 且需要較高程度手動設定的資源說明。
`automaticResources` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`)`` 在很大程度上由 Agent Platform 決定、僅需少量額外設定的資源說明。
`sharedResources` `string` 要部署到的共用 DeploymentResourcePool 的資源名稱。格式： `projects/{project}/locations/{location}/deploymentResourcePools/{deploymentResourcePool}`
互斥欄位清單結束。 `deployTaskName` `string` 選填。 部署工作的名稱（例如："text to image generation"）。
`deployMetadata` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployMetadata`)`` 選填。 關於此部署設定的中繼資料資訊。

| JSON 表示法 |
|---|
| ``` { "modelDisplayName": string, "largeModelReference": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#LargeModelReference`) }, "containerSpec": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/ModelContainerSpec`) }, "artifactUri": string, "title": string, "publicArtifactUri": string, // prediction_resources "dedicatedResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/DedicatedResources`) }, "automaticResources": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AutomaticResources`) }, "sharedResources": string // Union type "deployTaskName": string, "deployMetadata": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#DeployMetadata`) } } ``` |

## LargeModelReference

包含大型模型的相關資訊。
欄位 `name` `string` 必填。 大型基礎模型或預建模型的唯一名稱。例如：「chat-bison」、「text-bison」。或附版本 ID 的模型名稱，例如：「chat-bison@001」、「text-bison@005」等。

| JSON 表示法 |
|---|
| ``` { "name": string } ``` |

## DeployMetadata

用於管理部署設定的部署相關中繼資料資訊。
欄位 `labels` `map (key: string, value: string)` 選填。 部署設定的標籤。用於管理部署設定，例如驗證、部署設定的來源等。
`sampleRequest` `string` 選填。 已部署端點的範例請求。

| JSON 表示法 |
|---|
| ``` { "labels": { string: string, ... }, "sampleRequest": string } ``` |

## DeployVertex

部署 PublisherModel 的多組設定。
欄位 `multiDeployVertex[]` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Deploy`)`` 選填。 一鍵部署設定。

| JSON 表示法 |
|---|
| ``` { "multiDeployVertex": [ { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models#Deploy`) } ] } ``` |

## DeployGke

PublisherModel GKE 部署的設定
欄位 `gkeYamlConfigs[]` `string` 選填。 YAML 格式的 GKE 部署設定。

| JSON 表示法 |
|---|
| ``` { "gkeYamlConfigs": [ string ] } ``` |

## LaunchStage

代表 PublisherModel 發布階段的列舉。

| Enums ||
|---|---|
| `LAUNCH_STAGE_UNSPECIFIED` | 模型發布階段未指定。 |
| `EXPERIMENTAL` | 用於表示 PublisherModel 處於實驗性發布階段，僅提供給少數客戶。 |
| `PRIVATE_PREVIEW` | 用於表示 PublisherModel 處於非公開預覽發布階段，僅提供給少數客戶，不過客戶數量比實驗性發布多。預覽是用來取得客戶意見回饋的第一個發布階段。 |
| `PUBLIC_PREVIEW` | 用於表示 PublisherModel 處於公開預覽發布階段，提供給所有客戶，但不支援正式工作負載。 |
| `GA` | 用於表示 PublisherModel 處於 GA 發布階段，提供給所有客戶，且已可投入正式工作負載。 |

## VersionState

代表 PublicModelVersion 狀態的列舉。

| Enums ||
|---|---|
| `VERSION_STATE_UNSPECIFIED` | 版本狀態未指定。 |
| `VERSION_STATE_STABLE` | 用於表示版本為穩定版。 |
| `VERSION_STATE_UNSTABLE` | 用於表示版本為不穩定版。 |

| ## Methods ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/get` | 取得 Model Garden 發布者模型。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/publishers.models/list` | 列出 Model Garden 中的發布者模型。 |