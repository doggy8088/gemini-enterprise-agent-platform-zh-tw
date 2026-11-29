---
title: "取消管線執行"
original_title: "Cancel Pipeline Runs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/cancel-pipeline-runs"
lastmod: "2026-11-20T00:25:30+00:00"
---

如果您不再需要排定或執行中的管線執行，可以取消它。
如果有多個管線執行需要取消，可以批次取消這些
管線執行。

當您開始取消管線執行時，管線執行的狀態會變更為「**取消中**」。在此狀態期間，Gemini Enterprise Agent Platform Pipelines 會取消管線中所有剩餘的工作，以及管線執行叫用的所有 Google Cloud 服務與資源。在所有這些工作、服務與資源都取消之後，管線狀態會變更為「**已取消**」。

請注意，已取消的管線執行並不會遭到刪除。您可以在取消管線執行後，選擇[刪除管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/delete-pipeline-runs.md.txt)。

## 取消管線執行

如要取消管線執行，請使用 Google Cloud 控制台、REST API 或
Agent Platform SDK for Python。

### 控制台

請按照下列指示，在 Google Cloud 控制台中取消進行中的管線執行：

1. 在 Agent Platform 區段中，前往「**管線**」頁面上的「**執行**」分頁。

   <br />


   [前往「執行」](https://console.cloud.google.com/agent-platform/pipelines/runs)
2. 在「**執行**」欄中，按一下要取消的管線執行的名稱。
3. 在顯示管線執行詳細資料的頁面上，按一下「**停止**」。這個選項僅在管線執行處於「**執行中**」狀態時才會顯示。

按一下「**停止**」之後，管線的狀態會變更為
「**取消中**」。在執行叫用的所有管線工作、Google Cloud 服務與
Google Cloud 資源都取消之後，狀態會變更為
「**已取消**」。

### REST


如要取消進行中或已排定的管線執行，請使用 [pipelineJobs.cancel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/cancel.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 提供的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">PIPELINE_RUN_ID</var>：要取消的管線執行的專屬 ID。管線執行 ID 會顯示在 Google Cloud 控制台「**管線**」頁面上的「**執行**」分頁中。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID:cancel
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用的帳戶。


執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID:cancel"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID:cancel" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 與空白回應。

### Python

使用下列範例，透過
[`PipelineJob.cancel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt#google_cloud_aiplatform_PipelineJob_cancel) 方法取消進行中或已排定的管線執行：

```python
from google.cloud import aiplatform
aiplatform.init(project=PROJECT_ID, location=LOCATION)
pipeline_job = aiplatform.PipelineJob.get(resource_name="PIPELINE_RUN_ID")
pipeline_job.cancel()
```

<br />

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 提供的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PIPELINE_RUN_ID</var>：要取消的管線執行的專屬 ID。該 ID 會顯示在 Google Cloud 控制台「**管線**」頁面上的「**執行**」分頁中。

<br />

## 批次取消多個管線執行

如要同時取消多個管線執行，請使用 REST API 或
Agent Platform SDK for Python。您可以批次取消位於相同
專案與區域中的管線執行。

### REST


如要批次取消多個進行中或已排定的管線執行，請使用 [pipelineJobs.batchCancel](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/batchCancel.md.txt)
方法傳送 `POST` 要求。


在使用任何要求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 提供的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">PIPELINE_RUN_ID_1</var>、<var translate="no">PIPELINE_RUN_ID_2</var>：要取消的管線工作的 ID。您可以在 Google Cloud 控制台「**管線**」頁面上的「**執行**」分頁中找到工作 ID。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchCancel
```


要求 JSON 主體：

```
{
  "names": [
    "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_1",
    "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_2"
  ]
}
```

如要傳送要求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchCancel"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用的帳戶。


將要求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchCancel" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.BatchCancelPipelineJobsOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-05-25T16:11:21.011113Z",
      "updateTime": "2025-05-25T16:11:21.011113Z"
    }
  }
}
```

### Python

使用下列範例，透過
[`PipelineJob.batch_cancel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt#google_cloud_aiplatform_PipelineJob_batch_cancel) 方法取消多個進行中或已排定的管線執行：

```python
from google.cloud import aiplatform_v1
from google.api_core.client_options import ClientOptions
pipeline_run_ids_to_cancel = [
  "PIPELINE_RUN_ID_1",
  "PIPELINE_RUN_ID_2",
]
client_options = ClientOptions(api_endpoint=f"LOCATION-aiplatform.googleapis.com")
pipeline_job_client = aiplatform_v1.PipelineServiceClient(client_options=client_options)
pipeline_resource_names_to_cancel = []
for run_id in pipeline_run_ids_to_cancel:
  full_resource_name = f"projects/PROJECT_NUMBER/locations/LOCATION/pipelineJobs/{run_id.strip()}"
  pipeline_resource_names_to_cancel.append(full_resource_name)
parent = f"projects/PROJECT_ID/locations/LOCATION"
pipeline_job_client.batch_cancel_pipeline_jobs(parent=parent, names=pipeline_resource_names_to_cancel)
```

<br />

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">LOCATION</var>：建立管線執行的區域。
- <var translate="no">PROJECT_NUMBER</var>：您專案的專案編號。您可以在 Google Cloud 控制台中找到這個專案編號。詳情請參閱[找出專案名稱、編號與 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PIPELINE_RUN_ID_1</var> 與 <var translate="no">PIPELINE_JOB_ID_2</var>：要取消的管線執行的專屬 ID。管線執行 ID 會顯示在 Google Cloud 控制台「**管線**」頁面上的「**執行**」分頁中。

<br />
