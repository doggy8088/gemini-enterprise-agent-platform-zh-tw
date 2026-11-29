---
title: "機器類型"
original_title: "Machine Types"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/machine-types"
lastmod: "2026-11-20T00:25:38+00:00"
---

Kubeflow 管道元件是建立管道步驟的工廠函式。每個元件會說明該元件的輸入、輸出與實作方式。例如，`train_op` 是下列程式碼範例中的一個元件。

例如，訓練元件可以接受 CSV 檔案做為輸入，並用它來訓練模型。透過在管道步驟上設定機器類型參數，您可以管理管道中每個步驟的需求。如果您有兩個訓練步驟，其中一個步驟使用龐大的資料檔案進行訓練，另一個步驟使用小型資料檔案進行訓練，您可以為第一個任務分配較多的記憶體與 CPU，為第二個任務分配較少的資源。

預設情況下，元件將以 Gemini Enterprise Agent Platform [`CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs.md.txt) 執行，使用 **e2-standard-4** 機器，配備 4 核心 CPU 與 16GB 記憶體。如需進一步瞭解如何選取下列 Google Cloud 專屬機器資源，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)，另請參閱[使用 Gemini Enterprise Agent Platform Pipelines 請求 Google Cloud 機器資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/request-gcp-machine-resources)。

下列範例示範如何為一個步驟設定 CPU、記憶體與 GPU 設定：

> [!NOTE]
> **注意：** 如果您想在機器設定中指定磁碟空間，必須改為[透過請求 Google Cloud 機器資源，從元件建立自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/request-gcp-machine-resources.md.txt#create-customtrainingjob-from-component)。

```python
from kfp import dsl

@dsl.pipeline(name='custom-container-pipeline')
def pipeline():
  generate = generate_op()
  train = (
    train_op(
      training_data=generate.outputs['training_data'],
      test_data=generate.outputs['test_data'],
      config_file=generate.outputs['config_file'])
    .set_cpu_limit('CPU_LIMIT')
    .set_memory_limit('MEMORY_LIMIT')
    .add_node_selector_constraint(SELECTOR_CONSTRAINT)
    .set_accelerator_type(ACCELERATOR_TYPE)
    .set_accelerator_limit(ACCELERATOR_LIMIT))
```

請替換下列項目：

- <var translate="no">CPU_LIMIT</var>：此運算子的 CPU 上限最大值。此字串值可以是數字（CPU 數量的整數值），或數字後面加上「m」，代表千分之一。您最多可以指定 96 個 CPU。

- <var translate="no">MEMORY_LIMIT</var>：此運算子的記憶體上限最大值。此字串值可以是數字，或數字後面加上「K」（KB）、「M」（MB）或「G」（GB）。最多支援 624GB。

  > [!NOTE]
  > **注意：** Agent Platform Pipelines 不支援對運算子呼叫 [`set_memory_request`](https://kubeflow-pipelines.readthedocs.io/page/source/dsl.html#kfp.dsl.PipelineTask.set_memory_request)；您必須使用 [`set_memory_limit`](https://kubeflow-pipelines.readthedocs.io/page/source/dsl.html#kfp.dsl.PipelineTask.set_memory_request) 來請求特定的記憶體數量。

- <var translate="no">SELECTOR_CONSTRAINT</var>：每個限制條件都是一個鍵值組標籤。容器若要在某個節點上執行，該節點必須具備每個限制條件做為標籤。例如：
  `'cloud.google.com/gke-accelerator', 'NVIDIA_TESLA_T4'`

  下列限制條件可供使用：
  - `NVIDIA_GB200`^+^（包含 [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma)）
  - `NVIDIA_B200`^\*^（包含 [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma)）
  - `NVIDIA_H100_MEGA_80GB`^\*^（包含 [GPUDirect-TCPXO](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-tcpxo)）
  - `NVIDIA_H100_80GB`
  - `NVIDIA_H200_141GB`^\*^（包含 [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma)）
  - `NVIDIA_A100_80GB`
  - `NVIDIA_TESLA_A100`（NVIDIA A100 40GB）
  - `NVIDIA_TESLA_P4`
  - `NVIDIA_TESLA_P100`
  - `NVIDIA_TESLA_T4`
  - `NVIDIA_TESLA_V100`
  - `NVIDIA_L4`
  - `NVIDIA_RTX_PRO_6000`

  <br />

  - `TPU_V2`
  - `TPU_V3`
- <var translate="no">ACCELERATOR_TYPE</var>：加速器的類型。如需進一步瞭解可用的 GPU 以及如何設定，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。如需進一步瞭解可用的 TPU 類型以及如何設定，請參閱 [TPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#tpu)。如需進一步瞭解，請參閱 [`accelerator_type` 參數參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.accelerator_type)。

- <var translate="no">ACCELERATOR_LIMIT</var>：此運算子的加速器（GPU 或 TPU）上限。您可以指定一個正整數。如需進一步瞭解可用的 GPU 以及如何設定，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。如需進一步瞭解可用的 TPU 以及如何設定，請參閱 [TPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#tpu)。

  > [!NOTE]
  > **注意：** 部分加速器僅在特定位置提供。如需進一步瞭解，請參閱[使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

`CustomJob` 支援特定的機器類型，最多可使用 96 個 CPU 與 624GB 記憶體。Agent Platform Pipelines 會根據您指定的 CPU、記憶體與加速器設定，自動從支援的機器類型中選取最接近的類型。
