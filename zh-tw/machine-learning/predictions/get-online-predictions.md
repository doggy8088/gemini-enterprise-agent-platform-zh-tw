---
title: "取得線上預測"
original_title: "Get online predictions"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions"
lastmod: "2026-11-20T00:25:38+00:00"
---

[Video](https://www.youtube.com/watch?v=-9fU1xwBQYU)

本頁說明如何使用 Google Cloud CLI 或 Agent Platform API，從您的自訂訓練模型取得線上（即時）推論。

## 為線上推論設定輸入格式

本節說明如何將推論輸入執行個體設定格式並編碼為 JSON。如果您使用 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 或 [`explain`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain.md.txt) 方法，就必須這麼做。如果您使用 [`rawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/rawPredict.md.txt) 方法，則不需要這麼做。如需選擇方法的相關資訊，請參閱[將請求傳送到端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#send-request)。

如果您使用 Agent Platform SDK for Python 傳送推論請求，請指定執行個體清單，不必加上 `instances` 欄位。例如，請指定 `[["the","quick","brown"], ... ]`，而不是 `{ "instances": [["the","quick","brown"], ... ] }`。

如果您的模型使用[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)，您的輸入必須設定為 JSON 格式，此外還有一個可供容器使用的 `parameters` 欄位。進一步瞭解[使用自訂容器設定推論輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements#inference)。

### 將執行個體設定為 JSON 字串格式

線上推論的基本格式是資料執行個體的清單。這些執行個體可以是純值清單，也可以是 JSON 物件的成員，取決於您在訓練應用程式中如何設定輸入。TensorFlow 模型可以接受較複雜的輸入，而大多數 scikit-learn 與 XGBoost 模型則預期輸入為數字清單。

以下範例顯示傳給 TensorFlow 模型的輸入張量與執行個體鍵：

```json
 {"values": [1, 2, 3, 4], "key": 1}
```

JSON 字串的組成可以很複雜，只要遵循下列規則即可：

- 執行個體資料的最上層必須是 JSON 物件：由鍵值組成的字典。

- 執行個體物件中的個別值可以是字串、數字或清單。您無法嵌入 JSON 物件。

- 清單只能包含相同類型的項目（包括其他清單）。您不得混用字串與數值。

您可以在呼叫 `projects.locations.endpoints.predict` 時，將線上推論的輸入執行個體作為訊息主體傳遞。進一步瞭解[請求主體的格式要求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#request-response-examples)。

請將每個執行個體設為 JSON 陣列中的一個項目，並將該陣列作為 JSON 物件的 `instances` 欄位提供。例如：

```json
{"instances": [
  {"values": [1, 2, 3, 4], "key": 1},
  {"values": [5, 6, 7, 8], "key": 2}
]}
```

### 為推論輸入編碼二進位資料

> [!NOTE]
> **注意：** 以下這一節僅適用於使用 TensorFlow 的預測。

二進位資料無法設定為 JSON 支援的 UTF-8 編碼字串格式。如果您的輸入包含二進位資料，您必須使用 base64 編碼來表示它。需要下列特殊格式：

- 經編碼的字串必須設定為只有一個名為 `b64` 的鍵的 JSON 物件。在 Python 3 中，base64 編碼會輸出位元組序列。您必須將其轉換為字串，才能進行 JSON 序列化：

  ```python
  {'image_bytes': {'b64': base64.b64encode(jpeg_data).decode()}}
  ```
- 在您的 TensorFlow 模型程式碼中，您必須為二進位輸入與輸出張量命名別名，讓它們以「_bytes」結尾。

## 請求與回應範例

本節說明推論請求主體與回應主體的格式，並提供 TensorFlow、scikit-learn 與 XGBoost 的範例。

### 請求主體詳細資訊

### TensorFlow

請求主體包含具有下列結構的資料（JSON 表示法）：

```json
{
  "instances": [
    <value>|<simple/nested list>|<object>,
    ...
  ]
}
```

`instances[]` 物件為必填，且必須包含要取得推論的執行個體清單。

執行個體清單中每個元素的結構取決於模型的輸入定義。執行個體可以包含具名輸入（以物件表示），也可以只包含未標示的值。


並非所有資料都包含具名輸入。有些執行個體是簡單的 JSON 值（布林值、數字或字串）。然而，執行個體通常是簡單值的清單，或複雜的巢狀清單。

以下為一些請求主體範例。

CSV 資料，每一列編碼為字串值：

```
{"instances": ["1.0,true,\\"x\\"", "-2.0,false,\\"y\\""]}
```

純文字：

```
{"instances": ["the quick brown fox", "the lazy dog"]}
```

編碼為字詞清單的句子（字串向量）：

```
{
  "instances": [
    ["the","quick","brown"],
    ["the","lazy","dog"],
    ...
  ]
}
```

浮點純量值：

```
{"instances": [0.0, 1.1, 2.2]}
```

整數向量：

```
{
  "instances": [
    [0, 1, 2],
    [3, 4, 5],
    ...
  ]
}
```

張量（在此例中為二維張量）：

```
{
  "instances": [
    [
      [0, 1, 2],
      [3, 4, 5]
    ],
    ...
  ]
}
```

影像，可以用不同方式表示。在這種編碼方式中，前兩個維度代表影像的列與欄，第三個維度包含每個像素的 R、G 與 B 值的清單（向量）：

```
{
  "instances": [
    [
      [
        [138, 30, 66],
        [130, 20, 56],
        ...
      ],
      [
        [126, 38, 61],
        [122, 24, 57],
        ...
      ],
      ...
    ],
    ...
  ]
}
```

### 資料編碼

JSON 字串必須編碼為 UTF-8。若要傳送二進位資料，您必須以 base64 編碼該資料，並將其標示為二進位。若要將 JSON 字串標示為二進位，請將其替換為只有一個名為 `b64` 的屬性的 JSON 物件：

```
{"b64": "..."} 
```

下列範例顯示兩個序列化的 `tf.Examples` 執行個體，需要 base64 編碼（假資料，僅供說明之用）：

```
{"instances": [{"b64": "X5ad6u"}, {"b64": "IA9j4nx"}]}
```

下列範例顯示兩個 JPEG 影像位元組字串，需要 base64 編碼（假資料，僅供說明之用）：

```
{"instances": [{"b64": "ASa8asdf"}, {"b64": "JLK7ljk3"}]}
```

### 多個輸入張量

有些模型的底層 TensorFlow 圖形接受多個輸入張量。在這種情況下，請使用 JSON 名稱/值組的名稱來識別輸入張量。

對於輸入張量別名為「tag」（字串）與「image」（base64 編碼字串）的圖形：

```
{
  "instances": [
    {
      "tag": "beach",
      "image": {"b64": "ASa8asdf"}
    },
    {
      "tag": "car",
      "image": {"b64": "JLK7ljk3"}
    }
  ]
}
```

對於輸入張量別名為「tag」（字串）與「image」（8 位元整數的三維陣列）的圖形：

```
{
  "instances": [
    {
      "tag": "beach",
      "image": [
        [
          [138, 30, 66],
          [130, 20, 56],
          ...
        ],
        [
          [126, 38, 61],
          [122, 24, 57],
          ...
        ],
        ...
      ]
    },
    {
      "tag": "car",
      "image": [
        [
          [255, 0, 102],
          [255, 0, 97],
          ...
        ],
        [
          [254, 1, 101],
          [254, 2, 93],
          ...
        ],
        ...
      ]
    },
    ...
  ]
}
```

<br />

### scikit-learn

請求主體包含具有下列結構的資料（JSON 表示法）：

```json
{
  "instances": [
    <simple list>,
    ...
  ]
}
```

`instances[]` 物件為必填，且必須包含要取得推論的執行個體清單。在下列範例中，每個輸入執行個體都是浮點數清單：

```json
{
  "instances": [
    [0.0, 1.1, 2.2],
    [3.3, 4.4, 5.5],
    ...
  ]
}
```

輸入執行個體的維度必須符合模型的預期。例如，如果您的模型需要三個特徵，則每個輸入執行個體的長度必須為 3。

### XGBoost

請求主體包含具有下列結構的資料（JSON 表示法）：

```json
{
  "instances": [
    <simple list>,
    ...
  ]
}
```

`instances[]` 物件為必填，且必須包含要取得推論的執行個體清單。在下列範例中，每個輸入執行個體都是浮點數清單：

```json
{
  "instances": [
    [0.0, 1.1, 2.2],
    [3.3, 4.4, 5.5],
    ...
  ]
}
```

輸入執行個體的維度必須符合模型的預期。例如，如果您的模型需要三個特徵，則每個輸入執行個體的長度必須為 3。

Agent Platform 不支援 XGBoost 輸入執行個體的稀疏表示法。

線上推論服務對零與 `NaN` 的解讀方式不同。如果特徵的值為零，請在對應的輸入中使用 `0.0`。如果特徵的值缺失，請在對應的輸入中使用 `"NaN"`。

下列範例代表一個只有一個輸入執行個體的推論請求，其中第一個特徵的值為 0.0，第二個特徵的值為 1.1，第三個特徵的值缺失：

```json
{"instances": [[0.0, 1.1, "NaN"]]}
```

### PyTorch

如果您的模型使用 [PyTorch 預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers#pytorch)，TorchServe 的預設處理常式預期每個執行個體都會包裝在 `data` 欄位中。例如：

```json
{
  "instances": [
    { "data": , <value> },
    { "data": , <value> }
  ]
}
```

### 回應主體詳細資訊

如果呼叫成功，回應主體會為請求主體中的每個執行個體包含一個推論項目，並以相同順序提供：

```json
{
  "predictions": [
    {
      object
    }
  ],
  "deployedModelId": string
}
```

如果任何執行個體的推論失敗，回應主體將不包含推論，而是包含單一錯誤項目：

```json
{
  "error": string
}
```

`predictions[]` 物件包含推論清單，每個執行個體對應一個推論。

發生錯誤時，`error` 字串包含描述問題的訊息。如果在處理任何執行個體時發生錯誤，系統會傳回錯誤而非推論清單。

雖然每個執行個體對應一個推論，但推論的格式與執行個體的格式並無直接關聯。推論採用模型中定義的輸出集合所指定的任何格式。推論集合會以 JSON 清單傳回。清單中的每個成員可以是簡單值、清單，或任何複雜度的 JSON 物件。如果您的模型有多個輸出張量，每個推論都會是一個 JSON 物件，其中包含每個輸出的名稱-值組。這些名稱可識別圖形中的輸出別名。

### 回應主體範例

### TensorFlow

下列範例顯示一些可能的回應：

- 針對三個輸入執行個體的簡單預測集，其中每個預測都是整數值：

  ```
  {"predictions":
     [5, 4, 3],
     "deployedModelId": 123456789012345678
  }
  ```
- 較複雜的預測集，每個預測包含兩個具名值，分別對應名為 `label` 與 `scores` 的輸出張量。`label` 的值是預測類別（「car」或「beach」），`scores` 包含該執行個體在可能類別中的機率清單。

  ```
  {
    "predictions": [
      {
        "label": "beach",
        "scores": [0.1, 0.9]
      },
      {
        "label": "car",
        "scores": [0.75, 0.25]
      }
    ],
    "deployedModelId": 123456789012345678
  }
  ```
- 處理輸入執行個體時發生錯誤的回應：

  ```
  {"error": "Divide by zero"}
  ```

### scikit-learn

下列範例顯示一些可能的回應：

- 針對三個輸入執行個體的簡單預測集，其中每個預測都是整數值：

  ```
  {"predictions":
     [5, 4, 3],
     "deployedModelId": 123456789012345678
  }
  ```
- 處理輸入執行個體時發生錯誤的回應：

  ```
  {"error": "Divide by zero"}
  ```

### XGBoost

下列範例顯示一些可能的回應：

- 針對三個輸入執行個體的簡單預測集，其中每個預測都是整數值：

  ```
  {"predictions":
     [5, 4, 3],
     "deployedModelId": 123456789012345678
  }
  ```
- 處理輸入執行個體時發生錯誤的回應：

  ```
  {"error": "Divide by zero"}
  ```

## 將請求傳送到端點

您可以透過四種方式傳送請求：

- [推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#predict-request)：傳送請求到 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 以取得線上推論。

- [原始推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#raw-inference-request)：傳送請求到 [`rawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/rawPredict.md.txt)，讓您可以使用任意 HTTP 承載，而不必遵循本頁[設定輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#formatting-inference-input)各節所述的準則。如果您有下列情況，可能會想取得原始推論：

  - 您正在[使用自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)，它接收的請求與傳送的回應與準則不同。
  - 您需要較低的延遲。`rawPredict` 會略過序列化步驟，直接將請求轉送到推論容器。
  - 您正在使用 [NVIDIA Triton](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-nvidia-triton) 提供推論。
- [說明請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#explain-request)：傳送請求到 [`explain`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain.md.txt)。如果您已將 `Model` [設定為使用 Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/configuring-explanations-feature-based)，就可以[取得線上說明](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/getting-explanations.md.txt)。線上說明請求的格式與線上推論請求相同，傳回的回應也類似；唯一的差別是，線上說明回應除了推論之外，還包含特徵歸因。

- [叫用請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#invoke-request)：將任意請求轉送到模型伺服器。例如，「/invoke/foo/bar」會轉送為「/foo/bar」給模型伺服器。這項功能處於公開預覽階段，僅支援專用端點上的 HTTP 呼叫。若要建立啟用叫用的模型，請按照[使用任意自訂路徑](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-arbitrary-custom-routes.md.txt)的指示操作。

### 將線上推論請求傳送到專用公開端點

> [!NOTE]
> To learn more,
> run the " Model Garden - Gemma (Deployment)" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)

專用端點可同時使用 HTTP 與 gRPC 通訊協定進行通訊。對於 gRPC 請求，必須加入 `x-vertex-ai-endpoint-id` 標頭，以確保正確識別端點。這些專用端點支援下列 API：

- Predict
- RawPredict
- StreamRawPredict
- Chat Completion（僅限 Gemini Enterprise Agent Platform Model Garden）
- Invoke

專用端點使用新的 URL 路徑。您可以從 REST API 中的 [`dedicatedEndpointDns`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) 欄位，或從 Agent Platform SDK for Python 中的 [`Endpoint.dedicated_endpoint_dns`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt#properties) 擷取這個路徑。

若要使用 Agent Platform SDK for Python 將推論傳送到專用端點，請將 `use_dedicated_endpoint` 參數設為 `True`：

```python
endpoint.predict(instances=instances, use_dedicated_endpoint=True)
```

### 將線上推論請求傳送到共用公開端點

### gcloud

下列範例使用 [`gcloud ai endpoints predict` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/predict)：

1.

   將下列 JSON 物件寫入本機環境中的檔案。檔案名稱不重要，但在本範例中，請將檔案命名為 `request.json`。

   ```json
   {
    "instances": INSTANCES
   }
   ```

   請替換以下內容：
   - <var translate="no">INSTANCES</var>：您要取得推論的執行個體 JSON 陣列。每個執行個體的格式取決於您訓練好的 ML 模型預期的輸入。如需更多資訊，請參閱[為線上推論設定輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#formatting-inference-input)。

   <br />

2.

   執行下列指令：

   ```bash
   gcloud ai endpoints predict ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請替換以下內容：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。

   <br />

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">INSTANCES</var>：您要取得推論的執行個體 JSON 陣列。每個執行個體的格式取決於您訓練好的 ML 模型預期的輸入。如需更多資訊，請參閱[為線上推論設定輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#formatting-inference-input)。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict
```


請求 JSON 主體：

```
{
  "instances": INSTANCES
}
```

若要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:predict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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
如果成功，您會收到類似下列內容的 JSON 回應。在回應中，預期會有下列替換：

- <var translate="no">PREDICTIONS</var>：預測的 JSON 陣列，每個請求主體中的執行個體對應一個預測。
- <var translate="no">DEPLOYED_MODEL_ID</var>：提供預測的 [`DeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#DeployedModel) 的 ID。

```
{
  "predictions": PREDICTIONS,
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Java


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Java 設定指示操作。


如需更多資訊，請參閱 [Agent Platform Java API 參考文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


若要向 Agent Platform 驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictRequest;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.protobuf.ListValue;
import com.google.protobuf.Value;
import com.google.protobuf.util.JsonFormat;
import java.io.IOException;
import java.util.List;

public class PredictCustomTrainedModelSample {
  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String instance = "[{ "feature_column_a": "value", "feature_column_b": "value"}]";
    String project = "YOUR_PROJECT_ID";
    String endpointId = "YOUR_ENDPOINT_ID";
    predictCustomTrainedModel(project, endpointId, instance);
  }

  static void predictCustomTrainedModel(String project, String endpointId, String instance)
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

      PredictRequest pPredictRequest=
          PredictRequest.nPredictRequest            .setEndpoint(endpointName.toSendpointName.toString().addAllInstances(instanceList)
              .build();
      PredictResponse PredictResponse = predictionServiceClient.predict(predictRequest);

      System.out.println("Predict Custom Trained model Response");
      System.out.format("\tDeployed Model Id: %s\n", predictResponse.predictResponse.getDeployedModelId()out.println("Predictions");
      for (Value predictionValueedictResponse.predictResponse.getPredictionsList()em.out.format("\tPrediction: %s\n", prediction);
      }
    }
  }
}
```

### Node.js


在試用這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定指示操作。


如需更多資訊，請參閱 [Agent Platform Node.js API 參考文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


若要向 Agent Platform 驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const filename = "YOUR_PREDICTION_FILE_NAME";
// const endpointId = "YOUR_ENDPOINT_ID";
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';
const util = require('util');
const {readFile} = require('fs');
const readFileAsync = util.promisify(readFile);

// Imports the Google Cloud Prediction Service Client library
const {PredictionServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const predictionServiceClient = new PredictionServiceClient(clientOptions);

async function predictCustomTrainedModel() {
  // Configure the parent resource
  const endpoint = `projects/${project}/locations/${location}/endpoints/${endpointId}`;
  const parameters = {
    structValue: {
      fields: {},
    },
  };
  const instanceDict = await readFileAsync(filename, 'utf8');
  const instanceValue = JSON.parse(instanceDict);
  const instance = {
    structValue: {
      fields: {
        Age: {stringValue: instanceValue['Age']},
        Balance: {stringValue: instanceValue['Balance']},
        Campaign: {stringValue: instanceValue['Campaign']},
        Contact: {stringValue: instanceValue['Contact']},
        Day: {stringValue: instanceValue['Day']},
        Default: {stringValue: instanceValue['Default']},
        Deposit: {stringValue: instanceValue['Deposit']},
        Duration: {stringValue: instanceValue['Duration']},
        Housing: {stringValue: instanceValue['Housing']},
        Job: {stringValue: instanceValue['Job']},
        Loan: {stringValue: instanceValue['Loan']},
        MaritalStatus: {stringValue: instanceValue['MaritalStatus']},
        Month: {stringValue: instanceValue['Month']},
        PDays: {stringValue: instanceValue['PDays']},
        POutcome: {stringValue: instanceValue['POutcome']},
        Previous: {stringValue: instanceValue['Previous']},
      },
    },
  };

  const instances = [instance];
  const request = {
    endpoint,
    instances,
    parameters,
  };

  // Predict request
  const [response] = await predictionServiceClient.predict(request);

  console.log('Predict custom trained model response');
  console.log(`\tDeployed model id : ${response.deployedModelId}`);
  const predictions = response.predictions;
  console.log('\tPredictions :');
  for (const prediction of predictions) {
    console.log(`\t\tPrediction : ${JSON.stringify(prediction)}`);
  }
}
predictCustomTrainedModel();
```

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def endpoint_predict_sample(
        project: str, location: str, instances: list, endpoint: str
    ):
        aiplatform.init(project=project, location=location)

        endpoint = aiplatform.Endpoint(endpoint)

        prediction = endpoint.predict(instances=instances)
        print(prediction)
        return prediction

### 傳送線上原始推論請求

<br />

<br />

### gcloud

下列範例使用 [`gcloud ai endpoints raw-predict` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/raw-predict)：

- 若要在指令列上指定 <var translate="no">REQUEST</var> 中的 JSON 物件來請求推論：

  <br />

  <br />

  ```bash
   gcloud ai endpoints raw-predict ENDPOINT_ID \
       --region=LOCATION_ID \
       --request=REQUEST
   
  ```
-
  若要使用儲存在 `image.jpeg` 檔案中的影像，並搭配適當的 `Content-Type` 標頭來請求推論：

  <br />

  ```bash
   gcloud ai endpoints raw-predict ENDPOINT_ID \
       --region=LOCATION_ID \
       --http-headers=Content-Type=image/jpeg \
       --request=@image.jpeg
   
  ```

  <br />

  請替換以下內容：
  - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
  - <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
  - <var translate="no">REQUEST</var>：您要取得推論的請求內容。請求的格式取決於自訂容器預期的內容，不一定是 JSON 物件。

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform_v1


    def sample_raw_predict():
        # Create a client
        client = aiplatform_v1.PredictionServiceClient()

        # Initialize request argument(s)
        request = aiplatform_v1.RawPredictRequest(
            endpoint="endpoint_value",
        )

        # Make the request
        response = client.raw_predict(request=request)

        # Handle the response
        print(response)

回應包含下列 HTTP 標頭：

- `X-Vertex-AI-Endpoint-Id`：提供此推論的 `Endpoint` 的 ID。

- `X-Vertex-AI-Deployed-Model-Id`：提供此推論的端點 `DeployedModel` 的 ID。

> [!NOTE]
> **注意：** 如果您的容器接收的請求或傳送的回應與準則不同，則該容器與 [Vertex Explainable AI](https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview.md.txt) 或 [Gemini Enterprise Agent Platform Model Monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) 不相容。

### 傳送線上說明請求

### gcloud

下列範例使用 [`gcloud ai endpoints explain` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/explain)：

1.

   將下列 JSON 物件寫入本機環境中的檔案。檔案名稱不重要，但在本範例中，請將檔案命名為 `request.json`。

   ```json
   {
    "instances": INSTANCES
   }
   ```

   請替換以下內容：
   - <var translate="no">INSTANCES</var>：您要取得推論的執行個體 JSON 陣列。每個執行個體的格式取決於您訓練好的 ML 模型預期的輸入。如需更多資訊，請參閱[為線上推論設定輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#formatting-inference-input)。

   <br />

2.

   執行下列指令：

   ```bash
   gcloud ai endpoints explain ENDPOINT_ID \
     --region=LOCATION_ID \
     --json-request=request.json
   ```

   請替換以下內容：
   - <var translate="no">ENDPOINT_ID</var>：端點的 ID。
   - <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。

   另外，如果您想將說明請求傳送到 `Endpoint` 上的特定 `DeployedModel`，可以指定 `--deployed-model-id` 旗標：

   ```bash
   gcloud ai endpoints explain ENDPOINT_ID \
     --region=LOCATION \
     --deployed-model-id=DEPLOYED_MODEL_ID \
     --json-request=request.json
   ```

   除了前面所述的預留位置之外，請替換以下內容：
   - <var translate="no">DEPLOYED_MODEL_ID</var> 選用：您要取得說明的已部署模型的 ID。這個 ID 包含在 `predict` 方法的回應中。如果您需要為特定模型請求說明，且同一個端點部署了多個模型，可以使用這個 ID 來確保傳回該特定模型的說明。

   <br />

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：
- <var translate="no">ENDPOINT_ID</var>：端點的 ID。
- <var translate="no">INSTANCES</var>：您要取得推論的執行個體 JSON 陣列。每個執行個體的格式取決於您訓練好的 ML 模型預期的輸入。如需更多資訊，請參閱[為線上推論設定輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions#formatting-inference-input)。


HTTP 方法與 URL：

```
POST https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:explain
```


請求 JSON 主體：

```
{
  "instances": INSTANCES
}
```

若要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)，它會自動讓您登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:explain"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:explain" | Select-Object -Expand Content
```
如果成功，您會收到類似下列內容的 JSON 回應。在回應中，預期會有下列替換：

- <var translate="no">PREDICTIONS</var>：預測的 JSON 陣列，每個請求主體中的執行個體對應一個預測。
- <var translate="no">EXPLANATIONS</var>：[說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/explain.md.txt#Explanation)的 JSON 陣列，每個預測對應一個說明。
- <var translate="no">DEPLOYED_MODEL_ID</var>：提供預測的 [`DeployedModel`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt#DeployedModel) 的 ID。

```
{
  "predictions": PREDICTIONS,
  "explanations": EXPLANATIONS,
  "deployedModelId": "DEPLOYED_MODEL_ID"
}
```

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def explain_tabular_sample(
        project: str, location: str, endpoint_id: str, instance_dict: Dict
    ):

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

### 傳送線上叫用請求

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

叫用路徑可存取部署中的所有非根目錄請求路徑。例如，`/invoke/foo/bar` 會轉送為 `/foo/bar` 給模型伺服器。存取這個路徑有兩種方式。

#### 傳送自訂路徑請求到專用端點

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def invoke_tabular_sample(
        project: str,
        location: str,
        endpoint_id: str,
        request_path: str,
        http_request_body: Dict[str, Any],
        stream: bool = False,
    ):
        aiplatform.init(project=project, location=location)

        dedicated_endpoint = aiplatform.Endpoint(endpoint_id)
        if stream:
            for chunk in dedicated_endpoint.invoke(
                request_path=request_path,
                body=json.dumps(http_request_body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                stream=True,
            ):
                print(chunk)
        else:
            response = dedicated_endpoint.invoke(
                request_path=request_path,
                body=json.dumps(http_request_body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            print(response)

#### 直接傳送自訂路徑請求到已部署模型

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需更多資訊，請參閱 [Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def invoke_direct_deployed_model_inference_tabular_sample(
        project: str,
        location: str,
        endpoint_id: str,
        request_path: str,
        http_request_body: Dict[str, Any],
        deployed_model_id: str,
        stream: bool = False,
    ):
        aiplatform.init(project=project, location=location)

        dedicated_endpoint = aiplatform.Endpoint(endpoint_id)
        if stream:
            for chunk in dedicated_endpoint.invoke(
                request_path=request_path,
                body=json.dumps(http_request_body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                deployed_model_id=deployed_model_id,
                stream=True,
            ):
                print(chunk)
        else:
            response = dedicated_endpoint.invoke(
                request_path=request_path,
                body=json.dumps(http_request_body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                deployed_model_id=deployed_model_id,
            )
            print(response)

## 後續步驟

- 瞭解[線上推論記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt)。
