---
title: "線上預測記錄"
original_title: "Online prediction logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging"
lastmod: "2026-12-04T00:47:42+00:00"
---

對於 AutoML 表格模型、AutoML 影像模型及自訂訓練模型，您可以在模型部署期間或端點建立期間啟用或停用推論記錄。本頁說明可用的不同類型推論記錄，以及如何啟用或停用這些記錄。

## 推論記錄的類型

您可以使用數種推論記錄，從推論節點取得資訊：

- **容器記錄** ，會將推論節點的 `stdout` 與 `stderr` 串流記錄到 [Cloud Logging](https://docs.cloud.google.com/logging/docs/overview.md.txt)。這些記錄是偵錯所必需的。

  - 在 `v1` 服務端點上，容器記錄預設為啟用。您可以在部署模型時停用它。您也可以在[變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt)已部署模型時停用或啟用記錄。

  - 在 `v1beta1` 服務端點上，容器記錄預設為停用。您可以在部署模型時啟用它。您也可以在[變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt)已部署模型時停用或啟用記錄。

  > [!NOTE]
  > **注意：** Python 的預設記錄行為會將輸出傳送到 `stderr`，在 Cloud Logging 中會顯示為 `ERROR` 層級。如果您希望容器記錄顯示為 `INFO` 層級，請設定容器記錄，將輸出傳送到 `stdout`。如需更多資訊，請參閱 Python [Logging handlers](https://docs.python.org/3/library/logging.handlers.html) 教學課程與 Python [Logging Cookbook](https://docs.python.org/3/howto/logging-cookbook.html)。

  容器 `stdout` 與 `stderr` 的收集作業以非同步方式執行，因此記錄寫入作業不會延遲或阻擋推論請求。如果推論副本產生大量的記錄，或將記錄傳送至 Cloud Logging 時發生暫時性延遲，部分 `stdout` 與 `stderr` 項目可能會遭到捨棄，副本則會繼續提供預測服務。如果您的工作負載要求記錄每一筆推論記錄項目，請[直接將記錄寫入 Cloud Logging](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt#direct-cloud-logging)。

- **存取記錄**，會將每個請求的時間戳記與延遲等資訊記錄到 Cloud Logging。

  在 `v1` 與 `v1beta1` 服務端點上，存取記錄預設皆為停用。您可以在將模型部署到端點時啟用存取記錄。
- **請求-回應記錄**，會將線上推論請求與回應的樣本記錄到 BigQuery 資料表。

  您可以透過建立或修補推論端點來啟用請求-回應記錄。

您可以獨立啟用或停用每種記錄類型。

## 推論記錄設定

您可以在建立端點、將模型部署到端點，或變更已部署模型時，啟用或停用線上推論記錄。

若要更新存取記錄的設定，您必須[取消部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/undeployModel.md.txt)，然後使用新的設定重新部署模型。您可以不必重新部署模型就更新容器記錄的設定。

每秒查詢數（QPS）很高的線上推論可能會產生大量的記錄，這些記錄須遵守 [Cloud Logging 定價](https://cloud.google.com/stackdriver/pricing#logging-costs)。如需估算線上推論記錄的定價，請參閱記錄的[估算帳單](https://docs.cloud.google.com/stackdriver/estimating-bills.md.txt)。若要降低這項成本，您可以停用推論記錄。

### 啟用與停用推論記錄

以下範例會指出要修改預設記錄設定的位置：

### Console

當您在 Google Cloud 控制台中將模型部署到端點或建立新端點時，可以在**記錄**步驟中指定要啟用的推論記錄類型。勾選核取方塊以啟用**存取記錄**或**容器記錄**，或清除核取方塊以停用這些記錄。

使用 REST API 更新容器記錄的設定。

使用 REST API 啟用請求-回應記錄。Google Cloud 控制台與 gcloud CLI 不支援請求-回應記錄設定。

如需更多關於如何部署模型的背景資訊，請參閱[使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。

### gcloud

若要變更已部署模型中預設啟用的記錄，請在 `gcloud` 指令中加入旗標：

### `v1` 服務端點

執行 [`gcloud ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)：

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --accelerator=count=2,type=nvidia-tesla-t4 \
  --disable-container-logging \\
  --enable-access-logging
```

### `v1beta1` 服務端點

執行 [`gcloud beta ai endpoints deploy-model`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/endpoints/deploy-model.md.txt):

```bash
gcloud beta ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --accelerator=count=2,type=nvidia-tesla-t4 \
  --enable-access-logging \\
  --enable-container-logging
```

使用 REST API 更新容器記錄的設定。

使用 REST API 啟用請求-回應記錄。Google Cloud 控制台與 gcloud CLI 不支援請求-回應記錄設定。

如需更多關於如何部署模型的背景資訊，請參閱[使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。

### REST

若要變更已部署模型中預設啟用的記錄，請將相關欄位設為 `True`：

### `v1` 服務端點

若要停用**容器記錄** ，請在呼叫 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 或 [`projects.locations.endpoints.mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 時，將 `disableContainerLogging` 欄位設為 `True`。

若要啟用**存取記錄** ，請在使用 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 部署模型時，將 `enableAccessLogging` 設為 `True`。

### `v1beta1` 服務端點

若要啟用**容器記錄** ，請在呼叫 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/deployModel.md.txt) 或 [`projects.locations.endpoints.mutateDeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt) 時，將 `enableContainerLogging` 欄位設為 `True`。

若要啟用**存取記錄** ，請在使用 [`projects.locations.endpoints.deployModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel.md.txt) 部署模型時，將 `enableAccessLogging` 設為 `True`。

如需更多關於如何部署模型的背景資訊，請參閱[使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。

**請求-回應記錄**

您只能在使用 [`projects.locations.endpoints.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/create.md.txt) 建立端點，或使用 [`projects.locations.endpoints.patch`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/patch.md.txt) 修補現有端點時，啟用請求-回應記錄。

請求-回應記錄是在端點層級進行的，因此傳送到同一端點下任何已部署模型的請求都會被記錄。

建立或修補端點時，請在 [Endpoint 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt)的 `predictRequestResponseLoggingConfig` 欄位中填入下列項目：

- `enabled`：設為 `True` 以啟用請求-回應記錄。

- `samplingPercentage`：介於 0 或 1 之間的數字，定義要記錄的請求比例。例如，將這個值設為 `1` 可記錄所有請求，或設為 `0.1` 可記錄 10% 的請求。

- [`BigQueryDestination`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination.md.txt)：要用於記錄的 BigQuery 資料表。如果您只指定專案名稱，系統會建立一個名為 `logging_ENDPOINT_DISPLAY_NAME_ENDPOINT_ID` 的新資料集，其中 `ENDPOINT_DISPLAY_NAME` 遵循 [BigQuery 命名規則](https://docs.cloud.google.com/bigquery/docs/datasets.md.txt#dataset-naming)。如果您未指定資料表名稱，系統會建立一個名為 `request_response_logging` 的新資料表。

  BigQuery 資料表的結構應如下所示：

  | 欄位名稱 | 類型 | 模式 |
  |---|---|---|
  | `endpoint` | STRING | NULLABLE |
  | `deployed_model_id` | STRING | NULLABLE |
  | `logging_time` | TIMESTAMP | NULLABLE |
  | `request_id` | NUMERIC | NULLABLE |
  | `request_payload` | STRING | REPEATED |
  | `response_payload` | STRING | REPEATED |

以下為設定範例：

```
{
   "predict_request_response_logging_config": {
     "enabled": true,
     "sampling_rate": 0.5,
     "bigquery_destination": {
       "output_uri": "bq://PROJECT_ID.DATASET_NAME.TABLE_NAME"
     }
   }
}
```

<br />

## 專用端點與 Private Service Connect 端點的推論請求-回應記錄

對於[專用端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#create-dedicated-endpoint)與 [Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt) 端點，您可以使用請求-回應記錄來記錄 TensorFlow、PyTorch、sklearn 與 XGBoost 模型的請求與回應承載（10 MB 以下；較大的承載會自動略過）。

請求-回應記錄僅適用於 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 與 [`rawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/rawPredict.md.txt) 方法。

若要啟用請求-回應記錄，請在 [Endpoint 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt)的 [`predictRequestResponseLoggingConfig`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#PredictRequestResponseLoggingConfig) 欄位中填入下列項目：

- `enabled`：設為 `True` 以啟用請求-回應記錄。

- `samplingRate`：要記錄的請求與回應比例。設為大於 0 且小於或等於 1 的數字。例如，將這個值設為 `1` 可記錄所有請求，或設為 `0.1` 可記錄 10% 的請求。

- [`BigQueryDestination`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/BigQueryDestination.md.txt)：BigQuery 位置，用於輸出內容，以專案或資料表的 URI 表示。

以下為建立啟用請求-回應記錄的專用端點的設定範例：

```bash
curl -X POST \
-H "Content-Type: application/json" \
-H "Authorization: Bearer `gcloud auth print-access-token`" https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints \
-d '{displayName: "ENDPOINT_NAME", \
     dedicatedEndpointEnabled: true, \
     predictRequestResponseLoggingConfig: { \
       enabled: true, \
       samplingRate: 1.0, \
       bigqueryDestination: { \
          outputUri:"bq://PROJECT_ID" \
       } \
     } \
   }'
```

請替換以下內容：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_NUMBER</var>：您的 Google Cloud 專案的專案編號。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案的專案 ID。

以下為建立啟用請求-回應記錄的 Private Service Connect 端點的設定範例：

```bash
curl -X POST \
-H "Content-Type: application/json" \
-H "Authorization: Bearer `gcloud auth print-access-token`" https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints \
-d '{displayName: "ENDPOINT_NAME", \
     privateServiceConnectConfig: { \
       enablePrivateServiceConnect: true, \
       projectAllowlist: ["ALLOWED_PROJECTS"] \
     }, \
     predictRequestResponseLoggingConfig: { \
       enabled: true, \
       samplingRate: 1.0, \
       bigqueryDestination: { \
          outputUri:"bq://PROJECT_ID" \
       } \
     } \
   }'
```

請替換以下內容：

- <var translate="no">`ALLOWED_PROJECTS`</var>：以逗號分隔的 Google Cloud 專案 ID 清單，每個 ID 都以引號括住。例如：`["PROJECTID1", "PROJECTID2"]`。如果專案不在這份清單中，您將無法從該專案傳送推論請求到 Agent Platform 端點。請務必在這份清單中加入 <var translate="no">VERTEX_AI_PROJECT_ID</var>，以便從端點所在的相同專案呼叫端點。

## 請求-回應記錄與 Model Monitoring v1

請求-回應記錄與 [Model Monitoring v1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) 在後端使用相同的 BigQuery 資料表來記錄傳入的請求。為避免對這個 BigQuery 資料表造成非預期的變更，同時使用這兩項功能時會強制執行下列限制：

- 如果端點已啟用 Model Monitoring，您就無法為同一個端點啟用請求-回應記錄。

- 如果您先啟用請求-回應記錄，然後再啟用同一端點的 Model Monitoring，您將無法變更請求-回應記錄設定。

## 直接將記錄寫入 Cloud Logging

標準容器 `stdout` 與 `stderr` 記錄是為營運偵錯而設計。如果推論副本產生大量的記錄，或將記錄傳送至 Cloud Logging 時發生暫時性延遲，副本可能會捨棄部分 `stdout` 與 `stderr` 項目，而不會延遲或阻擋推論請求。如果您的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)工作負載要求完整記錄每一筆依請求產生的記錄項目、不得遺漏，請設定已部署模型使用[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)，並將記錄項目直接傳送至 Cloud Logging。

若要確保已部署模型的自訂服務帳戶具備將記錄項目直接寫入 Cloud Logging 所需的權限，請要求管理員將 [Logs Writer](https://docs.cloud.google.com/iam/docs/roles-permissions/logging.md.txt#logging.logWriter)（`roles/logging.logWriter`）IAM 角色授予專案中已部署模型的自訂服務帳戶。

**重要：**您必須將此角色授予已部署模型的自訂服務帳戶，*而非*您的使用者帳戶。若未將角色授予正確的主體，可能會導致權限錯誤。如需授予角色的更多資訊，請參閱[管理專案、資料夾與機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />

您的管理員或許也能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予已部署模型的自訂服務帳戶所需的權限。

將自訂服務帳戶附加至已部署模型後，請在自訂容器中使用背景執行緒或非同步工作，以 Cloud Logging API 的 [`entries.write`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/entries/write.md.txt) 方法寫入結構化記錄項目。

標準 Cloud Logging 用戶端程式庫不會自動偵測 [Agent Platform `AIP_*` 環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#aip-variables)，因此會記錄 `global` 這類一般資源類型。因此，這些項目在依 `resource.type="aiplatform.googleapis.com/Endpoint"` 篩選時，不符合查詢或[記錄接收器](https://docs.cloud.google.com/logging/docs/routing/overview.md.txt#sinks)（可將相符的記錄路由至支援的目的地）的條件。

在 `entries.write` 請求中，請傳遞明確的 [`aiplatform.googleapis.com/Endpoint`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/Endpoint) 受監控資源，並設定下列 `resource.labels` 欄位：

- 將 `endpoint_id` 設為 `AIP_ENDPOINT_ID` 的值。
- 將 `resource_container` 設為使用 `AIP_PROJECT_NUMBER` 的 `projects/PROJECT_NUMBER`。
- 將 `location` 設為端點的區域，例如 `us-central1`。

由於 Agent Platform 不會自動為區域設定 `AIP_*` 環境變數，請明確將區域傳遞給容器，例如在上傳模型時透過 [`containerSpec.env`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt#FIELDS.env) 傳遞。若要符合標準 Agent Platform 容器記錄篩選條件，也請設定 `LogEntry` 的 `labels` 欄位，將鍵 `deployed_model_id` 設為 `AIP_DEPLOYED_MODEL_ID` 的值，並將鍵 `replica_id` 設為 `HOSTNAME` 的值。

如果自訂容器固定使用特定版本的 `protobuf` 或 `grpcio`，或執行非同步 HTTP 堆疊，您可以透過 HTTPS 傳送批次 JSON 請求至 `https://logging.googleapis.com/v2/entries:write`，避免用戶端程式庫發生套件衝突。請使用容器現有的 HTTP 與驗證程式庫，搭配 `https://www.googleapis.com/auth/logging.write` OAuth 2.0 範圍驗證這些請求，或設定 `GOOGLE_CLOUD_DISABLE_GRPC=true`，將 Cloud Logging 用戶端程式庫設為使用 REST 傳輸。

## 後續步驟

- [估算定價](https://docs.cloud.google.com/stackdriver/estimating-bills.md.txt)以進行線上推論記錄。
- [使用 Google Cloud 控制台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)或[使用 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)部署模型。
- 瞭解[如何建立 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables.md.txt)。
