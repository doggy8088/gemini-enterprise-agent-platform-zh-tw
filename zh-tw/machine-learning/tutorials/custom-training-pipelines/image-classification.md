---
title: "影像分類"
original_title: "Image Classification"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/custom-training-pipelines/image-classification"
lastmod: "2026-11-20T00:25:24+00:00"
---

本教學課程說明如何使用 Gemini Enterprise Agent Platform Pipelines 執行端對端 ML 工作流程，包括下列任務：

- 匯入並轉換資料。
- 使用轉換後的資料微調[來自 TFHub 的影像分類模型](https://tfhub.dev/s?module-type=image-classification)。
- 將訓練好的模型匯入 Gemini Enterprise Agent Platform Model Registry。
- **選用**：使用 Vertex AI Inference 部署模型以進行線上服務。

## 開始之前

1. 確認您已完成[設定專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt#set_up_a_project)中的第 1 至 3 步。

2. 建立隔離的 Python 環境，並安裝[Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt).

3. 安裝 Kubeflow Pipelines SDK：

       python3 -m pip install "kfp<2.0.0" "google-cloud-aiplatform>=1.16.0" --upgrade --quiet

## 執行 ML 模型訓練管線

範例程式碼會執行下列操作：

- 從[元件存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/community-content/pipeline_components)載入元件，作為管線建構區塊。
- 建立元件任務並使用引數在任務之間傳遞資料，以組成管線。
- 將管線提交至 Gemini Enterprise Agent Platform Pipelines 執行。請參閱[Gemini Enterprise Agent Platform Pipelines 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#pipelines)。

將下列範例程式碼複製到您的開發環境中並執行。

### 影像分類

```python
# python3 -m pip install "kfp<2.0.0" "google-cloud-aiplatform>=1.16.0" --upgrade --quiet
from kfp import components
from kfp.v2 import dsl

# %% Loading components
upload_Tensorflow_model_to_Google_Cloud_Vertex_AI_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/399405402d95f4a011e2d2e967c96f8508ba5688/community-content/pipeline_components/google-cloud/Vertex_AI/Models/Upload_Tensorflow_model/component.yaml')
deploy_model_to_endpoint_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/399405402d95f4a011e2d2e967c96f8508ba5688/community-content/pipeline_components/google-cloud/Vertex_AI/Models/Deploy_to_endpoint/component.yaml')
transcode_imagedataset_tfrecord_from_csv_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/community-content/pipeline_components/image_ml_model_training/transcode_tfrecord_image_dataset_from_csv/component.yaml')
load_image_classification_model_from_tfhub_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/b5b65198a6c2ffe8c0fa2aa70127e3325752df68/community-content/pipeline_components/image_ml_model_training/load_image_classification_model/component.yaml')
preprocess_image_data_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/community-content/pipeline_components/image_ml_model_training/preprocess_image_data/component.yaml')
train_tensorflow_image_classification_model_op = components.load_component_from_url('https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/community-content/pipeline_components/image_ml_model_training/train_image_classification_model/component.yaml')


# %% Pipeline definition
def image_classification_pipeline():
    class_names = ['daisy', 'dandelion', 'roses', 'sunflowers', 'tulips']
    csv_image_data_path = 'gs://cloud-samples-data/ai-platform/flowers/flowers.csv'
    deploy_model = False

    image_data = dsl.importer(
        artifact_uri=csv_image_data_path, artifact_class=dsl.Dataset).output

    image_tfrecord_data = transcode_imagedataset_tfrecord_from_csv_op(
        csv_image_data_path=image_data,
        class_names=class_names
    ).outputs['tfrecord_image_data_path']

    loaded_model_outputs = load_image_classification_model_from_tfhub_op(
        class_names=class_names,
    ).outputs

    preprocessed_data = preprocess_image_data_op(
        image_tfrecord_data,
        height_width_path=loaded_model_outputs['image_size_path'],
    ).outputs

    trained_model = (train_tensorflow_image_classification_model_op(
        preprocessed_training_data_path = preprocessed_data['preprocessed_training_data_path'],
        preprocessed_validation_data_path = preprocessed_data['preprocessed_validation_data_path'],
        model_path=loaded_model_outputs['loaded_model_path']).
                   set_cpu_limit('96').
                   set_memory_limit('128G').
                   add_node_selector_constraint('cloud.google.com/gke-accelerator', 'NVIDIA_TESLA_A100').
                   set_gpu_limit('8').
                   outputs['trained_model_path'])

    vertex_model_name = upload_Tensorflow_model_to_Google_Cloud_Vertex_AI_op(
        model=trained_model,
    ).outputs['model_name']

    # Deploying the model might incur additional costs over time
    if deploy_model:
        vertex_endpoint_name = deploy_model_to_endpoint_op(
            model_name=vertex_model_name,
        ).outputs['endpoint_name']

pipeline_func = image_classification_pipeline

# %% Pipeline submission
if __name__ == '__main__':
    from google.cloud import aiplatform
    aiplatform.PipelineJob.from_pipeline_func(pipeline_func=pipeline_func).submit()
```

請注意下列有關所提供範例程式碼的事項：

- Kubeflow 管線會定義為 Python 函式。
- 管線的工作流程步驟是使用 Kubeflow 管線元件建立的。將某個元件的輸出用作另一個元件的輸入，即可將管線的工作流程定義為圖形。例如，`preprocess_image_data_op` 元件任務取決於 `transcode_imagedataset_tfrecord_from_csv_op` 元件任務的 `tfrecord_image_data_path` 輸出。
- 您可以使用 Agent Platform SDK for Python，在 Gemini Enterprise Agent Platform Pipelines 上建立管線執行作業。

## 監控管線

在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Pipelines** 頁面並開啟 **Runs** 分頁。

[前往管線執行作業](https://console.cloud.google.com/agent-platform/pipelines/runs)

## 後續步驟

- 如要進一步瞭解 Gemini Enterprise Agent Platform Pipelines，請參閱[Gemini Enterprise Agent Platform Pipelines 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)。