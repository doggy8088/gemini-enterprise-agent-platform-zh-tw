---
title: "請求回應記錄"
original_title: "Request-Response Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Gemini Enterprise Agent Platform 可以記錄 Gemini 與受支援合作夥伴模型的請求與回應樣本。記錄會儲存至 BigQuery 資料表，供檢視與分析。此外，Agent Platform 可以將特定 Advanced AI 模型的請求回應記錄與某些 MaaS 合作夥伴共用，協助您履行對這些 MaaS 合作夥伴的義務。

本頁說明如何為基礎模型與微調模型設定請求回應記錄。

> [!NOTE]
> 如要查看請求回應記錄的範例，
> 請在下列其中一個環境中執行「Intro to Request and Response Logging with Gemini」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/logging/intro_request_response_logging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Flogging%2Fintro_request_response_logging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/logging/intro_request_response_logging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/logging/intro_request_response_logging.ipynb)

## 支援記錄的 API 方法

所有使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 或 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 的 Gemini 模型都支援請求回應記錄。

下列使用 [`rawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/rawPredict.md.txt) 或 [`streamRawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamRawPredict.md.txt) 的合作夥伴模型也同樣支援：

- Anthropic Claude

## 基礎模型的請求回應記錄

您可以使用 REST API 或 Python SDK，為基礎模型設定請求回應記錄。記錄設定可能需要幾分鐘才會生效。

### 啟用請求回應記錄

請選取下列其中一個分頁標籤，查看為基礎模型啟用請求回應記錄的說明。

對於 Anthropic 模型，記錄設定僅支援 REST。請透過 REST API 啟用記錄設定：將 publisher 設為 `anthropic`，並將模型名稱設為[受支援的 Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt)之一。

### Python SDK

此方法可用來建立或更新 `PublisherModelConfig`。

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

publisher_model = GenerativeModel("gemini-2.5-flash")

# Set logging configuration
publisher_model.set_request_response_logging_config(
    enabled=True,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME",
    enable_otel_logging=True
    )
```

### REST API

使用 `setPublisherModelConfig` 建立或更新 `PublisherModelConfig`：


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>: 模型資源的區域，後接 `-`。例如 `us-central1-`。如果使用全球端點，請留空。請求回應記錄支援[模型支援的所有區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型資源的區域。如果使用全球端點，請輸入 `global`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 發布者名稱。例如 `google`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `gemini-2.0-flash-001`。
- <var class="edit" scope="SAMPLING_RATE" translate="no">SAMPLING_RATE</var>: 若要降低儲存成本，您可以設定 0 到 1 之間的數字，定義要記錄的請求比例。例如，值為 1 表示記錄所有請求，值為 0.1 表示記錄 10% 的請求。
- <var class="edit" scope="BQ_URI" translate="no">BQ_URI</var>: 用於記錄的 BigQuery 資料表的 URI。例如 `bq://PROJECT_ID.DATASET_NAME.TABLE_NAME`。如果您使用全球端點（`LOCATION` 設為 `global`），必須指定現有的 BigQuery 資料集，例如 `bq://PROJECT_ID.DATASET_NAME` 或 `bq://PROJECT_ID.DATASET_NAME.TABLE_NAME`。如果您使用區域端點且僅指定專案 ID（`bq://PROJECT_ID`），系統會建立一個名為 `publishers_PUBLISHER_models_MODEL_ENDPOINT_ID` 的資料集，其中 `PUBLISHER` 與 `MODEL` 遵循 [BigQuery 命名規則](https://docs.cloud.google.com/bigquery/docs/datasets.md.txt#dataset-naming)。如果您未指定資料表名稱，系統會建立一個名為 `request_response_logging` 的資料表。


HTTP 方法與 URL：

```
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```


請求 JSON 主體：

```
{
  "publisherModelConfig": {
     "loggingConfig": {
       "enabled": true,
       "samplingRate": SAMPLING_RATE,
       "bigqueryDestination": {
         "outputUri": "bq://BQ_URI"
       },
       "enableOtelLogging": true
     }
   }
 }
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.SetPublisherModelConfigOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-11T22:42:54.283184Z",
      "updateTime": "2025-03-11T22:42:54.283184Z"
    }
  }
}
```

<br />

### 取得記錄設定

