---
title: "使用端對端 AutoML 表格工作流程取得線上推論"
original_title: "E2E AutoML Online Predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions"
lastmod: "2026-11-23T19:49:43+00:00"
---

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API，從表格分類或迴歸模型取得線上（即時）推論與解釋。

線上推論是同步要求，相對於
[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-batch-predictions.md.txt)，
後者是非同步要求。當您需要回應應用程式輸入提出要求，或在其他需要及時推論的情況下，請使用線上推論。

您必須先將[模型部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions.md.txt#deploy-model)至端點，才能使用該模型提供線上推論。部署模型會將實體資源與模型建立關聯，讓模型能以低延遲提供線上推論。

涵蓋的主題如下：

1. 將[模型部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions.md.txt#deploy-model)至端點
2. 使用已部署的模型取得[線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions.md.txt#online-prediction)
3. 使用已部署的模型取得[線上解釋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-online-predictions.md.txt#online-explanation)

## 開始之前

取得線上推論之前，您必須先
[訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/e2e-automl-train.md.txt)
分類或迴歸模型。

## 將模型部署至端點

您可以將多個模型部署至一個端點，也可以將一個模型部署至多個端點。如需進一步瞭解部署模型的選項與使用案例，請參閱[關於部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

請使用下列其中一種方法部署模型：

### Google Cloud 控制台


1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的「**模型**」頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 按一下要部署的模型名稱，開啟其詳細資料頁面。

3. 選取「**部署與測試**」分頁。

   如果您的模型已部署至任何端點，會列在「**部署模型**」部分。
4. 按一下「**部署至端點**」。

5. 在「**定義端點**」頁面中，設定如下：

   1. 您可以選擇將模型部署至新端點或現有端點。

      - 如要將模型部署至新端點，請選取「**建立新端點**」，並為新端點提供名稱。
      - 如要將模型部署至現有端點，請選取「**新增至現有端點**」，並從下拉式清單中選取端點。
      - 您可以將多個模型新增至一個端點，也可以將一個模型新增至多個端點。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。
   2. 按一下「**繼續**」。

6. 在「**模型設定**」頁面中，設定如下：

   1. 如果您要將模型部署至新端點，請接受「**流量拆分**」的 100。如果您要將模型部署至已有一個以上模型的現有端點，必須更新正在部署的模型與已部署模型的「**流量拆分**」百分比，讓所有百分比的總和為 100%。

   2. 輸入要為模型提供的「**運算節點數量下限**」。

      這是隨時可供此模型使用的節點數量。

      系統會針對使用的節點收費，無論是用於處理推論負載或備用（下限）節點，即使沒有推論流量也一樣收費。
      請參閱[定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

      較大的機器資源可提升推論效能，但也會增加成本。
   4. 瞭解如何[變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。

   5. 按一下「**繼續**」

7. 在「**模型監控**」頁面中，按一下「**繼續**」。

8. 在「**監控目標**」頁面中，設定如下：

   1. 輸入訓練資料的位置。
   2. 輸入目標資料欄的名稱。
9.
   按一下「**部署**」，將模型部署至端點。

<br />

### API

使用 Agent Platform API 部署模型時，請完成下列步驟：

1. 視需要建立端點。
2. 取得端點 ID。
3. 將模型部署至端點。

### 建立端點


如果您要將模型部署至現有端點，可以略過這個步驟。

<br />


### gcloud

<br />

下列範例使用 [`gcloud ai endpoints create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create.md.txt)：

```bash
  gcloud ai endpoints create \
    --region=LOCATION \
    --display-name=ENDPOINT_NAME
```

請完成下列取代：

- <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。
-
  <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

  Google Cloud CLI 工具建立端點可能需要幾秒鐘。

### REST


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：您的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints
```


要求 JSON 內文：

```
{
  "display_name": "ENDPOINT_NAME"
}
```

如要傳送要求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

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


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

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

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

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

<br />

### 取得端點 ID


部署模型需要端點 ID。

<br />


### gcloud

<br />

下列範例使用 [`gcloud ai endpoints list` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt)：

```bash
  gcloud ai endpoints list \
    --region=LOCATION \
    --filter=display_name=ENDPOINT_NAME
```

請完成下列取代：

- <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。
-
  <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

  請記下 `ENDPOINT_ID` 資料欄中顯示的數字。在接下來的步驟中使用這個 ID。

### REST


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。


HTTP 方法與網址：

```
GET https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints?filter=display_name=ENDPOINT_NAME
```

如要傳送要求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints?filter=display_name=ENDPOINT_NAME"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


執行下列指令：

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

<br />

### 部署模型

請依您的語言或環境選取下方的分頁：

### gcloud

下列範例使用 [`gcloud ai endpoints deploy-model` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)。

下列範例會將 `Model` 部署至 `Endpoint`，不使用 GPU 加速預測服務，也不在多個 `DeployedModel` 資源之間拆分流量：


使用下列任何指令資料之前，
請先完成下列取代：

- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱做為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。此次部署中每個節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可視推論負載需求增加或減少，最高不超過節點數上限，且絕不會少於此節點數。此值必須大於或等於 1。如果省略 `--min-replica-count` 旗標，預設值為 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數上限。節點數量可視推論負載需求增加或減少，最高不超過此節點數，且絕不會少於節點數量下限。如果省略 `--max-replica-count` 旗標，節點數上限會設為 `--min-replica-count` 的值。


執行

[gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \
  --machine-type=MACHINE_TYPE \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID`
  --region=LOCATION_ID `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME `
  --machine-type=MACHINE_TYPE `
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=100
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID^
  --region=LOCATION_ID ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME ^
  --machine-type=MACHINE_TYPE ^
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=100
```

#### 拆分流量

上述範例中的 `--traffic-split=0=100` 旗標，會將 `Endpoint` 收到的 100% 預測流量傳送至新的 `DeployedModel`（以暫時 ID `0` 表示）。如果您的 `Endpoint` 已有其他 `DeployedModel` 資源，可以在新的 `DeployedModel` 與舊的 `DeployedModel` 之間拆分流量。

舉例來說，如要將 20% 的流量傳送至新的 `DeployedModel`、80% 傳送至較舊的模型，請執行下列指令。


使用下列任何指令資料之前，
請先完成下列取代：

- <var translate="no">OLD_DEPLOYED_MODEL_ID</var>：現有 `DeployedModel` 的 ID。


執行

[gcloud ai endpoints deploy-model](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model.md.txt)

指令：

#### Linux、macOS 或 Cloud Shell

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION_ID \
  --model=MODEL_ID \
  --display-name=DEPLOYED_MODEL_NAME \ 
  --machine-type=MACHINE_TYPE \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

#### Windows (PowerShell)

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID`
  --region=LOCATION_ID `
  --model=MODEL_ID `
  --display-name=DEPLOYED_MODEL_NAME \ 
  --machine-type=MACHINE_TYPE `
  --min-replica-count=MIN_REPLICA_COUNT `
  --max-replica-count=MAX_REPLICA_COUNT `
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

#### Windows (cmd.exe)

> [!NOTE]
> **注意：** 執行 [gcloud init](https://docs.cloud.google.com/sdk/gcloud/reference/init)，或執行 [gcloud auth login](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 與 [gcloud config set project](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt)，確認您已使用驗證與專案初始化 Google Cloud CLI。

```bash
gcloud ai endpoints deploy-model ENDPOINT_ID^
  --region=LOCATION_ID ^
  --model=MODEL_ID ^
  --display-name=DEPLOYED_MODEL_NAME \ 
  --machine-type=MACHINE_TYPE ^
  --min-replica-count=MIN_REPLICA_COUNT ^
  --max-replica-count=MAX_REPLICA_COUNT ^
  --traffic-split=0=20,OLD_DEPLOYED_MODEL_ID=80
```

### REST


您可以使用
[endpoints.predict](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)
方法要求線上推論。

部署模型。


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">MODEL_ID</var>：要部署的模型 ID。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱做為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。此次部署中每個節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">ACCELERATOR_TYPE</var>：要附加至機器的加速器類型。如果未指定 <var translate="no">ACCELERATOR_COUNT</var> 或其值為零，則為選用。不建議用於 AutoML 模型或使用非 GPU 映像檔的自訂訓練模型。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#gpus)。
- <var translate="no">ACCELERATOR_COUNT</var>：每個副本要使用的加速器數量。選用。對於 AutoML 模型或使用非 GPU 映像檔的自訂訓練模型，應設為零或不指定。
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可視推論負載需求增加或減少，最高不超過節點數上限，且絕不會少於此節點數。此值必須大於或等於 1。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數上限。節點數量可視推論負載需求增加或減少，最高不超過此節點數，且絕不會少於節點數量下限。
- <var translate="no">REQUIRED_REPLICA_COUNT</var>：選用。此次部署標示為成功所需的節點數量。必須大於或等於 1，且小於或等於節點數量下限。如果未指定，預設值為節點數量下限。
- <var translate="no">TRAFFIC_SPLIT_THIS_MODEL</var>：要透過此次作業路由傳送至正在部署的模型的端點預測流量百分比。預設值為 100。所有流量百分比的總和必須為 100。[進一步瞭解流量拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。
- <var translate="no">DEPLOYED_MODEL_ID_N</var>：選用。如果其他模型已部署至此端點，您必須更新其流量拆分百分比，讓所有百分比的總和為 100。
- <var translate="no">TRAFFIC_SPLIT_MODEL_N</var>：已部署模型 ID 鍵的流量拆分百分比值。
- <var translate="no">PROJECT_NUMBER</var>：專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```


要求 JSON 內文：

```
{
  "deployedModel": {
    "model": "projects/PROJECT/locations/us-central1/models/MODEL_ID",
    "displayName": "DEPLOYED_MODEL_NAME",
    "dedicatedResources": {
       "machineSpec": {
         "machineType": "MACHINE_TYPE",
         "acceleratorType": "ACCELERATOR_TYPE",
         "acceleratorCount": "ACCELERATOR_COUNT"
       },
       "minReplicaCount": MIN_REPLICA_COUNT,
       "maxReplicaCount": MAX_REPLICA_COUNT,
       "requiredReplicaCount": REQUIRED_REPLICA_COUNT
     },
  },
  "trafficSplit": {
    "0": TRAFFIC_SPLIT_THIS_MODEL,
    "DEPLOYED_MODEL_ID_1": TRAFFIC_SPLIT_MODEL_1,
    "DEPLOYED_MODEL_ID_2": TRAFFIC_SPLIT_MODEL_2
  },
}
```

如要傳送要求，請展開下列其中一個選項：

#### curl（Linux、macOS 或 Cloud Shell）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

#### PowerShell（Windows）

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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
  "name": "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID/operations/OPERATION_ID",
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


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java
import com.google.api.gax.longrunning.OperationFuture;
import com.google.cloud.aiplatform.v1.DedicatedResources;
import com.google.cloud.aiplatform.v1.DeployModelOperationMetadata;
import com.google.cloud.aiplatform.v1.DeployModelResponse;
import com.google.cloud.aiplatform.v1.DeployedModel;
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.EndpointServiceClient;
import com.google.cloud.aiplatform.v1.EndpointServiceSettings;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.ModelName;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.ExecutionException;

public class DeployModelCustomTrainedModelSample {

  public static void main(String[] args)
      throws IOException, ExecutionException, InterruptedException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String endpointId = "ENDPOINT_ID";
    String modelName = "MODEL_NAME";
    String deployedModelDisplayName = "DEPLOYED_MODEL_DISPLAY_NAME";
    deployModelCustomTrainedModelSample(project, endpointId, modelName, deployedModelDisplayName);
  }

  static void deployModelCustomTrainedModelSample(
      String project, String endpointId, String model, String deployedModelDisplayName)
      throws IOException, ExecutionException, InterruptedException {
    EndpointServiceSettings settings =
        EndpointServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (EndpointServiceClient client = EndpointServiceClient.create(settings)) {
      MachineSpec machineSpec = MachineSpec.newBuilder().setMachineType("n1-standard-2").build();
      DedicatedResources dedicatedResources =
          DedicatedResources.newBuilder().setMinReplicaCount(1).setMachineSpec(machineSpec).build();

      String modelName = ModelName.of(project, location, model).toString();
      DeployedModel deployedModel =
          DeployedModel.newBuilder()
              .setModel(modelName)
              .setDisplayName(deployedModelDisplayName)
              // `dedicated_resources` must be used for non-AutoML models
              .setDedicatedResources(dedicatedResources)
              .build();
      // key '0' assigns traffic for the newly deployed model
      // Traffic percentage values must add up to 100
      // Leave dictionary empty if endpoint should not accept any traffic
      Map<String, Integer> trafficSplit = new HashMap<>();
      trafficSplit.put("0", 100);
      EndpointName endpoint = EndpointName.of(project, location, endpointId);
      OperationFuture<DeployModelResponse, DeployModelOperationMetadata> response =
          client.deployModelAsync(endpoint, deployedModel, trafficSplit);

      // You can use OperationFuture.getInitialFuture to get a future representing the initial
      // response to the request, which contains information while the operation is in progress.
      System.out.format("Operation name: %s\n", response.getInitialFuture().get().getName());

      // OperationFuture.get() will block until the operation is finished.
      DeployModelResponse deployModelResponse = response.get();
      System.out.format("deployModelResponse: %s\n", deployModelResponse);
    }
  }
}
```

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def deploy_model_with_dedicated_resources_sample(
        project,
        location,
        model_name: str,
        machine_type: str,
        endpoint: Optional[aiplatform.Endpoint] = None,
        deployed_model_display_name: Optional[str] = None,
        traffic_percentage: Optional[int] = 0,
        traffic_split: Optional[Dict[str, int]] = None,
        min_replica_count: int = 1,
        max_replica_count: int = 1,
        accelerator_type: Optional[str] = None,
        accelerator_count: Optional[int] = None,
        explanation_metadata: Optional[explain.ExplanationMetadata] = None,
        explanation_parameters: Optional[explain.ExplanationParameters] = None,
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

        # The explanation_metadata and explanation_parameters should only be
        # provided for a custom trained model and not an AutoML model.
        model.deploy(
            endpoint=endpoint,
            deployed_model_display_name=deployed_model_display_name,
            traffic_percentage=traffic_percentage,
            traffic_split=traffic_split,
            machine_type=machine_type,
            min_replica_count=min_replica_count,
            max_replica_count=max_replica_count,
            accelerator_type=accelerator_type,
            accelerator_count=accelerator_count,
            explanation_metadata=explanation_metadata,
            explanation_parameters=explanation_parameters,
            metadata=metadata,
            sync=sync,
        )

        model.wait()

        print(model.display_name)
        print(model.resource_name)
        return model

瞭解如何[變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。

### 取得作業狀態


有些要求會啟動需要一段時間才能完成的長時間執行作業。這些要求會傳回作業名稱，您可以用來查看作業狀態或取消作業。Agent Platform 提供輔助方法，可用來呼叫長時間執行的作業。詳情請參閱[使用長時間執行的作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations.md.txt)。

<br />

## 使用已部署的模型取得線上推論

如要進行線上推論，請將一或多個測試項目提交給模型進行分析。模型會根據模型的目標傳回結果。使用 Google Cloud 控制台或 Agent Platform API 要求線上推論。

### Google Cloud 控制台


1. 在 Google Cloud 控制台中，前往 Agent Platform 部分的「**模型**」頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 在模型清單中，按一下要要求推論的模型名稱。

3. 選取「**部署與測試**」分頁。

4. 在「**測試模型**」部分，新增測試項目以要求推論。系統會為您填入基準推論資料，您也可以輸入自己的推論資料，然後按一下「**預測**」。

   推論完成後，Gemini Enterprise Agent Platform 會在控制台中傳回結果。

<br />

### API：分類


### gcloud

1.
   建立名為 `request.json` 的檔案，內容如下：

   ```
         {
     "instances": [
       {
         PREDICTION_DATA_ROW
       }
     ]
   }
       
   ```


   請完成下列取代：
   - <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個字串陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

     ```
     "length":3.6,
     "material":"cotton",
     "tag_array": ["abc","def"]
     ```

     訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
     [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
     。
2. 執行下列指令：

   ```bash
   gcloud ai endpoints predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請完成下列取代：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。

### REST


您可以使用
[endpoints.predict](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)
方法要求線上推論。


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：端點所在的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個字串陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

  ```
  "length":3.6,
  "material":"cotton",
  "tag_array": ["abc","def"]
  ```

  訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
  [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
  。
- <var translate="no">DEPLOYED_MODEL_ID</var>：由 `predict` 方法輸出，並由 `explain` 方法接受做為輸入。用來產生推論的模型 ID。如果您需要為先前要求的推論要求解釋，且部署了多個模型，可以使用這個 ID 確保傳回的解釋是針對提供先前推論的同一模型。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict
```


要求 JSON 內文：

```
{
  "instances": [
    {
      PREDICTION_DATA_ROW
    }
  ]
}
```

如要傳送要求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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
         "scores": [
           0.96771615743637085,
           0.032283786684274673
         ],
         "classes": [
           "0",
           "1"
         ]
      }
     ]
     "deployedModelId": "2429510197"
   }
   
```

### Java


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.util.ValueConverter;
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.cloud.aiplatform.v1.schema.predict.prediction.TabularClassificationPredictionResult;
import com.google.protobuf.ListValue;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.List;

public class PredictTabularClassificationSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String instance = "[{ "feature_column_a": "value", "feature_column_b": "value"}]";
    String endpointId = "YOUR_ENDPOINT_ID";
    predictTabularClassification(instance, project, endpointId);
  }

  static void predictTabularClassification(String instance, String project, String endpointId)
      throws IOException {
    PredictionServicPredictionServiceSettingsceSettings =
        PredictionServicPredictionServiceSettings          .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (PredictionServicPredictionServiceClientceClient =
        PredictionServicPredictionServiceClientonServiceSettings)) {
      String location = "us-central1";
      EndpointName endEndpointNameEndpointName.of(EndpointNameation, endpointId);

      ListValue.BuildeListValueue = ListValue.newBuiListValue     JsonFormat.parseJsonFormatinstance, listValue);
      List<Value> instanListValuelistValue.getValuesList();

      Value parametersValuelue.newBuilderValuetListValue(listValue).build();
      PredictResponse PredictResponse =
          predictionServiceClient.predict(endpointName, instanceList, parameters);
      System.out.println("Predict Tabular Classification Response");
      System.out.format("\tDeployed Model Id: %s\n", predictResponse.predictResponse.getDeployedModelId().out.println("Predictions");
      for (Value predictionValueedictResponse.predictResponse.getPredictionsList()larClassificTabularClassificationPredictionResultuilder =
            TabularClassificTabularClassificationPredictionResult       TabularClassificTabularClassificationPredictionResult      (TabularClassificTabularClassificationPredictionResult  ValueConverter.fValueConvertertBuilder, prediction);

        for (int i = 0; i < result.getClasseresult.getClassesCount()   System.out.printf("\tClass: %s", result.getClasseresult.getClasses(i)tem.out.printf("\tScore: %f", result.getScoresresult.getScores(i)   }
    }
  }
}
```

### Node.js


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const endpointId = 'YOUR_ENDPOINT_ID';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';
const aiplatform = require('@google-cloud/aiplatform');
const {prediction} =
  aiplatform.protos.google.cloud.aiplatform.v1.schema.predict;

// Imports the Google Cloud Prediction service client
const {PredictionServiceClient} = aiplatform.v1;

// Import the helper module for converting arbitrary protobuf.Value objects.
const {helpers} = aiplatform;

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const predictionServiceClient = new PredictionServiceClient(clientOptions);

async function predictTablesClassification() {
  // Configure the endpoint resource
  const endpoint = `projects/${project}/locations/${location}/endpoints/${endpointId}`;
  const parameters = helpers.toValue({});

  const instance = helpers.toValue({
    petal_length: '1.4',
    petal_width: '1.3',
    sepal_length: '5.1',
    sepal_width: '2.8',
  });

  const instances = [instance];
  const request = {
    endpoint,
    instances,
    parameters,
  };

  // Predict request
  const [response] = await predictionServiceClient.predict(request);

  console.log('Predict tabular classification response');
  console.log(`\tDeployed model id : ${response.deployedModelId}\n`);
  const predictions = response.predictions;
  console.log('Predictions :');
  for (const predictionResultVal of predictions) {
    const predictionResultObj =
      prediction.TabularClassificationPredictionResult.fromValue(
        predictionResultVal
      );
    for (const [i, class_] of predictionResultObj.classes.entries()) {
      console.log(`\tClass: ${class_}`);
      console.log(`\tScore: ${predictionResultObj.scores[i]}\n\n`);
    }
  }
}
predictTablesClassification();
```

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def predict_tabular_classification_sample(
        project: str,
        location: str,
        endpoint_name: str,
        instances: List[Dict],
    ):
        """
        Args
            project: Your project ID or project number.
            location: Region where Endpoint is located. For example, 'us-central1'.
            endpoint_name: A fully qualified endpoint name or endpoint ID. Example: "projects/123/locations/us-central1/endpoints/456" or
                   "456" when project and location are initialized or passed.
            instances: A list of one or more instances (examples) to return a prediction for.
        """
        aiplatform.init(project=project, location=location)

        endpoint = aiplatform.Endpoint(endpoint_name)

        response = endpoint.predict(instances=instances)

        for prediction_ in response.predictions:
            print(prediction_)

<br />

### API：迴歸


### gcloud

1.
   建立名為 \`request.json\` 的檔案，內容如下：

   ```
         {
     "instances": [
       {
         PREDICTION_DATA_ROW
       }
     ]
   }
       
   ```


   請完成下列取代：
   - <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個數字陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

     ```
     "age":3.6,
     "sq_ft":5392,
     "code": "90331"
     ```

     訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
     [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
     。
2. 執行下列指令：

   ```bash
   gcloud ai endpoints predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請完成下列取代：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。

### REST


您可以使用
[endpoints.predict](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)
方法要求線上推論。


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION_ID</var>：端點所在的區域。例如 `us-central1`。
- <var translate="no">PROJECT_ID</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個數字陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

  ```
  "age":3.6,
  "sq_ft":5392,
  "code": "90331"
  ```

  訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
  [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
  。
- <var translate="no">DEPLOYED_MODEL_ID</var>：由 `predict` 方法輸出，並由 `explain` 方法接受做為輸入。用來產生推論的模型 ID。如果您需要為先前要求的推論要求解釋，且部署了多個模型，可以使用這個 ID 確保傳回的解釋是針對提供先前推論的同一模型。


HTTP 方法與網址：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict
```


要求 JSON 內文：

```
{
  "instances": [
    {
      PREDICTION_DATA_ROW
    }
  ]
}
```

如要傳送要求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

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
    [
      {
        "value": 65.14233
      }
    ]
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}

```

### Java


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.util.ValueConverter;
import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.cloud.aiplatform.v1.schema.predict.prediction.TabularRegressionPredictionResult;
import com.google.protobuf.ListValue;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.List;

public class PredictTabularRegressionSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "YOUR_PROJECT_ID";
    String instance = "[{ "feature_column_a": "value", "feature_column_b": "value"}]";
    String endpointId = "YOUR_ENDPOINT_ID";
    predictTabularRegression(instance, project, endpointId);
  }

  static void predictTabularRegression(String instance, String project, String endpointId)
      throws IOException {
    PredictionServicPredictionServiceSettingsceSettings =
        PredictionServicPredictionServiceSettings          .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests. After completing all of your requests, call
    // the "close" method on the client to safely clean up any remaining background resources.
    try (PredictionServicPredictionServiceClientceClient =
        PredictionServicPredictionServiceClientonServiceSettings)) {
      String location = "us-central1";
      EndpointName endEndpointNameEndpointName.of(EndpointNameation, endpointId);

      ListValue.BuildeListValueue = ListValue.newBuiListValue     JsonFormat.parseJsonFormatinstance, listValue);
      List<Value> instanListValuelistValue.getValuesList();

      Value parametersValuelue.newBuilderValuetListValue(listValue).build();
      PredictResponse PredictResponse =
          predictionServiceClient.predict(endpointName, instanceList, parameters);
      System.out.println("Predict Tabular Regression Response");
      System.out.format("\tDisplay Model Id: %s\n", predictResponse.predictResponse.getDeployedModelId().out.println("Predictions");
      for (Value predictionValueedictResponse.predictResponse.getPredictionsList()larRegressioTabularRegressionPredictionResultuilder =
            TabularRegressioTabularRegressionPredictionResult        TabularRegressioTabularRegressionPredictionResult      (TabularRegressioTabularRegressionPredictionResult.fValueConvertertBuilder, prediction);

        System.out.printf("\tUpper bound: %f\n", result.getUpperBresult.getUpperBound()m.out.printf("\tLower bound: %f\n", result.getLowerBresult.getLowerBound()m.out.printf("\tValue: %f\n", result.getValue(result.getValue()
  }
}
```

### Node.js


嘗試此範例之前，請先按照
[使用用戶端程式庫快速入門 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定指示操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const endpointId = 'YOUR_ENDPOINT_ID';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';
const aiplatform = require('@google-cloud/aiplatform');
const {prediction} =
  aiplatform.protos.google.cloud.aiplatform.v1.schema.predict;

// Imports the Google Cloud Prediction service client
const {PredictionServiceClient} = aiplatform.v1;

// Import the helper module for converting arbitrary protobuf.Value objects.
const {helpers} = aiplatform;

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const predictionServiceClient = new PredictionServiceClient(clientOptions);

async function predictTablesRegression() {
  // Configure the endpoint resource
  const endpoint = `projects/${project}/locations/${location}/endpoints/${endpointId}`;
  const parameters = helpers.toValue({});

  // TODO (erschmid): Make this less painful
  const instance = helpers.toValue({
    BOOLEAN_2unique_NULLABLE: false,
    DATETIME_1unique_NULLABLE: '2019-01-01 00:00:00',
    DATE_1unique_NULLABLE: '2019-01-01',
    FLOAT_5000unique_NULLABLE: 1611,
    FLOAT_5000unique_REPEATED: [2320, 1192],
    INTEGER_5000unique_NULLABLE: '8',
    NUMERIC_5000unique_NULLABLE: 16,
    STRING_5000unique_NULLABLE: 'str-2',
    STRUCT_NULLABLE: {
      BOOLEAN_2unique_NULLABLE: false,
      DATE_1unique_NULLABLE: '2019-01-01',
      DATETIME_1unique_NULLABLE: '2019-01-01 00:00:00',
      FLOAT_5000unique_NULLABLE: 1308,
      FLOAT_5000unique_REPEATED: [2323, 1178],
      FLOAT_5000unique_REQUIRED: 3089,
      INTEGER_5000unique_NULLABLE: '1777',
      NUMERIC_5000unique_NULLABLE: 3323,
      TIME_1unique_NULLABLE: '23:59:59.999999',
      STRING_5000unique_NULLABLE: 'str-49',
      TIMESTAMP_1unique_NULLABLE: '1546387199999999',
    },
    TIMESTAMP_1unique_NULLABLE: '1546387199999999',
    TIME_1unique_NULLABLE: '23:59:59.999999',
  });

  const instances = [instance];
  const request = {
    endpoint,
    instances,
    parameters,
  };

  // Predict request
  const [response] = await predictionServiceClient.predict(request);

  console.log('Predict tabular regression response');
  console.log(`\tDeployed model id : ${response.deployedModelId}`);
  const predictions = response.predictions;
  console.log('\tPredictions :');
  for (const predictionResultVal of predictions) {
    const predictionResultObj =
      prediction.TabularRegressionPredictionResult.fromValue(
        predictionResultVal
      );
    console.log(`\tUpper bound: ${predictionResultObj.upper_bound}`);
    console.log(`\tLower bound: ${predictionResultObj.lower_bound}`);
    console.log(`\tLower bound: ${predictionResultObj.value}`);
  }
}
predictTablesRegression();
```

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def predict_tabular_regression_sample(
        project: str,
        location: str,
        endpoint_name: str,
        instances: List[Dict],
    ):
        aiplatform.init(project=project, location=location)

        endpoint = aiplatform.Endpoint(endpoint_name)

        response = endpoint.predict(instances=instances)

        for prediction_ in response.predictions:
            print(prediction_)

<br />

## 解讀預測結果

### 分類


分類模型會傳回信心分數。

信心分數傳達模型將每個類別或標籤與測試項目關聯的強度。數字越高，模型對該項目應套用此標籤的信心就越高。您自行決定信心分數必須高到什麼程度，才接受模型的結果。

<br />

### 迴歸


迴歸模型會傳回推論值。

如果您的模型使用機率推論，`value` 欄位會包含最佳化目標的最小值。舉例來說，如果您的最佳化目標是 `minimize-rmse`，`value` 欄位會包含平均值。
如果是 `minimize-mae`，`value` 欄位會包含中位數。

如果您的模型使用附帶分位數的機率推論，Gemini Enterprise Agent Platform 除了提供最佳化目標的最小值之外，還會提供分位數值與推論。分位數值是在模型訓練期間設定。分位數推論是與分位數值相關聯的推論值。

<br />

## 使用已部署的模型取得線上解釋


您可以要求附帶解釋的推論（也稱為特徵歸因），瞭解模型如何得出推論。局部特徵重要性值會告訴您每個特徵對推論結果的貢獻程度。Agent Platform 推論中會透過
[Vertex Explainable AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt) 納入特徵歸因。

### 控制台

使用 Google Cloud 控制台要求線上推論時，系統會自動傳回局部特徵重要性值。

如果您使用預先填入的預測值，局部特徵重要性值會全部為零。這是因為預先填入的值是基準預測資料，因此傳回的預測結果就是基準預測值。

> [!NOTE]
> **注意：** 您可能需要將參數視窗向右捲動，才能看到局部特徵重要性結果。

### gcloud

1. 建立名為 `request.json` 的檔案，內容如下：

   ```json
   {
     "instances": [
       {
         PREDICTION_DATA_ROW
       }
     ]
   }
   ```

   請完成下列取代：
   - <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個字串陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

     ```
     "length":3.6,
     "material":"cotton",
     "tag_array": ["abc","def"]
     ```

     訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
     [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
     。
2.

   執行下列指令：

   ```bash
   gcloud ai endpoints explain ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請完成下列取代：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：使用 Agent Platform 所在的區域。

   選用：如果您想將解釋要求傳送至 `Endpoint` 上的特定 `DeployedModel`，可以指定 `--deployed-model-id` 旗標：

   ```bash
   gcloud ai endpoints explain ENDPOINT_ID \
     --region=LOCATION \
     --deployed-model-id=DEPLOYED_MODEL_ID \
     --json-request=request.json
   ```

   除了上述預留位置之外，請另外取代下列項目：
   - <var translate="no">DEPLOYED_MODEL_ID</var> 選用：要取得解釋的已部署模型 ID。此 ID 包含在 `predict` 方法的回應中。如果您需要為特定模型要求解釋，且同一端點部署了多個模型，可以使用這個 ID 確保傳回的解釋是針對該特定模型。

   <br />

### REST


下列範例顯示附帶局部特徵歸因的表格分類模型線上推論要求。迴歸模型的要求格式相同。

<br />


使用任何要求資料之前，
請先完成下列取代：

- <var translate="no">LOCATION</var>：端點所在的區域。例如 `us-central1`。
- <var translate="no">PROJECT</var>：。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">PREDICTION_DATA_ROW</var>：含有特徵名稱做為鍵、特徵值做為值的 JSON 物件。舉例來說，對於具有三個特徵（一個數字、一個字串陣列和一個類別）的資料集，資料列可能如下列範例要求所示：

  ```
  "length":3.6,
  "material":"cotton",
  "tag_array": ["abc","def"]
  ```

  訓練時納入的每個特徵都必須提供值。推論使用的資料格式必須與訓練使用的格式相符，詳情請參閱
  [推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)
  。
- <var translate="no">DEPLOYED_MODEL_ID</var>（選用）：要取得解釋的已部署模型 ID。此 ID 包含在 `predict` 方法的回應中。如果您需要為特定模型要求解釋，且同一端點部署了多個模型，可以使用這個 ID 確保傳回的解釋是針對該特定模型。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:explain
```


要求 JSON 內文：

```
{
  "instances": [
    {
      PREDICTION_DATA_ROW
    }
  ],
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

如要傳送要求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動為您登入 `gcloud` CLI），以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:explain"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 查看目前使用中的帳戶。


將要求內文儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/endpoints/ENDPOINT_ID:explain" | Select-Object -Expand Content
```

### Python

如要瞭解如何安裝或更新 Vertex AI Python SDK，請參閱[安裝 Vertex AI Python SDK](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def explain_sample(project: str, location: str, endpoint_id: str, instance_dict: Dict):

        aiplatform.init(project=project, location=location)

        endpoint = aiplatform.Endpoint(endpoint_id)

        response = endpoint.explain(instances=[instance_dict], parameters={})

        for explanation in response.explanations:
            print(" explanation")
            # Feature attributions.
            attributions = explanation.attributions
            for attribution in attributions:
                print("  attribution")
                print("   baseline_output_value:", attribution.baseline_output_value)
                print("   instance_output_value:", attribution.instance_output_value)
                print("   output_display_name:", attribution.output_display_name)
                print("   approximation_error:", attribution.approximation_error)
                print("   output_name:", attribution.output_name)
                output_index = attribution.output_index
                for output_index in output_index:
                    print("   output_index:", output_index)

        for prediction in response.predictions:
            print(prediction)

*取得先前傳回預測結果的解釋*

由於解釋會增加資源用量，您可能只想在確實需要時才要求解釋。有時候，為已收到的推論結果要求解釋會很有幫助，例如該推論是離群值或不合理。

如果所有推論都來自同一個模型，您只要重新傳送要求資料，並在這次要求解釋即可。不過，如果有多個模型傳回推論，您必須確保將解釋要求傳送至正確的模型。您可以在要求中納入已部署模型的 ID `deployedModelID`（包含在原始推論要求的回應中），查看特定模型的解釋。請注意，已部署模型 ID 與模型 ID 不同。

## 解讀解釋結果


如要計算局部特徵重要性，首先會計算*基準推論分數*。基準值是根據訓練資料計算得出，數值特徵使用中位數，類別特徵使用眾數。根據基準值產生的推論就是*基準推論分數*。基準值是針對模型計算一次，且不會改變。


對於特定推論，每個特徵的局部特徵重要性會告訴您，相較於基準推論分數，該特徵為結果增加了或減少了多少。所有特徵重要性值的總和，等於基準推論分數與推論結果之間的差值。


對於分類模型，分數一律介於 0.0 至 1.0 之間（含兩端）。因此，分類模型的局部特徵重要性值一律介於 -1.0 至 1.0 之間（含兩端）。
如需特徵歸因查詢範例並進一步瞭解，請參閱[分類與迴歸的特徵歸因](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-explanations.md.txt)。

<br />

## 推論與解釋的輸出範例

### 分類

附帶特徵重要性的表格分類模型線上推論傳回酬載，類似下列範例。

`instanceOutputValue` 的值 `0.928652400970459` 是得分最高的類別（在此例中為 `class_a`）的信心分數。`baselineOutputValue` 欄位包含基準推論分數 `0.808652400970459`。對此結果貢獻最大的特徵是 `feature_3`。

```bash
{
"predictions": [
  {
    "scores": [
      0.928652400970459,
      0.071347599029541
    ],
    "classes": [
      "class_a",
      "class_b"
    ]
  }
]
"explanations": [
  {
    "attributions": [
      {
        "baselineOutputValue": 0.808652400970459,
        "instanceOutputValue": 0.928652400970459,
        "approximationError":  0.0058915703929231,
        "featureAttributions": {
          "feature_1": 0.012394922231235,
          "feature_2": 0.050212341234556,
          "feature_3": 0.057392736534209,
        },
        "outputIndex": [
          0
        ],
        "outputName": "scores"
      }
    ],
  }
]
"deployedModelId": "234567"
}
```

### 迴歸

附帶特徵重要性的表格迴歸模型線上推論傳回酬載，類似下列範例。

`instanceOutputValue` 的值 `1795.1246466281819` 是預測值。`baselineOutputValue` 欄位包含基準推論分數 `1788.7423095703125`。對此結果貢獻最大的特徵是 `feature_3`。

```bash
{
"predictions": [
  {
    "value": 1795.1246466281819
  }
]
"explanations": [
  {
    "attributions": [
      {
        "baselineOutputValue": 1788.7423095703125,
        "instanceOutputValue": 1795.1246466281819,
        "approximationError": 0.0038215703911553,
        "featureAttributions": {
          "feature_1": 0.123949222312359,
          "feature_2": 0.802123412345569,
          "feature_3": 5.456264423211472,
        },
        "outputIndex": [
          -1
        ]
      }
    ]
  }
],
"deployedModelId": "345678"
}
```

## 後續步驟

- 瞭解如何[匯出模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular.md.txt)。
- 瞭解[線上推論的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。