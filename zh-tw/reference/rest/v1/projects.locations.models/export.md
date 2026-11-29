---
title: "方法：projects.locations.models.export"
original_title: "Method: projects.locations.models.export"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export"
lastmod: "2026-10-22T16:02:32+00:00"
---

**完整名稱**：projects.locations.models.export

將經過訓練、可匯出的 Model 匯出至使用者指定的位置。若 Model 至少有一個 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_export_formats`，即視為可匯出。

### 端點

post `https://{service-endpoint}/v1/{name}:export`   
其中 `{service-endpoint}` 是其中一個[支援的服務端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest#rest_endpoints)。

### 路徑參數

`name` `string` 必填。要匯出的 Model 資源名稱。資源名稱可包含版本 ID 或版本別名以指定版本；若未指定版本，將匯出預設版本。

### 請求主體

請求主體包含具有以下結構的資料：
欄位 `outputConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export#OutputConfig`)`` 必填。所需的輸出位置與設定。

### 回應主體

若成功，回應主體包含 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ListOperationsResponse#Operation` 的執行個體。

### IAM 權限

需要在 `name` 資源上具備以下 [IAM](https://cloud.google.com/iam/docs) 權限：

- `aiplatform.models.export`

詳情請參閱 [IAM 文件](https://cloud.google.com/iam/docs).

## OutputConfig

Model 匯出的輸出設定。
欄位 `exportFormatId` `string` Model 必須匯出的格式 ID。每個 Model 都會列出 `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.supported_export_formats`。若此處未提供值，則預設使用該 Model 支援格式清單中的第一個格式。
`artifactDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`)`` 要寫入 Model 成果的 Cloud Storage 位置。在指定為目標的目錄下，會建立一個名稱為「`model-export-<model-display-name>-<timestamp-of-export-call>`」的新目錄，其中 timestamp 採用 YYYY-MM-DDThh:mm:ss.sssZ ISO-8601 格式。在該目錄內，會寫入 Model 及其所有支援檔案。只有在 \[Model.supported_export_formats\] 物件的 `exportableContent` 欄位包含 `ARTIFACT` 時，才應設定此欄位。
`imageDestination` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export#ContainerRegistryDestination`)`` 要將 Model 容器映像檔複製到的 Google Artifact Registry URI。只有在 \[Model.supported_export_formats\] 物件的 `exportableContent` 欄位包含 `IMAGE` 時，才應設定此欄位。

| JSON 表示法 |
|---|
| ``` { "exportFormatId": string, "artifactDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#GcsDestination`) }, "imageDestination": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models/export#ContainerRegistryDestination`) } } ``` |

## ContainerRegistryDestination

容器映像檔的 Artifact Registry 位置。
欄位 `outputUri` `string` 必填。容器映像檔的 Artifact Registry URI。目前僅支援 Google Artifact Registry。接受的形式如下：

- Google Artifact Registry 路徑。例如：`gcr.io/projectId/imageName:tag`。

- Artifact Registry 路徑。例如：`us-central1-docker.pkg.dev/projectId/repoName/imageName:tag`。

若未指定標籤，將使用 "latest" 作為預設標籤。

| JSON 表示法 |
|---|
| ``` { "outputUri": string } ``` |
