---
title: "設定容器設定"
original_title: "Configure container settings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-container-settings"
lastmod: "2026-11-20T00:25:09+00:00"
---

執行 Gemini Enterprise Agent Platform 無伺服器訓練時，您必須指定要讓 Gemini Enterprise Agent Platform 執行的機器學習 (ML) 程式碼。為此，請為[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)或[在預先建置容器上執行的 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)設定訓練容器設定。

如要決定要使用自訂容器還是預先建置容器，請參閱 [訓練程式碼需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt)。

本文件說明在上述任一情況下，您必須指定的 Agent Platform API 欄位。

## 在何處指定容器設定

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

## 設定容器設定

視您使用預先建置容器還是自訂容器而定，您必須在 `WorkerPoolSpec` 中指定不同的欄位。請選取符合您情境的分頁：

### 預先建置容器

1. 選取支援您計畫用於訓練的 ML 架構的[預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)。請在 [`pythonPackageSpec.executorImageUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec.FIELDS.executor_image_uri)中指定其中一個容器映像檔 URI。

2. 請在 [`pythonPackageSpec.packageUris` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec.FIELDS.package_uris)中指定您的 [Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container) 的 Cloud Storage URI。

3. 請在 [`pythonPackageSpec.pythonModule` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec.FIELDS.python_module)中指定訓練應用程式的進入點模組。

4. （選用）請在 [`pythonPackageSpec.args` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#PythonPackageSpec.FIELDS.args)中指定要傳遞給訓練應用程式進入點模組的指令列引數清單。

下列範例說明在建立 `CustomJob` 時，要在何處指定這些容器設定：

<br />

### 控制台

在 Google Cloud 控制台中，您無法直接建立 `CustomJob`。不過，您可以[建立會建立 `CustomJob` 的 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#create)。在 Google Cloud 控制台中建立 `TrainingPipeline` 時，您可以在 **Training container** 步驟的特定欄位中指定預先建置容器設定：

- `pythonPackageSpec.executorImageUri`：使用 **Model framework** 與 **Model framework version** 下拉式清單。

- `pythonPackageSpec.packageUris`：使用 **Package location** 欄位。

- `pythonPackageSpec.pythonModule`：使用 **Python module** 欄位。

- `pythonPackageSpec.args`：使用 **Arguments** 欄位。

### gcloud

```bash
gcloud ai custom-jobs create \
  --region=LOCATION \
  --display-name=JOB_NAME \
  --python-package-uris=PYTHON_PACKAGE_URIS \
  --worker-pool-spec=machine-type=MACHINE_TYPE,replica-count=REPLICA_COUNT,executor-image-uri=PYTHON_PACKAGE_EXECUTOR_IMAGE_URI,python-module=PYTHON_MODULE
```

如需更多背景資訊，請參閱[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

### 自訂容器

1. 請在 [`containerSpec.imageUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec#FIELDS.image_uri)中指定您的[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)的 Artifact Registry 或 Docker Hub URI。

2. （選用）如果您想覆寫容器中的 [`ENTRYPOINT`](https://docs.docker.com/engine/reference/builder/#entrypoint) 或 [`CMD`](https://docs.docker.com/engine/reference/builder/#cmd) 指令，請指定 [`containerSpec.command` 或 `containerSpec.args` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ContainerSpec)。這些欄位會依下列規則影響容器的執行方式：

   - **如果您兩個欄位都未指定：**容器會依照其 `ENTRYPOINT` 指令與 `CMD` 指令（如果存在）執行。請參閱 [Docker 說明文件中關於 `CMD` 與 `ENTRYPOINT` 如何互動的內容](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)。

   - **如果您只指定 `containerSpec.command`：**容器會以 `containerSpec.command` 的值取代其 `ENTRYPOINT` 指令來執行。如果容器有 `CMD` 指令，則會忽略該指令。

   - **如果您只指定 `containerSpec.args`：**容器會依照其 `ENTRYPOINT` 指令執行，並以 `containerSpec.args` 的值取代其 `CMD` 指令。

   - **如果您兩個欄位都指定：**容器會以 `containerSpec.command` 取代其 `ENTRYPOINT` 指令，並以 `containerSpec.args` 取代其 `CMD` 指令來執行。

下列範例說明在建立 `CustomJob` 時，要在何處指定其中部分容器設定：

<br />

### 控制台

在 Google Cloud 控制台中，您無法直接建立 `CustomJob`。不過，您可以[建立會建立 `CustomJob` 的 `TrainingPipeline`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job#create)。在 Google Cloud 控制台中建立 `TrainingPipeline` 時，您可以在 **Training container** 步驟的特定欄位中指定自訂容器設定：

- `containerSpec.imageUri`：使用 **Container image** 欄位。

- `containerSpec.command`：這個 API 欄位無法在 Google Cloud 控制台中設定。

- `containerSpec.args`：使用 **Arguments** 欄位。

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
              .setMachineType("n1-standard-4")
              .setAcceleratorType(AcceleratorType.NVIDIA_TESLA_T4)
              .setAcceleratorCount(1)
              .build();

[ContainerSpec](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.ContainerSpec.html) containerSpec =
[ContainerSpec](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.ContainerSpec.html).newBuilder().setImageUri(containerImageUri).build();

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
command: \[\],
args: \[\],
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
    "command": \[\],
    "args": \[\],
    },
                    }
                ]
            },
        }
        parent = f"projects/{project}/locations/{location}"
        response = client.create_custom_job(parent=parent, custom_job=custom_job)
        print("response:", response)

如需更多背景資訊，請參閱[建立 `CustomJob` 指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)。

## 後續步驟

- 瞭解如何透過[建立 `CustomJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job)執行無伺服器訓練。