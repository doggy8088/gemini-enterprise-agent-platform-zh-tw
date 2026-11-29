---
title: "取得預測結果"
original_title: "Get predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/get-predictions"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API，從您的影像物件偵測模型取得線上（即時）推論結果。

<br />

## 線上推論與批次推論的差異

線上推論是對模型端點發出的同步請求。當您因應應用程式輸入而發出請求，或在需要及時推論的情況下，請使用線上推論。

批次推論是非同步請求。您可以直接向模型資源請求批次推論，不需要將模型部署到端點。對於影像資料，當您不需要立即回應，且想用單一請求處理累積的資料時，請使用批次推論。

## 取得線上推論結果

如要從模型取得線上推論結果，您必須先將模型部署到端點，然後再傳送推論請求。

### 將模型部署到端點

模型必須先部署到端點，才能用來提供線上推論。將模型部署後，實體資源會與模型建立關聯，使其能以低延遲提供線上推論。

您可以將多個模型部署到同一個端點，也可以將同一個模型部署到多個端點。關於部署模型的選項與使用案例，請參閱 [About deploying models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

請使用以下其中一種方法部署模型：

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要部署的模型名稱，開啟其詳細資料頁面。

3. 選取 **Deploy \& Test** 分頁。

   如果您的模型已部署到任何端點，這些端點會列在
   **Deploy your model** 部分中。
4. 按一下 **Deploy to endpoint**。

5. 如要將模型部署到新的端點，請選取
   **Create new endpoint**
   並為新端點提供名稱。如要將模型部署到現有的端點，請選取
   **Add to existing endpoint**
   並從下拉式清單中選取端點。

   您可以將多個模型加入同一個端點，也可以將同一個模型加入
   多個端點。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。
6. 如果您將模型部署到已有一個或
   多個模型部署的現有端點，您必須更新正在部署的模型與已部署模型的 **Traffic split**
   百分比，讓所有百分比加總為 100%。

7. 選取 **AutoML Image** 並依下列方式進行設定：

   1.
      如果您將模型部署到新的端點，請接受 **Traffic split** 的 100。否則，請調整端點上所有模型的流量分割值，讓它們加總為 100。

   2. 輸入要為模型提供的 **Number of compute nodes**。

      這是此模型隨時可用的節點數量。即使沒有推論流量，您仍需為這些節點付費。請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。
   3. 瞭解如何[變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。

   4.
      ***Classification** 模型專用（選填）*：在 **Explainability options**
      部分中，選取 **Enable feature attributions for
      this model** 以啟用
      [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt)。
      接受現有的[視覺化設定](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/visualization-settings-automl-icn.md.txt)
      或選擇新的值，然後按一下 **Done**。

      使用已設定 Vertex Explainable AI 的 AutoML 影像分類模型進行部署及執行附帶解釋的推論為選填功能。在部署時啟用 Vertex Explainable AI 會根據已部署的節點數量與部署時間產生額外費用。詳情請參閱 [Pricing](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

      <br />

   5.
      按一下模型的 **Done**，當所有 **Traffic split**
      百分比都正確時，按一下 **Continue**。

      畫面會顯示模型部署的地區。該地區
      必須是您建立模型的地區。

      <br />

   6.
      按一下 **Deploy**，將模型部署到端點。

### API

使用 Agent Platform API 部署模型時，請完成以下步驟：

1. 視需要建立端點。
2. 取得端點 ID。
3. 將模型部署到端點。

### 建立端點

如果您要將模型部署到現有的端點，可以跳過這個步驟。

<br />


### gcloud

<br />

以下範例使用 [`gcloud ai endpoints create`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create)：

```bash
gcloud ai endpoints create \
  --region=LOCATION \
  --display-name=ENDPOINT_NAME
```

請替換以下內容：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

Google Cloud CLI 工具建立端點可能需要幾秒鐘的時間。

### REST


使用任何請求資料之前，
請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：您的地區。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```


請求 JSON 主體：

```
{
  "display_name": "ENDPOINT_NAME"
}
```

如要傳送請求，請展開以下其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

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

您應該會收到類似以下的 JSON 回應：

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

### Java


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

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


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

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

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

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

<br />

### 取得端點 ID

部署模型需要端點 ID。

<br />


### gcloud

<br />

以下範例使用 [`gcloud ai endpoints list`
指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list)：

```bash
gcloud ai endpoints list \
  --region=LOCATION \
  --filter=display_name=ENDPOINT_NAME
```

請替換以下內容：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

請記下出現在 `ENDPOINT_ID` 欄中的數字。在
下一個步驟中使用此 ID。

### REST


使用任何請求資料之前，
請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。


HTTP 方法與 URL：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints?filter=display_name=ENDPOINT_NAME
```

如要傳送請求，請展開以下其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行以下指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints?filter=display_name=ENDPOINT_NAME"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints?filter=display_name=ENDPOINT_NAME" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "endpoints": [
    {
      "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/endpoints/ENDPOINT_ID",
      "displayName": "ENDPOINT_NAME",
      "etag": "AMEw9yPz5pf4PwBHbRWOGh0PcAxUdjbdX2Jm3QO_amguy3DbZGP5Oi_YUKRywIE-BtLx",
      "createTime": "2020-04-17T18:31:11.585169Z",
      "updateTime": "2020-04-17T18:35:08.568959Z"
    }
  ]
}
```
請記下 <var translate="no">ENDPOINT_ID</var>。

<br />

<br />

### 部署模型

請在下方選取您使用的語言或環境所對應的分頁：

### gcloud

以下範例使用 [`gcloud ai endpoints deploy-model` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)。

以下範例會將 `Model` 部署到 `Endpoint`，且不在多個 `DeployedModel` 資源之間分割流量：


使用以下任何指令資料之前，
請先進行以下替換：

- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可依推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數量上限。節點數量可依推論負載需求增加或減少，最多不超過此數量，且絕不少於節點數量下限。如果省略 `--max-replica-count` 旗標，節點數量上限會設為 `--min-replica-count` 的值。


請執行

[gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)

指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID`
  --region=LOCATION_ID `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME `
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=100
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID^
  --region=LOCATION_ID ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME ^
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=100
```

#### 分割流量

上述範例中的 `--traffic-split=0=100` 旗標會將 `Endpoint` 收到的 100% 預測流量傳送給新的 `DeployedModel`，該模型以臨時 ID `0` 表示。如果您的 `Endpoint` 已有其他
`DeployedModel` 資源，您可以在新的
`DeployedModel` 與舊的模型之間分割流量。

舉例來說，如要將 20% 的流量傳送給新的 `DeployedModel`、80% 傳送給較舊的模型，
請執行以下指令。


使用以下任何指令資料之前，
請先進行以下替換：

- <var translate="no">OLD_DEPLOYED_MODEL_ID</var>：現有 `DeployedModel` 的 ID。


請執行

[gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)

指令：

#### Linux, macOS, or Cloud Shell

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \ 
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID`
  --region=LOCATION_ID `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME \ 
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：**請先執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確保您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID^
  --region=LOCATION_ID ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME \ 
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

### REST

部署模型。


使用任何請求資料之前，
請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱作為 `DeployedModel` 的名稱。
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可依推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數量上限。節點數量可依推論負載需求增加或減少，最多不超過此數量，且絕不少於節點數量下限。
- <var translate="no">TRAFFIC_SPLIT_THIS_MODEL</var>：要透過此次作業路由到正在部署的模型的端點預測流量百分比。預設值為 100。所有流量百分比總和必須為 100。[進一步瞭解流量分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。
- <var translate="no">DEPLOYED_MODEL_ID_N</var>：選填。如果有其他模型部署到此端點，您必須更新它們的流量分割百分比，讓所有百分比加總為 100。
- <var translate="no">TRAFFIC_SPLIT_MODEL_N</var>：已部署模型 ID 索引鍵對應的流量分割百分比值。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


請求 JSON 主體：

```
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "automaticResources": {
       "minReplicaCount": MIN_REPLICA_COUNT,
       "maxReplicaCount": MAX_REPLICA_COUNT
     }
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  },
}
```

如要傳送請求，請展開以下其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeployModelOperationMetadata",
    "genericMetadata": {
      "createTime": "2020-10-19T17:53:16.502088Z",
      "updateTime": "2020-10-19T17:53:16.502088Z"
    }
  }
}
```

