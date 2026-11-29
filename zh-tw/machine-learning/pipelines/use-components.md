---
title: "使用元件"
original_title: "Use components"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/use-components"
lastmod: "2026-11-20T00:25:24+00:00"
---

使用 Google Cloud Pipeline Components (GCPC) 時，您可以運用下列 Gemini Enterprise Agent Platform 與 Google Cloud 功能，保護您的元件與成品。

## 為元件指定服務帳戶

使用元件時，您可以選擇性地指定服務帳戶。您的元件會以該服務帳戶的權限啟動並執行。例如，您可以使用下列程式碼指定 `ModelDeploy` 元件的服務帳戶：

```python
model_deploy_op = ModelDeployOp(model=training_job_run_op.outputs["model"],
    endpoint=endpoint_op.outputs["endpoint"],
    automatic_resources_min_replica_count=1,
    automatic_resources_max_replica_count=1,
    service_account="SERVICE_ACCOUNT_ID@PROJECT_ID.iam.gserviceaccount.com")
```

請替換下列項目：

- <var translate="no">SERVICE_ACCOUNT_ID</var>：服務帳戶的 ID。
- <var translate="no">PROJECT_ID</var>：專案的 ID。

進一步瞭解[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)與[設定服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)，以搭配 Gemini Enterprise Agent Platform Pipelines 使用。

## 使用 VPC Service Controls 防止資料外洩

