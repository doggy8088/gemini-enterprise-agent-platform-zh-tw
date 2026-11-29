---
title: "使用 Dynamic Workload Scheduler 排程工作"
original_title: "Schedule jobs with Dynamic Workload Scheduler"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws"
lastmod: "2026-11-20T00:24:58+00:00"
---

對於請求 GPU 資源的無伺服器訓練工作，Dynamic Workload Scheduler 可讓您根據所請求 GPU 資源的可用時間來排程工作。本頁說明如何使用 Dynamic Workload Scheduler 排程無伺服器訓練工作，以及如何在 Gemini Enterprise Agent Platform 上自訂排程行為。

## 建議使用情境

建議您在下列情況下使用 Dynamic Workload Scheduler 排程無伺服器訓練工作：

- 無伺服器訓練工作請求 L4、A100、H100、H200 或 B200 GPU，且您希望在所請求的資源可用時立即執行工作。例如，Gemini Enterprise Agent Platform 在離峰時段以外分配 GPU 資源時。
- 您的工作負載需要多個節點，且必須等到所有 GPU 節點都佈建完成並同時就緒後才能開始執行。例如，您要建立分散式訓練工作。

## 需求條件

如要使用 Dynamic Workload Scheduler，您的無伺服器訓練工作必須符合下列需求條件：

- 您的無伺服器訓練工作請求 L4、A100、H100、H200 或 B200 GPU。
- 您的無伺服器訓練工作最長 `timeout` 為 7 天或更短。
- 您的無伺服器訓練工作在所有 worker 集區中使用相同的機器設定。

### 支援的工作類型

支援所有無伺服器訓練工作類型，包括 `CustomJob`、`HyperparameterTuningjob` 和 `TrainingPipeline`。

## 在無伺服器訓練工作中啟用 Dynamic Workload Scheduler

如要在無伺服器訓練工作中啟用 Dynamic Workload Scheduler，請在建立工作時將 `scheduling.strategy` API 欄位設為 `FLEX_START`。

如需瞭解如何建立無伺服器訓練工作，請參閱下列連結。

- [建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)
- [建立 `HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)
- [建立 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)

### 設定等待資源可用的時間長度

您可以在 `scheduling.maxWaitDuration` 欄位中，設定工作等待資源的時間長度。值為 `0` 表示工作會無限期等待，直到所請求的資源可用為止。預設值為 **1 天**。

### 範例

下列範例說明如何為 `customJob` 啟用 Dynamic Workload Scheduler。請選取您要使用的介面所對應的分頁標籤。

### gcloud

使用 Google Cloud CLI 提交工作時，請在 [`config.yaml`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create.md.txt#--config) 檔案中加入 `scheduling.strategy` 欄位。

YAML 設定檔範例：

```yaml
workerPoolSpecs:
  machineSpec:
    machineType: a2-highgpu-1g
    acceleratorType: NVIDIA_TESLA_A100
    acceleratorCount: 1
  replicaCount: 1
  containerSpec:
    imageUri: gcr.io/ucaip-test/ucaip-training-test
    args:
    - port=8500
    command:
    - start
scheduling:
  strategy: FLEX_START
maxWaitDuration: 7200s
```

### Python

使用 Agent Platform SDK for Python 提交工作時，請在相關的 `CustomJob` 建立方法中設定 `scheduling_strategy` 欄位。

```python
from google.cloud.aiplatform_v1.types import custom_job as gca_custom_job_compat

def create_custom_job_with_dws_sample(
    project: str,
    location: str,
    staging_bucket: str,
    display_name: str,
    script_path: str,
    container_uri: str,
    service_account: str,
    experiment: str,
    experiment_run: Optional[str] = None,
) -> None:
    aiplatform.init(project=project, location=location, staging_bucket=staging_bucket, experiment=experiment)

    job = aiplatform.CustomJob.from_local_script(
        display_name=display_name,
        script_path=script_path,
        container_uri=container_uri,
        enable_autolog=True,
        machine_type="a2-highgpu-1g",
        accelerator_type="NVIDIA_TESLA_A100",
        accelerator_count=1,
    )

    job.run(
        service_account=service_account,
        experiment=experiment,
        experiment_run=experiment_run,
        max_wait_duration=1800,
scheduling_strategy=gca_custom_job_compat.Scheduling.Strategy.FLEX_START
    )
```

### REST

使用 Gemini Enterprise Agent Platform REST API 提交工作時，請在建立無伺服器訓練工作時設定 `scheduling.strategy` 和 `scheduling.maxWaitDuration` 欄位。

請求 JSON 主體範例：

```json
{
  "displayName": "MyDwsJob",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "a2-highgpu-1g",
          "acceleratorType": "NVIDIA_TESLA_A100",
          "acceleratorCount": 1
        },
        "replicaCount": 1,
        "diskSpec": {
          "bootDiskType": "pd-ssd",
          "bootDiskSizeGb": 100
        },
        "containerSpec": {
          "imageUri": "python:3.10",
          "command": [
            "sleep"
          ],
          "args": [
            "100"
          ]
        }
      }
    ],
    "scheduling": {
      "maxWaitDuration": "1800s",
"strategy": "FLEX_START"
    }
  }
}
```

## 配額

使用 Dynamic Workload Scheduler 提交工作時，Gemini Enterprise Agent Platform 消耗的是 *preemptible* 配額，而非隨選 Gemini Enterprise Agent Platform 配額。例如，對於 Nvidia H100 GPU，Gemini Enterprise Agent Platform 消耗的不是：

`aiplatform.googleapis.com/custom_model_training_nvidia_h100_gpus`，

Gemini Enterprise Agent Platform 消耗的是：

`aiplatform.googleapis.com/custom_model_training_preemptible_nvidia_h100_gpus`。

不過，*preemptible* 配額僅是名義上的用法。您的資源並非 preemptible 資源，其行為與標準資源相同。

使用 Dynamic Workload Scheduler 提交工作之前，請確認您的 preemptible 配額已提高至足夠的數量。如需瞭解 Gemini Enterprise Agent Platform 配額的詳細資訊與提出配額提高請求的操作說明，請參閱[Gemini Enterprise Agent Platform 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt)。

## 計費

使用 DWS 彈性啟動時，系統會依據 [Dynamic Workload Scheduler 定價](https://cloud.google.com/products/dws/pricing)向您收費。除了基礎架構用量之外，還會收取無伺服器訓練管理費用。

## 後續步驟

- 進一步瞭解如何為無伺服器訓練工作[設定運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt)。
- 進一步瞭解如何為無伺服器訓練工作[使用分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training.md.txt)。
- 進一步瞭解[其他排程選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#Scheduling)。
