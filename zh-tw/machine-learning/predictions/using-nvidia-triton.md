---
title: "使用 NVIDIA Triton"
original_title: "Using NVIDIA Triton"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-nvidia-triton"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何使用 Gemini Enterprise Agent Platform，透過
[NVIDIA Triton inference server](https://developer.nvidia.com/nvidia-triton-inference-server)
提供推論請求。NVIDIA Triton inference server (Triton) 是 NVIDIA 推出的開放原始碼推論服務
解決方案，針對 CPU 與 GPU 進行最佳化，可簡化推論服務流程。

## Gemini Enterprise Agent Platform 上的 NVIDIA Triton

Gemini Enterprise Agent Platform 支援在 NVIDIA GPU Cloud (NGC) 發布的自訂容器上執行的 Triton
inference server 上部署模型 - [NVIDIA Triton inference server 映像檔](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/tritonserver)。
NVIDIA 的 Triton 映像檔包含符合 [Gemini Enterprise Agent Platform 自訂服務容器映像檔需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements)
的所有必要套件與設定。該映像檔包含支援 TensorFlow、PyTorch、TensorRT、ONNX 與 OpenVINO 模型的 Triton inference server。該映像檔也包含
FIL（[Forest Inference Library](https://github.com/rapidsai/cuml/tree/branch-21.10/python/cuml/fil)）
後端，可支援執行 XGBoost、LightGBM 與 Scikit-Learn 等 ML 架構。

Triton 會載入模型，並公開使用[標準推論通訊協定](https://github.com/kserve/kserve/tree/master/docs/predict-api/v2)
的推論、健康狀態與模型管理 REST 端點。將模型部署至 Gemini Enterprise Agent Platform 時，Triton 會識別
Gemini Enterprise Agent Platform 環境，並採用 Vertex AI Inference 通訊協定處理
[健康狀態檢查](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt#health)
與推論請求。

下列清單概述 NVIDIA Triton inference server 的主要功能與使用案例：

- **支援多種深度學習與機器學習架構：**Triton 支援部署多個模型，以及混合架構與模型格式 - TensorFlow（SavedModel 與 GraphDef）、PyTorch（TorchScript）、TensorRT、ONNX、OpenVINO，以及支援 XGBoost、LightGBM、Scikit-Learn 等架構與任何自訂 Python 或 C++ 模型格式的 FIL 後端。
- **同時執行多個模型：**Triton 允許在具有零個或多個 GPU 的同一運算資源上，同時執行多個模型、同一模型的多個執行個體，或兩者兼具。
- **模型集成（串連或管線化）：**Triton *ensemble* 支援多個模型組合成管線（或 DAG，有向無環圖）的使用案例，其中輸入與輸出張量會在模型之間連結。此外，透過 Triton Python 後端，您可以加入任何由 [Business Logic Scripting (BLS)](https://github.com/triton-inference-server/python_backend#business-logic-scripting) 定義的前置處理、後置處理或控制流程邏輯。
- **在 CPU 與 GPU 後端上執行：**Triton 支援在具有 CPU 與 GPU 的節點上部署的模型進行推論。
- **推論請求的動態批次處理：**對於支援批次處理的模型，Triton 內建排程與批次處理演算法。這些演算法會在伺服器端動態將個別推論請求合併為批次，以提升推論輸送量並提高 GPU 使用率。

如需進一步瞭解 NVIDIA Triton inference server，請參閱
[Triton](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html)
說明文件。

### 可用的 NVIDIA Triton 容器映像檔

下表列出 [NVIDIA NGC Catalog 上提供的 Triton Docker 映像檔](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/tritonserver)。
請依據模型架構、後端，以及您使用的容器映像檔大小選擇映像檔。

`xx` 與 `yy` 分別代表 Triton 的主要版本與次要版本。

| NVIDIA Triton 映像檔 | 支援 |
|---|---|
| **`xx.yy-py3`** | 完整容器，支援 TensorFlow、PyTorch、TensorRT、ONNX 與 OpenVINO 模型 |
| **`xx.yy-pyt-python-py3`** | 僅支援 PyTorch 與 Python 後端 |
| **`xx.yy-tf2-python-py3`** | 僅支援 TensorFlow 2.x 與 Python 後端 |
| **`xx.yy-py3-min`** | 視需要[自訂 Triton 容器](https://github.com/triton-inference-server/server/blob/main/docs/customization_guide/compose.md) |

## 開始使用：使用 NVIDIA Triton 提供推論

下圖顯示 Vertex AI Inference 上 Triton 的高階架構：

![triton-on-vertex-ai-prediction](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/predictions/images/using-triton-on-vertex-ai-predictions-architecture.png)

- 要由 Triton 提供的 ML 模型會向 Gemini Enterprise Agent Platform Model Registry 註冊。模型的元資料會參照 Cloud Storage 中模型構件的位置、自訂服務容器及其設定。
- Gemini Enterprise Agent Platform Model Registry 中的模型會部署至 Vertex AI Inference 端點，該端點會在具有 CPU 與 GPU 的運算節點上，將 Triton inference server 做為[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)執行。
- 推論請求會透過 Vertex AI Inference 端點傳送至 Triton inference server，並路由至適當的排程器。
- 後端會使用批次請求中提供的輸入執行推論，並傳回回應。
- Triton 提供整備與存活健康端點，可將 Triton 整合至 Gemini Enterprise Agent Platform 等部署環境。

本教學課程說明如何使用執行 NVIDIA Triton inference server 的
[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)
，在 Gemini Enterprise Agent Platform 上部署機器學習 (ML) 模型，以提供線上推論。您會部署執行 Triton 的容器，透過已在
[COCO 2017 資料集](https://cocodataset.org/#download)上預先訓練的
[TensorFlow Hub 物件偵測模型](https://www.kaggle.com/models/tensorflow/faster-rcnn-resnet-v1/frameworks/tensorFlow2/variations/faster-rcnn-resnet101-v1-640x640/versions/1)
提供推論。接著，您可以使用 Gemini Enterprise Agent Platform 偵測圖片中的物件。

如要以筆記本形式執行本教學課程：
[在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/nvidia-triton/nvidia-triton-custom-container-prediction.ipynb) \| [在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fvertex_endpoints%2Fnvidia-triton%2Fnvidia-triton-custom-container-prediction.ipynb) \| [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/nvidia-triton/nvidia-triton-custom-container-prediction.ipynb) \| [在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/vertex_endpoints/nvidia-triton/nvidia-triton-custom-container-prediction.ipynb) \|

<br />

> [!NOTE]
> **注意：**[教學筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/nvidia-triton/nvidia-triton-custom-container-prediction.ipynb)使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt#python)。本教學課程會執行 [`gcloud ai`](https://cloud.google.com/sdk/gcloud/reference/ai) 指令。

## 開始之前

1. 在 Google Cloud 控制台中啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)


   在 Google Cloud 控制台底部，
   [Cloud Shell](https://docs.cloud.google.com/shell/docs/how-cloud-shell-works.md.txt)
   工作階段會啟動並顯示指令列提示。Cloud Shell 是殼層環境，已安裝 Google Cloud CLI，
   並已為您目前的專案設定好相關值。工作階段初始化可能需要幾秒鐘。

在本教學課程中，建議您使用
[Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) 與 Google Cloud 互動。如果您想
改用 Cloud Shell 以外的 Bash 殼層，請執行下列額外設定：

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分識別資訊提供者 (IdP)，必須先
   [使用同盟身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.
   如要[初始化](https://docs.cloud.google.com/sdk/docs/initializing) gcloud CLI，請執行下列指令：

   ```bash
   gcloud init
   ```
4. 請依照 Artifact Registry 說明文件[安裝 Docker。](https://docs.cloud.google.com/artifact-registry/docs/docker/quickstart#before-you-begin)

## 建置並推送容器映像檔

如要使用自訂容器，您必須指定符合
[自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt) 的 Docker 容器映像檔。
本節說明如何建立容器映像檔並將其推送至 Artifact Registry。

### 下載模型構件

模型構件是 ML 訓練建立的檔案，可用於提供推論。這些檔案至少包含您已訓練的 ML 模型的結構與
[權重](https://developers.google.com/machine-learning/glossary#weight)。模型構件的格式取決於您用於訓練的 ML
架構。

在本教學課程中，您不需要從頭訓練模型，而是下載 [TensorFlow Hub](https://www.kaggle.com/models/tensorflow/faster-rcnn-resnet-v1/frameworks/tensorFlow2/variations/faster-rcnn-resnet101-v1-640x640/versions/1)
上已在 [COCO 2017 資料集](https://cocodataset.org/#download)上訓練的物件偵測模型。
Triton 要求
[模型存放區](https://github.com/triton-inference-server/server/blob/main/docs/user_guide/model_repository.md)
採用下列結構來提供
[TensorFlow `SavedModel`](https://www.tensorflow.org/guide/saved_model) 格式：

    └── model-repository-path
           └── model_name
                  ├── config.pbtxt
                  └── 1
                      └── model.savedmodel
                            └── <saved-model-files>

`config.pbtxt` 檔案說明模型的
[模型設定](https://github.com/triton-inference-server/server/blob/main/docs/user_guide/model_configuration.md)。
根據預設，必須提供包含必要設定的模型設定檔。不過，如果使用
`--strict-model-config=false` 選項啟動 Triton，在某些情況下，模型設定可以由
[自動產生](https://github.com/triton-inference-server/server/blob/main/docs/user_guide/model_configuration.md#auto-generated-model-configuration)
，而不需要明確提供。具體來說，TensorRT、TensorFlow SavedModel 與 ONNX 模型不需要模型設定檔，因為 Triton 可以自動推導出所有
必要的設定。所有其他模型類型都必須提供模型設定檔。

```bash
# Download and organize model artifacts according to the Triton model repository spec
mkdir -p models/object_detector/1/model.savedmodel/
curl -L "https://tfhub.dev/tensorflow/faster_rcnn/resnet101_v1_640x640/1?tf-hub-format=compressed" | \
    tar -zxvC ./models/object_detector/1/model.savedmodel/
ls -ltr ./models/object_detector/1/model.savedmodel/
```

在本機下載模型後，模型存放區的結構如下：

    ./models
    └── object_detector
        └── 1
            └── model.savedmodel
                ├── saved_model.pb
                └── variables
                    ├── variables.data-00000-of-00001
                    └── variables.index

### 將模型構件複製到 Cloud Storage 值區

下載的模型構件（包含模型設定檔）會推送至由 `MODEL_ARTIFACTS_REPOSITORY` 指定的 Cloud Storage 值區，您可以在建立 Gemini Enterprise Agent Platform 模型資源時使用該值區。

```bash
gcloud storage cp ./models/object_detector MODEL_ARTIFACTS_REPOSITORY/ --recursive
```

### 建立 Artifact Registry 存放區

建立 Artifact Registry 存放區，用於存放您在下一節建立的容器映像檔。

為您的專案啟用 Artifact Registry API 服務。

```bash
gcloud services enable artifactregistry.googleapis.com
```

請在殼層中執行下列指令，建立 Artifact Registry 存放區：

```bash
gcloud artifacts repositories create getting-started-nvidia-triton \
    --repository-format=docker \
    --location=LOCATION_ID \
    --description="NVIDIA Triton Docker repository"
```

請將 <var translate="no">LOCATION_ID</var> 替換為 Artifact Registry 存放容器映像檔的區域。稍後，您必須在與此區域相符的位置端點上建立 Gemini Enterprise Agent Platform 模型資源，因此請選擇 [Gemini Enterprise Agent Platform 設有位置端點的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#feature-availability)，
例如 `us-central1`。

作業完成後，指令會印出下列輸出內容：

    Created repository [getting-started-nvidia-triton].

### 建置容器映像檔

NVIDIA 提供
[Docker 映像檔](https://catalog.ngc.nvidia.com/orgs/nvidia/containers/tritonserver)
，可用於建置執行 Triton 的容器映像檔，並符合 Gemini Enterprise Agent Platform
[自訂容器需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements.md.txt)，
以供服務使用。您可以使用 `docker` 拉取映像檔，並為映像檔要推送至的 Artifact Registry 路徑加上標記。

```bash
NGC_TRITON_IMAGE_URI="nvcr.io/nvidia/tritonserver:22.01-py3"
docker pull $NGC_TRITON_IMAGE_URI
docker tag $NGC_TRITON_IMAGE_URI LOCATION_ID-docker.pkg.dev/PROJECT_ID/getting-started-nvidia-triton/vertex-triton-inference
```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：Artifact Registry 存放區所在的區域，如前一節所述
- <var translate="no">PROJECT_ID</var>：您的 [Google Cloud
  專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)的 ID

這個指令可能需要執行幾分鐘。

### 準備用於測試推論請求的承載檔案

如要向容器的伺服器傳送推論請求，請使用 Python 搭配範例圖片檔準備承載。請執行下列 Python 指令碼來產生承載檔案：

```python
import json
import requests

# install required packages before running
# pip install pillow numpy --upgrade
from PIL import Image
import numpy as np

# method to generate payload from image url
def generate_payload(image_url):
    # download image from url and resize
    image_inputs = Image.open(requests.get(image_url, stream=True).raw)
    image_inputs = image_inputs.resize((200, 200))

    # convert image to numpy array
    image_tensor = np.asarray(image_inputs)
    # derive image shape
    image_shape = [1] + list(image_tensor.shape)

    # create payload request
    payload = {
        "id": "0",
        "inputs": [
            {
                "name": "input_tensor",
                "shape": image_shape,
                "datatype": "UINT8",
                "parameters": {},
                "data": image_tensor.tolist(),
            }
        ],
    }

    # save payload as json file
    payload_file = "instances.json"
    with open(payload_file, "w") as f:
        json.dump(payload, f)
    print(f"Payload generated at {payload_file}")

    return payload_file

if __name__ == '__main__':
  image_url = "https://github.com/tensorflow/models/raw/master/research/object_detection/test_images/image2.jpg"
  payload_file = generate_payload(image_url)
```

Python 指令碼會產生承載，並印出下列回應：

    Payload generated at instances.json

### 在本機執行容器（選用）

將容器映像檔推送至 Artifact Registry 以搭配 Gemini Enterprise Agent Platform 使用之前，您可以在本機環境中將其做為容器執行，以驗證伺服器是否如預期運作：

1. 如要在本機執行容器映像檔，請在殼層中執行下列指令：

   ```bash
   docker run -t -d -p 8000:8000 --rm \
     --name=local_object_detector \
     -e AIP_MODE=True \
     LOCATION_ID-docker.pkg.dev/PROJECT_ID/getting-started-nvidia-triton/vertex-triton-inference \
     --model-repository MODEL_ARTIFACTS_REPOSITORY \
     --strict-model-config=false
   ```

   請替換下列項目，如同您在前一節中所做的一樣：
   - <var translate="no">LOCATION_ID</var>：Artifact Registry 存放區所在的區域，如前一節所述。
   - <var translate="no">PROJECT_ID</var>：您的 [Google Cloud.
     專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)的 ID
   - <var translate="no">MODEL_ARTIFACTS_REPOSITORY</var>：模型構件所在的 Cloud Storage 路徑。

   這個指令會以[分離模式](https://docs.docker.com/engine/reference/run/#detached-vs-foreground)執行容器，將容器的通訊埠 `8000` 對應至本機環境的通訊埠 `8000`。來自 NGC 的 Triton 映像檔會將 Triton 設定為使用通訊埠 `8000`。
2. 如要向容器的伺服器傳送[健康狀態檢查](https://github.com/triton-inference-server/server/blob/main/docs/getting_started/quickstart.md#verify-triton-is-running-correctly)，請在殼層中執行下列指令：

   ```bash
   curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/v2/health/ready
   ```

   如果成功，伺服器會傳回狀態碼 `200`。
3. 請執行下列指令，使用先前產生的承載向容器的伺服器傳送推論請求，並取得推論回應：

   ```bash
   curl -X POST \
       -H "Content-Type: application/json" \
       -d @instances.json \
       localhost:8000/v2/models/object_detector/infer |
          jq -c '.outputs[] | select(.name == "detection_classes")'
   ```

   這個請求使用 TensorFlow 物件偵測範例隨附的其中一張
   [測試圖片](https://github.com/tensorflow/models/raw/master/research/object_detection/test_images/image2.jpg)。

   如果成功，伺服器會傳回下列推論結果：

       {"name":"detection_classes","datatype":"FP32","shape":[1,300],"data":[38,1,...,44]}

4. 如要停止容器，請在殼層中執行下列指令：

   ```bash
   docker stop local_object_detector
   ```

### 將容器映像檔推送至 Artifact Registry

設定 Docker 以存取 Artifact Registry。接著將容器映像檔推送至您的 Artifact Registry 存放區。

1. 如要授予本機 Docker 安裝權限，將映像檔推送至您所選區域中的 Artifact Registry，請在殼層中執行下列指令：

   ```bash
   gcloud auth configure-docker LOCATION_ID-docker.pkg.dev
   ```
   - 請將 <var translate="no">LOCATION_ID</var> 替換為您在前一節建立存放區的區域。
2. 如要將您剛才要推送至 Artifact Registry 的容器映像檔，請在殼層中執行下列指令：

   ```bash
   docker push LOCATION_ID-docker.pkg.dev/PROJECT_ID/getting-started-nvidia-triton/vertex-triton-inference
   ```

   請替換下列項目，如同您在前一節中所做的一樣：
   - <var translate="no">LOCATION_ID</var>：Artifact Registry 存放區所在的區域，如前一節所述。
   - <var translate="no">PROJECT_ID</var>：您的 [Google Cloud
     專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)的 ID。

## 部署模型

在本節中，您會建立模型與端點，然後將模型部署至端點。

### 建立模型

如要建立使用執行 Triton 的自訂容器的 `Model` 資源，請使用 [`gcloud ai models upload` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload)。

建立模型之前，請參閱
[自訂容器的設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-genai.md.txt#settings-for-custom-containers)
，瞭解您是否需要為容器指定選用的 `sharedMemorySizeMb`、`startupProbe` 與
`healthProbe` 欄位。

```bash
gcloud ai models upload \
    --region=LOCATION_ID \
    --display-name=DEPLOYED_MODEL_NAME \
    --container-image-uri=LOCATION_ID-docker.pkg.dev/PROJECT_ID/getting-started-nvidia-triton/vertex-triton-inference \
    --artifact-uri=MODEL_ARTIFACTS_REPOSITORY \
    --container-args='--strict-model-config=false'
```

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">PROJECT_ID</var>：您的 [Google Cloud
  專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects)的 ID
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱做為 `DeployedModel` 的名稱。

引數 `--container-args='--strict-model-config=false'` 可讓 Triton 自動產生模型設定。

### 建立端點

您必須先將模型部署至端點，模型才能用於提供線上推論。如果您要將模型部署至現有端點，可以略過這個步驟。下列範例使用
[`gcloud ai endpoints create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/create)：

```bash
gcloud ai endpoints create \
    --region=LOCATION_ID \
    --display-name=ENDPOINT_NAME
```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

Google Cloud CLI 工具建立端點可能需要幾秒鐘。

### 將模型部署至端點

端點就緒後，請將模型部署至端點。將模型部署至端點時，服務會將實體資源與執行 Triton 以提供線上推論的模型建立關聯。

下列範例使用 [`gcloud ai endpoints deploy-model` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/deploy-model)，將 `Model` 部署至在 GPU 上執行 Triton 的 `endpoint`，以加速推論服務，且不在多個 `DeployedModel` 資源之間分配流量：

```bash
ENDPOINT_ID=$(gcloud ai endpoints list \
    --region=`LOCATION_ID` \
    --filter=display_name=`ENDPOINT_NAME` \
    --format="value(name)")

MODEL_ID=$(gcloud ai models list \
    --region=`LOCATION_ID` \
    --filter=display_name=`DEPLOYED_MODEL_NAME` \
    --format="value(name)")

gcloud ai endpoints deploy-model $ENDPOINT_ID \
    --region=`LOCATION_ID` \
    --model=$MODEL_ID \
    --display-name=`DEPLOYED_MODEL_NAME` \
    --machine-type=`MACHINE_TYPE` \
    --min-replica-count=`MIN_REPLICA_COUNT` \
    --max-replica-count=`MAX_REPLICA_COUNT` \
    --accelerator=count=ACCELERATOR_COUNT,type=ACCELERATOR_TYPE \
    --traffic-split=0=100
```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。
- <var translate="no">DEPLOYED_MODEL_NAME</var>：`DeployedModel` 的名稱。您也可以使用 `Model` 的顯示名稱做為 `DeployedModel` 的名稱。
- <var translate="no">MACHINE_TYPE</var>：選用。每次部署節點使用的機器資源。預設設定為 `n1-standard-2`。[進一步瞭解機器類型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt)
- <var translate="no">MIN_REPLICA_COUNT</var>：此次部署的節點數量下限。節點數量可以視推論負載需求增加或減少，最多不超過節點數量上限，且絕不少於此節點數量。
- <var translate="no">MAX_REPLICA_COUNT</var>：此次部署的節點數量上限。節點數量可以視推論負載需求增加或減少，最多不超過此節點數量，且絕不少於節點數量下限。
- <var translate="no">ACCELERATOR_COUNT</var>：要附加至每台執行工作的機器的加速器數量。通常為 1。如果未指定，預設值為 1。

- <var translate="no">ACCELERATOR_TYPE</var>：管理 GPU 服務的加速器設定。使用 Compute Engine 機器類型部署模型時，也可以選取 GPU 加速器，且必須指定類型。可選擇
  `nvidia-tesla-a100`、`nvidia-tesla-p100`、
  `nvidia-tesla-p4`、`nvidia-tesla-t4` 與 `nvidia-tesla-v100`。

  > [!CAUTION]
  > **注意：**NVIDIA P100 GPU 將於 2026 年 9 月 15 日終止支援。詳情請參閱 [NVIDIA P100 終止支援](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)。

Google Cloud CLI 將模型部署至端點可能需要幾秒鐘。模型成功部署後，這個指令會印出下列輸出內容：

      Deployed a model to the endpoint xxxxx. Id of the deployed model: xxxxx.

## 從已部署的模型取得線上推論

如要透過 Vertex AI Inference 端點叫用模型，請使用[標準推論請求 JSON 物件](https://github.com/kserve/kserve/blob/master/docs/predict-api/v2/required_api.md#inference)
或[具有二進位擴充功能的推論請求 JSON 物件](https://github.com/triton-inference-server/server/blob/main/docs/protocol/extension_binary_data.md)
來設定推論請求格式，並將請求提交至 Gemini Enterprise Agent Platform [REST `rawPredict` 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/rawPredict)。

> [!NOTE]
> **注意：**您必須使用 [`rawPredict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#raw-predict-request) API，而非 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#predict-request) API，因為 Triton 使用的推論請求格式與 Gemini Enterprise Agent Platform [標準輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#formatting-prediction-input)不相容。

下列範例使用 [`gcloud ai endpoints raw-predict` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/raw-predict)：

```bash
ENDPOINT_ID=$(gcloud ai endpoints list \
    --region=LOCATION_ID \
    --filter=display_name=ENDPOINT_NAME \
    --format="value(name)")

gcloud ai endpoints raw-predict $ENDPOINT_ID \
    --region=LOCATION_ID \
    --http-headers=Content-Type=application/json \
    --request=@instances.json
```

請替換下列項目：

- <var translate="no">LOCATION_ID</var>：您使用 Agent Platform 的區域。
- <var translate="no">ENDPOINT_NAME</var>：端點的顯示名稱。

對於有效的請求，端點會傳回下列回應：

```json
{
    "id": "0",
    "model_name": "object_detector",
    "model_version": "1",
    "outputs": [{
        "name": "detection_anchor_indices",
        "datatype": "FP32",
        "shape": [1, 300],
        "data": [2.0, 1.0, 0.0, 3.0, 26.0, 11.0, 6.0, 92.0, 76.0, 17.0, 58.0, ...]
    }]
}
```

## 清除資源

為避免繼續產生 [Gemini Enterprise Agent Platform 費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)與 [Artifact Registry 費用](https://cloud.google.com/artifact-registry/pricing)，請刪除您在本教學課程中建立的 Google Cloud 資源：

1. 如要從端點取消部署模型並刪除端點，請在殼層中執行下列指令：

   ```bash
   ENDPOINT_ID=$(gcloud ai endpoints list \
       --region=LOCATION_ID \
       --filter=display_name=ENDPOINT_NAME \
       --format="value(name)")

   DEPLOYED_MODEL_ID=$(gcloud ai endpoints describe $ENDPOINT_ID \
       --region=LOCATION_ID \
       --format="value(deployedModels.id)")

   gcloud ai endpoints undeploy-model $ENDPOINT_ID \
       --region=LOCATION_ID \
       --deployed-model-id=$DEPLOYED_MODEL_ID

   gcloud ai endpoints delete $ENDPOINT_ID \
       --region=LOCATION_ID \
       --quiet
   ```

   請將 <var translate="no">LOCATION_ID</var> 替換為您在前一節建立模型的區域。
2. 如要刪除模型，請在殼層中執行下列指令：

   ```bash
   MODEL_ID=$(gcloud ai models list \
       --region=LOCATION_ID \
       --filter=display_name=DEPLOYED_MODEL_NAME \
       --format="value(name)")

   gcloud ai models delete $MODEL_ID \
       --region=LOCATION_ID \
       --quiet
   ```

   請將 <var translate="no">LOCATION_ID</var> 替換為您在前一節建立模型的區域。
3. 如要刪除 Artifact Registry 存放區及其中的容器映像檔，請在殼層中執行下列指令：

   ```bash
   gcloud artifacts repositories delete getting-started-nvidia-triton \
     --location=LOCATION_ID \
     --quiet
   ```

   請將 <var translate="no">LOCATION_ID</var> 替換為您在前一節建立 Artifact Registry 存放區的區域。

## 後續步驟

- 如要進一步瞭解在 Gemini Enterprise Agent Platform 上使用 NVIDIA Triton inference server 的部署模式，請參閱 [NVIDIA Triton 筆記本教學課程](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/nvidia-triton/).
