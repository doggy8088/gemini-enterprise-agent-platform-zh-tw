---
title: "ExecutionTemplate"
original_title: "ExecutionTemplate"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate"
lastmod: "2026-10-05T21:30:38+00:00"
---

筆記本執行工作負載的描述。

| JSON representation |
|---|
| ``` { "scaleTier": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#ScaleTier`), "masterType": string, "acceleratorConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#SchedulerAcceleratorConfig`) }, "labels": { string: string, ... }, "inputNotebookFile": string, "containerImageUri": string, "outputNotebookFolder": string, "paramsYamlFile": string, "parameters": string, "serviceAccount": string, "jobType": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#JobType`), "kernelSpec": string, "tensorboard": string, // The following is a list of mutually exclusive fields. At most one of the // fields will be set in a response: "dataprocParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#DataprocParameters`) }, "vertexAiParameters": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#VertexAIParameters`) } // End of mutually exclusive fields. } ``` |

| Fields ||
|---|---|
| `scaleTier (deprecated)` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#ScaleTier`)`` > [!WARNING] > 此項目已淘汰！必填。執行筆記本所用硬體的擴充層級。已淘汰，即將停止支援。目前僅支援 CUSTOM。 |
| `masterType` | `string` 指定訓練工作主工作站要使用的虛擬機器類型。當 `scaleTier` 設為 `CUSTOM` 時，必須指定此欄位。您可以在此欄位中直接使用特定的 Compute Engine 機器類型。支援下列類型： - `n1-standard-4` - `n1-standard-8` - `n1-standard-16` - `n1-standard-32` - `n1-standard-64` - `n1-standard-96` - `n1-highmem-2` - `n1-highmem-4` - `n1-highmem-8` - `n1-highmem-16` - `n1-highmem-32` - `n1-highmem-64` - `n1-highmem-96` - `n1-highcpu-16` - `n1-highcpu-32` - `n1-highcpu-64` - `n1-highcpu-96` 或者，您可以使用下列舊版機器類型： - `standard` - `large_model` - `complex_model_s` - `complex_model_m` - `complex_model_l` - `standard_gpu` - `complex_model_m_gpu` - `complex_model_l_gpu` - `standard_p100` - `complex_model_m_p100` - `standard_v100` - `large_model_v100` - `complex_model_m_v100` - `complex_model_l_v100` 最後，若要使用 TPU 進行訓練，請在此欄位中指定 `cloud_tpu`。如需瞭解詳情，請參閱[使用 TPU 進行訓練的特殊設定選項](https://cloud.google.com/ai-platform/training/docs/using-tpus#configuring_a_custom_tpu_machine)。 |
| `acceleratorConfig` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#SchedulerAcceleratorConfig`)`` 執行筆記本之硬體的設定（數量與加速器類型）。 |
| `labels` | `map (key: string, value: string)` 執行的標籤。若執行已排程，納入的欄位會是 'nbs-scheduled'。否則為立即執行，納入的欄位會是 'nbs-immediate'。使用欄位可在各種類型的執行之間有效建立索引。內含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
| `inputNotebookFile` | `string` 要執行的筆記本檔案路徑。必須位於 Google Cloud Storage 值區中。格式：`gs://{bucket_name}/{folder}/{notebook_file_name}` 例如：`gs://notebook_user/scheduled_notebooks/sentiment_notebook.ipynb` |
| `containerImageUri` | `string` DLVM 的容器映像 URI。例如：'gcr.io/deeplearning-platform-release/base-cu100' 更多範例請參閱：<https://cloud.google.com/ai-platform/deep-learning-containers/docs/choosing-container> |
| `outputNotebookFolder` | `string` 要寫入的筆記本資料夾路徑。必須位於 Google Cloud Storage 值區路徑中。格式：`gs://{bucket_name}/{folder}` 例如：`gs://notebook_user/scheduled_notebooks` |
| `paramsYamlFile` | `string` 執行期間要在筆記本中覆寫的參數。請參閱 <https://papermill.readthedocs.io/en/latest/usage-parameterize.html>，瞭解如何在輸入筆記本中指定參數，並在此處以 YAML 檔案傳遞這些參數。例如：`gs://notebook_user/scheduled_notebooks/sentiment_notebook_params.yaml` |
| `parameters` | `string` 在 'inputNotebookFile' 筆記本內使用的參數。 |
| `serviceAccount` | `string` 執行時要使用的服務帳戶電子郵件地址。您必須具備指定服務帳戶的 `iam.serviceAccounts.actAs` 權限。 |
| `jobType` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#JobType`)`` 此次執行要使用的 Job 類型。 |
| `kernelSpec` | `string` 要使用的核心規格名稱。若執行目標上的核心規格名稱與輸入筆記本檔案中的名稱不符，必須指定此欄位。 |
| `tensorboard` | `string` Vertex AI \[Tensorboard\] 資源的名稱，此次執行會將 Tensorboard 記錄上傳至該資源。格式：`projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| 執行類型的參數。注意：目前 VertexAI 工作沒有額外參數。以下是互斥欄位清單。在回應中最多只會設定其中一個欄位： ||
| `dataprocParameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#DataprocParameters`)`` 在 Dataproc JobType 執行中使用的參數。 |
| `vertexAiParameters` | ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#VertexAIParameters`)`` 在 Vertex AI JobType 執行中使用的參數。 |
| 互斥欄位結束。 ||

## ScaleTier

必填。指定機器類型，以及工作站與參數伺服器的副本數量。

| Enums ||
|---|---|
| `SCALE_TIER_UNSPECIFIED` | 未指定擴充層級。 |
| `BASIC` | 單一工作站執行個體。此層級適合學習如何使用 Cloud ML，以及使用小型資料集嘗試新模型。 |
| `STANDARD_1` | 多個工作站與少數參數伺服器。 |
| `PREMIUM_1` | 大量工作站與眾多參數伺服器。 |
| `BASIC_GPU` | 配備 K80 GPU 的單一工作站執行個體。 |
| `BASIC_TPU` | 配備 Cloud TPU 的單一工作站執行個體。 |
| `CUSTOM` | CUSTOM 層級並非固定層級，而是可讓您使用自己的叢集規格。使用此層級時，請設定數值以依據下列指引設定處理叢集： - 您 *必須* 設定 `ExecutionTemplate.masterType`，以指定主節點要使用的機器類型。這是唯一的必填設定。 |

## SchedulerAcceleratorConfig

硬體加速器的定義。請注意，`type` 與 `coreCount` 並非所有組合都有效。請參閱 [Compute Engine 上的 GPU](https://cloud.google.com/compute/docs/gpus)，找出有效的組合。不支援 TPU。

| JSON representation |
|---|
| ``` { "type": enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#SchedulerAcceleratorType`), "coreCount": string } ``` |

| Fields ||
|---|---|
| `type` | ``enum (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/reference/rest/v1/ExecutionTemplate#SchedulerAcceleratorType`)`` 此加速器的類型。 |
| `coreCount` | `string (https://developers.google.com/discovery/v1/type-format format)` 此加速器的核心數量。 |

