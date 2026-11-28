---
title: "部署與推論教學課程（TPU）"
original_title: "Deploy and Inference Tutorial TPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial-tpu"
lastmod: "2026-11-27T14:56:06+00:00"
---

在本教學課程中，您將使用 Model Garden，將 [Gemma 2 2B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt) 開放模型部署到具備 TPU 的 Gemini Enterprise Agent Platform 端點。模型必須先[部署到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)，才能用於提供線上預測。部署模型會將實體資源與模型建立關聯，使模型能以低延遲提供線上預測。

部署 Gemma 2 2B 模型之後，您將使用 [`PredictionServiceClient`](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient) 對訓練好的模型進行推論，以取得[線上預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions)。線上預測是向部署在端點上的模型發出的同步請求。

## 目標

本教學課程將引導您完成下列工作：

- 使用 Model Garden 將 Gemma 2 2B 開放模型部署到具備 TPU 的端點
- 使用 `PredictionServiceClient` 取得線上預測

## 費用


在本文中，您將使用下列 Google Cloud 的計費元件：


- [一部配備一個 TPU_V5 加速器的 `ct5lp-hightpu-1t` 機器類型](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#custom-trained_models)
- [Gemini Enterprise Agent Platform 預測與解釋](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#prediction-prices)


若要根據您的預估用量產生費用估算，請使用[定價計算工具](https://docs.cloud.google.com/products/calculator)。新的 Google Cloud 使用者可能符合[免費試用](https://docs.cloud.google.com/free)的資格。

<br />

完成本文所述的工作後，您可以刪除所建立的資源，以避免持續計費。如需更多資訊，請參閱[清理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial-tpu.md.txt#clean-up)。

## 事前準備

本教學課程需要您：

- 設定 Google Cloud 專案並啟用 Agent Platform API
- 在您的本機上：
  - 安裝 Google Cloud CLI、進行初始化並完成驗證
  - 安裝您所用語言的 SDK

### 設定 Google Cloud 專案

設定您的 Google Cloud 專案並啟用 Agent Platform API。

<br />

### 設定 Google Cloud CLI

在您的本機上設定 Google Cloud CLI。

1. [安裝並初始化](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您先前已安裝 gcloud CLI，請執行下列指令，確保您的 `gcloud` 元件已更新至最新版本。

   ```bash
   gcloud components update
   ```
3. 如要向 gcloud CLI 進行驗證，請執行下列指令，產生本機的 Application Default Credentials (ADC) 檔案。此指令啟動的網頁流程用於提供您的使用者憑證。

   ```bash
   gcloud auth application-default login
   ```

   如需更多資訊，請參閱 [gcloud CLI 驗證設定與 ADC 設定](https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.md.txt#gcloud-credentials)。

> [!NOTE]
> **Note:** 如要避免向 Google Cloud CLI 提供專案 ID 與區域，您可以使用 [`gcloud config set`](https://docs.cloud.google.com/sdk/gcloud/reference/config/set.md.txt) 指令設定預設專案與區域。

### 為您的程式語言設定 SDK

如要設定本教學課程使用的環境，請安裝您所用語言的 Gemini Enterprise Agent Platform SDK 與 Protocol Buffers 程式庫。程式碼範例使用 Protocol Buffers 程式庫中的函式，將輸入字典轉換為 API 預期的 JSON 格式。

在您的本機上，按一下下列其中一個分頁，安裝您所用語言的 SDK。

### Python

在您的本機上，按一下下列其中一個分頁，安裝您所用語言的 SDK。

- 執行下列指令，安裝並更新 Agent Platform SDK for Python。

  ```bash
  pip3 install --upgrade "google-cloud-aiplatform>=1.64"
  ```
- 執行下列指令，安裝 Protocol Buffers 程式庫 for Python。

  ```bash
  pip3 install --upgrade "protobuf>=5.28"
  ```

### Node.js

執行下列指令，安裝或更新 Node.js 的 `aiplatform` SDK。

```bash
npm install @google-cloud/aiplatform
```

### Java

如要將 `google-cloud-aiplatform` 加入為相依性，請為您的環境加入適當的程式碼。

### Maven with BOM

將下列 HTML 加入您的 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml)：

```xml
<dependencyManagement>
<dependencies>
  <dependency>
    <artifactId>libraries-bom</artifactId>
    <groupId>com.google.cloud</groupId>
    <scope>import</scope>
    <type>pom</type>
    <version>26.34.0</version>
  </dependency>
</dependencies>
</dependencyManagement>
<dependencies>
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
</dependency>
</dependencies>
```

### Maven without BOM

將下列內容加入您的 [`pom.xml`](https://github.com/GoogleCloudPlatform/java-docs-samples/blob/main/aiplatform/pom.xml)：

```xml
<dependency>
  <groupId>com.google.cloud</groupId>
  <artifactId>google-cloud-aiplatform</artifactId>
  <version>1.1.0</version>
</dependency>
<dependency>
  <groupId>com.google.protobuf</groupId>
  <artifactId>protobuf-java-util</artifactId>
  <version>5.28</version>
</dependency>
<dependency>
  <groupId>com.google.code.gson</groupId>
  <artifactId>gson</artifactId>
  <version>2.11.0</version>
</dependency>
```

### Gradle without BOM

將下列內容加入您的 `build.gradle`：

```xml
implementation 'com.google.cloud:google-cloud-aiplatform:1.1.0'
```

### Go

執行下列指令，安裝這些 Go 套件。

- [`aiplatform` Go 用戶端程式庫](https://pkg.go.dev/cloud.google.com/go/aiplatform)
- [Go 對 Protocol Buffers 的支援](https://pkg.go.dev/google.golang.org/protobuf#section-readme)
- [Google API Extensions for Go (gax-go)](https://github.com/googleapis/gax-go)

```bash
go get cloud.google.com/go/aiplatform
go get google.golang.org/protobuf
go get github.com/googleapis/gax-go/v2
```

## 使用 Model Garden 部署 Gemma

您將 Gemma 2 2B 模型部署到 [`ct5lp-hightpu-1t`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#tpu_v5e) Compute Engine 機器類型，該類型已針對中小規模訓練最佳化。此機器配備一個 [TPU v5e](https://docs.cloud.google.com/tpu/docs/v5e.md.txt) 加速器。如需使用 TPU 訓練模型的更多資訊，請參閱 [Cloud TPU v5e 訓練](https://docs.cloud.google.com/tpu/docs/v5e-training.md.txt)。

在本教學課程中，您將使用 Model Garden 中的模型卡，部署經過指令調校的 Gemma 2 2B 開放模型。具體的模型版本為 `gemma2-2b-it`——`-it` 代表[經過指令調校](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt#gem-model-sizes)。

Gemma 2 2B 模型的參數規模較小，意味著資源需求較低、部署彈性更高。

1. 在 Google Cloud 控制台中，前往 **Model Garden** 頁面。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 按一下 **Gemma 2** 模型卡。

   [前往 Gemma 2](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma2)
3. 按一下 **Deploy**，開啟 **Deploy model** 窗格。

4. 在 **Deploy model** 窗格中，指定下列詳細資訊。

   1. 在 **Deployment environment** 中按一下 **Agent Platform**。

   2. 在 **Deploy model** 區段中：

      1. 在 **Resource ID** 中，選擇 `gemma-2b-it`。

      2. 在 **Model name** 與 **Endpoint name** 中，接受預設值。例如：

         - Model name: `gemma2-2b-it-1234567891234`
         - Endpoint name: `gemma2-2b-it-mg-one-click-deploy`

         請記下端點名稱。您需要用它來找到程式碼範例中使用的端點 ID。
   3. 在 **Deployment settings** 區段中：

      1. 在 **Basic** 設定中接受預設選項。

      2. 在 **Region** 中，接受預設值或從清單中選擇區域。請記下該區域。程式碼範例中會需要它。

      3. 在 **Machine spec** 中，選擇具備 TPU 的執行個體：`ct5lp-hightpu-1t (1 TPU_V5_LITEPOD; ct5lp-hightpu-1t)`。

5. 按一下 **Deploy**。部署完成後，您會收到一封包含新端點詳細資訊的電子郵件。您也可以按一下 **Online prediction \> Endpoints** 並選取您的區域，查看端點詳細資訊。

   [前往 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)

## 使用 PredictionServiceClient 推論 Gemma 2 2B

部署 Gemma 2 2B 之後，您將使用 `PredictionServiceClient`，針對提示詞「Why is the sky blue?」取得線上[預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。

### 程式碼參數

`PredictionServiceClient` 程式碼範例需要您更新下列項目。

- `PROJECT_ID`：如要[找到您的專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)，請按照下列步驟操作。

  1. 前往 Google Cloud 控制台的 **Welcome** 頁面。

     [前往 Welcome](https://console.cloud.google.com/welcome)

     <br />

  2. 在頁面頂端的專案選取器中，選取您的專案。

     專案名稱、專案編號與專案 ID 會出現在 **Welcome** 標題之後。
- `ENDPOINT_REGION`：這是您[部署端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial-tpu.md.txt#deploy-gemma)的區域。

- `ENDPOINT_ID`：如要找到您的端點 ID，請在控制台中查看，或執行 `gcloud ai endpoints list` 指令。您需要 [**Deploy model**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial-tpu.md.txt#deploy-gemma) 窗格中的端點名稱與區域。

  ### Console

  您可以按一下 **Online prediction \> Endpoints** 並選取您的區域，查看端點詳細資訊。請記下 `ID` 欄中出現的編號。

  [前往 Endpoints](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)

  ### gcloud

  您可以執行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list) 指令，查看端點詳細資訊。

  ```bash
  gcloud ai endpoints list \
    --region=ENDPOINT_REGION \
    --filter=display_name=ENDPOINT_NAME
  ```

  輸出如下所示。

      Using endpoint [https://us-central1-aiplatform.googleapis.com/]
      ENDPOINT_ID: 1234567891234567891
      DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy

### 範例程式碼

在您所用語言的範例程式碼中，更新 `PROJECT_ID`、`ENDPOINT_REGION` 與 `ENDPOINT_ID`。然後執行您的程式碼。

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    """
    Sample to run inference on a Gemma2 model deployed to a Vertex AI endpoint with TPU accellerators.
    """

    from google.cloud import aiplatform
    from google.protobuf import json_format
    from google.protobuf.struct_pb2 import Value

    # TODO(developer): Update & uncomment lines below
    # PROJECT_ID = "your-project-id"
    # ENDPOINT_REGION = "your-vertex-endpoint-region"
    # ENDPOINT_ID = "your-vertex-endpoint-id"

    # Default configuration
    config = {"max_tokens": 1024, "temperature": 0.9, "top_p": 1.0, "top_k": 1}

    # Prompt used in the prediction
    prompt = "Why is the sky blue?"

    # Encapsulate the prompt in a correct format for TPUs
    # Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
    input = {"prompt": prompt}
    input.update(config)

    # Convert input message to a list of GAPIC instances for model input
    instances = [json_format.ParseDict(input, Value())]

    # Create a client
    api_endpoint = f"{ENDPOINT_REGION}-aiplatform.googleapis.com"
    client = aiplatform.gapic.PredictionServiceClient(
        client_options={"api_endpoint": api_endpoint}
    )

    # Call the Gemma2 endpoint
    gemma2_end_point = (
        f"projects/{PROJECT_ID}/locations/{ENDPOINT_REGION}/endpoints/{ENDPOINT_ID}"
    )
    response = client.predict(
        endpoint=gemma2_end_point,
        instances=instances,
    )
    text_responses = response.predictions
    print(text_responses[0])

### Node.js


試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
// Imports the Google Cloud Prediction Service Client library
const {
  // TODO(developer): Uncomment PredictionServiceClient before running the sample.
  // PredictionServiceClient,
  helpers,
} = require('@google-cloud/aiplatform');
/**
 * TODO(developer): Update these variables before running the sample.
 */
const projectId = 'your-project-id';
const endpointRegion = 'your-vertex-endpoint-region';
const endpointId = 'your-vertex-endpoint-id';

// Prompt used in the prediction
const prompt = 'Why is the sky blue?';

// Encapsulate the prompt in a correct format for TPUs
// Example format: [{prompt: 'Why is the sky blue?', temperature: 0.9}]
const input = {
  prompt,
  // Parameters for default configuration
  maxOutputTokens: 1024,
  temperature: 0.9,
  topP: 1.0,
  topK: 1,
};

// Convert input message to a list of GAPIC instances for model input
const instances = [helpers.toValue(input)];

// TODO(developer): Uncomment apiEndpoint and predictionServiceClient before running the sample.
// const apiEndpoint = `${endpointRegion}-aiplatform.googleapis.com`;

// Create a client
// predictionServiceClient = new PredictionServiceClient({apiEndpoint});

// Call the Gemma2 endpoint
const gemma2Endpoint = `projects/${projectId}/locations/${endpointRegion}/endpoints/${endpointId}`;

const [response] = await predictionServiceClient.predict({
  endpoint: gemma2Endpoint,
  instances,
});

const predictions = response.predictions;
const text = predictions[0].stringValue;

console.log('Predictions:', text);
```

### Java


試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.gson.Gson;
import com.google.protobuf.InvalidProtocolBufferException;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Gemma2PredictTpu {
  private final PredictionServiceClient predictionServiceClient;

  // Constructor to inject the PredictionServiceClient
  public Gemma2PredictTpu(PredictionServiceClient predictionServiceClient) {
    this.predictionServiceClient = predictionServiceClient;
  }

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String projectId = "YOUR_PROJECT_ID";
    String endpointRegion = "us-west1";
    String endpointId = "YOUR_ENDPOINT_ID";

    PredictionServiceSettings predictionServiceSettings =
        PredictionServiceSettings.newBuilder()
            .setEndpoint(String.format("%s-aiplatform.googleapis.com:443", endpointRegion))
            .build();
    PredictionServiceClient predictionServiceClient =
        PredictionServiceClient.create(predictionServiceSettings);
    Gemma2PredictTpu creator = new Gemma2PredictTpu(predictionServiceClient);

    creator.gemma2PredictTpu(projectId, endpointRegion, endpointId);
  }

  // Demonstrates how to run inference on a Gemma2 model
  // deployed to a Vertex AI endpoint with TPU accelerators.
  public String gemma2PredictTpu(String projectId, String region,
           String endpointId) throws IOException {
    Map<String, Object> paramsMap = new HashMap<>();
    paramsMap.put("temperature", 0.9);
    paramsMap.put("maxOutputTokens", 1024);
    paramsMap.put("topP", 1.0);
    paramsMap.put("topK", 1);
    Value parameters = mapToValue(paramsMap);
    // Prompt used in the prediction
    String instance = "{ \"prompt\": \"Why is the sky blue?\"}";
    Value.Builder instanceValue = Value.newBuilder();
    JsonFormat.parser().merge(instance, instanceValue);
    // Encapsulate the prompt in a correct format for TPUs
    // Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
    List<Value> instances = new ArrayList<>();
    instances.add(instanceValue.build());

    EndpointName endpointName = EndpointName.of(projectId, region, endpointId);

    PredictResponse predictResponse = this.predictionServiceClient
        .predict(endpointName, instances, parameters);
    String textResponse = predictResponse.getPredictions(0).getStringValue();
    System.out.println(textResponse);
    return textResponse;
  }

  private static Value mapToValue(Map<String, Object> map) throws InvalidProtocolBufferException {
    Gson gson = new Gson();
    String json = gson.toJson(map);
    Value.Builder builder = Value.newBuilder();
    JsonFormat.parser().merge(json, builder);
    return builder.build();
  }
}
```

### Go


試用此範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Go 設定說明操作。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```go
import (
	"context"
	"fmt"
	"io"

	"cloud.google.com/go/aiplatform/apiv1/aiplatformpb"

	"google.golang.org/protobuf/types/known/structpb"
)

// predictTPU demonstrates how to run interference on a Gemma2 model deployed to a Vertex AI endpoint with TPU accelerators.
func predictTPU(w io.Writer, client PredictionsClient, projectID, location, endpointID string) error {
	ctx := context.Background()

	// Note: client can be initialized in the following way:
	// apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	// client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	// if err != nil {
	// 	return fmt.Errorf("unable to create prediction client: %v", err)
	// }
	// defer client.Close()

	gemma2Endpoint := fmt.Sprintf("projects/%s/locations/%s/endpoints/%s", projectID, location, endpointID)
	prompt := "Why is the sky blue?"
	parameters := map[string]interface{}{
		"temperature":     0.9,
		"maxOutputTokens": 1024,
		"topP":            1.0,
		"topK":            1,
	}

	// Encapsulate the prompt in a correct format for TPUs.
	// Example format: [{'prompt': 'Why is the sky blue?', 'temperature': 0.9}]
	promptValue, err := structpb.NewValue(map[string]interface{}{
		"prompt":     prompt,
		"parameters": parameters,
	})
	if err != nil {
		fmt.Fprintf(w, "unable to convert prompt to Value: %v", err)
		return err
	}

	req := &aiplatformpb.PredictRequest{
		Endpoint:  gemma2Endpoint,
		Instances: []*structpb.Value{promptValue},
	}

	resp, err := client.Predict(ctx, req)
	if err != nil {
		return err
	}

	prediction := resp.GetPredictions()
	value := prediction[0].GetStringValue()
	fmt.Fprintf(w, "%v", value)

	return nil
}
```

<br />

## 清理


如要避免本教學課程所用資源對您的 Google Cloud 帳戶產生費用，請刪除包含這些資源的專案，或保留專案並刪除個別資源。

### 刪除專案

> [!CAUTION]
> **Caution**：刪除專案會產生下列影響：
>
> - **專案中的所有內容都會被刪除。** 如果您將現有專案用於本文中的工作，刪除專案時也會刪除您在該專案中完成的其他任何工作。
> - **自訂專案 ID 會遺失。** 建立此專案時，您可能建立了日後想使用的自訂專案 ID。如要保留使用該專案 ID 的 URL（例如 `appspot.com` URL），請刪除專案內的選定資源，而不要刪除整個專案。
>
>
> 如果您打算探索多種架構、教學課程或快速入門，重複使用專案可協助您避免超出專案配額上限。

1. 在 Google Cloud 控制台中，前往 **Manage resources** 頁面。

   [前往 Manage resources](https://console.cloud.google.com/iam-admin/projects)
2. 在專案清單中，選取要刪除的專案，然後按一下 **Delete**。
3. 在對話框中輸入專案 ID，然後按一下 **Shut down** 以刪除專案。

<br />

### 刪除個別資源

如果您要保留專案，請刪除本教學課程使用的資源：

- 取消部署模型並刪除端點
- 從 Model Registry 刪除模型

#### 取消部署模型並刪除端點

使用下列其中一種方法取消部署模型並刪除端點。

> [!NOTE]
> **Note:** 只有在所有模型都已從端點取消部署後，您才能刪除該端點。

### Console

1. 在 Google Cloud 控制台中，按一下 **Online prediction**，然後按一下 **Endpoints**。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/endpoints)
2. 在 **Region** 下拉式清單中，選擇您部署端點的區域。

3. 按一下端點名稱以開啟詳細資訊頁面。例如：`gemma2-2b-it-mg-one-click-deploy`。

4. 在 `Gemma 2 (Version 1)` 模型所在的那一列，按一下 **Actions**，然後按一下 **Undeploy model from endpoint**。

5. 在 **Undeploy model from endpoint** 對話框中，按一下 **Undeploy**。

6. 按一下 **Back** 按鈕，返回 **Endpoints** 頁面。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)
7. 在 `gemma2-2b-it-mg-one-click-deploy` 列的末尾，按一下 **Actions**，然後選取 **Delete endpoint**。

8. 在確認提示中，按一下 **Confirm**。

### gcloud

如要使用 Google Cloud CLI 取消部署模型並刪除端點，請按照下列步驟操作。

在這些指令中，請將下列項目取代為您的值：

- <var translate="no">PROJECT_ID</var>：您的專案名稱
- <var translate="no">LOCATION_ID</var>：您部署模型與端點的區域
- <var translate="no">ENDPOINT_ID</var>：端點 ID
- <var translate="no">DEPLOYED_MODEL_NAME</var>：模型的顯示名稱
- <var translate="no">DEPLOYED_MODEL_ID</var>：模型 ID

1. 執行 [`gcloud ai endpoints list`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/list.md.txt) 指令，取得端點 ID。此指令會列出您專案中所有端點的端點 ID。請記下本教學課程所用端點的 ID。

   ```bash
   gcloud ai endpoints list \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   輸出如下所示。在輸出中，該 ID 稱為 `ENDPOINT_ID`。

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       ENDPOINT_ID: 1234567891234567891
       DISPLAY_NAME: gemma2-2b-it-mg-one-click-deploy

2. 執行 [`gcloud ai models describe`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/describe.md.txt) 指令，取得模型 ID。請記下您在本教學課程中部署之模型的 ID。

   ```bash
   gcloud ai models describe DEPLOYED_MODEL_NAME \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   簡略輸出如下所示。在輸出中，該 ID 稱為 `deployedModelId`。

       Using endpoint [https://us-central1-aiplatform.googleapis.com/]
       artifactUri: [URI removed]
       baseModelSource:
         modelGardenSource:
           publicModelName: publishers/google/models/gemma2
       ...
       deployedModels:
       - deployedModelId: '1234567891234567891'
         endpoint: projects/12345678912/locations/us-central1/endpoints/12345678912345
       displayName: gemma2-2b-it-12345678912345
       etag: [ETag removed]
       modelSourceInfo:
         sourceType: MODEL_GARDEN
       name: projects/123456789123/locations/us-central1/models/gemma2-2b-it-12345678912345
       ...

3. 將模型從端點取消部署。您需要前述指令取得的端點 ID 與模型 ID。

   ```bash
   gcloud ai endpoints undeploy-model ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=DEPLOYED_MODEL_ID
   ```

   此指令不會產生輸出。
4. 執行 [`gcloud ai endpoints delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/delete.md.txt) 指令，刪除端點。

   ```bash
   gcloud ai endpoints delete ENDPOINT_ID \
       --project=PROJECT_ID \
       --region=LOCATION_ID
   ```

   系統提示時，輸入 `y` 確認。此指令不會產生輸出。

#### 刪除模型

### Console

1. 在 Google Cloud 控制台中，從 Agent Platform 區段前往 **Model Registry** 頁面。

   [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
2. 在 **Region** 下拉式清單中，選擇您部署模型的區域。

3. 在 `gemma2-2b-it-1234567891234` 列的末尾，按一下 **Actions**。

4. 選取 **Delete model**。

   刪除模型時，所有相關聯的模型版本與評估都會從您的 Google Cloud 專案中刪除。
5. 在確認提示中，按一下 **Delete**。

### gcloud

如要使用 Google Cloud CLI 刪除模型，請將模型的顯示名稱與區域提供給 [`gcloud ai models delete`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/delete.md.txt) 指令。

```bash
gcloud ai models delete DEPLOYED_MODEL_NAME \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

將 <var translate="no">DEPLOYED_MODEL_NAME</var> 取代為模型的顯示名稱。將 <var translate="no">PROJECT_ID</var> 取代為您的專案名稱。將 <var translate="no">LOCATION_ID</var> 取代為您部署模型的區域。

## 後續步驟

- 進一步瞭解 [Gemma 開放模型](https://gemma.ai/)。
- 閱讀 [Gemma 使用條款](https://gemma.ai/resources/terms/)。
- 進一步瞭解[開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)。
- 瞭解如何[部署經過調校的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
- 進一步瞭解您偏好語言的 `PredictionServiceClient`：[Python](https://docs.cloud.google.com/python/docs/reference/aiplatform/1.18.2/google.cloud.aiplatform_v1beta1.services.prediction_service.PredictionServiceClient)、[Node.js](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/3.13.0/aiplatform/v1.predictionserviceclient)、[Java](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.PredictionServiceClient.md.txt) 或 [Go](https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/aiplatform/1.0.0/apiv1.md.txt#cloud_google_com_go_aiplatform_apiv1_PredictionClient_Predict)。
