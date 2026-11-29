---
title: "請求 Google Cloud 機器資源"
original_title: "Request GCP Machine Resources"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/request-gcp-machine-resources"
lastmod: "2026-11-20T00:25:16+00:00"
---

您可以使用 Gemini Enterprise Agent Platform 自訂訓練提供的 Google Cloud 專屬機器資源，在 Gemini Enterprise Agent Platform Pipelines 上執行 Python 元件。

您可以使用 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/gcpc-list.md.txt) 的 [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component) 方法，將 Python 元件轉換為 Gemini Enterprise Agent Platform 自訂訓練工作。[瞭解如何建立自訂工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。

## 使用 Gemini Enterprise Agent Platform Pipelines 從元件建立自訂訓練工作

下列範例說明如何使用 [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component) 方法，將 Python 元件轉換為使用使用者定義之 Google Cloud 機器資源的自訂訓練工作，然後在 Gemini Enterprise Agent Platform Pipelines 上執行編譯後的管線：

```python

import kfp
from kfp import dsl
from google_cloud_pipeline_components.v1.custom_job import create_custom_training_job_from_component

# Create a Python component
@dsl.component
def my_python_component():
  import time
  time.sleep(1)

# Convert the above component into a custom training job
custom_training_job = create_custom_training_job_from_component(
    my_python_component,
    display_name = 'DISPLAY_NAME',
    machine_type = 'MACHINE_TYPE',
    accelerator_type='ACCELERATOR_TYPE',
    accelerator_count='ACCELERATOR_COUNT',
    boot_disk_type: 'BOOT_DISK_TYPE',
    boot_disk_size_gb: 'BOOT_DISK_SIZE',
    network: 'NETWORK',
    reserved_ip_ranges: 'RESERVED_IP_RANGES',
    nfs_mounts: 'NFS_MOUNTS'
    persistent_resource_id: 'PERSISTENT_RESOURCE_ID'
)

# Define a pipeline that runs the custom training job
@dsl.pipeline(
  name="resource-spec-request",
  description="A simple pipeline that requests a Google Cloud machine resource",
  pipeline_root='PIPELINE_ROOT',
)
def pipeline():
  training_job_task = custom_training_job(
      project='PROJECT_ID',
      location='LOCATION',
  ).set_display_name('training-job-task')
```

請替換下列項目：

- <var translate="no">DISPLAY_NAME</var>：自訂工作的名稱。如果您未指定名稱，預設會使用元件名稱。

- <var translate="no">MACHINE_TYPE</var>: 執行自訂工作之機器的類型，例如 `e2-standard-4`。如要進一步瞭解機器類型，請參閱[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#machine-types)。如果您將 `accelerator_type` 指定為 TPU，請將此值設為 `cloud-tpu`。
  如要進一步瞭解，請參閱 [`machine_type` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.machine_type)。

- <var translate="no">ACCELERATOR_TYPE</var>: 連接至機器的加速器類型。如要進一步瞭解可用的 GPU 以及如何設定，請參閱 [GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#specifying_gpus)。如要進一步瞭解可用的 TPU 類型以及如何設定，請參閱 [TPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#tpu)。
  如要進一步瞭解，請參閱 [`accelerator_type` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.accelerator_type)。

- <var translate="no">ACCELERATOR_COUNT</var>：連接至執行自訂工作之機器的加速器數量。如果您指定加速器類型，預設加速器數量會設為 `1`。

- <var translate="no">BOOT_DISK_TYPE</var>：開機磁碟的類型。
  如要進一步瞭解，請參閱 [`boot_disk_type` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.boot_disk_type)。

- <var translate="no">BOOT_DISK_SIZE</var>：開機磁碟的大小，單位為 GB。
  如要進一步瞭解，請參閱 [`boot_disk_size_gb` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.boot_disk_size_gb)。

- <var translate="no">NETWORK</var>: 如果自訂工作已與設定了私人服務存取權的 Compute Engine 網路對接，請指定該網路的完整名稱。如要進一步瞭解，請參閱 [`network` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.network)。

- <var translate="no">RESERVED_IP_RANGES</var>: 用於部署自訂工作之 VPC 網路下保留 IP 範圍的名稱清單。
  如要進一步瞭解，請參閱 [`reserved_ip_ranges` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.reserved_ip_ranges)。

- <var translate="no">NFS_MOUNTS</var>: JSON dict 格式的 NFS 掛接資源清單。
  如要進一步瞭解，請參閱 [`nfs_mounts` 參數參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component.nfs_mounts)。

- <var translate="no">PERSISTENT_RESOURCE_ID</var>（預覽版）：用來執行管線之持續性資源的 ID。如果您指定持續性資源，管線會在與該持續性資源相關聯的現有機器上執行，而非使用隨需的短期機器資源。請注意，管線的網路與 CMEK 設定必須與為持續性資源指定的設定相符。如要進一步瞭解持續性資源以及如何建立，請參閱[建立持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt#create-persistent-resource-gcloud)。

- <var translate="no">PIPELINE_ROOT</var>：指定您的管線服務帳戶可存取的 Cloud Storage URI。管線執行的成品會儲存在管線根目錄中。

- <var translate="no">PROJECT_ID</var>：此管線執行所在的 Google Cloud 專案。

- <var translate="no">LOCATION</var>：此管線執行所在的位置或區域。

## API 參考資料

如要查看 [`create_custom_training_job_from_component`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/custom_job.html#v1.custom_job.create_custom_training_job_from_component) 方法支援的完整引數清單，請參閱 [Google Cloud Pipeline Components SDK 參考資料](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html)。