## SchedulerAcceleratorType

AI Platform Training 工作的硬體加速器類型。

| Enums ||
|---|---|
| `SCHEDULER_ACCELERATOR_TYPE_UNSPECIFIED` | 未指定加速器類型。預設為沒有 GPU。 |
| `NVIDIA_TESLA_K80` | Nvidia Tesla K80 GPU。 |
| `NVIDIA_TESLA_P100` | Nvidia Tesla P100 GPU。 |
| `NVIDIA_TESLA_V100` | Nvidia Tesla V100 GPU。 |
| `NVIDIA_TESLA_P4` | Nvidia Tesla P4 GPU。 |
| `NVIDIA_TESLA_T4` | Nvidia Tesla T4 GPU。 |
| `NVIDIA_TESLA_A100` | Nvidia Tesla A100 GPU。 |
| `TPU_V2` | TPU v2。 |
| `TPU_V3` | TPU v3。 |

## JobType

此次執行使用的後端。

| Enums ||
|---|---|
| `JOB_TYPE_UNSPECIFIED` | 未指定類型。 |
| `VERTEX_AI` | `aiplatform.googleapis.com` 中的自訂工作。執行的預設值。 |
| `DATAPROC` | 在叢集上以 Dataproc 作為工作執行。<https://cloud.google.com/dataproc/docs/reference/rest/v1/projects.regions.jobs> |

## DataprocParameters

在 Dataproc JobType 執行中使用的參數。

| JSON representation |
|---|
| ``` { "cluster": string } ``` |

| Fields ||
|---|---|
| `cluster` | `string` 用於執行 Dataproc 執行的叢集 URI。格式：`projects/{PROJECT_ID}/regions/{REGION}/clusters/{CLUSTER_NAME}` |

## VertexAIParameters

在 Vertex AI JobType 執行中使用的參數。

| JSON representation |
|---|
| ``` { "network": string, "env": { string: string, ... } } ``` |

| Fields ||
|---|---|
| `network` | `string` Job 應對接的 Compute Engine [network](https://cloud.google.com/compute/docs/networks-and-firewalls#networks) 全名。例如：`projects/12345/global/networks/myVPC`。[格式](https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert)為 `projects/{project}/global/networks/{network}` 的形式。其中 `{project}` 是專案編號，例如 `12345`，`{network}` 則是網路名稱。該網路必須已設定私人服務存取。若未指定，工作不會與任何網路對接。 |
| `env` | `map (key: string, value: string)` 環境變數。最多可指定 100 個環境變數，且必須唯一。範例：`GCP_BUCKET=gs://my-bucket/samples/` 內含 `"key": value` 配對清單的物件。範例：`{ "name": "wrench", "mass": "1.3kg", "count": "3" }`。 |