[VPC Service Controls](https://docs.cloud.google.com/vpc-service-controls/docs/overview.md.txt) 有助於降低 Gemini Enterprise Agent Platform Pipelines 資料外洩的風險。當您使用 VPC Service Controls 建立服務範圍時，Gemini Enterprise Agent Platform Pipelines 與 Google Cloud Pipeline Components 所建立的資源與資料會自動受到保護。例如，當您使用 VPC Service Controls 保護管線時，下列成品無法離開您的服務範圍：

- AutoML 模型的訓練資料
- 您建立的模型
- 批次預測請求的結果

進一步瞭解 [Gemini Enterprise Agent Platform 搭配 VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。

## 設定 VPC Network Peering

您可以提供額外參數，設定 Google Cloud Pipeline Components 與 Virtual Private Cloud 對等互連。例如，您可以使用下列程式碼為 `EndpointCreate` 元件指定 VPC 網路：

```python
endpoint_create_op = EndpointCreateOp(
    project="PROJECT_ID",
    location="REGION",
    display_name="endpoint-display-name",
    network="NETWORK")
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：專案的 ID。
- <var translate="no">REGION</var>：您使用 Gemini Enterprise Agent Platform 的區域。
- <var translate="no">NETWORK</var>：VPC 網路，例如 `"projects/12345/global/networks/myVPC"`。

進一步瞭解 [Gemini Enterprise Agent Platform 中的 VPC Network Peering](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)。

## 使用客戶管理的加密金鑰 (CMEK)

根據預設，Google Cloud 會使用 Google 管理的加密金鑰，自動[加密靜態資料](https://docs.cloud.google.com/docs/security/encryption/default-encryption)。如果您對於保護資料的金鑰有特定的法規遵循或監管要求，可以為資源使用客戶管理的加密金鑰 (CMEK)。開始使用客戶管理的加密金鑰之前，請先瞭解 [在 Gemini Enterprise Agent Platform 上使用 CMEK 的優點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#benefits)與[目前支援 CMEK 的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#resource-list)。

### 使用 CMEK 設定元件

在 [Cloud Key Management Service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#configure-cmek) 中建立金鑰環與金鑰，並授予 Gemini Enterprise Agent Platform 金鑰的加密與解密權限後，您可以將金鑰指定為其中一個建立參數，藉此建立支援 CMEK 的新元件。例如，您可以使用下列程式碼為 `ModelBatchPredict` 元件指定金鑰：

```python
model_batch_predict_op = ModelBatchPredictOp(project="PROJECT_ID",
    model=model_upload_op.outputs["model"],
    encryption_spec_key_name="projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME")
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">LOCATION_ID</var>：有效的位置或區域識別碼，例如 `us-central1`。
- <var translate="no">KEY_RING_NAME</var>：CMEK 金鑰環的名稱。如需進一步瞭解金鑰環，請參閱 [Cloud KMS 資源](https://docs.cloud.google.com/kms/docs/resource-hierarchy.md.txt#key_rings)。
- <var translate="no">KEY_NAME</var>：CMEK 金鑰名稱。

**注意：**並非 Gemini Enterprise Agent Platform 元件的 Google Cloud 元件可能需要額外權限。例如，BigQuery 元件可能需要[加密與解密權限](https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption.md.txt#grant_permission)。此外，CMEK 金鑰的位置必須與元件的位置相同。例如，如果 BigQuery 元件從位於[多區域 US 位置](https://docs.cloud.google.com/bigquery/docs/locations.md.txt#multi-regional_locations)的資料集載入資料，CMEK 金鑰也必須位於多區域 US 位置。

## 在元件中使用或產生成品

Google Cloud SDK 定義了一組 [ML 中繼資料成品類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/artifact-types.md.txt)，做為元件的輸入與輸出。部分 Google Cloud Pipeline Components 會將這些成品做為輸入使用，或將其做為輸出產生。

本頁說明如何使用與產生這些成品。

### 使用 ML 成品

#### 在元件 YAML 中使用成品

成品的中繼資料可以做為元件的輸入。如要準備成品做為輸入使用，您必須將其擷取出來，並放入元件 YAML 檔案中。

例如，[`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model.html#v1.model.ModelUploadOp) 元件會產生 `google.VertexModel` 成品，可由 [`ModelDeployOp`](https://github.com/kubeflow/pipelines/blob/google-cloud-pipeline-components-0.1.9/components/google-cloud/google_cloud_pipeline_components/aiplatform/endpoint/deploy_model/component.yaml#L137) 元件使用。請在元件 YAML 檔案中使用下列程式碼，從輸入（參照）中擷取 Gemini Enterprise Agent Platform `Model` 資源：

```
"model": "',"{{$.inputs.artifacts['model'].metadata['resourceName']}}", '"'
```

如需成品中繼資料的完整結構描述，請參閱 Kubeflow GitHub 存放區中的 [`artifact_types.py` 檔案](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/types/artifact_types.py)。

#### 在輕量 Python 元件中使用成品

<br />

```python
from kfp.dsl import Artifact, Input

@dsl.component
def classification_model_eval_metrics(
    project: str,
    location: str,  # "us-central1",
    model: Input[Artifact],
) :
   # Consumes the `resourceName` metadata
   model_resource_path = model.metadata["resourceName"]
```

如需瞭解如何使用 Vertex ML Metadata 成品類型的範例，請參閱[使用表格資料與 Agent Platform AutoML 訓練分類模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/automl_tabular_classification_beans.ipynb)。

### 建立 ML 成品

下列程式碼範例說明如何建立 GCPC 元件可接受做為輸入的 Vertex ML Metadata 成品。

#### 使用匯入器節點

下列範例會建立 Importer 節點，將新的成品項目註冊到 Vertex ML Metadata。匯入器節點會將成品的 URI 與中繼資料做為基本型別，封裝成成品。

    from google_cloud_pipeline_components import v1
    from google_cloud_pipeline_components.types import artifact_types
    from kfp.components import importer_node
    from kfp import dsl

    @dsl.pipeline(name=_PIPELINE_NAME)
    def pipeline():
      # Using importer and UnmanagedContainerModel artifact for model upload
      # component.
      importer_spec = importer_node.importer(
          artifact_uri='gs://managed-pipeline-gcpc-e2e-test/automl-tabular/model',
          artifact_class=artifact_types.UnmanagedContainerModel,
          metadata={
              'containerSpec': {
                  'imageUri':
                      'us-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server:prod'
              }
          })

      # Consuming the UnmanagedContainerModel artifact for the previous step
      model_upload_with_artifact_op = v1.model.ModelUploadOp(
          project=_GCP_PROJECT_ID,
          location=_GCP_REGION,
          display_name=_MODEL_DISPLAY_NAME,
          unmanaged_container_model=importer_spec.outputs['artifact'])

#### 使用以 Python 函式為基礎的元件

下列範例說明如何直接從 Python 元件輸出 Vertex ML Metadata 成品。

    from google_cloud_pipeline_components import v1
    from kfp.components import importer_node
    from kfp import dsl

    @dsl.component(
        base_image='python:3.9',
        packages_to_install=['google-cloud-aiplatform'],
    )
    # Note currently KFP SDK doesn't support outputting artifacts in `google` namespace.
    # Use the base type dsl.Artifact instead.
    def return_unmanaged_model(model: dsl.Output[dsl.Artifact]):
      model.metadata['containerSpec'] = {
          'imageUri':
              'us-docker.pkg.dev/vertex-ai/automl-tabular/prediction-server:prod'
      }
      model.uri = f'gs://automl-tabular-pipeline/automl-tabular/model'

    @dsl.pipeline(name=_PIPELINE_NAME)
    def pipeline():

      unmanaged_model_op = return_unmanaged_model()

      # Consuming the UnmanagedContainerModel artifact for the previous step
      model_upload_with_artifact_op = v1.model.ModelUploadOp(
          project=_GCP_PROJECT_ID,
          location=_GCP_REGION,
          display_name=_MODEL_DISPLAY_NAME,
          unmanaged_container_model=unmanaged_model_op.outputs['model'])

#### 使用自有的容器式元件

下列範例說明如何使用 [`artifact_types.py`](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/types/artifact_types.py) 公用程式類別，從容器式元件產生 [`VertexBatchPredictionJob`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/artifact_types.html#google_cloud_pipeline_components.types.artifact_types.VertexBatchPredictionJob) 成品做為輸出。

    bp_job_artifact = VertexBatchPredictionJob(
        'batchpredictionjob', vertex_uri_prefix + get_job_response.name,
        get_job_response.name, get_job_response.output_info.bigquery_output_table,
        get_job_response.output_info.bigquery_output_dataset,
        get_job_response.output_info.gcs_output_directory)

        output_artifacts = executor_input_json.get('outputs', {}).get('artifacts', {})
        executor_output['artifacts'] = bp_job_artifact.to_executor_output_artifact(output_artifacts[bp_job_artifact.name])
