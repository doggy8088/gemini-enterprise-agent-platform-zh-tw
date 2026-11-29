---
title: "預先建置的訓練器"
original_title: "Pre-built Trainer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/pre-built-trainer"
lastmod: "2026-11-20T00:25:24+00:00"
---

本指南說明如何使用 Google 以 [TF-vision](https://github.com/tensorflow/models/tree/master/official/vision) 為基礎、針對 MnasNet 與 SpineNet 提供的預先建置搜尋空間與預先建置訓練器程式碼，執行 Agent Platform Neural Architecture Search 工作。如需端對端範例，請參閱 [MnasNet 分類筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)與 [SpineNet 物件偵測筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_detection_tfvision.ipynb)。

## 預先建置訓練器的資料準備

Agent Platform Neural Architecture Search 預先建置訓練器要求您的資料採用 `TFRecord` 格式，並包含 `tf.train.Example`。`tf.train.Example` 必須包含以下欄位：

    'image/encoded': tf.FixedLenFeature(tf.string)
    'image/height': tf.FixedLenFeature(tf.int64)
    'image/width': tf.FixedLenFeature(tf.int64)

    # For image classification only.
    'image/class/label': tf.FixedLenFeature(tf.int64)

    # For object detection only.
    'image/object/bbox/xmin': tf.VarLenFeature(tf.float32)
    'image/object/bbox/xmax': tf.VarLenFeature(tf.float32)
    'image/object/bbox/ymin': tf.VarLenFeature(tf.float32)
    'image/object/bbox/ymax': tf.VarLenFeature(tf.float32)
    'image/object/class/label': tf.VarLenFeature(tf.int64)

您可以參閱[此處的 ImageNet 資料準備說明](https://cloud.google.com/tpu/docs/imagenet-setup)。

如要轉換自訂資料，請使用隨[您下載的範例程式碼與公用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/environment-setup.md.txt#download-samples)附帶的剖析指令碼。如要自訂資料剖析，請修改 [tf_vision/dataloaders/\*_input.py](https://github.com/google/vertex-ai-nas/blob/main/tf_vision/dataloaders/retinanet_input.py) 檔案。

> [!NOTE]
> **Note:** 對於影像分類與物件偵測，類別總數包含一個索引值為 0 的背景類別。

進一步瞭解 [`TFRecord` 與 `tf.train.Example`](https://www.tensorflow.org/tutorials/load_data/tfrecord)。

## 定義實驗環境變數

在執行實驗之前，您需要定義幾個環境變數，包括：

- TRAINER_DOCKER_ID：`${USER}_nas_experiment`（建議格式）
- 實驗將使用的訓練與驗證資料集所在的 Cloud Storage 位置。例如（CoCo 物件偵測）：

  - `gs://cloud-samples-data/ai-platform/built-in/image/coco/train*`
  - `gs://cloud-samples-data/ai-platform/built-in/image/coco/val*`
- 實驗輸出的 Cloud Storage 位置。建議格式：

  - `gs://${USER}_nas_experiment`
- REGION：與實驗輸出值區位於相同區域的區域。例如：`us-central1`。

- PARAM_OVERRIDE：覆寫預先建置訓練器參數的 YAML 檔案。Agent Platform Neural Architecture Search 提供一些可用的預設設定：

```bash
PROJECT_ID=PROJECT_ID
TRAINER_DOCKER_ID=TRAINER_DOCKER_ID
LATENCY_CALCULATOR_DOCKER_ID=LATENCY_CALCULATOR_DOCKER_ID
GCS_ROOT_DIR=OUTPUT_DIR
REGION=REGION
PARAM_OVERRIDE=tf_vision/configs/experiments/spinenet_search_gpu.yaml
TRAINING_DATA_PATH=gs://PATH_TO_TRAINING_DATA
VALIDATION_DATA_PATH=gs://PATH_TO_VALIDATION_DATA
```

您可能需要選擇或修改符合訓練需求的覆寫檔案。請考量以下事項：

- 您可以設定 `--accelerator_type`，從 GPU 或 CPU 中選擇。如要只執行幾個 epoch 以使用 CPU 快速測試，可以設定旗標 `--accelerator_type=""`，並使用設定檔 `tf_vision/test_files/fast_nas_detection_spinenet_search_for_testing.yaml`。
- Epoch 數
- 訓練執行時間
- 超參數，例如學習率

如需控制訓練工作的所有參數清單，請參閱 `tf_vision/configs/`。以下是主要參數：

    task:
      train_data:
        global_batch_size: 80
      validation_data:
        global_batch_size: 16
      init_checkpoint: null
    trainer:
      train_steps: 16634
      steps_per_loop: 1386
      optimizer_config:
        learning_rate:
          cosine:
            initial_learning_rate: 0.16
            decay_steps: 16634
          type: 'cosine'
        warmup:
          type: 'linear'
          linear:
            warmup_learning_rate: 0.0067
            warmup_steps: 1386

建立 Cloud Storage 值區，供 Agent Platform Neural Architecture Search 存放工作輸出內容（例如檢查點）：

```bash
gcloud storage buckets create $GCS_ROOT_DIR
```

## 建置訓練器容器與延遲計算器容器

以下指令會在 Google Cloud 中建置訓練器映像檔，其 URI 如下：`gcr.io/PROJECT_ID/TRAINER_DOCKER_ID`，將在下一步的 Agent Platform Neural Architecture Search 工作中使用。

```bash
python3 vertex_nas_cli.py build \
--project_id=PROJECT_ID \
--trainer_docker_id=TRAINER_DOCKER_ID \
--latency_calculator_docker_id=LATENCY_CALCULATOR_DOCKER_ID \
--trainer_docker_file=tf_vision/nas_multi_trial.Dockerfile \
--latency_calculator_docker_file=tf_vision/latency_computation_using_saved_model.Dockerfile
```

如要變更搜尋空間與獎勵，請在 Python 檔案中更新，然後重新建置 docker 映像檔。

## 在本機測試訓練器

由於在 Google Cloud 服務中啟動工作需要數分鐘，在本機測試訓練器 docker 可能更方便，例如驗證 TFRecord 格式。以 `spinenet` 搜尋空間為例，您可以在本機執行搜尋工作（模型將隨機取樣）：

```bash
# Define the local job output dir.
JOB_DIR="/tmp/iod_${search_space}"

python3 vertex_nas_cli.py search_in_local \
--project_id=PROJECT_ID \
--trainer_docker_id=TRAINER_DOCKER_ID \
--prebuilt_search_space=spinenet \
--use_prebuilt_trainer=True \
--local_output_dir=${JOB_DIR} \
--search_docker_flags \
params_override="tf_vision/test_files/fast_nas_detection_spinenet_search_for_testing.yaml" \
training_data_path=TEST_COCO_TF_RECORD \
validation_data_path=TEST_COCO_TF_RECORD \
model=retinanet
```

`training_data_path` 與 `validation_data_path` 是 TFRecord 的路徑。

## 在 Google Cloud 上啟動第一階段搜尋，隨後執行第二階段訓練工作

請參閱 [MnasNet 分類筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)與 [SpineNet 物件偵測筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_detection_tfvision.ipynb)，瞭解端對端範例。

- 您可以設定旗標 `--max_parallel_nas_trial` 與 `--max_nas_trial` 來自訂。Agent Platform Neural Architecture Search 會平行啟動 `max_parallel_nas_trial` 個試驗，並在完成 `max_nas_trial` 個試驗後結束。

- 如果設定了旗標 `--target_device_latency_ms`，系統會啟動一個獨立的 `latency calculator` 工作，並使用旗標 `--target_device_type` 指定的加速器。

- Agent Platform Neural Architecture Search Controller 會透過旗標 `--nas_params_str`，為每個試驗提供新的架構候選建議。

- 每個試驗會根據旗標 `nas_params_str` 的值建置圖形並開始訓練工作。每個試驗也會將其值儲存到 json 檔案（位於 `os.path.join(nas_job_dir, str(trial_id), "nas_params_str.json")`）。

### 附帶延遲限制的獎勵

[MnasNet 分類筆記本](https://github.com/google/vertex-ai-nas/blob/main/notebooks/vertex_nas_classification_tfvision.ipynb)展示了以雲端 CPU 裝置為基礎、附帶延遲限制的搜尋範例。

如要搜尋附帶延遲限制的模型，訓練器可以回報同時考量準確度與延遲的獎勵。

在共用的原始碼中，獎勵的計算方式如下：

```python
def compute_reward(target_latency, accuracy, inference_latency, weight=0.07):
  """Compute reward from accuracy and latency."""
  speed_ratio = target_latency / inference_latency
  return accuracy * (speed_ratio**weight)
```

您也可以使用 [MnasNet 論文](https://arxiv.org/pdf/1807.11626.pdf)第 3 頁中 `reward` 計算的其他變體。

- `target_device_type` 會指定目標裝置類型，該類型須為 [Google Cloud 支援的類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AcceleratorType.md.txt)，例如 `NVIDIA_TESLA_P100`。
- `use_prebuilt_latency_calculator` 會使用我們預先建置的延遲計算器 [`tf_vision/latency_computation_using_saved_model.py`](https://github.com/google/vertex-ai-nas/blob/main/tf_vision/latency_computation_using_saved_model.py)。
- `target_device_latency_ms` 會指定目標裝置延遲。

如需瞭解如何自訂延遲計算函式，請參閱 [`tf_vision/latency_computation_using_saved_model.py`](https://github.com/google/vertex-ai-nas/blob/main/tf_vision/latency_computation_using_saved_model.py)。

## 監控 Agent Platform Neural Architecture Search 工作進度

在 Google Cloud 控制台的工作頁面中，**圖表**會顯示 `reward vs. trial number`，而**表格**則會顯示每個試驗的獎勵。您可以找到獎勵最高的頂尖試驗。

![工作詳細資料頁面，顯示 Google Cloud 控制台中的試驗獎勵圖表與指標表格。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/nas_cloud_console.png)

## 繪製第二階段訓練曲線

完成第二階段訓練後，您可以使用 Cloud Shell 或 Google Cloud `TensorBoard`，將其指向工作目錄來繪製訓練曲線：

![TensorBoard 中以步驟呈現的訓練曲線指標。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/training/neural-architecture-search/machine-learning/training/neural-architecture-search/images/tensorboard.png)

## 部署選定的模型

如要建立 SavedModel，您可以使用 [`export_saved_model.py`](https://github.com/tensorflow/models/blob/master/official/vision/serving/export_saved_model.py) 指令碼，並搭配 `params_override=${GCS_ROOT_DIR}/${TRIAL_ID}/params.yaml`。
