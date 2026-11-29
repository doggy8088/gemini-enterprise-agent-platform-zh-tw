---
title: "重新執行管線工作"
original_title: "Rerun Pipeline Task"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/rerun-pipeline-task"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

您可以重新執行已完成、已取消或失敗的機器學習 (ML) 管線執行中的特定工作。發起重新執行時，您可以修改工作層級的設定，或選擇略過工作，然後根據更新後的設定建立執行。新的管線執行會保留對原始管線執行的參照，以利追蹤。如果某項工作在先前的執行中已成功，Gemini Enterprise Agent Platform Pipelines 會重複使用該工作的快取結果。否則，如果該步驟先前失敗，Agent Platform Pipelines 會在管線重新執行期間執行該步驟。

這樣一來，您就能有效率地處理 ML 管線失敗的問題，只要調整 ML 管線即可，不必重新啟動整個 ML 管線。您可以調整失敗的工作、使用不同的參數組合比較結果，或略過非必要但失敗的工作。

對於管理正式環境中複雜 ML 管線的 MLOps 實務工作者來說，重新執行管線相當實用。以下列舉幾個實用的情境：

- **處理平行處理程序中的部分失敗**：大型平行處理程序的一部分失敗時，您可以略過失敗的工作，讓管線其餘部分繼續執行。舉例來說，如果 100 項工作中有 1 項資料管線失敗，您可以略過該工作。

- **使用更新後的輸入資料重新執行工作**：如果單一工作需要使用更新後的資料重新執行，您可以重新執行該特定工作。

- **不需變更程式碼即可偵錯正式環境問題**：重新執行特定工作及其所有相依工作，不必牽涉管線程式碼的作者。

## 重新執行管線

如要重新執行管線，請使用 Agent Platform SDK for Python。

### Python

請使用下列範例，透過 `PipelineJob.rerun()` 方法，略過失敗的工作，並使用更新後的參數重新執行另一項工作，藉此重新執行管線：

<br />

```python
from google.cloud import aiplatform
from google.cloud.aiplatform.preview.pipelinejob.pipeline_jobs import (
  _PipelineJob as PipelineJob
)
from google.cloud.aiplatform_v1beta1.types.ui_pipeline_spec import RuntimeArtifact
from google.protobuf.struct_pb2 import Value
from google.cloud.aiplatform_v1beta1.types import PipelineTaskRerunConfig
aiplatform.init(project="PROJECT_ID", location="LOCATION")
job = aiplatform.PipelineJob.get(resource_name="PIPELINE_RUN_RESOURCE_NAME")
original_job_name = job.resource_name
rerun_task_id = None
skip_failed_task_id = None
task_inputs_override = PipelineTaskRerunConfig.Inputs(
    parameter_values={
      "TASK_PARAMETER_1": Value(TASK_PARAMETER_1_VALUE),
      "TASK_PARAMETER_2": Value(TASK_PARAMETER_2_VALUE)
    }
)
for task in job.task_details:
    if task.task_name == RERUN_TASK_NAME:
        rerun_task_id = task.task_id
    if task.task_name == SKIP_FAILED_TASK_NAME:
        skip_failed_task_id = task.task_id
pipeline_job.rerun(original_pipelinejob_name=original_job_name,
  pipeline_task_rerun_configs=[
    PipelineTaskRerunConfig(task_id = rerun_task_id,
      skip_task = False,
      inputs = PipelineTaskRerunConfig.Inputs(task_inputs_override)
    ),
    PipelineTaskRerunConfig(task_id = skip_failed_task_id,
      skip_task = True
    )
  ],
  parameter_values=PIPELINE_PARAMETER_VALUES,
  job_id=RERUN_PIPELINE_JOB_ID)
```

<br />

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PIPELINE_RUN_RESOURCE_NAME</var>：您要重新執行的已完成、失敗或已取消管線執行的完整資源名稱。請以下列格式輸入資源名稱 `projects/PROJECT_NUMBER/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID`，其中：

  - <var translate="no">PROJECT_NUMBER</var>：您的專案編號。您可以在 Google Cloud 控制台中找到這個專案編號。詳情請參閱[找出專案名稱、編號和 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
  - <var translate="no">PIPELINE_RUN_ID</var>：您要重新執行的管線執行的專屬 ID。此 ID 會顯示在 Google Cloud 控制台「**管線**」頁面的「**執行**」分頁中。
- <var translate="no">RERUN_TASK_NAME</var>：要使用更新後的參數重新執行的工作名稱。
- <var translate="no">SKIP_FAILED_TASK_NAME</var>：要在重新執行期間略過的失敗工作名稱。
- <var translate="no">TASK_PARAMETER_1</var> 和 <var translate="no">TASK_PARAMETER_2</var>：要在管線重新執行中覆寫的工作參數名稱。
- <var translate="no">TASK_PARAMETER_1_VALUE</var> 和 <var translate="no">TASK_PARAMETER_2_VALUE</var>：管線重新執行中 <var translate="no">TASK_PARAMETER_1</var> 和 <var translate="no">TASK_PARAMETER_2</var> 各自的新值。
- <var translate="no">PIPELINE_PARAMETER_VALUES</var>：選填。要用於管線重新執行的更新後管線執行層級參數值。
- <var translate="no">RERUN_PIPELINE_JOB_ID</var>：選填。要指派給新管線重新執行工作的專屬 ID。

<br />