### Java


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```java

import com.google.api.gax.longrunning.OperationFuture;
import com.google.api.gax.longrunning.OperationTimedPollAlgorithm;
import com.google.api.gax.retrying.RetrySettings;
import com.google.cloud.aiplatform.v1.AutomaticResources;
import com.google.cloud.aiplatform.v1.DedicatedResources;
import com.google.cloud.aiplatform.v1.DeployModelOperationMetadata;
import com.google.cloud.aiplatform.v1.DeployModelResponse;
import com.google.cloud.aiplatform.v1.DeployedModel;
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.EndpointServiceClient;
import com.google.cloud.aiplatform.v1.EndpointServiceSettings;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.ModelName;
import com.google.cloud.aiplatform.v1.stub.EndpointServiceStubSettings;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;
import org.threeten.bp.Duration;

public class DeployModelSample {

  public static void main(String[] args)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String deployedModelDisplayName = "YOUR_DEPLOYED_MODEL_DISPLAY_NAME";
    String endpointId = "YOUR_ENDPOINT_NAME";
    String modelId = "YOUR_MODEL_ID";
    int timeout = 900;
    deployModelSample(project, deployedModelDisplayName, endpointId, modelId, timeout);
  }

  static void deployModelSample(
      String project,
      String deployedModelDisplayName,
      String endpointId,
      String modelId,
      int timeout)
      throws IOException, InterruptedException, ExecutionException, TimeoutException {

    // Set long-running operations (LROs) timeout
    final OperationTimedPollAlgorithm operationTimedPollAlgorithm =
        OperationTimedPollAlgorithm.create(
            RetrySettings.newBuilder()
                .setInitialRetryDelay(Duration.ofMillis(5000L))
                .setRetryDelayMultiplier(1.5)
                .setMaxRetryDelay(Duration.ofMillis(45000L))
                .setInitialRpcTimeout(Duration.ZERO)
                .setRpcTimeoutMultiplier(1.0)
                .setMaxRpcTimeout(Duration.ZERO)
                .setTotalTimeout(Duration.ofSeconds(timeout))
                .build());

    EndpointServiceStubSettings.Builder endpointServiceStubSettingsBuilder =
        EndpointServiceStubSettings.newBuilder();
    endpointServiceStubSettingsBuilder
        .deployModelOperationSettings()
        .setPollingAlgorithm(operationTimedPollAlgorithm);
    EndpointServiceStubSettings endpointStubSettings = endpointServiceStubSettingsBuilder.build();
    EndpointServiceSettings endpointServiceSettings =
        EndpointServiceSettings.create(endpointStubSettings);
    endpointServiceSettings =
        endpointServiceSettings.toBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (EndpointServiceClient endpointServiceClient =
        EndpointServiceClient.create(endpointServiceSettings)) {
      String location = "us-central1";
      EndpointName endpointName = EndpointName.of(project, location, endpointId);
      // key '0' assigns traffic for the newly deployed model
      // Traffic percentage values must add up to 100
      // Leave dictionary empty if endpoint should not accept any traffic
      Map<String, Integer> trafficSplit = new HashMap<>();
      trafficSplit.put("0", 100);
      ModelName modelName = ModelName.of(project, location, modelId);
      AutomaticResources automaticResourcesInput =
          AutomaticResources.newBuilder().setMinReplicaCount(1).setMaxReplicaCount(1).build();
      DeployedModel deployedModelInput =
          DeployedModel.newBuilder()
              .setModel(modelName.toString())
              .setDisplayName(deployedModelDisplayName)
              .setAutomaticResources(automaticResourcesInput)
              .build();

      OperationFuture<DeployModelResponse, DeployModelOperationMetadata> deployModelResponseFuture =
          endpointServiceClient.deployModelAsync(endpointName, deployedModelInput, trafficSplit);
      System.out.format(
          "Operation name: %s\n", deployModelResponseFuture.getInitialFuture().get().getName());
      System.out.println("Waiting for operation to finish...");
      DeployModelResponse deployModelResponse = deployModelResponseFuture.get(20, TimeUnit.MINUTES);

      System.out.println("Deploy Model Response");
      DeployedModel deployedModel = deployModelResponse.getDeployedModel();
      System.out.println("\tDeployed Model");
      System.out.format("\t\tid: %s\n", deployedModel.getId());
      System.out.format("\t\tmodel: %s\n", deployedModel.getModel());
      System.out.format("\t\tDisplay Name: %s\n", deployedModel.getDisplayName());
      System.out.format("\t\tCreate Time: %s\n", deployedModel.getCreateTime());

      DedicatedResources dedicatedResources = deployedModel.getDedicatedResources();
      System.out.println("\t\tDedicated Resources");
      System.out.format("\t\t\tMin Replica Count: %s\n", dedicatedResources.getMinReplicaCount());

      MachineSpec machineSpec = dedicatedResources.getMachineSpec();
      System.out.println("\t\t\tMachine Spec");
      System.out.format("\t\t\t\tMachine Type: %s\n", machineSpec.getMachineType());
      System.out.format("\t\t\t\tAccelerator Type: %s\n", machineSpec.getAcceleratorType());
      System.out.format("\t\t\t\tAccelerator Count: %s\n", machineSpec.getAcceleratorCount());

      AutomaticResources automaticResources = deployedModel.getAutomaticResources();
      System.out.println("\t\tAutomatic Resources");
      System.out.format("\t\t\tMin Replica Count: %s\n", automaticResources.getMinReplicaCount());
      System.out.format("\t\t\tMax Replica Count: %s\n", automaticResources.getMaxReplicaCount());
    }
  }
}
```

