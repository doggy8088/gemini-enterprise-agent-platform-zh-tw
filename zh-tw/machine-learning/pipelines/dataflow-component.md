---
title: "Dataflow 元件"
original_title: "Dataflow component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataflow-component"
lastmod: "2026-11-20T00:24:58+00:00"
---

Dataflow 元件可讓您將 Apache Beam 工作提交至 Dataflow 執行。在 Dataflow 中，[`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs.md.txt#Job) 資源代表一個 Dataflow 工作。

Google Cloud SDK 提供下列運算子，可建立 `Job` 資源並監控其執行：


- [`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#preview.dataflow.DataflowFlexTemplateJobOp)
- [`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp)

<br />

此外，Google Cloud SDK 還提供 [`WaitGcpResourcesOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/wait_gcp_resources.html#v1.wait_gcp_resources.WaitGcpResourcesOp) 元件，可用來降低執行 Dataflow 工作時的費用。

## `DataflowFlexTemplateJobOp`

[`DataflowFlexTemplateJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowFlexTemplateJobOp) 運算子可讓您建立 Gemini Enterprise Agent Platform Pipelines 元件，以啟動 [Dataflow Flex Template](https://docs.cloud.google.com/dataflow/docs/guides/templates/using-flex-templates.md.txt)。

在 Dataflow 中，[`LaunchFlexTemplateParameter`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.flexTemplates/launch.md.txt#LaunchFlexTemplateParameter) 資源代表要啟動的 Flex Template。此元件會建立 `LaunchFlexTemplateParameter` 資源，然後要求 Dataflow 透過啟動範本來建立工作。如果範本順利啟動，Dataflow 會傳回 [`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs.md.txt#Job) 資源。

Dataflow Flex Template 元件會在收到 Dataflow 傳回的 `Job` 資源後終止。此元件會輸出 `job_id`，做為[序列化的 `gcp_resources` proto](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/proto/README.md#usage)。您可以將這個參數傳遞給 [`WaitGcpResourcesOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/wait_gcp_resources.html#v1.wait_gcp_resources.WaitGcpResourcesOp) 元件，以等待 Dataflow 工作完成。

## `DataflowPythonJobOp`

[`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 運算子可讓您建立 Gemini Enterprise Agent Platform Pipelines 元件，透過將以 Python 為基礎的 Apache Beam 工作提交至 Dataflow 執行來準備資料。

Apache Beam 工作的 Python 程式碼會使用 Dataflow Runner 執行。當您使用 Dataflow 服務執行管道時，Runner 會將您的可執行程式碼上傳至 `python_module_path` 參數指定的位置，並將相依性上傳至 Cloud Storage 值區（由 `temp_location` 指定），然後建立一個 Dataflow 工作，在 Google Cloud 的受管資源上執行您的 Apache Beam 管道。

如要進一步瞭解 Dataflow Runner，請參閱 [Using the Dataflow Runner](https://beam.apache.org/documentation/runners/dataflow/)。

Dataflow Python 元件接受一份引數清單，這些引數會透過 Beam Runner 傳遞給您的 Apache Beam 程式碼。這些引數由 `args` 指定。例如，您可以使用這些引數設定 [`apache_beam.options.pipeline_options`](https://beam.apache.org/releases/pydoc/2.33.0/apache_beam.options.pipeline_options.html#apache_beam.options.pipeline_options.PipelineOptions)，以在執行 Dataflow 工作時指定網路、子網路、客戶管理的加密金鑰 (CMEK) 及其他選項。

## `WaitGcpResourcesOp`

Dataflow 工作通常需要很長時間才能完成。`busy-wait` 容器（啟動 Dataflow 工作並等待結果的容器）的費用可能會變得昂貴。

使用 Beam Runner 提交 Dataflow 工作後，[`DataflowPythonJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html#v1.dataflow.DataflowPythonJobOp) 元件會立即終止，並傳回 `job_id` 輸出參數，做為[序列化的 `gcp_resources` proto](https://github.com/kubeflow/pipelines/blob/master/components/google-cloud/google_cloud_pipeline_components/proto/README.md#usage)。您可以將這個參數傳遞給 `WaitGcpResourcesOp` 元件，以等待 Dataflow 工作完成。

```python
    dataflow_python_op = DataflowPythonJobOp(
        project=project_id,
        location=location,
        python_module_path=python_file_path,
        temp_location = staging_dir,
        requirements_file_path = requirements_file_path,
        args = ['--output', OUTPUT_FILE],
    )
  
    dataflow_wait_op =  WaitGcpResourcesOp(
        gcp_resources = dataflow_python_op.outputs["gcp_resources"]
    )
```

Gemini Enterprise Agent Platform Pipelines 會將 `WaitGcpResourcesOp` 最佳化為以無伺服器方式執行，費用為零。

如果 `DataflowPythonJobOp` 和 `DataflowFlexTemplateJobOp` 不符合您的需求，您也可以自行建立輸出 `gcp_resources` 參數的元件，並將其傳遞給 `WaitGcpResourcesOp` 元件。

如要進一步瞭解如何建立 `gcp_resources` 輸出參數，請參閱 [Write a component to show a Google Cloud console link](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-own-components.md.txt#show-console-link)。

## API 參考

- 如需元件參考，請參閱
  [Dataflow 元件的 Google Cloud SDK 參考](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html)。

- 如需 Dataflow 資源參考，請參閱下列 API 參考頁面：

  - [`LaunchFlexTemplateParameter`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.locations.flexTemplates/launch.md.txt#LaunchFlexTemplateParameter) 資源

  - [`Job`](https://docs.cloud.google.com/dataflow/docs/reference/rest/v1b3/projects.jobs.md.txt#Job) 資源

### 教學課程

- [開始使用 Dataflow Flex Template 元件](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/fe7d3e4b8edc137d90ec061789b879b7cc8d3854/notebooks/community/ml_ops/stage3/get_started_with_dataflow_flex_template_component.ipynb)
- [開始使用 Dataflow Python Job 元件](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/139d805c9fac45f3a663d4f4651fbca4bb0932b7/notebooks/community/ml_ops/stage3/get_started_with_dataflow_pipeline_components.ipynb)
- [指定網路與子網路](https://docs.cloud.google.com/dataflow/docs/guides/specifying-networks.md.txt#network_parameter)
- [使用客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/dataflow/docs/guides/customer-managed-encryption-keys.md.txt)

## 版本記錄與版本說明

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本說明](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。

## 技術支援聯絡資訊

如有任何問題，請聯絡
[kubeflow-pipelines-components@google.com](mailto: kubeflow-pipelines-components@google.com).
