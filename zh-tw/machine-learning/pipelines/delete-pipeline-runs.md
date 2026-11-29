---
title: "刪除管線執行"
original_title: "Delete pipeline runs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/delete-pipeline-runs"
lastmod: "2026-11-20T00:25:24+00:00"
---

如果專案中有失敗或已取消的管線執行，您可以將其刪除。
在一次批次刪除作業中，最多可以刪除 32 個管線執行。

當您啟動管線執行刪除作業時，管線執行的狀態會變更為 **Being deleted**。管線執行維持此狀態一小時後，Gemini Enterprise Agent Platform Pipelines 會將其排入永久刪除佇列。隨後，每日排程作業會永久移除所有排入永久刪除佇列的管線執行。

## 刪除管線執行

如要刪除管線執行，請使用 Google Cloud 控制台、REST API 或 Agent Platform SDK for Python。

### Console

請按照下列指示，從 Google Cloud 控制台刪除進行中的管線執行：

1. 在 Agent Platform 區段中，前往 **Pipelines** 頁面的 **Runs** 分頁。

   <br />


   [前往 Runs](https://console.cloud.google.com/agent-platform/pipelines/runs)
2. 勾選要刪除的已取消或失敗管線執行旁的核取方塊。
3. 按一下 **Delete**。只有當管線執行處於 **Failed** 或 **Canceled** 狀態時，才會顯示這個選項。

按一下 **Delete** 後，管線執行的狀態會變更為 **Being deleted**，之後才會永久刪除。

### REST


如要刪除進行中或已排程的管線執行，請使用 [pipelineJobs.delete](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/delete.md.txt) 方法傳送 `DELETE` 請求。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">PIPELINE_RUN_ID</var>：要刪除的管線執行的專屬 ID。管線執行 ID 會顯示在 Google Cloud 控制台 **Pipelines** 頁面的 **Runs** 分頁中。


HTTP 方法與網址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-07-25T16:23:47.201943Z",
      "updateTime": "2025-07-25T16:23:47.201943Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
```

### Python

請使用下列範例，透過 [`PipelineJob.delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt#google_cloud_aiplatform_PipelineJob_delete) 方法刪除失敗或已取消的管線執行：

```python
from google.cloud import aiplatform
aiplatform.init(project="PROJECT_ID", location="LOCATION")
pipeline_job = aiplatform.PipelineJob.get(resource_name="PIPELINE_RUN_ID")
pipeline_job.delete()
```

<br />

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PIPELINE_RUN_ID</var>：要刪除的管線執行的專屬 ID。此 ID 會顯示在 Google Cloud 控制台 **Pipelines** 頁面的 **Runs** 分頁中。

<br />

## 刪除多個管線執行

如要同時刪除多個失敗或已取消的管線執行，請使用 Google Cloud 控制台、REST API 或 Agent Platform SDK for Python。您可以批次刪除位於相同專案與區域的管線執行。

### Console

請按照下列指示，從 Google Cloud 控制台刪除多個進行中的管線執行：

1. 在 Agent Platform 區段中，前往 **Pipelines** 頁面的 **Runs** 分頁。

   <br />


   [前往 Runs](https://console.cloud.google.com/agent-platform/pipelines/runs)
2. 勾選要刪除的已取消或失敗管線執行旁的核取方塊。
3. 按一下 **Delete**。只有當所有選取的管線執行都處於 **Failed** 或 **Canceled** 狀態時，才會顯示這個選項。

按一下 **Delete** 後，選取的管線執行的狀態會變更為 **Being deleted**，之後才會永久刪除。

### REST


如要批次刪除多個進行中或已排程的管線執行，請使用 [pipelineJobs.batchDelete](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/batchDelete.md.txt) 方法傳送 `POST` 請求。


在使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行所在的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability)。
- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">PIPELINE_RUN_ID_1</var>、<var translate="no">PIPELINE_RUN_ID_2</var>：要刪除的管線工作的 ID。您可以在 Google Cloud 控制台 **Pipelines** 頁面的 **Runs** 分頁中找到工作 ID。


HTTP 方法與網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchDelete
```


請求 JSON 主體：

```
{
  "names": [
    "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_1",
    "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_2"
  ]
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI，或使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchDelete"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs:batchDelete" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "2025-05-31T16:07:12.233655Z",
      "updateTime": "2025-05-31T16:07:12.233655Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.BatchDeletePipelineJobsResponse",
    "pipelineJobs": [
      {
        "name": "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_1"
      },
      {
        "name": "projects/PROJECT_ID/locations/LOCATION/pipelineJobs/PIPELINE_RUN_ID_2"
      }
    ]
  }
}
```

### Python

請使用下列範例，透過 [`PipelineJob.batch_delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt#google_cloud_aiplatform_PipelineJob_batch_delete) 方法刪除多個進行中或已排程的管線執行：

```python
from google.cloud import aiplatform_v1
from google.api_core.client_options import ClientOptions
pipeline_run_ids_to_delete = ["PIPELINE_RUN_ID_1",
  "PIPELINE_RUN_ID_2",
]
client_options = ClientOptions(api_endpoint=f"LOCATION-aiplatform.googleapis.com")
pipeline_job_client = aiplatform_v1.PipelineServiceClient(client_options=client_options)
pipeline_resource_names_to_delete = []
for run_id in pipeline_run_ids_to_delete:
  full_resource_name = f"projects/PROJECT_NUMBER/locations/LOCATION/pipelineJobs/{run_id}"
  pipeline_resource_names_to_delete.append(full_resource_name)
parent = f"projects/PROJECT_ID/locations/LOCATION"
pipeline_job_client.batch_delete_pipeline_jobs(
  parent=parent,
  names=pipeline_resource_names_to_delete
)
```

<br />

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的專案 ID。
- <var translate="no">PROJECT_ID</var>：包含管線執行的 Google Cloud 專案。
- <var translate="no">PROJECT_NUMBER</var>：您專案的專案編號。您可以在 Google Cloud 控制台中找到這個專案編號。如需更多資訊，請參閱 [找出專案名稱、編號和 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifying_projects)。
- <var translate="no">PIPELINE_RUN_ID_1</var>、<var translate="no">PIPELINE_RUN_ID_2</var>：要刪除的管線工作的 ID。管線執行 ID 會顯示在 Google Cloud 控制台 **Pipelines** 頁面的 **Runs** 分頁中。

<br />
