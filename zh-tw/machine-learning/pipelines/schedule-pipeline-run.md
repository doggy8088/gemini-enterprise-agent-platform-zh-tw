---
title: "排定管線執行"
original_title: "Schedule Pipeline Run"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run"
lastmod: "2026-11-20T00:25:09+00:00"
---

您可以使用排程器 API，在 Gemini Enterprise Agent Platform 中排定一次性或定期執行的管線執行，藉此在專案中實作持續訓練。

建立排程後，排程可能處於下列其中一種狀態：

- `ACTIVE`：有效的排程會根據使用 cron 排程運算式設定的頻率，持續建立管線執行。排程會在開始時間生效，並維持該狀態，直到指定的結束時間或您暫停排程為止。

- `PAUSED`：已暫停的排程不會建立管線執行。您可以繼續已暫停的排程，使其再次生效。繼續已暫停的排程時，您可以使用 `catch_up` 參數，指定是否需要盡早重新排定並提交略過的執行 (如果排程當時處於有效狀態，原本會排定的執行)。

- `COMPLETED`：已完成的排程不再建立新的管線執行。排程會根據指定的結束時間完成。

您可以使用排程器 API 執行下列操作：

- [建立排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#create-a-schedule)

- [列出排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#list-schedules)

- [擷取排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#retrieve-schedule)

- [暫停排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#pause-schedule)

- [更新排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#update-schedule)

- [繼續排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#resume-schedule)

- [刪除排程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/schedule-pipeline-run.md.txt#delete-schedule)

## 開始之前

使用排程器 API 排定管線執行之前，請按照下列指示，在 Google Cloud 控制台中設定 Google Cloud 專案和開發環境。

1. 將下列至少其中一項 IAM 權限授予要使用排程器 API 的使用者或服務帳戶：

   - `roles/aiplatform.admin`
   - `roles/aiplatform.user`
2. 建構並編譯管線。詳情請參閱[建構管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline.md.txt)。

## 建立排程

您可以建立一次性或定期執行的排程。

### 控制台

請按照下列指示，使用 Google Cloud 控制台建立排程。如果專案和區域已有排程，請按照[建立管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt#create_a_pipeline_run)中的指示操作。

<br />

請按照下列指示建立管線排程：

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往「**管線**」頁面上的「**排程**」分頁。

   [前往「排程」](https://console.cloud.google.com/agent-platform/pipelines/schedules)
2. 按一下「**建立排定的執行**」，開啟「**建立管線執行**」窗格。

3. 選取下列其中一個選項，指定下列「**執行詳細資料**」：

   - 如要根據現有管線範本建立管線執行，請按一下「**從現有管線中選取**」，並輸入下列詳細資料：

     1. 選取包含管線或元件定義檔案的「**存放區**」。

     2. 選取「**管線或元件**」和「**版本**」。

   - 如要上傳已編譯的管線定義，請按一下「**上傳檔案**」，並輸入下列詳細資料：

     1. 按一下「**瀏覽**」，開啟檔案選取器。前往要執行的已編譯管線 YAML 檔案，選取管線，然後按一下「**開啟**」。

     2. 「**管線或元件名稱**」預設會顯示管線定義中指定的名稱。您可以視需要指定不同的管線名稱。

   - 如要從 Cloud Storage 匯入管線定義檔案，請按一下「**從 Cloud Storage 匯入**」，並輸入下列詳細資料：

     1. 按一下「**瀏覽**」，前往包含管線定義物件的 Cloud Storage 值區，選取檔案，然後按一下「**選取**」。

     2. 指定「**管線或元件名稱**」。

4. 指定「**執行名稱**」，以便專屬識別管線執行。

5. 依下列方式指定「**執行排程**」：

   1. 選取「**定期**」。

   2. 在「**開始時間**」下方，指定排程生效的時間。

      - 如要將首次執行排定在建立排程後立即發生，請選取「**立即**」。

      - 如要將首次執行排定在特定時間和日期發生，請選取「**於**」。

   3. 在「**頻率**」欄位中，使用以 [unix-cron](https://man7.org/linux/man-pages/man5/crontab.5.html) 為基礎的 cron 排程運算式，指定排定及執行管線執行的頻率。

   4. 在「**結束**」下方，指定排程結束的時間。

      - 如要表示排程會無限期地建立管線執行，請選取「**永不**」。

      - 如要表示排程會在特定日期和時間結束，請選取「**於**」，並指定排程的結束日期和時間。

6. 選填：如要指定自訂服務帳戶、客戶管理的加密金鑰 (CMEK) 或對等互連 VPC 網路，請按一下「**進階選項**」，並指定服務帳戶、CMEK 或對等互連 VPC 網路名稱。

7. 按一下「**繼續**」，並指定管線的「**執行階段設定**」。

8. 按一下「**提交**」，建立管線執行排程。


### REST


如要建立管線執行排程，請使用 [projects.locations.schedules.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/create.md.txt) 方法傳送 POST 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要執行管線的 Google Cloud 專案。
- <var translate="no">DISPLAY_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。
- <var translate="no">START_TIME</var>：可排定首次執行的起始時間戳記，例如 `2045-07-26T00:00:00Z`。如果您未指定這個參數，系統會使用建立排程的日期和時間所對應的時間戳記做為預設值。
- <var translate="no">END_TIME</var>：此時間戳記之後不再排定管線執行。達到 <var translate="no">END_TIME</var> 後，排程的狀態會變更為 `COMPLETED`。如果您未指定這個參數，排程會無限期地繼續執行新的管線工作，直到您暫停或刪除排程為止。
- <var translate="no">CRON_EXPRESSION</var>：代表排定及執行管線執行頻率的 cron 排程運算式。詳情請參閱 [cron](https://en.wikipedia.org/wiki/Cron)。
- <var translate="no">MAX_CONCURRENT_RUN_COUNT</var>：排程的並行執行數量上限。
- <var translate="no">API_REQUEST_TEMPLATE</var>：`PipelineService.CreatePipelineJob` API 請求範本，用於執行排定的管線執行。如要進一步瞭解 API 請求範本中的參數，請參閱 [`pipelineJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt) 的文件。請注意，您無法在這個範本中指定 `pipelineJobId` 參數，因為排程器 API 不支援這個參數。按一下這裡查看 API 請求範本範例，其中 `gs://gcs_directory` 是管線輸出成品的 Cloud Storage 值區。

  ```
  {
    "parent":"projects//locations/us-central1",
    "pipelineJob": {
      "displayName": "hello-world",
      "pipelineSpec": {
        "deploymentConfig": {
          "@type": "type.googleapis.com/ml_pipelines.PipelineDeploymentConfig",
          "executors": {
            "HelloWorld_executor": {
              "container": {
                "command": ["sleep", "1"],
                "image": "google/cloud-sdk:latest"
              }
            }
          }
        },
        "pipelineInfo": {
          "name": "hello-world"
        },
        "root": {
          "dag": {
            "tasks": {
              "task-test-hello-world": {
                "taskInfo": {"name": "HelloWorld"},
                "componentRef": {"name": "HelloWorld"},
                "cachingOptions": {}
              }
            }
          }
        },
        "components": {
          "HelloWorld": {
            "executorLabel": "HelloWorld_executor"
          }
        },
        "schemaVersion": "2.0.0"
      },
      "runtimeConfig": {
        "gcsOutputDirectory": "gs://gcs_directory"
      }
    }
  }
        
  ```


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules
```


請求 JSON 主體：

```
{
  "display_name":"DISPLAY_NAME",
  "start_time": "START_TIME",
  "end_time": "END_TIME",
  "cron": "CRON_EXPRESSION",
  "max_concurrent_run_count": "MAX_CONCURRENT_RUN_COUNT",
  "create_pipeline_job_request": API_REQUEST_TEMPLATE
}

```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容。您可以使用回應中的 <var translate="no">SCHEDULE_ID</var> 擷取、暫停、繼續或刪除排程。<var translate="no">PIPELINE_JOB_CREATION_REQUEST</var> 代表建立管線工作的 API 請求。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID",
  "displayName": "DISPLAY_NAME",
  "startTime": "START_TIME",
  "state": "ACTIVE",
  "createTime": "2025-01-01T00:00:00.000000Z",
  "nextRunTime": "2045-08-01T00:00:00Z",
  "cron": "CRON_EXPRESSION",
  "maxConcurrentRunCount": "MAX_CONCURRENT_RUN_COUNT",
  "createPipelineJobRequest": PIPELINE_JOB_CREATION_REQUEST
}
```

### Python

您可以透過下列方式建立管線執行排程：

<br />

- 根據 `PipelineJob`，使用 `PipelineJob.create_schedule` 方法建立排程。

- 使用 `PipelineJobSchedule.create` 方法建立排程。

建立管線執行排程時，您也可以傳遞 KFP SDK 支援的下列預留位置做為輸入：

- `{{$.pipeline_job_name_placeholder}}`

- `{{$.pipeline_job_resource_name_placeholder}}`

- `{{$.pipeline_job_id_placeholder}}`

- `{{$.pipeline_task_name_placeholder}}`

- `{{$.pipeline_task_id_placeholder}}`

- `{{$.pipeline_job_create_time_utc_placeholder}}`

- `{{$.pipeline_job_schedule_time_utc_placeholder}}`

- `{{$.pipeline_root_placeholder}}`

詳情請參閱[特殊輸入類型](https://www.kubeflow.org/docs/components/pipelines/v2/pipelines/pipeline-basics/#special-input-types)（位於 [Kubeflow Pipelines v2 文件](https://www.kubeflow.org/docs/components/pipelines/v2/introduction/)中）。

### 使用 `PipelineJob` 建立排程

請使用下列範例，透過 `PipelineJob.create_schedule` 方法排定管線執行：

```python
from google.cloud import aiplatform

pipeline_job = aiplatform.PipelineJob(
  template_path="COMPILED_PIPELINE_PATH",
  pipeline_root="PIPELINE_ROOT_PATH",
  display_name="DISPLAY_NAME",
)

pipeline_job_schedule = pipeline_job.create_schedule(
  display_name="SCHEDULE_NAME",
  cron="TZ=CRON",
  max_concurrent_run_count=MAX_CONCURRENT_RUN_COUNT,
  max_run_count=MAX_RUN_COUNT,
)

```

- <var translate="no">COMPILED_PIPELINE_PATH</var>：已編譯管線 YAML 檔案的路徑。可以是本機路徑或 Cloud Storage URI。

  選填：如要指定範本的特定版本，請以下列任一格式，在路徑中加入版本標記：
  - `COMPILED_PIPELINE_PATH:TAG`，其中 <var translate="no">TAG</var> 是版本標記。

  - `COMPILED_PIPELINE_PATH@SHA256_TAG`，其中 <var translate="no">SHA256_TAG</var> 是管線版本的 `sha256` 雜湊值。

- <var translate="no">PIPELINE_ROOT_PATH</var>：(*optional*) 如要覆寫管線定義中指定的管線根路徑，請指定管線工作可以存取的路徑，例如 Cloud Storage 值區 URI。

- <var translate="no">DISPLAY_NAME</var>：管線的名稱。這個名稱會顯示在 Google Cloud 控制台中。

- <var translate="no">SCHEDULE_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。

- <var translate="no">CRON</var>：代表排定及執行管線執行頻率的 cron 排程運算式。詳情請參閱 [Cron](https://en.wikipedia.org/wiki/Cron)。

- <var translate="no">MAX_CONCURRENT_RUN_COUNT</var>：排程的並行執行數量上限。

- <var translate="no">MAX_RUN_COUNT</var>：排程建立的管線執行數量上限，達到上限後排程即完成。

### 使用 `PipelineJobSchedule.create` 建立排程

請使用下列範例，透過 `PipelineJobSchedule.create` 方法排定管線執行：

```python
from google.cloud import aiplatform

pipeline_job = aiplatform.PipelineJob(
  template_path="COMPILED_PIPELINE_PATH",
  pipeline_root="PIPELINE_ROOT_PATH",
  display_name="DISPLAY_NAME",
)

pipeline_job_schedule = aiplatform.PipelineJobSchedule(
  pipeline_job=pipeline_job,
  display_name="SCHEDULE_NAME"
)

pipeline_job_schedule.create(
  cron="TZ=CRON",
  max_concurrent_run_count=MAX_CONCURRENT_RUN_COUNT,
  max_run_count=MAX_RUN_COUNT,
)

```

- <var translate="no">COMPILED_PIPELINE_PATH</var>：已編譯管線 YAML 檔案的路徑。可以是本機路徑或 Cloud Storage URI。

  選填：如要指定範本的特定版本，請以下列任一格式，在路徑中加入版本標記：
  - <var translate="no">COMPILED_PIPELINE_PATH</var>：<var translate="no">TAG</var>，其中 <var translate="no">TAG</var>
    是版本標記。

  - <var translate="no">COMPILED_PIPELINE_PATH</var>@<var translate="no">SHA256_TAG</var>，其中 <var translate="no">SHA256_TAG</var> 是管線版本的 sha256 雜湊值。

- <var translate="no">PIPELINE_ROOT_PATH</var>：(*optional*) 如要覆寫管線定義中指定的管線根路徑，請指定管線工作可以存取的路徑，例如 Cloud Storage 值區 URI。

- <var translate="no">DISPLAY_NAME</var>：管線的名稱。這個名稱會顯示在 Google Cloud 控制台中。

- <var translate="no">SCHEDULE_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。

- <var translate="no">CRON</var>：代表排定及執行管線執行頻率的 cron 排程運算式。詳情請參閱 [Cron](https://en.wikipedia.org/wiki/Cron)。

- <var translate="no">MAX_CONCURRENT_RUN_COUNT</var>：排程的並行執行數量上限。

- <var translate="no">MAX_RUN_COUNT</var>：排程建立的管線執行數量上限，達到上限後排程即完成。

<br />

## 列出排程

您可以查看為 Google Cloud 專案建立的管線排程清單。

### 控制台

您可以在所選區域的 Google Cloud 控制台「**排程**」分頁中，查看管線排程清單。

<br />

如要查看管線排程清單，請在 Google Cloud 控制台中，於 Agent Platform 區段前往「**管線**」頁面上的「**排程**」分頁。

[前往「排程」](https://console.cloud.google.com/agent-platform/pipelines/schedules)

### REST


如要列出專案中的管線執行排程，請使用 [projects.locations.schedules.list](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/list.md.txt) 方法傳送 GET 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要執行管線的 Google Cloud 專案。
- <var translate="no">FILTER</var>：(*optional*) 用來篩選排程清單的運算式。詳情請參閱 ...
- <var translate="no">PAGE_SIZE</var>：(*optional*) 每頁要列出的排程數量。
- <var translate="no">PAGE_TOKEN</var>：(*optional* ) 標準清單頁面 token，通常是透過先前的 `ScheduleService.ListSchedules[]` 呼叫取得 ` ListSchedulesResponse.next_page_token[]`。
- <var translate="no">ORDER_BY</var>：(*optional*) 以半形逗號分隔的欄位清單，表示回應中排程的排序順序。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules?FILTER&PAGE_SIZE&PAGE_TOKEN&ORDER_BY
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules?FILTER&PAGE_SIZE&PAGE_TOKEN&ORDER_BY"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules?FILTER&PAGE_SIZE&PAGE_TOKEN&ORDER_BY" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容：

```
{
  "schedules": [
    SCHEDULE_ENTITY_OBJECT_1,
    SCHEDULE_ENTITY_OBJECT_2,
    ...
  ],
}
```

### Python

請使用下列範例，以建立時間遞減順序列出專案中的所有排程：

<br />

```python
from google.cloud import aiplatform

aiplatform.PipelineJobSchedule.list(
  filter='display_name="DISPLAY_NAME"',
  order_by='create_time desc'
)

```

<var translate="no">DISPLAY_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。

<br />

## 擷取排程

您可以使用排程 ID 擷取管線執行排程。

### REST


如要擷取管線執行排程，請使用 [projects.locations.schedules.get](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/get.md.txt) 方法和排程 ID 傳送 GET 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要執行管線的 Google Cloud 專案。
- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容。<var translate="no">PIPELINE_JOB_CREATION_REQUEST</var> 代表建立管線工作的 API 請求。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID",
  "displayName": "schedule_display_name",
  "startTime": "2045-07-26T06:59:59Z",
  "state": "ACTIVE",
  "createTime": "20xx-01-01T00:00:00.000000Z",
  "nextRunTime": "2045-08-01T00:00:00Z",
  "cron": "TZ=America/New_York 0 0 1 * *",
  "maxConcurrentRunCount": "10",
  "createPipelineJobRequest": PIPELINE_JOB_CREATION_REQUEST
}
```

### Python

請使用下列範例，透過排程 ID 擷取管線執行排程：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)
```

<var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。

<br />

## 暫停排程

您可以指定排程 ID，暫停有效的管線排程。暫停排程時，排程的狀態會從 `ACTIVE` 變更為 `PAUSED`。

### 控制台

您可以暫停目前有效的管線執行排程。

<br />

請按照下列指示暫停排程：

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往「**管線**」頁面上的「**排程**」分頁。

   [前往「排程」](https://console.cloud.google.com/agent-platform/pipelines/schedules)
2. 前往與要暫停的排程同一列的選項選單，然後按一下「**暫停**」。您可以暫停「**狀態**」欄顯示「**有效**」的任何排程。  

### REST


如要在專案中暫停管線執行排程，請使用 [projects.locations.schedules.pause](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/pause.md.txt) 方法傳送 POST 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行排程目前有效的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：管線執行排程目前有效的 Google Cloud 專案。
- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:pause
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:pause"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:pause" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 和空白回應。

<br />


### Python

請使用下列範例暫停管線執行排程：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)

pipeline_job_schedule.pause()
```

<var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。

<br />

## 更新排程

您可以更新已為 Google Cloud 專案建立的現有管線排程。

更新排程類似於刪除並重新建立排程。更新排程時，系統會根據更新後排程的頻率排定新的執行，不再根據舊排程建立新的執行，任何已排入佇列的執行都會遭到捨棄。舊排程已建立的管線執行不會暫停或取消。

### REST


如要在專案中更新管線執行排程，請使用 [projects.locations.schedules.patch](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/patch.md.txt) 方法傳送 PATCH 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要執行管線的 Google Cloud 專案。
- <var translate="no">DISPLAY_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。
- <var translate="no">MAX_CONCURRENT_RUN_COUNT</var>：排程的並行執行數量上限。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID?updateMask=display_name,max_run_count -d '{"display_name":"DISPLAY_NAME", "max_concurrent_run_count": MAX_CONCURRENT_RUN_COUNT}'
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID?updateMask=display_name,max_run_count -d '{"display_name":"DISPLAY_NAME", "max_concurrent_run_count": MAX_CONCURRENT_RUN_COUNT}'"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID?updateMask=display_name,max_run_count -d '{"display_name":"DISPLAY_NAME", "max_concurrent_run_count": MAX_CONCURRENT_RUN_COUNT}'" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容。系統會根據更新內容重新計算 <var translate="no">NEXT_RUN_TIME</var>。更新排程時，<var translate="no">START_TIME</var> 維持不變。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID",
  "displayName": "DISPLAY_NAME",
  "startTime": "START_TIME",
  "state": "ACTIVE",
  "createTime": "2025-01-01T00:00:00.000000Z",
  "nextRunTime": NEXT_RUN_TIME,
  "maxConcurrentRunCount": "MAX_CONCURRENT_RUN_COUNT",
}
```

### Python

請使用下列範例，透過 `PipelineJobSchedule.update` 方法排定管線執行：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)

pipeline_job_schedule.update(
  display_name='DISPLAY_NAME',
  max_concurrent_run_count=MAX_CONCURRENT_RUN_COUNT,
)

```

- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。
- <var translate="no">DISPLAY_NAME</var>：管線排程的名稱。名稱長度上限為 128 個 UTF-8 字元。
- <var translate="no">MAX_CONCURRENT_RUN_COUNT</var>：排程的並行執行數量上限。

<br />

## 繼續排程

您可以指定排程 ID，繼續已暫停的管線排程。繼續排程時，排程的狀態會從 `PAUSED` 變更為 `ACTIVE`。

### 控制台

您可以繼續目前已暫停的管線執行排程。

<br />

請按照下列指示繼續排程：

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往「**管線**」頁面上的「**排程**」分頁。

   [前往「排程」](https://console.cloud.google.com/agent-platform/pipelines/schedules)
2. 前往與要繼續的排程同一列的選項選單，然後按一下「**繼續**」。您可以繼續「**狀態**」欄顯示「**已暫停**」的任何排程。  

### REST


如要在專案中繼續管線執行排程，請使用 [projects.locations.schedules.resume](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/resume.md.txt) 方法傳送 POST 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：管線執行排程目前已暫停的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：管線執行排程目前已暫停的 Google Cloud 專案。
- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。
- <var translate="no">CATCH_UP</var>：(*Optional* ) 指定已暫停的排程是否應補齊略過的管線執行。如要補齊並重新排定略過的管線執行，請輸入下列內容：  
  `{ "catch_up":true }` 這個參數預設設為 \`false\`。


HTTP 方法和網址：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:resume -d 'CATCH_UP'
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:resume -d 'CATCH_UP'"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID:resume -d 'CATCH_UP'" | Select-Object -Expand Content
```

您應該會收到成功的狀態碼 (2xx) 和空白回應。

### Python

請使用下列範例，繼續已暫停的管線執行排程：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)

pipeline_job_schedule.resume(catch_up=CATCH_UP)
```

- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。
- <var translate="no">CATCH_UP</var>：(*Optional* ) 指定已暫停的排程是否應補齊略過的管線執行。如要補齊並重新排定略過的管線執行，請輸入下列內容：  
  `{ "catch_up":true }`

<br />

## 刪除排程

您可以指定排程 ID，刪除管線排程。

### 控制台

無論管線執行排程處於何種狀態，您都可以刪除它。

<br />

請按照下列指示刪除排程：

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往「**管線**」頁面上的「**排程**」分頁。

   [前往「排程」](https://console.cloud.google.com/agent-platform/pipelines/schedules)
2. 前往與要刪除的排程同一列的選項選單，然後按一下「**刪除**」。

3. 如要確認刪除，請按一下「**刪除**」。

### REST


如要在專案中刪除管線執行排程，請使用 [projects.locations.schedules.delete](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules/delete.md.txt) 方法傳送 DELETE 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要刪除管線排程的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要刪除排程的 Google Cloud 專案。
- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。


HTTP 方法和網址：

```
DELETE https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method DELETE `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/schedules/SCHEDULE_ID" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容。<var translate="no">OPERATION_ID</var> 代表刪除作業。

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.aiplatform.v1.DeleteOperationMetadata",
    "genericMetadata": {
      "createTime": "20xx-01-01T00:00:00.000000Z",
      "updateTime": "20xx-01-01T00:00:00.000000Z"
    }
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
```

### Python

請使用下列範例刪除管線執行排程：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)

pipeline_job_schedule.delete()
```

<var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。

<br />

## 列出排程建立的所有管線工作

您可以指定排程 ID，查看排程建立的所有管線工作清單。

### REST


如要列出管線排程已建立的所有管線執行，請使用 [projects.locations.pipelineJobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt) 方法傳送 GET 請求。


使用任何請求資料之前，請先進行下列替換：

- <var translate="no">LOCATION</var>：您要執行管線的區域。如要進一步瞭解 Agent Platform Pipelines 支援的區域，請參閱 [Gemini Enterprise Agent Platform 位置指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#feature-availability).
- <var translate="no">PROJECT_ID</var>：您要執行管線的 Google Cloud 專案。
- <var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。


HTTP 方法和網址：

```
GET https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs?filter=schedule_name=projects/PROJECT/locations/LOCATION/schedules/SCHEDULE_ID
```

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt) (系統會自動讓您登入 `gcloud` CLI)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs?filter=schedule_name=projects/PROJECT/locations/LOCATION/schedules/SCHEDULE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶，執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt)，查看目前使用中的帳戶。


請執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method GET `
    -Headers $headers `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs?filter=schedule_name=projects/PROJECT/locations/LOCATION/schedules/SCHEDULE_ID" | Select-Object -Expand Content
```

您應該會看到類似下列的輸出內容。

```
{
  "pipelineJobs": [
    PIPELINE_JOB_ENTITY_1,
    PIPELINE_JOB_ENTITY_2,
    ...
  ],
}
```

### Python

請使用下列範例，以建立時間遞減順序列出排程建立的所有管線工作：

<br />

```python
from google.cloud import aiplatform

pipeline_job_schedule = aiplatform.PipelineJobSchedule.get(schedule_id=SCHEDULE_ID)

pipeline_job_schedule.list_jobs(order_by='create_time_desc')
```

<var translate="no">SCHEDULE_ID</var>：建立排程時產生的專屬排程 ID。

<br />