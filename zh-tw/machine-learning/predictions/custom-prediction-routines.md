---
title: "自訂推論常式"
original_title: "Custom prediction routines"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-prediction-routines"
lastmod: "2026-11-20T00:25:16+00:00"
---

自訂推論常式可讓您建構含有前處理與後處理程式碼的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container.md.txt)，無須處理設定 HTTP 伺服器或從頭建構容器的細節。您可以使用前處理來正規化與轉換輸入內容，或呼叫外部服務以取得額外資料，並使用後處理來格式化模型推論結果或執行業務邏輯。

下圖描繪了使用與不使用自訂推論常式的使用者工作流程。

![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/predictions/images/cpr.svg)

主要差異如下：

- 您不需要撰寫模型伺服器或 Dockerfile。模型伺服器（即裝載模型的 HTTP 伺服器）已為您提供。

- 您可以在本機部署與除錯模型，加快開發期間的反覆運算週期。

## 建構並部署自訂容器

本節說明如何使用 CPR 建構含有前處理與後處理邏輯的自訂容器，並將其部署至本機端點與線上端點。

### 設定

您的環境中必須已安裝 [Agent Platform SDK for Python](https://github.com/googleapis/python-aiplatform) 與 [Docker](https://www.docker.com/)。

### 撰寫自訂 `Predictor` 推論介面

實作 [`Predictor`](https://github.com/googleapis/python-aiplatform/blob/main/google/cloud/aiplatform/prediction/predictor.py) 介面。

例如，請參閱 [Sklearn 的 `Predictor` 實作](https://github.com/googleapis/python-aiplatform/blob/main/google/cloud/aiplatform/prediction/sklearn/predictor.py)。

### 撰寫自訂 `Handler`（選用）

自訂處理常式可存取原始請求物件，因此在少數需要自訂網路伺服器相關邏輯的情況下很有用，例如支援額外的請求與回應標頭，或還原序列化非 JSON 格式的推論請求。

以下是一份同時實作 Predictor 與 Handler 的[範例筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Predict_and_Handler_SDK_Integration.ipynb)。

雖然不是必要做法，但為了讓程式碼組織更完善、更具可重複使用性，我們建議您依照預設處理常式所示，將網路伺服器邏輯實作於 Handler，並將 ML 邏輯實作於 Predictor。

### 建構自訂容器

將您的自訂程式碼與額外的 `requirements.txt` 檔案（如果您需要在映像檔中安裝任何套件）放在一個目錄中。

使用 Agent Platform SDK for Python 依下列方式建構自訂容器：

```python
from google.cloud.aiplatform.prediction import LocalModel

# {import your predictor and handler}

local_model = LocalModel.build_cpr_model(
    {PATH_TO_THE_SOURCE_DIR},
    f"{REGION}-docker.pkg.dev/{PROJECT_ID}/{REPOSITORY}/{IMAGE}",
    predictor={PREDICTOR_CLASS},
    handler={HANDLER_CLASS},
    requirements_path={PATH_TO_REQUIREMENTS_TXT},
)
```

您可以檢查容器規格，以取得映像檔 URI 與環境變數等實用資訊。

```python
local_model.get_serving_container_spec()
```

### 在本機執行容器（選用）

只有當您想在本機執行並測試容器時，才需要執行這個步驟，這有助於加快反覆運算速度。在下列範例中，您會部署至本機端點並傳送推論請求（[請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt#request-body)的格式）。

```python
with local_model.deploy_to_local_endpoint(
    artifact_uri={GCS_PATH_TO_MODEL_ARTIFACTS},
    credential_path={PATH_TO_CREDENTIALS},
) as local_endpoint:
    health_check_response = local_endpoint.run_health_check()
    predict_response = local_endpoint.predict(
        request_file={PATH_TO_INPUT_FILE},
        headers={ANY_NEEDED_HEADERS},
    )
```

印出健康狀態檢查與推論回應。

```python
print(health_check_response, health_check_response.content)
print(predict_response, predict_response.content)
```

印出所有容器記錄。

```python
local_endpoint.print_container_logs(show_all=True)
```

### 上傳至 Gemini Enterprise Agent Platform Model Registry

您的模型需要存取模型構件（訓練產生的檔案），因此請確認您已將其上傳至 Cloud Storage。

將映像檔推送至 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs.md.txt)。

```python
local_model.push_image()
```

接著上傳至 Model Registry。

```python
from google.cloud import aiplatform

model = aiplatform.Model.upload(
    local_model=local_model,
    display_name={MODEL_DISPLAY_NAME},
    artifact_uri={GCS_PATH_TO_MODEL_ARTIFACTS},
)
```

> [!NOTE]
> **注意：****安全性最佳做法**：當您指定的 `artifact_uri` 不是 Cloud Storage（`gs://`）位置時，必須將 `staging_bucket` 參數設為 Cloud Storage 位置，以協助確保資產完全隔離。

模型上傳至 Model Registry 後，即可用來[取得批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt)，或部署至 Agent Platform 端點以取得線上推論。

### 部署至 Agent Platform 端點

```python
endpoint = model.deploy(machine_type="n1-standard-4")
```

模型部署完成後，您可以[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)。

## 筆記本範例

這些範例展示了使用 Vertex AI Inference 部署具有自訂前處理與後處理功能的模型的不同方式。

- [適用於 Sklearn 的自訂 Predictor（含自訂前／後處理），使用 Agent Platform SDK for Python 建構您自己的容器。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Preprocess.ipynb)
  - 只在 Predictor 中實作序列化前處理器的載入，以及 preprocess 與 postprocess 方法。預設的模型載入與預測行為則繼承自 Agent Platform 隨附的 `SklearnPredictor`。
- [自訂 Predictor，使用 Agent Platform SDK for Python 建構您自己的容器。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Predict_SDK_Integration.ipynb)
  - 自訂實作整個 Predictor。
- [自訂 Predictor 與 Handler，使用 Agent Platform SDK for Python 建構您自己的容器。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Predict_and_Handler_SDK_Integration.ipynb)
  - 自訂實作 Predictor 與 Handler。
  - 自訂 Handler 可讓模型伺服器處理 csv 輸入。
- [自訂 Predictor，使用 Agent Platform SDK for Python 與 PyTorch 建構您自己的容器。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Pytorch_Custom_Predict.ipynb)
  - 自訂實作 Predictor。
- [現有映像檔，使用 Agent Platform SDK for Python 在本機測試推論並部署模型。](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Triton_PyTorch_Local_Prediction.ipynb)
  - 針對 PyTorch 模型使用 NVIDIA Triton 推論伺服器。