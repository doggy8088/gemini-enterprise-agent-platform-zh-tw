---
title: "設定運算資源"
original_title: "Configure compute"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute"
lastmod: "2026-11-20T00:25:30+00:00"
---

執行無伺服器訓練時，您的訓練程式碼會在一部或多部虛擬機器 (VM) 執行個體上執行。您可以設定要用於訓練的 VM 類型：使用運算資源較多的 VM 可以加快訓練速度，並讓您處理較大的資料集，但也可能產生較高的[訓練費用](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

在某些情況下，您還可以使用 GPU 加速訓練。GPU 會產生額外費用。

您也可以選擇自訂訓練 VM 開機磁碟的類型與大小。

本文件說明可用於無伺服器訓練的不同運算資源，以及如何設定這些資源。

## 管理費用與可用性

為協助管理費用或確保 VM 資源的可用性，Agent Platform 提供下列項目：

- 為確保訓練工作需要時有可用的 VM 資源，您可以使用 Compute Engine 預留資源。預留資源可高度確保取得 Compute Engine 資源的容量。詳情請參閱 [將預留資源用於訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt)。

- 為降低執行訓練工作的費用，您可以使用 Spot VM。Spot VM 是使用 Compute Engine 剩餘容量的虛擬機器 (VM) 執行個體。Spot VM 有大幅折扣，但 Compute Engine 可能會隨時搶先停止或刪除 Spot VM，以收回容量。詳情請參閱 [將 Spot VM 用於訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms.md.txt)。

- 對於要求 GPU 資源的無伺服器訓練工作，Dynamic Workload Scheduler 可讓您根據所要求的 GPU 資源何時可用來排定工作。詳情請參閱 [根據資源可用性排定訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws)。

## 在何處指定運算資源

請在 [`WorkerPoolSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#WorkerPoolSpec) 中指定設定詳細資訊。視您執行無伺服器訓練的方式而定，請將這個 `WorkerPoolSpec` 放在下列其中一個 API 欄位中：

- **如果您要建立 [`CustomJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs)，**請在 `CustomJob.jobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  如果您使用 Google Cloud CLI，可以在 [`gcloud ai custom-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create)上使用 `--worker-pool-spec` 旗標或 `--config` 旗標來指定工作站集區選項。

  進一步瞭解[建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。
- **如果您要建立 [`HyperparameterTuningJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs)，**請在 `HyperparameterTuningJob.trialJobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  如果您使用 gcloud CLI，可以在 [`gcloud ai hpt-tuning-jobs create` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/ai/hp-tuning-jobs/create)上使用 `--config` 旗標來指定工作站集區選項。

  進一步瞭解[建立 `HyperparameterTuningJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)。
- **如果您要建立不含超參數調校的 [`TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines)，**請在 `TrainingPipeline.trainingTaskInputs.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

  進一步瞭解[建立自訂 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。
- **如果您要建立含超參數調校的 `TrainingPipeline`**，請在 `TrainingPipeline.trainingTaskInputs.trialJobSpec.workerPoolSpecs` 中指定 `WorkerPoolSpec`。

如果您正在執行[分散式訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#distributed)，可以為每個工作站集區使用不同的設定。

<br />

## 機器類型

在 `WorkerPoolSpec` 中，您必須在 [`machineSpec.machineType` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#MachineSpec)中指定下列其中一種機器類型。工作站集區中的每個複本會在具有指定機器類型的個別 VM 上執行。

- `a4x-highgpu-4g`^\*^
- `a4-highgpu-8g`^\*^
- `a3-ultragpu-8g`^\*^
- `a3-megagpu-8g`^\*^
- `a3-highgpu-1g`^\*^
- `a3-highgpu-2g`^\*^
- `a3-highgpu-4g`^\*^
- `a3-highgpu-8g`^\*^
- `a2-ultragpu-1g`^\*^
- `a2-ultragpu-2g`^\*^
- `a2-ultragpu-4g`^\*^
- `a2-ultragpu-8g`^\*^
- `a2-highgpu-1g`^\*^
- `a2-highgpu-2g`^\*^
- `a2-highgpu-4g`^\*^
- `a2-highgpu-8g`^\*^
- `a2-megagpu-16g`^\*^
- `e2-standard-4`
- `e2-standard-8`
- `e2-standard-16`
- `e2-standard-32`
- `e2-highmem-2`
- `e2-highmem-4`
- `e2-highmem-8`
- `e2-highmem-16`
- `e2-highcpu-16`
- `e2-highcpu-32`
- `n4-standard-2`
- `n4-standard-4`
- `n4-standard-8`
- `n4-standard-16`
- `n4-standard-32`
- `n4-standard-48`
- `n4-standard-64`
- `n4-standard-80`
- `n4-highmem-2`
- `n4-highmem-4`
- `n4-highmem-8`
- `n4-highmem-16`
- `n4-highmem-32`
- `n4-highmem-48`
- `n4-highmem-64`
- `n4-highmem-80`
- `n4-highcpu-2`
- `n4-highcpu-4`
- `n4-highcpu-8`
- `n4-highcpu-16`
- `n4-highcpu-32`
- `n4-highcpu-48`
- `n4-highcpu-64`
- `n4-highcpu-80`
- `n4d-standard-4`^†^
- `n4d-standard-8`^†^
- `n4d-standard-16`^†^
- `n4d-standard-32`^†^
- `n4d-standard-48`^†^
- `n4d-standard-64`^†^
- `n4d-standard-80`^†^
- `n4d-standard-96`^†^
- `n4d-highmem-2`^†^
- `n4d-highmem-4`^†^
- `n4d-highmem-8`^†^
- `n4d-highmem-16`^†^
- `n4d-highmem-32`^†^
- `n4d-highmem-48`^†^
- `n4d-highmem-64`^†^
- `n4d-highmem-80`^†^
- `n4d-highmem-96`^†^
- `n4d-highcpu-8`^†^
- `n4d-highcpu-16`^†^
- `n4d-highcpu-32`^†^
- `n4d-highcpu-48`^†^
- `n4d-highcpu-64`^†^
- `n4d-highcpu-80`^†^
- `n4d-highcpu-96`^†^
- `n2-standard-4`
- `n2-standard-8`
- `n2-standard-16`
- `n2-standard-32`
- `n2-standard-48`
- `n2-standard-64`
- `n2-standard-80`
- `n2-highmem-2`
- `n2-highmem-4`
- `n2-highmem-8`
- `n2-highmem-16`
- `n2-highmem-32`
- `n2-highmem-48`
- `n2-highmem-64`
- `n2-highmem-80`
- `n2-highcpu-16`
- `n2-highcpu-32`
- `n2-highcpu-48`
- `n2-highcpu-64`
- `n2-highcpu-80`
- `n2d-standard-4`^†^
- `n2d-standard-8`^†^
- `n2d-standard-16`^†^
- `n2d-standard-32`^†^
- `n2d-standard-48`^†^
- `n2d-standard-64`^†^
- `n2d-standard-80`^†^
- `n2d-standard-96`^†^
- `n2d-standard-128`^†^
- `n2d-standard-224`^†^
- `n2d-highmem-2`^†^
- `n2d-highmem-4`^†^
- `n2d-highmem-8`^†^
- `n2d-highmem-16`^†^
- `n2d-highmem-32`^†^
- `n2d-highmem-48`^†^
- `n2d-highmem-64`^†^
- `n2d-highmem-80`^†^
- `n2d-highmem-96`^†^
- `n2d-highcpu-16`^†^
- `n2d-highcpu-32`^†^
- `n2d-highcpu-48`^†^
- `n2d-highcpu-64`^†^
- `n2d-highcpu-80`^†^
- `n2d-highcpu-96`^†^
- `n2d-highcpu-128`^†^
- `n2d-highcpu-224`^†^
- `n1-standard-4`
- `n1-standard-8`
- `n1-standard-16`
- `n1-standard-32`
- `n1-standard-64`
- `n1-standard-96`
- `n1-highmem-2`
- `n1-highmem-4`
- `n1-highmem-8`
- `n1-highmem-16`
- `n1-highmem-32`
- `n1-highmem-64`
- `n1-highmem-96`
- `n1-highcpu-16`
- `n1-highcpu-32`
- `n1-highcpu-64`
- `n1-highcpu-96`
- `c4-standard-8`^†^
- `c4-standard-16`^†^
- `c4-standard-24`^†^
- `c4-standard-32`^†^
- `c4-standard-48`^†^
- `c4-standard-96`^†^
- `c4-standard-144`^†^
- `c4-standard-192`^†^
- `c4-standard-288`^†^
- `c4-highmem-8`^†^
- `c4-highmem-16`^†^
- `c4-highmem-24`^†^
- `c4-highmem-32`^†^
- `c4-highmem-48`^†^
- `c4-highmem-96`^†^
- `c4-highmem-144`^†^
- `c4-highmem-192`^†^
- `c4-highmem-288`^†^
- `c4-highcpu-8`^†^
- `c4-highcpu-16`^†^
- `c4-highcpu-24`^†^
- `c4-highcpu-32`^†^
- `c4-highcpu-48`^†^
- `c4-highcpu-96`^†^
- `c4-highcpu-144`^†^
- `c4-highcpu-192`^†^
- `c4-highcpu-288`^†^
- `c4d-standard-8`^†^
- `c4d-standard-16`^†^
- `c4d-standard-32`^†^
- `c4d-standard-48`^†^
- `c4d-standard-64`^†^
- `c4d-standard-96`^†^
- `c4d-standard-192`^†^
- `c4d-standard-384`^†^
- `c4d-highmem-8`^†^
- `c4d-highmem-16`^†^
- `c4d-highmem-32`^†^
- `c4d-highmem-48`^†^
- `c4d-highmem-64`^†^
- `c4d-highmem-96`^†^
- `c4d-highmem-192`^†^
- `c4d-highmem-384`^†^
- `c4d-highcpu-16`^†^
- `c4d-highcpu-32`^†^
- `c4d-highcpu-48`^†^
- `c4d-highcpu-64`^†^
- `c4d-highcpu-96`^†^
- `c4d-highcpu-192`^†^
- `c4d-highcpu-384`^†^
- `c3-standard-4`^†^
- `c3-standard-8`^†^
- `c3-standard-22`^†^
- `c3-standard-44`^†^
- `c3-standard-88`^†^
- `c3-standard-176`^†^
- `c3-highmem-4`^†^
- `c3-highmem-8`^†^
- `c3-highmem-22`^†^
- `c3-highmem-44`^†^
- `c3-highmem-88`^†^
- `c3-highmem-176`^†^
- `c3-highcpu-8`^†^
- `c3-highcpu-22`^†^
- `c3-highcpu-44`^†^
- `c3-highcpu-88`^†^
- `c3-highcpu-176`^†^
- `c2-standard-4`
- `c2-standard-8`
- `c2-standard-16`
- `c2-standard-30`
- `c2-standard-60`
- `cloud-tpu`^\*^
- `ct5lp-hightpu-1t`^\*^
- `ct5lp-hightpu-4t`^\*^
- `ct5lp-hightpu-8t`^\*^
- `ct6e-standard-1t`^\*^
- `ct6e-standard-4t`^\*^
- `ct6e-standard-8t `^\*^
- `tpu7x-standard-4t`^\*^
- `m1-ultramem-40`
- `m1-ultramem-80`
- `m1-ultramem-160`
- `m1-megamem-96`
- `g2-standard-4`^\*^
- `g2-standard-8`^\*^
- `g2-standard-12`^\*^
- `g2-standard-16`^\*^
- `g2-standard-24`^\*^
- `g2-standard-32`^\*^
- `g2-standard-48`^\*^
- `g2-standard-96`^\*^
- `g4-standard-48`^\*^
- `g4-standard-96`^\*^
- `g4-standard-192`^\*^
- `g4-standard-384`^\*^

＊ 前述清單中以星號標示的機器類型必須搭配特定的 GPU 或 TPU 使用。請參閱本指南的後續章節。

† 前述清單中以匕首號標示的機器類型僅適用於 `us-central1`、`us-east1` 和 `us-west1` 區域。

如需瞭解每種機器類型的技術規格，請參閱 [Compute Engine 機器類型說明文件](https://docs.cloud.google.com/compute/docs/machine-resource)。如需瞭解每種機器類型用於無伺服器訓練的費用，請參閱 [定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

下列範例說明在建立 `CustomJob` 時，要在何處指定機器類型：

### 控制台

在 Google Cloud 控制台中，您無法直接建立 `CustomJob`。不過，您可以[建立會建立 `CustomJob` 的 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#create)。在 Google Cloud 控制台中建立 `TrainingPipeline` 時，請在 **Compute and pricing** 步驟的 **Machine type** 欄位中，為每個工作站集區指定機器類型。

### gcloud

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,container-image-uri=CUSTOM_CONTAINER_IMAGE_URI
```

### Java


嘗試這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Java 設定操作說明進行操作。


詳情請參閱 [Agent Platform Java API 參考說明文件](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱 [為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```java

import com.google.cloud.aiplatform.v1.AcceleratorType;
import com.google.cloud.aiplatform.v1.ContainerSpec;
import com.google.cloud.aiplatform.v1.CustomJob;
import com.google.cloud.aiplatform.v1.CustomJobSpec;
import com.google.cloud.aiplatform.v1.JobServiceClient;
import com.google.cloud.aiplatform.v1.JobServiceSettings;
import com.google.cloud.aiplatform.v1.LocationName;
import com.google.cloud.aiplatform.v1.MachineSpec;
import com.google.cloud.aiplatform.v1.WorkerPoolSpec;
import java.io.IOException;

// Create a custom job to run machine learning training code in Vertex AI
public class CreateCustomJobSample {

  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    String project = "PROJECT";
    String displayName = "DISPLAY_NAME";

    // Vertex AI runs your training application in a Docker container image. A Docker container
    // image is a self-contained software package that includes code and all dependencies. Learn
    // more about preparing your training application at
    // https://cloud.google.com/vertex-ai/docs/training/overview#prepare_your_training_application
    String containerImageUri = "CONTAINER_IMAGE_URI";
    createCustomJobSample(project, displayName, containerImageUri);
  }

  static void createCustomJobSample(String project, String displayName, String containerImageUri)
      throws IOException {
    JobServiceSettings settings =
        JobServiceSettings.newBuilder()
            .setEndpoint("us-central1-aiplatform.googleapis.com:443")
            .build();
    String location = "us-central1";

    // Initialize client that will be used to send requests. This client only needs to be created
    // once, and can be reused for multiple requests.
    try (JobServiceClient client = JobServiceClient.create(settings)) {
      MachineSpec machineSpec =
          MachineSpec.newBuilder()
.[setMachineType](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.MachineSpec.Builder.html#com_google_cloud_aiplatform_v1_MachineSpec_Builder_setMachineType_java_lang_String_)("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

      ContainerSpec containerSpec =
          ContainerSpec.newBuilder().setImageUri(containerImageUri).build();

      WorkerPoolSpec workerPoolSpec =
          WorkerPoolSpec.newBuilder()
              .setMachineSpec(machineSpec)
              .setReplicaCount(1)
              .setContainerSpec(containerSpec)
              .build();

      CustomJobSpec customJobSpecJobSpec =
          CustomJobSpec.newBuilder().addWorkerPoolSpecs(workerPoolSpec).build();

      CustomJob customJob =
          CustomJob.newBuilder()
              .setDisplayName(displayName)
              .setJobSpec(customJobSpecJobSpec)
              .build();
      LocationName parent = LocationName.of(project, location);
      CustomJob response = client.createCustomJob(parent, customJob);
      System.out.format("response: %s\n", response);
      System.out.format("Name: %s\n", response.getName());
    }
  }
}
```

### Node.js


嘗試這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定操作說明進行操作。


詳情請參閱 [Agent Platform Node.js API 參考說明文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱 [為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const customJobDisplayName = 'YOUR_CUSTOM_JOB_DISPLAY_NAME';
// const containerImageUri = 'YOUR_CONTAINER_IMAGE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Job Service Client library
const {JobServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const jobServiceClient = new JobServiceClient(clientOptions);

async function createCustomJob() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const customJob = {
    displayName: customJobDisplayName,
    jobSpec: {
      workerPoolSpecs: [
        {
          machineSpec: {
machineType: 'n1-standard-4',
            acceleratorType: 'NVIDIA_TESLA_T4',
            acceleratorCount: 1,
          },
          replicaCount: 1,
          containerSpec: {
            imageUri: containerImageUri,
            command: [],
            args: [],
          },
        },
      ],
    },
  };
  const request = {parent, customJob};

  // Create custom job request
  const [response] = await jobServiceClient.createCustomJob(request);

  console.log('Create custom job response:\n', JSON.stringify(response));
}
createCustomJob();
```

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform


    def create_custom_job_sample(
        project: str,
        display_name: str,
        container_image_uri: str,
        location: str = "us-central1",
        api_endpoint: str = "us-central1-aiplatform.googleapis.com",
    ):
        # The AI Platform services require regional API endpoints.
        client_options = {"api_endpoint": api_endpoint}
        # Initialize client that will be used to create and send requests.
        # This client only needs to be created once, and can be reused for multiple requests.
        client = aiplatform.gapic.JobServiceClient(client_options=client_options)
        custom_job = {
            "display_name": display_name,
            "job_spec": {
                "worker_pool_specs": [
                    {
                        "machine_spec": {
    "machine_type": "n1-standard-4",
                            "accelerator_type": aiplatform.gapic.AcceleratorType.NVIDIA_TESLA_K80,
                            "accelerator_count": 1,
                        },
                        "replica_count": 1,
                        "container_spec": {
                            "image_uri": container_image_uri,
                            "command": [],
                            "args": [],
                        },
                    }
                ]
            },
        }
        parent = f"projects/{project}/locations/{location}"
        response = client.create_custom_job(parent=parent, custom_job=custom_job)
        print("response:", response)

<br />

如需更多背景資訊，請參閱[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

## GPU

如果您已[撰寫訓練程式碼以使用 GPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#gpus)，可以設定工作站集區在每部 VM 上使用一或多部 GPU。若要使用 GPU，必須使用 A2、N1 或 G2 機器類型。此外，將較小的機器類型（例如 `n1-highmem-2`）與 GPU 搭配使用時，可能會因為 CPU 限制而導致部分工作負載的記錄失敗。如果訓練工作停止傳回記錄，請考慮選取較大的機器類型。

Agent Platform 支援下列 GPU 類型用於無伺服器訓練：

> [!CAUTION]
> **注意：** NVIDIA P100 GPU 將於 2026 年 9 月 15 日終止支援。詳情請參閱 [NVIDIA P100 終止支援](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)。

<br />

- `NVIDIA_GB200`^+^ (includes [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma))
- `NVIDIA_B200`^\*^ (includes [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma))
- `NVIDIA_H100_MEGA_80GB`^\*^ (includes [GPUDirect-TCPXO](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-tcpxo))
- `NVIDIA_H100_80GB`
- `NVIDIA_H200_141GB`^\*^ (includes [GPUDirect-RDMA](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpudirect-rdma))
- `NVIDIA_A100_80GB`
- `NVIDIA_TESLA_A100` (NVIDIA A100 40GB)
- `NVIDIA_TESLA_P4`
- `NVIDIA_TESLA_P100`
- `NVIDIA_TESLA_T4`
- `NVIDIA_TESLA_V100`
- `NVIDIA_L4`
- `NVIDIA_RTX_PRO_6000`

^\*^ 建議您使用[共用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt)或 [Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms.md.txt) 取得容量。

<br />

^+^ 需要使用[共用預留資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations.md.txt)取得容量。

如需進一步瞭解每種 GPU 的技術規格，請參閱 [Compute Engine 運算工作負載 GPU 說明文件](https://docs.cloud.google.com/compute/docs/gpus.md.txt#gpu-models)。如需瞭解每種機器類型用於無伺服器訓練的費用，請參閱 [定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

在 `WorkerPoolSpec` 中，請在 [`machineSpec.acceleratorType` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#MachineSpec)中指定您想使用的 GPU 類型，並在 [`machineSpec.acceleratorCount` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#MachineSpec)中指定工作站集區中每部 VM 要使用的 GPU 數量。不過，您對這些欄位的選擇必須符合下列限制：

- 您選擇的 GPU 類型必須在您執行無伺服器訓練的位置可用。並非所有 GPU 類型在所有區域都可用。[瞭解區域可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

- 在設定中，您只能使用特定數量的 GPU。例如，您可以在 VM 上使用 2 或 4 部 `NVIDIA_TESLA_T4` GPU，但不能使用 3 部。如需查看每種 GPU 類型有效的 `acceleratorCount` 值，請參閱[下方的相容性表格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpu-compatibility-table)。

- 您必須確保 GPU 設定為搭配使用的機器類型提供足夠的虛擬 CPU 與記憶體。例如，如果您在工作站集區中使用 `n1-standard-32` 機器類型，每部 VM 會有 32 個虛擬 CPU 與 120 GB 記憶體。由於每部 `NVIDIA_TESLA_V100` GPU 最多可提供 12 個虛擬 CPU 與 76 GB 記憶體，因此每部 `n1-standard-32` VM 至少必須使用 4 部 GPU 才能滿足其需求。（2 部 GPU 提供的資源不足，而且您無法指定 3 部 GPU。）

  [下方的相容性表格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute.md.txt#gpu-compatibility-table)已將這項需求納入考量。

  請注意下列使用 GPU 進行自訂訓練的額外限制，這與在 Compute Engine 中使用 GPU 不同：
  - 含有 4 部 `NVIDIA_TESLA_P100` GPU 的設定在*所有*區域與可用區中，最多僅提供 64 個虛擬 CPU 與最多 208 GB 記憶體。
- 對於使用 [Dynamic Workload Scheduler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/schedule-jobs-dws.md.txt) 或 [Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms.md.txt) 的工作，請將 `CustomJob` 的 `scheduling.strategy` 欄位更新為所選策略。

下方的相容性表格列出 `machineSpec.acceleratorCount` 的有效值，視您對 `machineSpec.machineType` 與 `machineSpec.acceleratorType` 的選擇而定：

| 每種機器類型的有效 GPU 數量 |||||||||
| 機器類型 | `NVIDIA_H100_MEGA_80GB` | `NVIDIA_H100_80GB` | `NVIDIA_A100_80GB` | `NVIDIA_TESLA_A100` | `NVIDIA_TESLA_P4` | `NVIDIA_TESLA_P100` | `NVIDIA_TESLA_T4` | `NVIDIA_TESLA_V100` | `NVIDIA_L4` | `NVIDIA_H200_141GB` | `NVIDIA_B200` | `NVIDIA_GB200` | `NVIDIA_RTX_PRO_6000` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `a3-megagpu-8g` | 8 |   |   |   |   |   |   |   |   |   |   |   |   |
| `a3-highgpu-1g` |   | 1 |   |   |   |   |   |   |   |   |   |   |   |
| `a3-highgpu-2g` |   | 2 |   |   |   |   |   |   |   |   |   |   |   |
| `a3-highgpu-4g` |   | 4 |   |   |   |   |   |   |   |   |   |   |   |
| `a3-highgpu-8g` |   | 8 |   |   |   |   |   |   |   |   |   |   |   |
| `a3-ultragpu-8g` |   |   |   |   |   |   |   |   |   | 8 |   |   |   |
| `a4-highgpu-8g` |   |   |   |   |   |   |   |   |   |   | 8 |   |
| `a4x-highgpu-4g` |   |   |   |   |   |   |   |   |   |   |   | 4 |   |
| `a2-ultragpu-1g` |   |   | 1 |   |   |   |   |   |   |   |   |   |   |
| `a2-ultragpu-2g` |   |   | 2 |   |   |   |   |   |   |   |   |   |   |
| `a2-ultragpu-4g` |   |   | 4 |   |   |   |   |   |   |   |   |   |   |
| `a2-ultragpu-8g` |   |   | 8 |   |   |   |   |   |   |   |   |   |   |
| `a2-highgpu-1g` |   |   |   | 1 |   |   |   |   |   |   |   |   |   |
| `a2-highgpu-2g` |   |   |   | 2 |   |   |   |   |   |   |   |   |   |
| `a2-highgpu-4g` |   |   |   | 4 |   |   |   |   |   |   |   |   |   |
| `a2-highgpu-8g` |   |   |   | 8 |   |   |   |   |   |   |   |   |   |
| `a2-megagpu-16g` |   |   |   | 16 |   |   |   |   |   |   |   |   |   |
| `n1-standard-4` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |   |   |   |   |   |
| `n1-standard-8` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |   |   |   |   |   |
| `n1-standard-16` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 2, 4, 8 |   |   |   |   |   |
| `n1-standard-32` |   |   |   |   | 2, 4 | 2, 4 | 2, 4 | 4, 8 |   |   |   |   |   |
| `n1-standard-64` |   |   |   |   | 4 |   | 4 | 8 |   |   |   |   |   |
| `n1-standard-96` |   |   |   |   | 4 |   | 4 | 8 |   |   |   |   |   |
| `n1-highmem-2` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |   |   |   |   |   |
| `n1-highmem-4` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |   |   |   |   |   |
| `n1-highmem-8` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 1, 2, 4, 8 |   |   |   |   |   |
| `n1-highmem-16` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 2, 4, 8 |   |   |   |   |   |
| `n1-highmem-32` |   |   |   |   | 2, 4 | 2, 4 | 2, 4 | 4, 8 |   |   |   |   |   |
| `n1-highmem-64` |   |   |   |   | 4 |   | 4 | 8 |   |   |   |   |   |
| `n1-highmem-96` |   |   |   |   | 4 |   | 4 | 8 |   |   |   |   |   |
| `n1-highcpu-16` |   |   |   |   | 1, 2, 4 | 1, 2, 4 | 1, 2, 4 | 2, 4, 8 |   |   |   |   |   |
| `n1-highcpu-32` |   |   |   |   | 2, 4 | 2, 4 | 2, 4 | 4, 8 |   |   |   |   |   |
| `n1-highcpu-64` |   |   |   |   | 4 | 4 | 4 | 8 |   |   |   |   |   |
| `n1-highcpu-96` |   |   |   |   | 4 |   | 4 | 8 |   |   |   |   |   |
| `g2-standard-4` |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| `g2-standard-8` |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| `g2-standard-12` |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| `g2-standard-16` |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| `g2-standard-24` |   |   |   |   |   |   |   |   | 2 |   |   |   |   |
| `g2-standard-32` |   |   |   |   |   |   |   |   | 1 |   |   |   |   |
| `g2-standard-48` |   |   |   |   |   |   |   |   | 4 |   |   |   |   |
| `g2-standard-96` |   |   |   |   |   |   |   |   | 8 |   |   |   |   |
| `g4-standard-48` |   |   |   |   |   |   |   |   |   |   |   |   | 1 |
| `g4-standard-96` |   |   |   |   |   |   |   |   |   |   |   |   | 2 |
| `g4-standard-192` |   |   |   |   |   |   |   |   |   |   |   |   | 4 |
| `g4-standard-384` |   |   |   |   |   |   |   |   |   |   |   |   | 8 |

下列範例說明在建立 `CustomJob` 時，要在何處指定 GPU：

### 控制台

在 Google Cloud 控制台中，您無法直接建立 `CustomJob`。不過，您可以[建立會建立 `CustomJob` 的 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#create)。在 Google Cloud 控制台中建立 `TrainingPipeline` 時，您可以在 **Compute and pricing** 步驟中為每個工作站集區指定 GPU。請先指定 **Machine type**。接著，您可以在 **Accelerator type** 與 **Accelerator count** 欄位中指定 GPU 詳細資訊。

### gcloud

若要使用 Google Cloud CLI 工具指定 GPU，必須使用 [`config.yaml` 檔案](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create#--config)。例如：

#### `config.yaml`

```yaml
workerPoolSpecs:
  machineSpec:
    machineType: MACHINE_TYPE
    acceleratorType: ACCELERATOR_TYPE
acceleratorCount: ACCELERATOR_COUNT
  replicaCount: REPLICA_COUNT
  containerSpec:
    imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

接著執行類似下列的指令：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

### Node.js


嘗試這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Node.js 設定操作說明進行操作。


詳情請參閱 [Agent Platform Node.js API 參考說明文件](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱 [為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.\
 * (Not necessary if passing values as arguments)
 */

// const customJobDisplayName = 'YOUR_CUSTOM_JOB_DISPLAY_NAME';
// const containerImageUri = 'YOUR_CONTAINER_IMAGE_URI';
// const project = 'YOUR_PROJECT_ID';
// const location = 'YOUR_PROJECT_LOCATION';

// Imports the Google Cloud Job Service Client library
const {JobServiceClient} = require('@google-cloud/aiplatform');

// Specifies the location of the api endpoint
const clientOptions = {
  apiEndpoint: 'us-central1-aiplatform.googleapis.com',
};

// Instantiates a client
const jobServiceClient = new JobServiceClient(clientOptions);

async function createCustomJob() {
  // Configure the parent resource
  const parent = `projects/${project}/locations/${location}`;
  const customJob = {
    displayName: customJobDisplayName,
    jobSpec: {
      workerPoolSpecs: [
        {
          machineSpec: {
            machineType: 'n1-standard-4',
acceleratorType: 'NVIDIA_TESLA_T4',
acceleratorCount: 1,
          },
          replicaCount: 1,
          containerSpec: {
            imageUri: containerImageUri,
            command: [],
            args: [],
          },
        },
      ],
    },
  };
  const request = {parent, customJob};

  // Create custom job request
  const [response] = await jobServiceClient.createCustomJob(request);

  console.log('Create custom job response:\n', JSON.stringify(response));
}
createCustomJob();
```

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱 [安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱 [Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    from google.cloud import aiplatform


    def create_custom_job_sample(
        project: str,
        display_name: str,
        container_image_uri: str,
        location: str = "us-central1",
        api_endpoint: str = "us-central1-aiplatform.googleapis.com",
    ):
        # The AI Platform services require regional API endpoints.
        client_options = {"api_endpoint": api_endpoint}
        # Initialize client that will be used to create and send requests.
        # This client only needs to be created once, and can be reused for multiple requests.
        client = aiplatform.gapic.JobServiceClient(client_options=client_options)
        custom_job = {
            "display_name": display_name,
            "job_spec": {
                "worker_pool_specs": [
                    {
                        "machine_spec": {
                            "machine_type": "n1-standard-4",
    "accelerator_type": aiplatform.gapic.AcceleratorType.NVIDIA_TESLA_K80,
    "accelerator_count": 1,
                        },
                        "replica_count": 1,
                        "container_spec": {
                            "image_uri": container_image_uri,
                            "command": [],
                            "args": [],
                        },
                    }
                ]
            },
        }
        parent = f"projects/{project}/locations/{location}"
        response = client.create_custom_job(parent=parent, custom_job=custom_job)
        print("response:", response)

<br />

如需更多背景資訊，請參閱[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

## GPUDirect 網路

在 Vertex Training 上，部分 H100、H200、B200 與 GB200 系列機器已預先設定 GPUDirect 網路堆疊。與沒有 GPUDirect 的 GPU 相比，GPUDirect 可將 GPU 間網路速度提高最多 2 倍。

GPUDirect 之所以能做到這一點，是因為它減少了在 GPU 之間傳輸封包承載資料所需的額外負擔，從而大幅提升大規模作業的輸送量。

### GPUDirect-TCPXO

`a3-megagpu-8g` 機器類型具有下列特性：

- 每部機器有 8 部 NVIDIA H100 GPU
- 主要 NIC 的頻寬最高可達 200 Gbps
- 8 個次要 NIC，每個支援最高 200 Gbps 的 GPU 資料傳輸
- GPUDirect-TCPXO，可進一步改善 GPU 與 VM 之間的通訊

具備 GPUDirect 的 GPU 特別適合用於大型模型的分散式訓練。

> [!NOTE]
> **注意：** 如需疑難排解，請在所有 GPU 節點的 `containerSpec.env` 清單中設定 `NCCL_DEBUG=INFO`，以取得額外記錄。

### GPUDirect-RDMA

`a4x-highgpu-4g` 機器類型具有下列特性：

- 每部機器有 4 部 GB200 GPU
- 2 個主機 NIC，提供 400 Gbps 頻寬
- 6 個 NIC，提供最高 2400 Gbps 的 GPU 資料傳輸
- GPUDirect-RDMA，可透過 RoCE（RDMA over Converged Ethernet，融合乙太網路上的 RDMA）為大規模 ML 訓練工作負載的 GPU 通訊提供更高的網路效能

`a3-ultragpu-8g` 與 `a4-highgpu-8g` 機器類型具有下列特性：

- 每部機器有 8 部 NVIDIA H200/B200 GPU
- 2 個主機 NIC，提供 400 Gbps 頻寬
- 8 個 NIC，提供最高 3200 Gbps 的 GPU 資料傳輸
- GPUDirect-RDMA，可透過 RoCE（RDMA over Converged Ethernet，融合乙太網路上的 RDMA）為大規模 ML 訓練工作負載的 GPU 通訊提供更高的網路效能

> [!NOTE]
> **注意：** 使用 RDMA 時，請在訓練指令開頭加入 `source /usr/local/gib/scripts/set_nccl_env.sh`，以設定設定 NCCL 所需的所有環境變數。

## TPU

如要在 Agent Platform 上將 [Tensor Processing Unit (TPU)](https://docs.cloud.google.com/tpu/docs/tpus) 用於自訂訓練，您可以設定工作站集區使用 [TPU VM](https://docs.cloud.google.com/tpu/docs/system-architecture-tpu-vm.md.txt#tpu-vm)。

在 Agent Platform 中使用 TPU VM 時，自訂訓練只能使用單一工作站集區，而且必須將這個工作站集區設定為只使用一個複本。

### TPU v2 and v3

若要在工作站集區中使用 TPU v2 或 v3 VM，必須使用下列其中一種設定：

- 如要使用 [TPU v2](https://docs.cloud.google.com/tpu/docs/v2.md.txt) 設定 TPU VM，請在 `WorkerPoolSpec` 中指定下列欄位：

  - 將 `machineSpec.machineType` 設為 `cloud-tpu`。
  - 將 `machineSpec.acceleratorType` 設為 `TPU_V2`。
  - 將 `machineSpec.acceleratorCount` 設為 `8`（單一 TPU）或 `32 or multiple of 32`（TPU Pod）。
  - 將 `replicaCount` 設為 `1`。
- 如要使用 [TPU v3](https://docs.cloud.google.com/tpu/docs/v3.md.txt) 設定 TPU VM，請在 `WorkerPoolSpec` 中指定下列欄位：

  - 將 `machineSpec.machineType` 設為 `cloud-tpu`。
  - 將 `machineSpec.acceleratorType` 設為 `TPU_V3`。
  - 將 `machineSpec.acceleratorCount` 設為 `8`（單一 TPU）或 `32+`（TPU Pod）。
  - 將 `replicaCount` 設為 `1`。

如需瞭解 TPU 的區域可用性，請參閱 [使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。

### TPU v5e

[TPU v5e](https://docs.cloud.google.com/tpu/docs/v5e.md.txt) 需要 JAX 0.4.6 以上版本、TensorFlow 2.15 以上版本或 PyTorch 2.1 以上版本。如要使用 TPU v5e 設定 TPU VM，請在 `WorkerPoolSpec` 中指定下列欄位：

- 將 `machineSpec.machineType` 設為 `ct5lp-hightpu-1t`、`ct5lp-hightpu-4t` 或 `ct5lp-hightpu-8t`。
- 將 `machineSpec.tpuTopology` 設為該機器類型支援的拓撲。詳情請參閱下表。
- Set `replicaCount` to `1`.

下表列出自訂訓練支援的 TPU v5e 機器類型與拓撲：

| *機器類型* | *拓撲* | *TPU 晶片數量* | *VM 數量* | *建議用途* |
|---|---|---|---|---|
| `ct5lp-hightpu-1t` | 1x1 | 1 | 1 | 中小規模訓練 |
| `ct5lp-hightpu-4t` | 2x2 | 4 | 1 | 中小規模訓練 |
| `ct5lp-hightpu-8t` | 2x4 | 8 | 1 | 中小規模訓練 |
| `ct5lp-hightpu-4t` | 2x4 | 8 | 2 | 中小規模訓練 |
| `ct5lp-hightpu-4t` | 4x4 | 16 | 4 | 大規模訓練 |
| `ct5lp-hightpu-4t` | 4x8 | 32 | 8 | 大規模訓練 |
| `ct5lp-hightpu-4t` | 8x8 | 64 | 16 | 大規模訓練 |
| `ct5lp-hightpu-4t` | 8x16 | 128 | 32 | 大規模訓練 |
| `ct5lp-hightpu-4t` | 16x16 | 256 | 64 | 大規模訓練 |

在 TPU v5e VM 上執行的自訂訓練工作已針對輸送量與可用性進行最佳化。詳情請參閱 [v5e 訓練加速器類型](https://docs.cloud.google.com/tpu/docs/v5e-training.md.txt#accelerator-types)。

如需瞭解 TPU 的區域可用性，請參閱 [使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。
如需進一步瞭解 TPU v5e，請參閱 [Cloud TPU v5e 訓練](https://docs.cloud.google.com/tpu/docs/v5e-training.md.txt)。

機器類型比較：

| *機器類型* | *ct5lp-hightpu-1t* | *ct5lp-hightpu-4t* | *ct5lp-hightpu-8t* |
|---|---|---|---|
| v5e 晶片數量 | 1 | 4 | 8 |
| vCPU 數量 | 24 | 112 | 224 |
| RAM (GB) | 48 | 192 | 384 |
| NUMA 節點數量 | 1 | 1 | 2 |
| 搶占可能性 | 高 | 中 | 低 |

### TPU v6e

[TPU v6e](https://docs.cloud.google.com/tpu/docs/v6e.md.txt) 需要 Python 3.10 以上版本、JAX 0.4.37 以上版本、使用 PJRT 做為預設執行階段的 PyTorch 2.1 以上版本，或僅使用 tf-nightly 執行階段 2.18 以上版本的 TensorFlow。如要使用 TPU v6e 設定 TPU VM，請在 `WorkerPoolSpec` 中指定下列欄位：

- 將 `machineSpec.machineType` 設為 `ct6e`。
- 將 `machineSpec.tpuTopology` 設為該機器類型支援的拓撲。詳情請參閱下表。
- Set `replicaCount` to `1`.

下表列出自訂訓練支援的 TPU v6e 機器類型與拓撲：

| *機器類型* | *拓撲* | *TPU 晶片數量* | *VM 數量* | *建議用途* |
|---|---|---|---|---|
| `ct6e-standard-1t` | 1x1 | 1 | 1 | 中小規模訓練 |
| `ct6e-standard-8t` | 2x4 | 8 | 1 | 中小規模訓練 |
| `ct6e-standard-4t` | 2x2 | 4 | 1 | 中小規模訓練 |
| `ct6e-standard-4t` | 2x4 | 8 | 2 | 中小規模訓練 |
| `ct6e-standard-4t` | 4x4 | 16 | 4 | 大規模訓練 |
| `ct6e-standard-4t` | 4x8 | 32 | 8 | 大規模訓練 |
| `ct6e-standard-4t` | 8x8 | 64 | 16 | 大規模訓練 |
| `ct6e-standard-4t` | 8x16 | 128 | 32 | 大規模訓練 |
| `ct6e-standard-4t` | 16x16 | 256 | 64 | 大規模訓練 |

如需瞭解 TPU 的區域可用性，請參閱 [使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。
如需進一步瞭解 TPU v6e，請參閱 [Cloud TPU v6e 訓練](https://docs.cloud.google.com/tpu/docs/v6e-intro)。

機器類型比較：

| *機器類型* | *ct6e-standard-1t* | *ct6e-standard-4t* | *ct6e-standard-8t* |
|---|---|---|---|
| v6e 晶片數量 | 1 | 4 | 8 |
| vCPU 數量 | 44 | 180 | 180 |
| RAM (GB) | 48 | 720 | 1440 |
| NUMA 節點數量 | 2 | 1 | 2 |
| 搶占可能性 | 高 | 中 | 低 |

### TPU 7x

[TPU7x](https://docs.cloud.google.com/tpu/docs/tpu7x.md.txt) 需要 Python 3.12 以上版本。

針對功能測試與工作負載遷移，我們建議使用下列穩定組合：

- JAX + JAX Lib: `jax-0.8.1.dev20251104`, `jaxlib-0.8.1.dev2025104`
- Stable libtpu: `libtpu-0.0.27`

如要使用 TPU 7x 設定 TPU VM，請在 `WorkerPoolSpec` 中指定下列欄位：

- 將 `machineSpec.machineType` 設為 `tpu7x-standard-4t`。
- 將 `machineSpec.tpuTopology` 設為該機器類型支援的拓撲。詳情請參閱下表。
- Set `replicaCount` to `1`.

下表列出自訂訓練支援的 TPU 7x 拓撲。所有拓撲都使用 `tpu7x-standard-4t` 機器類型。

| *拓撲* | *TPU 晶片數量* | *VM 數量* | *範圍* |
|---|---|---|---|
| 2x2x1 | 4 | 1 | 單一主機 |
| 2x2x2 | 8 | 2 | 多主機 |
| 2x2x4 | 16 | 4 | 多主機 |
| 2x4x4 | 32 | 8 | 多主機 |
| 4x4x4 | 64 | 16 | 多主機 |
| 4x4x8 | 128 | 32 | 多主機 |
| 4x8x8 | 256 | 64 | 多主機 |
| 8x8x8 | 512 | 128 | 多主機 |
| 8x8x16 | 1024 | 256 | 多主機 |

如需瞭解 TPU 的區域可用性，請參閱 [使用加速器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#accelerators)。 如需進一步瞭解 TPU7x，請參閱 [Cloud TPU7x 訓練](https://docs.cloud.google.com/tpu/docs/tpu7x-training.md.txt)。

### 指定 TPU VM 的 `CustomJob` 範例

下列範例說明在建立 `CustomJob` 時，如何指定 TPU VM：

### gcloud

若要使用 gcloud CLI 工具指定 TPU VM，必須使用 [`config.yaml` 檔案](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create.md.txt#--config)。請選取下列其中一個分頁查看範例：

### TPU v2/v3

```yaml
workerPoolSpecs:
  machineSpec:
    machineType: cloud-tpu
    acceleratorType: TPU_V2
    acceleratorCount: 8
  replicaCount: 1
  containerSpec:
    imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

### TPU v5e

```yaml
workerPoolSpecs:
  machineSpec:
    machineType: ct5lp-hightpu-4t
    tpuTopology: 4x4
  replicaCount: 1
  containerSpec:
    imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

接著執行類似下列的指令：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

### Python


嘗試這個範例之前，請按照 [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries) 中的 Python 設定操作說明進行操作。


詳情請參閱 [Agent Platform Python API 參考說明文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱 [為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

如要使用 Agent Platform SDK for Python 指定 TPU VM，請參閱下列範例：

```python
from google.cloud.aiplatform import aiplatform

job = aiplatform.CustomContainerTrainingJob(
    display_name='DISPLAY_NAME',
    location='us-west1',
    project='PROJECT_ID',
    staging_bucket="gs://CLOUD_STORAGE_URI",
    container_uri='CONTAINER_URI')

job.run(machine_type='ct5lp-hightpu-4t', tpu_topology='2x2')
```

如需進一步瞭解如何建立自訂訓練工作，請參閱 [建立自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)。

## 開機磁碟選項

您可以選擇自訂訓練 VM 的開機磁碟。工作站集區中的所有 VM 都使用相同類型與大小的開機磁碟。

- **如要自訂每部訓練 VM 使用的開機磁碟類型，**請在 `WorkerPoolSpec` 中指定 [`diskSpec.bootDiskType` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec.md.txt#DiskSpec.FIELDS.boot_disk_type)。

  您可以將這個欄位設為下列其中一個值：
  - `pd-standard`：使用由標準硬碟支援的標準永久磁碟
  - `pd-ssd`：使用由固態硬碟支援的 SSD 永久磁碟
  - [`hyperdisk-balanced`](https://docs.cloud.google.com/compute/docs/disks/hyperdisks.md.txt)：提供更高的 IOPS 與輸送量。

  預設值為 `pd-ssd`（`a3-ultragpu-8g`、`a4-highgpu-8g` 以及 N4D、C4 與 C4D 機器類型的預設值為 `hyperdisk-balanced`）。

  如果訓練程式碼會讀寫磁碟，使用 `pd-ssd` 或 [`hyperdisk-balanced`](https://docs.cloud.google.com/compute/docs/disks/hyperdisks.md.txt#machine-type-support) 可能可以提升效能。請瞭解 [磁碟類型](https://docs.cloud.google.com/compute/docs/disks.md.txt#disk-types)，另請參閱 [Hyperdisk 支援的機器](https://docs.cloud.google.com/compute/docs/disks/hyperdisks.md.txt#machine-type-support)。
- **如要自訂每部訓練 VM 使用的開機磁碟大小（以 GB 為單位），**請在 `WorkerPoolSpec` 中指定 [`diskSpec.bootDiskSizeGb` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#DiskSpec.FIELDS.boot_disk_size_gb)。

  您可以將這個欄位設為 100 至 64,000 之間的整數（包含兩端）。預設值為 `100`。

  如果訓練程式碼會將大量暫存資料寫入磁碟，您可能需要增加開機磁碟大小。請注意，您寫入開機磁碟的任何資料都是暫存資料，訓練完成後便無法取回。

變更開機磁碟的類型與大小會影響[自訂訓練定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#training)。

下列範例說明在建立 `CustomJob` 時，要在何處指定開機磁碟選項：

### 控制台

在 Google Cloud 控制台中，您無法直接建立 `CustomJob`。不過，您可以[建立會建立 `CustomJob` 的 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#create)。在 Google Cloud 控制台中建立 `TrainingPipeline` 時，您可以在 **Compute and pricing** 步驟的 **Disk type** 下拉式清單與 **Disk size (GB)** 欄位中，為每個工作站集區指定開機磁碟選項。

### gcloud

若要使用 Google Cloud CLI 工具指定開機磁碟選項，必須使用 [`config.yaml` 檔案](https://docs.cloud.google.com/sdk/gcloud/reference/ai/custom-jobs/create#--config)。例如：

#### `config.yaml`

```yaml
workerPoolSpecs:
  machineSpec:
    machineType: MACHINE_TYPE
  diskSpec:
bootDiskType: DISK_TYPE
bootDiskSizeGb: DISK_SIZE
  replicaCount: REPLICA_COUNT
  containerSpec:
    imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

接著執行類似下列的指令：

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --config=config.yaml
```

<br />

如需更多背景資訊，請參閱[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

## 後續步驟

- 瞭解如何[建立永久資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview.md.txt)來執行自訂訓練工作。
- 瞭解如何透過[建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)執行自訂訓練。