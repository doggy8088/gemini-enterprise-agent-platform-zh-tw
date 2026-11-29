---
title: "建立自己的元件"
original_title: "Build Own Components"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-own-components"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要瞭解詳情，
> 請在下列任一環境中執行「Custom training workflow with prebuilt Pipeline Components and custom components」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fpipelines%2Fgoogle_cloud_pipeline_components_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/pipelines/google_cloud_pipeline_components_model_train_upload_deploy.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/pipelines/google_cloud_pipeline_components_model_train_upload_deploy.ipynb)

## 撰寫元件以顯示 Google Cloud 主控台連結

執行元件時，除了查看正在啟動的元件工作連結外，通常也會想查看底層雲端資源的連結，例如 Vertex 批次預測工作或 Dataflow 工作。

在元件中，您可以使用特殊的 [`gcp_resource` proto](https://github.com/kubeflow/pipelines/tree/master/components/google-cloud/google_cloud_pipeline_components/proto) 參數，讓 Google Cloud 主控台在 Gemini Enterprise Agent Platform Pipelines 主控台中，提供該資源記錄與狀態的自訂檢視畫面。

### 輸出 `gcp_resource` 參數

#### 使用容器式元件

首先，您需要在元件中定義 `gcp_resource` 參數，如下列 `component.py` 檔案範例所示：

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需進一步資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    # Copyright 2023 The Kubeflow Authors. All Rights Reserved.
    #
    # Licensed under the Apache License, Version 2.0 (the "License");
    # you may not use this file except in compliance with the License.
    # You may obtain a copy of the License at
    #
    #     http://www.apache.org/licenses/LICENSE-2.0
    #
    # Unless required by applicable law or agreed to in writing, software
    # distributed under the License is distributed on an "AS IS" BASIS,
    # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
    # See the License for the specific language governing permissions and
    # limitations under the License.
    from typing import List

    from google_cloud_pipeline_components import _image
    from google_cloud_pipeline_components import _placeholders
    from kfp.dsl import container_component
    from kfp.dsl import ContainerSpec
    from kfp.dsl import OutputPath


    @container_component
    def dataflow_python(
        python_module_path: str,
        temp_location: str,
        gcp_resources: OutputPath(str),
        location: str = 'us-central1',
        requirements_file_path: str = '',
        args: List[str] = [],
        project: str = _placeholders.PROJECT_ID_PLACEHOLDER,
    ):
      # fmt: off
      """Launch a self-executing Beam Python file on Google Cloud using the
      Dataflow Runner.

      Args:
          location: Location of the Dataflow job. If not set, defaults to `'us-central1'`.
          python_module_path: The GCS path to the Python file to run.
          temp_location: A GCS path for Dataflow to stage temporary job files created during the execution of the pipeline.
          requirements_file_path: The GCS path to the pip requirements file.
          args: The list of args to pass to the Python file. Can include additional parameters for the Dataflow Runner.
          project: Project to create the Dataflow job. Defaults to the project in which the PipelineJob is run.

      Returns:
          gcp_resources: Serialized gcp_resources proto tracking the Dataflow job. For more details, see https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/proto/README.md.
      """
      # fmt: on
      return ContainerSpec(
          image=_image.GCPC_IMAGE_TAG,
          command=[
              'python3',
              '-u',
              '-m',
              'google_cloud_pipeline_components.container.v1.dataflow.dataflow_launcher',
          ],
          args=[
              '--project',
              project,
              '--location',
              location,
              '--python_module_path',
              python_module_path,
              '--temp_location',
              temp_location,
              '--requirements_file_path',
              requirements_file_path,
              '--args',
              args,
              '--gcp_resources',
              gcp_resources,
          ],
      )

<br />

接著，在容器內安裝 Google Cloud Pipeline Components 套件：

    pip install --upgrade google-cloud-pipeline-components

接著，在 Python 程式碼中，將資源定義為 `gcp_resource` 參數：

### Python

如要瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

如需進一步資訊，請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

```python
from google_cloud_pipeline_components.proto.gcp_resources_pb2 import GcpResources
from google.protobuf.json_format import MessageToJson

dataflow_resources = GcpResources()
dr = dataflow_resources.resources.add()
dr.resource_type='DataflowJob'
dr.resource_uri='https://dataflow.googleapis.com/v1b3/projects/[your-project]/locations/us-east1/jobs/[dataflow-job-id]'

with open(gcp_resources, 'w') as f:
    f.write(MessageToJson(dataflow_resources))
```

<br />

#### 使用 Python 元件

或者，您可以像回傳任何字串輸出參數一樣，回傳 `gcp_resources` 輸出參數：

    @dsl.component(
        base_image='python:3.9',
        packages_to_install=['google-cloud-pipeline-components==2.23.0'],
    )
    def launch_dataflow_component(project: str, location:str) -> NamedTuple("Outputs",  [("gcp_resources", str)]):
      # Launch the dataflow job
      dataflow_job_id = [dataflow-id]
      dataflow_resources = GcpResources()
      dr = dataflow_resources.resources.add()
      dr.resource_type='DataflowJob'
      dr.resource_uri=f'https://dataflow.googleapis.com/v1b3/projects/{project}/locations/{location}/jobs/{dataflow_job_id}'
      gcp_resources=MessageToJson(dataflow_resources)
      return gcp_resources

#### 支援的 `resource_type` 值

您可以將 `resource_type` 設定為任意字串，但只有下列類型會在 Google Cloud 主控台中顯示連結：

- BatchPredictionJob
- BigQueryJob
- CustomJob
- DataflowJob
- HyperparameterTuningJob

## 撰寫元件以取消底層資源

當管道工作取消時，預設行為是讓底層 Google Cloud 資源繼續執行，不會自動取消。如要改變這項行為，您應該為管道工作附加 [SIGTERM](https://docs.python.org/3/library/signal.html#signal.SIGTERM) 處理常式。適合附加的位置，是在可能長時間執行的工作的輪詢迴圈之前。

多個 Google Cloud Pipeline Components 已實作取消功能，包括：

- 批次預測工作
- BigQuery ML 工作
- 自訂工作
- Apache Spark 批次工作的代管服務
- 超參數調校工作

如需進一步資訊，包括說明如何附加 SIGTERM 處理常式的程式碼範例，請參閱下列 GitHub 連結：

- <https://github.com/kubeflow/pipelines/blob/google-cloud-pipeline-components-2.23.0/components/google-cloud/google_cloud_pipeline_components/container/utils/execution_context.py>
- <https://github.com/kubeflow/pipelines/blob/google-cloud-pipeline-components-2.23.0/components/google-cloud/google_cloud_pipeline_components/container/v1/gcp_launcher/job_remote_runner.py#L124>

實作 SIGTERM 處理常式時，請考量下列事項：

- 取消傳播只有在元件執行幾分鐘後才會生效。這通常是因為背景啟動工作需要先[處理](https://docs.python.org/3/library/signal.html#execution-of-python-signal-handlers)完成，Python 信號處理常式才會被呼叫。
- 部分 Google Cloud 資源可能未實作取消功能。例如，建立或刪除 Gemini Enterprise Agent Platform Endpoint 或 Model 可能會建立長時間執行的作業，該作業雖然可透過 REST API 接受取消請求，但本身並未實作取消操作。