使用 REST API 取得基礎模型的請求回應記錄設定。在您使用 `setPublisherModelConfig` 設定 `PublisherModelConfig` 資源之前，請求回應記錄預設為停用。

### REST API

使用 `fetchPublisherModelConfig` 取得請求回應記錄設定：


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型資源的位置。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 發布者名稱。例如 `google`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `gemini-2.0-flash-001`。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

#### Response

```
{
  "loggingConfig": {
    "enabled": true,
    "samplingRate": 1,
    "bigqueryDestination": {
      "outputUri": "bq://output-uri"
    },
    "enableOtelLogging": true
  }
}
```

如果指定位置的模型尚未設定請求回應記錄，請求會傳回 `404 NOT_FOUND` 錯誤。此錯誤表示不存在 `PublisherModelConfig` 資源，且請求回應記錄處於預設的停用狀態。如果請求回應記錄先前曾設定、之後又停用，回應會在 `loggingConfig` 欄位中傳回 `"enabled": false`。如果已為模型設定與 MaaS 合作夥伴共用請求回應記錄，回應也會包含 `dataSharingEnabledProvider` 欄位（請參閱[與 MaaS 合作夥伴共用請求與回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging#share-requests-responses-with-maas-partners)）。

<br />

### 停用記錄

使用 REST API 或 Python SDK，停用基礎模型的請求回應記錄。

### Python SDK

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

publisher_model = GenerativeModel("gemini-2.5-flash")

# Disable logging
publisher_model.set_request_response_logging_config(
    enabled=False,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    )
```

### REST API

使用 `setPublisherModelConfig` 停用記錄：


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型資源的位置。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 發布者名稱。例如 `google`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `gemini-2.0-flash-001`。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```


請求 JSON 主體：

```
{
  "publisherModelConfig": {
     "loggingConfig": {
       "enabled": false
     }
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

#### Response

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1beta1.SetPublisherModelConfigOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-03-11T22:42:54.283184Z",
      "updateTime": "2025-03-11T22:42:54.283184Z"
    }
  }
}
```

<br />

## 微調模型的請求回應記錄

您可以使用 REST API 或 Python SDK，為微調模型設定請求回應記錄。

> [!NOTE]
> **注意：** 在 Preview 階段，您必須使用 v1beta1 版的 REST API，才能看到更新後的 BigQuery 記錄結構定義。

### 啟用請求回應記錄

請選取下列其中一個分頁標籤，查看為微調模型啟用請求回應記錄的說明。

### Python SDK

此方法可用來更新端點的請求回應記錄設定。

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

tuned_model = GenerativeModel(f"projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/ENDPOINT_ID")

# Set logging configuration
tuned_model.set_request_response_logging_config(
    enabled=True,
    sampling_rate=1.0,
    bigquery_destination=f"bq://{PROJECT_ID}.DATASET_NAME.TABLE_NAME",
    enable_otel_logging=True,
    )
```

### REST API

您只能在使用 [`projects.locations.endpoints.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/create.md.txt) 建立端點時，或使用 [`projects.locations.endpoints.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/patch.md.txt) 修補現有端點時，啟用請求回應記錄。

請求與回應是在端點層級記錄，因此傳送給同一端點下任何已部署模型的請求都會被記錄。

[建立或修補端點](https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment#deploy_a_model_to_an_endpoint)時，請在 [Endpoint 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) 的 `predictRequestResponseLoggingConfig` 欄位中填入下列項目：

- `enabled`：設為 `True` 以啟用請求回應記錄。

- `samplingRate`：若要降低儲存成本，您可以設定 0 到 1 之間的數字，定義要記錄的請求比例。例如，值為 1 表示記錄所有請求，值為 0.1 表示記錄 10% 的請求。

- [`BigQueryDestination`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination.md.txt): the
  用於記錄的 BigQuery 資料表。如果您僅指定專案 ID，系統會建立一個名為 `ENDPOINT_DISPLAYNAMEENDPOINT_ID` 的資料集，其中 `ENDPOINT_DISPLAY_NAME` 遵循 [BigQuery 命名規則](https://cloud.google.com/bigquery/docs/datasets#dataset-naming)。如果您未指定資料表名稱，系統會建立一個名為 `request_response_logging` 的資料表。

- `enableOtelLogging`：設為 `true`，即可在預設的請求回應記錄之外，另外啟用 [OpenTelemetry (OTEL)](https://opentelemetry.io/docs/specs/otel/logs/) 記錄。

如要查看 BigQuery 資料表結構定義，請參閱[記錄資料表結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#schema)。

以下是一個設定範例：

```
{
  "predictRequestResponseLoggingConfig": {
    "enabled": true,
    "samplingRate": 0.5,
    "bigqueryDestination": {
      "outputUri": "bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    },
    "enableOtelLogging": true
  }
}
```

### 取得記錄設定

使用 REST API 取得微調模型的請求回應記錄設定。

### REST API


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 端點資源的位置。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `gemini-2.0-flash-001`。
- <var class="edit" scope="ENDPOINT_ID" translate="no">ENDPOINT_ID</var>: 端點的 ID。


HTTP 方法與 URL：

```
GET https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

#### Response

```
{
  "loggingConfig": {
    "enabled": true,
    "samplingRate": 1,
    "bigqueryDestination": {
      "outputUri": "bq://output-uri"
    },
    "enableOtelLogging": true
  }
}
```

<br />

### 停用記錄設定

停用端點的請求回應記錄設定。

### Python SDK

```python
# Specify the preview version of GenerativeModel
import vertexai
from vertexai.preview.generative_models import(
    GenerativeModel,
    )

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"

vertexai.init(project=PROJECT_ID, location=LOCATION)

tuned_model = GenerativeModel(f"projects/{PROJECT_ID}/locations/{LOCATION}/endpoints/ENDPOINT_ID")

# Disable logging
tuned_model.set_request_response_logging_config(
    enabled=False,
    sampling_rate=1.0,
    bigquery_destination="bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
    )
```

### REST API

```
{
"predictRequestResponseLoggingConfig": {
  "enabled": false
}
}
```

## 記錄資料表結構定義

在 BigQuery 中，記錄會使用下列結構定義儲存：

| 欄位名稱 | 類型 | 備註 |
|---|---|---|
| endpoint | STRING | 微調模型所部署端點的資源名稱。 |
| deployed_model_id | STRING | 部署至端點的微調模型的已部署模型 ID。 |
| logging_time | TIMESTAMP | 執行記錄的時間，大致為回應傳回的時間。 |
| request_id | NUMERIC | 依 API 請求自動產生的整數請求 ID。 |
| request_payload | STRING | 為合作夥伴模型記錄，以及與 Agent Platform 端點請求回應記錄的回溯相容性而包含。 |
| response_payload | STRING | 為合作夥伴模型記錄，以及與 Agent Platform 端點請求回應記錄的回溯相容性而包含。 |
| model | STRING | 模型資源名稱。 |
| model_version | STRING | 模型版本。Gemini 模型通常為 "default"。 |
| api_method | STRING | generateContent, streamGenerateContent, rawPredict, streamRawPredict |
| full_request | JSON | 完整的 `GenerateContentRequest`。 |
| full_response | JSON | 完整的 `GenerateContentResponse`。 |
| metadata | JSON | 呼叫的任何中繼資料；包含請求延遲。 |
| otel_log | JSON | OpenTelemetry 結構定義格式的記錄。僅在記錄設定中啟用 `otel_logging` 時可用。 |

請注意，大於 BigQuery [write API 10MB 資料列上限](https://docs.cloud.google.com/bigquery/quotas#write-api-limits) 的請求回應配對不會被記錄。

## 與 MaaS 合作夥伴共用請求與回應

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

對於某些 Advanced AI 模型，部分 MaaS 合作夥伴要求以防竄改的方式，將提示詞與回應的記錄與其信任與安全團隊共用，以便監控潛在的濫用行為。舉例來說，Anthropic Advanced AI 的使用受 Anthropic [Service Specific Terms](https://www.anthropic.com/legal/service-specific-terms) 第 F 節規範。當 `dataSharingEnabledProvider` 功能啟用時，依 [Advanced AI Safety Addendum](https://cloud.google.com/terms/advanced-ai-safety-addendum) 記錄的請求與回應會即時與 MaaS 合作夥伴共用。

如以下各節所述，您可以使用 [`setPublisherModelConfig` API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.publishers.models/setPublisherModelConfig.md.txt) 啟用防竄改的請求回應記錄共用。

### 支援的模型

下表列出支援共用請求與回應的 MaaS 合作夥伴與模型：

| 支援的 MaaS 合作夥伴 | 支援的模型 |
|---|---|
| Anthropic | - Claude Mythos Preview - Claude Mythos 5 - Anthropic's Claude Fable 5 on Google Cloud |

MaaS 合作夥伴與模型必須相符。請求回應記錄只能與發布該模型的 MaaS 合作夥伴共用。

### 事前準備

Google 必須先取得本專案對 Advanced AI Safety Addendum 的同意，才能啟用資料共用。如需附錄的更多資訊，請參閱 [Advanced AI safety](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt#advanced-ai-safety)。

您不需要為 BigQuery 啟用請求回應記錄，也能使用請求回應記錄共用。

### 限制

受 VPC Service Controls 保護的專案預設無法與 MaaS 合作夥伴共用資料。不支援設定 VPC Service Controls 輸出規則。若要為受 VPC Service Controls 保護的專案啟用資料共用，請提出[支援案件](https://cloud.google.com/support-hub?e=13802955)。

### 啟用資料共用

若要為基礎模型啟用請求回應記錄共用，請使用 `setPublisherModelConfig`，將 `PublisherModelConfig` 資源的 `dataSharingEnabledProvider` 欄位設為模型發布者的大寫名稱（例如 `ANTHROPIC`）：

### REST API


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>: 模型端點位置的適當前置字串。請使用下列值：
  - 對於 `global` 端點，使用 `aiplatform`。
  - 對於 `us` 或 `eu` 等多區域端點，使用 `aiplatform.LOCATION.rep`。
  - 對於 `us-central1` 等區域端點，使用 `LOCATION-aiplatform`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型端點的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 模型發布者的名稱，使用小寫。例如 `anthropic`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `claude-fable-5`。
- <var class="edit" scope="MAAS_PARTNER" translate="no">MAAS_PARTNER</var>: 若要啟用共用，請將此欄位設為模型發布者的名稱，使用大寫。MaaS 合作夥伴必須是 `MODEL` 的 `PUBLISHER` 的大寫版本。例如 `ANTHROPIC`。將此欄位設為 `MODEL_PROVIDER_UNSPECIFIED` 會停用資料共用。


HTTP 方法與 URL：

```
POST https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```


請求 JSON 主體：

```
{
  "publisherModelConfig": {
    "dataSharingEnabledProvider": "MAAS_PARTNER"
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

<br />

### 取得共用設定

使用 `fetchPublisherModelConfig` 取得基礎模型的資料共用設定。這與[取得基礎模型的記錄設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#get-logging-configuration)所用的 API 方法相同，會傳回完整的 `PublisherModelConfig` 資源：

### REST API


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>: 模型端點位置的適當前置字串。請使用下列值：
  - 對於 `global` 端點，使用 `aiplatform`。
  - 對於 `us` 或 `eu` 等多區域端點，使用 `aiplatform.LOCATION.rep`。
  - 對於 `us-central1` 等區域端點，使用 `LOCATION-aiplatform`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型端點的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 模型發布者的名稱，使用小寫。例如 `anthropic`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `claude-fable-5`。


HTTP 方法與 URL：

```
GET https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "loggingConfig": {},
  "dataSharingEnabledProvider": "ANTHROPIC"
}
```

回應包含下列欄位：

- `loggingConfig`：BigQuery 的請求回應記錄設定。如果尚未設定請求回應記錄，此物件為空白（`{}`）。如需 `loggingConfig` 中各欄位的詳細資訊，請參閱[啟用請求回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#enable-request-response-logging)與[取得記錄設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt#get-logging-configuration)。
- `dataSharingEnabledProvider`：已啟用請求回應記錄共用的 MaaS 合作夥伴，例如 `ANTHROPIC`。如果資料共用已停用，此欄位會設為 `MODEL_PROVIDER_UNSPECIFIED`，或從回應中省略。

如果指定位置的模型既未設定請求回應記錄，也未設定資料共用，請求會傳回 `404 NOT_FOUND` 錯誤，表示不存在 `PublisherModelConfig` 資源，且兩項設定都處於預設的停用狀態。

<br />

### 停用資料共用

若要為基礎模型停用請求回應記錄共用，請使用 `setPublisherModelConfig`，將 `dataSharingEnabledProvider` 設為 `MODEL_PROVIDER_UNSPECIFIED`（任何與模型發布者大寫名稱不同的有效提供者值，都會停用該模型的資料共用）：

### REST API


使用任何請求資料之前，請先進行以下替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>: 模型端點位置的適當前置字串。請使用下列值：
  - 對於 `global` 端點，使用 `aiplatform`。
  - 對於 `us` 或 `eu` 等多區域端點，使用 `aiplatform.LOCATION.rep`。
  - 對於 `us-central1` 等區域端點，使用 `LOCATION-aiplatform`。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型端點的位置。例如 `global`、`us`、`eu` 或 `us-central1`。
- <var class="edit" scope="PUBLISHER" translate="no">PUBLISHER</var>: 模型發布者的名稱，使用小寫。例如 `anthropic`。
- <var class="edit" scope="MODEL" translate="no">MODEL</var>: 基礎模型名稱。例如 `claude-fable-5`。


HTTP 方法與 URL：

```
POST https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig
```


請求 JSON 主體：

```
{
  "publisherModelConfig": {
    "dataSharingEnabledProvider": "MODEL_PROVIDER_UNSPECIFIED"
  }
}
```

若要傳送您的請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前有效的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT_PREFIX.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

<br />

### 防止資料共用請求

若要防止與 MaaS 合作夥伴共用請求與回應記錄，專案管理員可以採取下列任一措施：

- **強制執行 Organization Policy Service 自訂限制**：在 `aiplatform.googleapis.com/Endpoint` 上建立並強制執行 [Organization Policy Service 自訂限制](https://docs.cloud.google.com/organization-policy/create-custom-constraints.md.txt)，禁止為任何合作夥伴模型提供者設定 `dataSharingEnabledProvider`。如需更多資訊，請參閱[強制執行自訂限制以防止資料共用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging#enforce-custom-constraint)。

- **建立 VPC Service Controls 邊界**：建立一個 VPC Service Controls 服務邊界，將專案與 `aiplatform.googleapis.com` 納入受限制的服務。受 VPC Service Controls 保護的專案預設無法與合作夥伴模型共用資料。

- **停用 Gemini Enterprise Agent Platform Model Garden 模型的存取權**：[停用支援資料共用的 Model Garden 模型存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

- **落實最小權限原則**：限制 `aiplatform.endpoints.setPublisherModelConfig` 權限，防止未經授權的使用者啟用記錄或記錄共用。

#### 強制執行自訂限制以防止資料共用

若要建立並強制執行 Organization Policy Service 自訂限制，防止與合作夥伴模型提供者共用請求與回應記錄，請按照下列步驟操作：

1. 建立一個名為 `prevent_data_sharing.yaml` 的自訂限制 YAML 檔案，類似下列範例。

   ```yaml
   name: organizations/ORGANIZATION_ID/customConstraints/custom.denyPartnerModelDataSharing
   resourceTypes:

   - aiplatform.googleapis.com/Endpoint
   methodTypes:

   - CREATE
   - UPDATE
   condition: "has(resource.publisherModelConfig.dataSharingEnabledProvider)"
   actionType: DENY
   displayName: Prevent partner model data sharing
   description: Prohibits enabling request and response log sharing with any partner model provider.
   ```

   將 `ORGANIZATION_ID` 替換為您的 Google Cloud 組織 ID。
2. 使用 `gcloud org-policies` 指令建立自訂限制：

   ```bash
   gcloud org-policies set-custom-constraint prevent_data_sharing.yaml
   ```
3. 建立一個名為 `enforce_policy.yaml` 的組織政策強制執行檔案（類似下列範例），以強制執行政策：

   ```yaml
   name: organizations/ORGANIZATION_ID/policies/custom.denyPartnerModelDataSharing
   spec:
     rules:

     - enforce: true
   ```
4. 套用組織政策：

   ```bash
   gcloud org-policies set-policy enforce_policy.yaml
   ```

## 後續步驟

- 為線上預測記錄[估算費用](https://docs.cloud.google.com/stackdriver/estimating-bills.md.txt)。
- [使用 Google Cloud 主控台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)或[使用 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)部署模型。
- 瞭解[如何建立 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables.md.txt)。

- 如需請求回應記錄相關政策的更多資訊，請參閱下列內容：

  - 瞭解 [Responsible AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)
  - [濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)
  - [零資料保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention.md.txt)