### Node.js


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const modelId = "YOUR_MODEL_ID";
// const endpointId = 'YOUR_ENDPOINT_ID';
// const deployedModelDisplayName = 'YOUR_DEPLOYED_MODEL_DISPLAY_NAME';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

const modelName = `projects/${project}/locations/${location}/models/${modelId}`;
const endpoint = `projects/${project}/locations/${location}/endpoints/${endpointId}`;
// Imports the Google Cloud Endpoint Service Client library
const {EndpointServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint:
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const endpointServiceClient = new EndpointServiceClient(clientOptions);

async function deployModel() {
  // Configure the parent resource
  // key '0' assigns traffic for the newly deployed model
  // Traffic percentage values must add up to 100
  // Leave dictionary empty if endpoint should not accept any traffic
  const trafficSplit = {0: 100};
  const deployedModel = {
    // format: 'projects/{project}/locations/{location}/models/{model}'
    model: modelName,
    displayName: deployedModelDisplayName,
    automaticResources: {minReplicaCount: 1, maxReplicaCount: 1},
  };
  const request = {
    endpoint,
    deployedModel,
    trafficSplit,
  };

  // Get and print out a list of all the endpoints for this resource
  const [response] = await endpointServiceClient.deployModel(request);
  console.log(`Long running operation : ${response.name}`);

  // Wait for operation to complete
  await response.promise();
  const result = response.result;

  console.log('Deploy model response');
  const modelDeployed = result.deployedModel;
  console.log('\tDeployed model');
  if (!modelDeployed) {
    console.log('\t\tId : {}');
    console.log('\t\tModel : {}');
    console.log('\t\tDisplay name : {}');
    console.log('\t\tCreate time : {}');

    console.log('\t\tDedicated resources');
    console.log('\t\t\tMin replica count : {}');
    console.log('\t\t\tMachine spec {}');
    console.log('\t\t\t\tMachine type : {}');
    console.log('\t\t\t\tAccelerator type : {}');
    console.log('\t\t\t\tAccelerator count : {}');

    console.log('\t\tAutomatic resources');
    console.log('\t\t\tMin replica count : {}');
    console.log('\t\t\tMax replica count : {}');
  } else {
    console.log(`\t\tId : ${modelDeployed.id}`);
    console.log(`\t\tModel : ${modelDeployed.model}`);
    console.log(`\t\tDisplay name : ${modelDeployed.displayName}`);
    console.log(`\t\tCreate time : ${modelDeployed.createTime}`);

    const dedicatedResources = modelDeployed.dedicatedResources;
    console.log('\t\tDedicated resources');
    if (!dedicatedResources) {
      console.log('\t\t\tMin replica count : {}');
      console.log('\t\t\tMachine spec {}');
      console.log('\t\t\t\tMachine type : {}');
      console.log('\t\t\t\tAccelerator type : {}');
      console.log('\t\t\t\tAccelerator count : {}');
    } else {
      console.log(
        `\t\t\tMin replica count : \
          ${dedicatedResources.minReplicaCount}`
      );
      const machineSpec = dedicatedResources.machineSpec;
      console.log('\t\t\tMachine spec');
      console.log(`\t\t\t\tMachine type : ${machineSpec.machineType}`);
      console.log(
        `\t\t\t\tAccelerator type : ${machineSpec.acceleratorType}`
      );
      console.log(
        `\t\t\t\tAccelerator count : ${machineSpec.acceleratorCount}`
      );
    }

    const automaticResources = modelDeployed.automaticResources;
    console.log('\t\tAutomatic resources');
    if (!automaticResources) {
      console.log('\t\t\tMin replica count : {}');
      console.log('\t\t\tMax replica count : {}');
    } else {
      console.log(
        `\t\t\tMin replica count : \
          ${automaticResources.minReplicaCount}`
      );
      console.log(
        `\t\t\tMax replica count : \
          ${automaticResources.maxReplicaCount}`
      );
    }
  }
}
deployModel();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    def deploy_model_with_automatic_resources_sample(
        project,
        location,
        model_name: str,
        endpoint: Optional[aiplatform.Endpoint] = None,
        deployed_model_display_name: Optional[str] = None,
        traffic_percentage: Optional[int] = 0,
        traffic_split: Optional[Dict[str, int]] = None,
        min_replica_count: int = 1,
        max_replica_count: int = 1,
        metadata: Optional[Sequence[Tuple[str, str]]] = (),
        sync: bool = True,
    ):
        """
        model_name: A fully-qualified model resource name or model ID.
              Example: "projects/123/locations/us-central1/models/456" or
              "456" when project and location are initialized or passed.
        """

        aiplatform.init(project=project, location=location)

        model = aiplatform.Model(model_name=model_name)

        model.deploy(
            endpoint=endpoint,
            deployed_model_display_name=deployed_model_display_name,
            traffic_percentage=traffic_percentage,
            traffic_split=traffic_split,
            min_replica_count=min_replica_count,
            max_replica_count=max_replica_count,
            metadata=metadata,
            sync=sync,
        )

        model.wait()

        print(model.display_name)
        print(model.resource_name)
        return model

瞭解如何[變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。

## 取得作業狀態


有些請求會啟動需要時間才能完成的長時間執行作業。這些請求會回傳作業名稱，您可以用它查看作業狀態或取消作業。Agent Platform 提供輔助方法，可針對長時間執行作業進行呼叫。詳情請參閱 [Working with long-running operations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

### 使用已部署的模型進行線上推論

如要進行線上推論，請將一或多個測試項目提交給模型進行分析，模型會依據您的模型目標回傳結果。關於推論結果的詳情，請參閱
[解讀結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/interpret-results.md.txt) 頁面。

### Console

使用 Google Cloud 控制台請求線上推論。您的模型必須已部署到端點。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **Models** 頁面。

   [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在模型清單中，按一下要請求推論的模型名稱。

3. 選取 **Deploy \& test** 分頁。

4. 在 **Test your model** 部分中，加入測試項目以請求推論。

   AutoML 影像目標模型要求您上傳影像
   才能請求推論。

   關於本機特徵重要性，請參閱
   [Get explanations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain.md.txt)。

   推論完成後，Gemini Enterprise Agent Platform 會在控制台中回傳結果。

### API

使用 Agent Platform API 請求線上推論。您的模型必須已部署到端點。

<br />


影像資料類型目標包括分類與物件偵測。

**Edge 模型推論：**使用 AutoML 影像 Edge 模型進行推論時，您必須在傳送推論請求之前，將所有非 JPEG 推論檔案轉換為 JPEG 檔案。

> [!NOTE]
> **注意：**AutoML Edge 物件偵測目前處於維護模式。只會處理嚴重的故障問題。建議您遷移至其他解決方案，例如開放原始碼 (OSS) 模型。


<br />


### gcloud

<br />

1. 建立名為 `request.json` 的檔案，內容如下：

   ```json
   {
     "instances": [{
       "content": "CONTENT"
     }],
     "parameters": {
       "confidenceThreshold": THRESHOLD_VALUE,
       "maxPredictions": MAX_PREDICTIONS
     }
   }
   ```

   請替換以下內容：
   - <var translate="no">CONTENT</var>：[base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)的影像內容。
   - <var translate="no">THRESHOLD_VALUE</var> 選填：模型只會回傳信賴度分數至少達到此值的預測結果。
   - <var translate="no">MAX_PREDICTIONS</var> 選填：模型最多回傳這麼多個信賴度分數最高的預測結果。
2.

   請執行以下指令：

   ```bash
   gcloud ai endpoints predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請替換以下內容：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的地區。

   <br />

### REST


使用任何請求資料之前，
請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：端點所在的地區。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">CONTENT</var>：[base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)的影像內容。
- <var translate="no">THRESHOLD_VALUE</var> 選填：模型只會回傳信賴度分數至少達到此值的預測結果。
- <var translate="no">MAX_PREDICTIONS</var> 選填：模型最多回傳這麼多個信賴度分數最高的預測結果。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict
```


請求 JSON 主體：

```
{
  "instances": [{
    "content": "CONTENT"
  }],
  "parameters": {
    "confidenceThreshold": THRESHOLD_VALUE,
    "maxPredictions": MAX_PREDICTIONS
  }
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict"
```

#### PowerShell

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "predictions": [
    {
      "confidences": [
        0.975873291,
        0.972160876,
        0.879488528,
        0.866532683,
        0.686478078
      ],
      "displayNames": [
        "Salad",
        "Salad",
        "Tomato",
        "Tomato",
        "Salad"
      ],
      "ids": [
        "7517774415476555776",
        "7517774415476555776",
        "2906088397049167872",
        "2906088397049167872",
        "7517774415476555776"
      ],
      "bboxes": [
        [
          0.0869686604,
          0.977020741,
          0.395135701,
          1
        ],
        [
          0,
          0.488701463,
          0.00157663226,
          0.512249
        ],
        [
          0.361617863,
          0.509664357,
          0.772928834,
          0.914706349
        ],
        [
          0.310678929,
          0.45781514,
          0.565507233,
          0.711237729
        ],
        [
          0.584359646,
          1,
          0.00116168708,
          0.130817384
        ]
      ]
    }
  ],
  "deployedModelId": "3860570043075002368"
}
```

### Java


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```java

import com.google.cloud.aiplatform.util.ValueConverter;
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.cloud.aiplatform.v1.schema.predict.instance.ImageObjectDetectionPredictionInstance;
import com.google.cloud.aiplatform.v1.schema.predict.params.ImageObjectDetectionPredictionParams;
import com.google.cloud.aiplatform.v1.schema.predict.prediction.ImageObjectDetectionPredictionResult;
import com.google.protobuf.Value;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Base64;
import java.util.List;

public class PredictImageObjectDetectionSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String fileName = "YOUR_IMAGE_FILE_PATH";
    String endpointId = "YOUR_ENDPOINT_ID";
    predictImageObjectDetection(project, fileName, endpointId);
  }

  static void predictImageObjectDetection(String project, String fileName, String endpointId)
      throws IOException {
    PredictionServiceSettings settings =
        PredictionServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (PredictionServiceClient predictionServiceClient =
        PredictionServiceClient.create(settings)) {
      String location = "us-central1";
      EndpointName endpointName = EndpointName.of(project, location, endpointId);

      byte[] contents = Base64.getEncoder().encode(Files.readAllBytes(Paths.get(fileName)));
      String content = new String(contents, StandardCharsets.UTF_8);

      ImageObjectDetectionPredictionParams params =
          ImageObjectDetectionPredictionParams.newBuilder()
              .setConfidenceThreshold((float) (0.5))
              .setMaxPredictions(5)
              .build();

      ImageObjectDetectionPredictionInstance instance =
          ImageObjectDetectionPredictionInstance.newBuilder().setContent(content).build();

      List<Value> instances = new ArrayList<>();
      instances.add(ValueConverter.toValue(instance));

      PredictResponse predictResponse =
          predictionServiceClient.predict(endpointName, instances, ValueConverter.toValue(params));
      System.out.println("Predict Image Object Detection Response");
      System.out.format("\tDeployed Model Id: %s\n", predictResponse.getDeployedModelId());

      System.out.println("Predictions");
      for (Value prediction : predictResponse.getPredictionsList()) {

        ImageObjectDetectionPredictionResult.Builder resultBuilder =
            ImageObjectDetectionPredictionResult.newBuilder();

        ImageObjectDetectionPredictionResult result =
            (ImageObjectDetectionPredictionResult)
                ValueConverter.fromValue(resultBuilder, prediction);

        for (int i = 0; i < result.getIdsCount(); i++) {
          System.out.printf("\tDisplay name: %s\n", result.getDisplayNames(i));
          System.out.printf("\tConfidences: %f\n", result.getConfidences(i));
          System.out.printf("\tIDs: %d\n", result.getIds(i));
          System.out.printf("\tBounding boxes: %s\n", result.getBboxes(i));
        }
      }
    }
  }
}
```

### Node.js


在試用此範例之前，請先依照
[Agent Platform quickstart using
client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[Set up authentication for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const filename = "YOUR_PREDICTION_FILE_NAME";
// const endpointId = "YOUR_ENDPOINT_ID";
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';
const aiplatform = require('@google-cloud/aiplatform');
const {instance, params, prediction} =
  aiplatform.protos.google.cloud.aiplatform.v1.schema.predict;

// Imports the Google Cloud Prediction Service Client library
const {PredictionServiceClient} = aiplatform.v1;

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const predictionServiceClient = new PredictionServiceClient(clientOptions);

async function predictImageObjectDetection() {
  // Configure the endpoint resource
  const endpoint = `projects/${project}/locations/${location}/endpoints/${endpointId}`;

  const parametersObj = new params.ImageObjectDetectionPredictionParams({
    confidenceThreshold: 0.5,
    maxPredictions: 5,
  });
  const parameters = parametersObj.toValue();

  const fs = require('fs');
  const image = fs.readFileSync(filename, 'base64');
  const instanceObj = new instance.ImageObjectDetectionPredictionInstance({
    content: image,
  });

  const instanceVal = instanceObj.toValue();
  const instances = [instanceVal];
  const request = {
    endpoint,
    instances,
    parameters,
  };

  // Predict request
  const [response] = await predictionServiceClient.predict(request);

  console.log('Predict image object detection response');
  console.log(`\tDeployed model id : ${response.deployedModelId}`);
  const predictions = response.predictions;
  console.log('Predictions :');
  for (const predictionResultVal of predictions) {
    const predictionResultObj =
      prediction.ImageObjectDetectionPredictionResult.fromValue(
        predictionResultVal
      );
    for (const [i, label] of predictionResultObj.displayNames.entries()) {
      console.log(`\tDisplay name: ${label}`);
      console.log(`\tConfidences: ${predictionResultObj.confidences[i]}`);
      console.log(`\tIDs: ${predictionResultObj.ids[i]}`);
      console.log(`\tBounding boxes: ${predictionResultObj.bboxes[i]}\n\n`);
    }
  }
}
predictImageObjectDetection();
```

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    import base64

    from google.cloud import aiplatform
    from google.cloud.aiplatform.gapic.schema import predict


    def predict_image_object_detection_sample(
        project: str,
        endpoint_id: str,
        filename: str,
        location: str = "us-central1",
        api_endpoint: str = "us-central1-aiplatform.googleapis.com",
    ):
        # The AI Platform services require regional API endpoints.
        client_options = {"api_endpoint": api_endpoint}
        # Initialize client that will be used to create and send requests.
        # This client only needs to be created once, and can be reused for multiple requests.
        client = aiplatform.gapic.PredictionServiceClient(client_options=client_options)
        with open(filename, "rb") as f:
            file_content = f.read()

        # The format of each instance should conform to the deployed model's prediction input schema.
        encoded_content = base64.b64encode(file_content).decode("utf-8")
        instance = predict.instance.ImageObjectDetectionPredictionInstance(
            content=encoded_content,
        ).to_value()
        instances = [instance]
        # See gs://google-cloud-aiplatform/schema/predict/params/image_object_detection_1.0.0.yaml for the format of the parameters.
        parameters = predict.params.ImageObjectDetectionPredictionParams(
            confidence_threshold=0.5,
            max_predictions=5,
        ).to_value()
        endpoint = client.endpoint_path(
            project=project, location=location, endpoint=endpoint_id
        )
        response = client.predict(
            endpoint=endpoint, instances=instances, parameters=parameters
        )
        print("response")
        print(" deployed_model_id:", response.deployed_model_id)
        # See gs://google-cloud-aiplatform/schema/predict/prediction/image_object_detection_1.0.0.yaml for the format of the predictions.
        predictions = response.predictions
        for prediction in predictions:
            print(" prediction:", dict(prediction))

<br />

## 取得批次推論結果

如要提出批次推論請求，您需要指定輸入來源與輸出格式，讓 Gemini Enterprise Agent Platform 儲存推論結果。AutoML 影像模型類型的批次推論需要一個輸入
[JSON Lines](https://jsonlines.org/)
檔案，以及一個用來儲存輸出的 Cloud Storage 儲存桶名稱。

> [!NOTE]
> **注意：**如要盡量縮短使用 Google Cloud 控制台建立批次推論時的處理時間，建議您選取與模型位於同一地區的輸入與輸出位置。如果您使用 API 建立批次推論，請將請求傳送到與輸入及輸出位置位於同一地區或地理位置相近的服務端點（例如 `https://us-central1-aiplatform.googleapis.com`）。

### 輸入資料需求

批次請求的輸入會指定要傳送給模型進行推論的項目。對於影像物件偵測模型，您可以使用 JSON Lines 檔案指定要進行推論的影像清單，然後將 JSON Lines 檔案儲存在 Cloud Storage 儲存桶中。以下範例顯示輸入 JSON Lines 檔案中的一行：

    {"content": "gs://sourcebucket/datasets/images/source_image.jpg", "mimeType": "image/jpeg"}

### 請求批次推論

對於批次推論請求，您可以使用 Google Cloud 控制台或 Agent Platform API。視您提交的輸入項目數量而定，批次推論工作可能需要一些時間才能完成。

### Google Cloud 控制台

使用 Google Cloud 控制台請求批次推論。

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **Batch predictions** 頁面。

   [前往 Batch predictions 頁面](https://console.cloud.google.com/agent-platform/batch-predictions)
2. 按一下 **Create**，開啟 **New batch prediction** 視窗並完成
   以下步驟：

   1. 為批次推論輸入名稱。
   2. 在 **Model name** 中，選取要用於此次批次推論的模型名稱。
   3. 在 **Source path** 中，指定 JSON Lines 輸入檔案所在的 Cloud Storage 位置。
   4. 在 **Destination path** 中，指定儲存批次推論結果的 Cloud Storage 位置。**Output** 格式由模型目標決定。AutoML 影像目標模型會輸出 JSON Lines 檔案。

### API

使用 Agent Platform API 傳送批次推論請求。

<br />


### REST


使用任何請求資料之前，
請先進行以下替換：

- <var translate="no">LOCATION_ID</var>：模型儲存與批次推論工作執行的地區。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：
- <var translate="no">BATCH_JOB_NAME</var>：批次工作的顯示名稱
- <var translate="no">MODEL_ID</var>：要用於推論的模型 ID
- <var translate="no">THRESHOLD_VALUE</var>（選填）：Gemini Enterprise Agent Platform 只會回傳信賴度分數至少達到此值的推論結果。預設值為 `0.0`。
- <var translate="no">MAX_PREDICTIONS</var>（選填）：Gemini Enterprise Agent Platform 最多回傳這麼多個推論結果，從信賴度分數最高的推論結果開始。預設值為 `10`。
- <var translate="no">URI</var>：輸入 JSON Lines 檔案所在的 Cloud Storage URI。
- <var translate="no">BUCKET</var>：您的 Cloud Storage 儲存桶
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs
```


請求 JSON 主體：

```
{
    "displayName": "BATCH_JOB_NAME",
    "model": "projects/PROJECT/locations/LOCATION/models/MODEL_ID",
    "modelParameters": {
      "confidenceThreshold": THRESHOLD_VALUE,
      "maxPredictions": MAX_PREDICTIONS
    },
    "inputConfig": {
        "instancesFormat": "jsonl",
        "gcsSource": {
            "uris": ["URI"],
        },
    },
    "outputConfig": {
        "predictionsFormat": "jsonl",
        "gcsDestination": {
            "outputUriPrefix": "OUTPUT_BUCKET",
        },
    },
}
```

如要傳送請求，請選擇以下其中一個選項：

#### curl

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**以下指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行以下指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似以下的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "BATCH_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "CONTENT"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "BUCKET"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2020-05-30T02:58:44.341643Z",
  "updateTime": "2020-05-30T02:58:44.341643Z",
  "modelDisplayName": "MODEL_NAME",
  "modelObjective": "MODEL_OBJECTIVE"
}
```

<br />

您可以使用
<var translate="no">BATCH_JOB_ID</var> 輪詢批次工作的狀態，直到工作 `state` 為
`JOB_STATE_SUCCEEDED` 為止。


### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [Install the Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API reference documentation](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt).

    def create_batch_prediction_job_sample(
        project: str,
        location: str,
        model_resource_name: str,
        job_display_name: str,
        gcs_source: Union[str, Sequence[str]],
        gcs_destination: str,
        sync: bool = True,
    ):
        aiplatform.init(project=project, location=location)

        my_model = aiplatform.Model(model_resource_name)

        batch_prediction_job = my_model.batch_predict(
            job_display_name=job_display_name,
            gcs_source=gcs_source,
            gcs_destination_prefix=gcs_destination,
            sync=sync,
        )

        batch_prediction_job.wait()

        print(batch_prediction_job.display_name)
        print(batch_prediction_job.resource_name)
        print(batch_prediction_job.state)
        return batch_prediction_job

<br />

### 擷取批次推論結果


批次推論工作完成後，推論輸出會儲存在您在請求中指定的 Cloud Storage 儲存桶中。

<br />

### 批次推論結果範例

以下是影像物件偵測模型的批次推論結果範例。


**重要事項：**邊界框的指定方式如下：


`
"bboxes": [
[xMin, xMax, yMin, yMax],
...]
`
其中 `xMin` 與 `xMax` 分別是 x 的最小值與最大值，`
yMin` 與 `yMax` 則分別是 y 的最小值與最大值。

<br />

```
{
  "instance": {"content": "gs://bucket/image.jpg", "mimeType": "image/jpeg"},
  "prediction": {
    "ids": [1, 2],
    "displayNames": ["cat", "dog"],
    "bboxes":  [
      [0.1, 0.2, 0.3, 0.4],
      [0.2, 0.3, 0.4, 0.5]
    ],
    "confidences": [0.7, 0.5]
  }
}
```

<br />
