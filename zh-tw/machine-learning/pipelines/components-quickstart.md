---
title: "元件快速入門"
original_title: "Components Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-quickstart"
lastmod: "2026-11-20T00:25:38+00:00"
---

本快速入門指南將引導您安裝
Google Cloud Pipeline Components (GCPC) SDK。

## 安裝最新版本

使用下列指令，從 Python
Package Index (PyPI) 安裝 Google Cloud SDK：

```python
pip install --upgrade google-cloud-pipeline-components
```

## 使用 Google Cloud SDK 匯入預先建立的元件

安裝 Google Cloud SDK 之後，您可以使用它來匯入
預先建立的元件。

如需瞭解支援元件的 SDK 參考資訊，請參閱
[Google Cloud SDK 文件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/index.html)。

舉例來說，您可以使用下列程式碼，在管線中匯入並使用
[Dataflow 元件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/dataflow.html)。

```python
from google_cloud_pipeline_components.v1.dataflow import DataflowPythonJobOp
from kfp import dsl

@dsl.pipeline(
    name=PIPELINE_NAME,
    description='Dataflow launch python pipeline'
)
def pipeline(
    python_file_path:str = 'gs://ml-pipeline-playground/samples/dataflow/wc/wc.py',
    project_id:str = PROJECT_ID,
    location:str = LOCATION,
    staging_dir:str = PIPELINE_ROOT,
    requirements_file_path:str = 'gs://ml-pipeline-playground/samples/dataflow/wc/requirements.txt',
):
    dataflow_python_op = DataflowPythonJobOp(
        project=project_id,
        location=location,
        python_module_path=python_file_path,
        temp_location = staging_dir,
        requirements_file_path = requirements_file_path,
        args = ['--output', OUTPUT_FILE],
    )
```

## 後續步驟

- 參閱 [Google Cloud Pipeline Components 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)。
- 查看所有[使用 `google_cloud_pipeline_components`
  SDK 的教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/notebooks)。
- 開始使用 [Dataflow 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/dataflow-component.md.txt)。
