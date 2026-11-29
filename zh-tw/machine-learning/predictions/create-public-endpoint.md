---
title: "建立公開端點"
original_title: "Create public endpoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint"
lastmod: "2026-11-20T00:25:30+00:00"
---

如要使用 gcloud CLI 或 Gemini Enterprise API 部署模型，您首先需要建立[公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。

如果您已有現成的公開端點，可以跳過這個步驟，直接前往[使用 gcloud CLI 或 Gemini Enterprise API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。

本文件說明建立新公開端點的流程。

## 建立專用公開端點（建議）

專用公開端點的預設請求逾時為 10 分鐘。在 Gemini Enterprise API 與 Agent Platform SDK for Python 中，您可以選擇性地加入含有新 [`inferenceTimeout`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#ClientConnectionConfig) 值的 `clientConnectionConfig` 物件，來指定不同的請求逾時，如下列範例所示。逾時的最大值為 3600 秒（1 小時）。

### Google Cloud 控制台

1. 在 Google Cloud 控制台中，於 Agent Platform 部分前往「**線上預測**」頁面。
   [前往「線上預測」頁面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
2. 按一下「**建立**」。
3. 在「**新增端點**」窗格中：
   1. 輸入「**端點名稱**」。
   2. 將存取類型選取為「**標準**」。
   3. 勾選「**啟用專用 DNS**」核取方塊。
   4. 按一下「**繼續**」。
4. 按一下「**完成**」。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">INFERENCE_TIMEOUT_SECS</var>：（選用）選用 `inferenceTimeout` 欄位中的秒數。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```


請求 JSON 主體：

```
{
  "display_name": "ENDPOINT_NAME",
  "dedicatedEndpointEnabled": true,
  "clientConnectionConfig": {
    "inferenceTimeout": "INFERENCE_TIMEOUT_SECSs"
  }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）來登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 來登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```
您可以輪詢作業狀態，直到回應包含 `"done": true` 為止。

### Python


嘗試這個範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定指示操作。


詳情請參閱 [Agent Platform Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

替換下列內容：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">INFERENCE_TIMEOUT_SECS</var>：（選用）選用 [`inference_timeout`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#google_cloud_aiplatform_Endpoint_create) 值中的秒數。

```python
from google.cloud import aiplatform

PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION_ID"
ENDPOINT_NAME = "ENDPOINT_NAME"
INFERENCE_TIMEOUT_SECS = "INFERENCE_TIMEOUT_SECS"

aiplatform.init(
    project=PROJECT_ID,
    location=LOCATION,
    api_endpoint=ENDPOINT_NAME,
)

dedicated_endpoint = aiplatform.Endpoint.create(
    display_name=DISPLAY_NAME,
    dedicated_endpoint_enabled=True,
    sync=True,
    inference_timeout=INFERENCE_TIMEOUT_SECS,
)
```

### 推論逾時設定

推論請求的預設逾時時間為 600 秒（10 分鐘）。如果在建立端點期間未明確指定推論逾時，系統會套用這個逾時。允許的逾時最大值為一小時。

如要在建立端點期間設定推論逾時，請使用 `inference_timeout` 參數，如下列程式碼片段所示：

```python
timeout_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-timeout",
    dedicated_endpoint_enabled=True,
    inference_timeout=1800,  # Unit: Seconds
)
```

建立端點後，您可以使用 `EndpointService.UpdateEndpointLongRunning` 方法修改推論逾時設定。`EndpointService.UpdateEndpoint` 方法不支援這項修改。

### 請求－回應記錄

請求－回應記錄功能會擷取 API 互動。不過，為了符合 BigQuery 的限制，大小超過 10MB 的承載將不會納入記錄。

如要在建立端點期間啟用並設定請求－回應記錄，請使用下列參數，如後續程式碼片段所示：

```python
logging_endpoint = aiplatform.Endpoint.create(
    display_name="dedicated-endpoint-with-logging",
    dedicated_endpoint_enabled=True,
    enable_request_response_logging=True,
    request_response_logging_sampling_rate=1.0,  # Default: 0.0
    request_response_logging_bq_destination_table="bq://test_logging",
    # If not set, a new BigQuery table will be created with the name:
    # bq://{project_id}.logging_{endpoint_display_name}_{endpoint_id}.request_response_logging
)
```

建立端點後，您可以使用 `EndpointService.UpdateEndpointLongRunning` 方法修改請求－回應記錄設定。`EndpointService.UpdateEndpoint` 方法不支援這項修改。

## 建立共用公開端點


### Google Cloud 控制台

1. 在 Google Cloud 控制台中，於 Agent Platform 部分前往「**線上預測**」頁面。
   [前往「線上預測」頁面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
2. 按一下「**建立**」。
3. 在「**新增端點**」窗格中：
   1. 輸入「**端點名稱**」。
   2. 將存取類型選取為「**標準**」。
   3. 按一下「**繼續**」。
4. 按一下「**完成**」。

### gcloud

下列範例使用 [`gcloud ai endpoints create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create)：

```bash
gcloud ai endpoints create \
    --region=LOCATION_ID \
    --display-name=ENDPOINT_NAME
```

替換下列內容：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

Google Cloud CLI 工具建立端點可能需要幾秒鐘。

### REST


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```


請求 JSON 主體：

```
{
  "display_name": "ENDPOINT_NAME"
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI）來登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 來登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來查看目前使用中的帳戶。


將請求主體儲存為名為 `request.json` 的檔案，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.CreateEndpointOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-11-05T17:45:42.812656Z",
      "updateTime": "2020-11-05T17:45:42.812656Z"
    }
  }
}
```
您可以輪詢作業狀態，直到回應包含 `"done": true` 為止。

### Terraform

下列範例使用 [`google_vertex_ai_endpoint`](https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/vertex_ai_endpoint) Terraform 資源來建立端點。

如要瞭解如何套用或移除 Terraform 設定，請參閱[基本 Terraform 指令](https://docs.cloud.google.com/docs/terraform/basic-commands.md.txt)。

```terraform
# Endpoint name must be unique for the project
resource "random_id" "endpoint_id" {
  byte_length = 4
}

resource "google_vertex_ai_endpoint" "default" {
  name         = substr(random_id.endpoint_id.dec, 0, 10)
  display_name = "sample-endpoint"
  description  = "A sample Vertex AI endpoint"
  location     = "us-central1"
  labels = {
    label-one = "value-one"
  }
}
```

### Java


嘗試這個範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定指示操作。


詳情請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.CreateEndpointOperationMetadata;
import com.google.cloud.aiplatform.v1.Endpoint;
import com.google.cloud.aiplatform.v1.EndpointServiceClient;
import com.google.cloud.aiplatform.v1.EndpointServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import java.io.IOException;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class CreateEndpointSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String endpointDisplayName = "YOUR_ENDPOINT_DISPLAY_NAME";
    createEndpointSample(project, endpointDisplayName);
  }

  static void createEndpointSample(String project, String endpointDisplayName)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    EndpointServiceSettings endpointServiceSettings =
        EndpointServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (EndpointServiceClient endpointServiceClient =
        EndpointServiceClient.create(endpointServiceSettings)) {
      String location = "us-central1";
      LocationName locationName = LocationName.of(project, location);
      Endpoint endpoint = Endpoint.newBuilder().setDisplayName(endpointDisplayName).build();

      OperationFuture<Endpoint, CreateEndpointOperationMetadata> endpointFuture =
          endpointServiceClient.createEndpointAsync(locationName, endpoint);
      System.out.format("Operation name: %s\n", endpointFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      Endpoint endpointResponse = endpointFuture.get(300, TimeUnit.SECONDS);

      System.out.println("Create Endpoint Response");
      System.out.format("Name: %s\n", endpointResponse.getName());
      System.out.format("Display Name: %s\n", endpointResponse.getDisplayName());
      System.out.format("Description: %s\n", endpointResponse.getDescription());
      System.out.format("Labels: %s\n", endpointResponse.getLabelsMap());
      System.out.format("Create Time: %s\n", endpointResponse.getCreateTime());
      System.out.format("Update Time: %s\n", endpointResponse.getUpdateTime());
    }
  }
}
```

### Node.js


嘗試這個範例之前，請先依照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定指示操作。


詳情請參閱 [Agent Platform Node.js API 參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。詳情請參閱[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const endpointDisplayName = 'YOUR_ENDPOINT_DISPLAY_NAME';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Endpoint Service Client library
const {EndpointServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const endpointServiceClient = new EndpointServiceClient(clientOptions);

async function createEndpoint() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const endpoint = {
    displayName: endpointDisplayName,
  };
  const request = {
    parent,
    endpoint,
  };

  // Get and print out a list of all the endpoints for this resource
  const [response] = await endpointServiceClient.createEndpoint(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Create endpoint response');
  console.log(`\tName : ${result.name}`);
  console.log(`\tDisplay name : ${result.displayName}`);
  console.log(`\tDescription : ${result.description}`);
  console.log(`\tLabels : ${JSON.stringify(result.labels)}`);
  console.log(`\tCreate time : ${JSON.stringify(result.createTime)}`);
  console.log(`\tUpdate time : ${JSON.stringify(result.updateTime)}`);
}
createEndpoint();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_endpoint_sample(
        project: str,
        display_name: str,
        location: str,
    ):
        aiplatform.init(project=project, location=location)

        endpoint = aiplatform.Endpoint.create(
            display_name=display_name,
            project=project,
            location=location,
        )

        print(endpoint.display_name)
        print(endpoint.resource_name)
        return endpoint

<br />

## 後續步驟

- [使用 gcloud CLI 或 Gemini Enterprise API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)。
- 瞭解如何[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)。