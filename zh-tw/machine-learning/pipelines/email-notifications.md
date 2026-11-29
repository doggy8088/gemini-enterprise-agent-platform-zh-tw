---
title: "電子郵件通知"
original_title: "Email notifications"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/email-notifications"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform Pipelines 可以在管線執行成功或失敗時通知您。管線結束時，Google Cloud 會將最終狀態通知電子郵件傳送到您指定的電子郵件地址。

本指南說明如何使用 Google Cloud SDK 中的 [電子郵件通知元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/email-notification-component) 來設定管線發出的電子郵件通知。

> [!NOTE]
> **注意：**Google 會保留您傳送通知的電子郵件地址，最長 14 天用於偵錯，30 天用於分析。

## 開始之前

在建構會傳送通知的管線之前，請按照下列指示設定您的 Google Cloud 專案與開發環境。

1. 如要讓 Google Cloud 專案做好執行 ML 管線的準備，請按照 [設定 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project) 指南中的指示操作。

2. 安裝第 2 版或更新版本的 Kubeflow Pipelines SDK。

   ```bash
   pip install --upgrade "kfp>=2,<3"
   ```

> [!NOTE]
> **注意：**如要升級至最新版本的 Kubeflow Pipelines SDK，請執行下列指令：  
> `pip install kfp --upgrade`  
> 如果有更新版本可用，執行這個指令會解除安裝 KFP 並安裝最新版本。\\

1. 如要在管線中使用 Gemini Enterprise Agent Platform Python 用戶端，請 [安裝 Gemini Enterprise Agent Platform 用戶端程式庫第 1.7 版或更新版本](https://github.com/googleapis/python-aiplatform)。

2. 如要在管線中使用 Gemini Enterprise Agent Platform 服務，請 [安裝 Google Cloud Pipeline Components](https://github.com/kubeflow/pipelines/tree/master/components/google-cloud#installation)。

## 從管線傳送通知

下列範例說明如何設定電子郵件通知：定義電子郵件通知工作（`notify_email_task`），並將其加入管線的結束處理常式（`dsl.ExitHandler`）。當管線結束時，這個通知工作會叫用電子郵件通知元件中的 `VertexNotificationEmailOp` 運算子。

```python
from kfp import dsl
from kfp import compiler
from google_cloud_pipeline_components.v1.vertex_notification_email import VertexNotificationEmailOp

@dsl.pipeline(
    name='PIPELINE_NAME',
    pipeline_root=PIPELINE_ROOT_PATH,
)
def TASK_NAME():
    notify_email_task = VertexNotificationEmailOp(recipients=RECIPIENTS_LIST)

    with dsl.ExitHandler(notify_email_task):
        # Add your pipeline tasks here.

compiler.Compiler().compile(pipeline_func=notification_email_pipeline,
        package_path='notification_email_pipeline.yaml')
```

請替換下列項目：

- <var translate="no">PIPELINE_NAME</var>：管線的名稱。

- <var translate="no">PIPELINE_ROOT_PATH</var>：指定[管線服務帳戶可以存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt#service-account)的 Cloud Storage URI。管線執行的構件會儲存在管線根目錄中。

  管線根目錄可以設定為管線函式上 `@kfp.dsl.pipeline` 註解的引數，也可以在呼叫 `create_run_from_job_spec` 建立管線執行時設定。
- <var translate="no">TASK_NAME</var>：要設定電子郵件通知的管線工作的名稱。

- <var translate="no">RECIPIENTS_LIST</var>：要傳送通知電子郵件的電子郵件地址清單，以半形逗號分隔，最多三個地址。

請在 `dsl.ExitHandler` 結束處理常式函式的主體中加入您的管線工作。以這種方式將工作包裝在結束處理常式函式中，即表示當管線結束時，通知電子郵件元件應回報這些工作的狀態。例如，如果結束處理常式內容中的某個工作失敗，通知就會將狀態回報為失敗。

## 通知電子郵件範例

如果您使用 [從管線傳送通知](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/email-notifications.md.txt#sending-notification-from-pipeline) 中的程式碼範例為管線設定電子郵件通知，當管線結束時，Gemini Enterprise Agent Platform 會傳送類似下列的電子郵件通知：
> Subject: Vertex Pipelines job "<var translate="no">PIPELINE_NAME</var>" task "<var translate="no">TASK_NAME</var>"  
> From: Google Notifications \<notify-noreply@google.com\>  
>
> Hello Agent Platform Customer,  
>
> Gemini Enterprise Agent Platform Pipelines job "<var translate="no">PIPELINE_NAME</var>" task "<var translate="no">TASK_NAME</var>" ended with the following state: {status}.  
>
> Additional details:  
> - Project: {project}  
> - Pipeline name: <var translate="no">PIPELINE_NAME</var>  
> - Pipeline job ID: {pipeline_job_id}  
> - Start time: {start_time}  
>
> To view this pipeline job in Cloud Console, use the following link: {console_link}  
>
> Sincerely,  
> The Google Cloud AI Team  

在這個範例中：

- `{status}` 代表工作的最終狀態，可以是 `SUCCEEDED`、`FAILED` 或 `CANCELLED`。
- `{project}` 是專案名稱。
- `{pipeline_job_id}` 是專屬的管線工作 ID。
- `{start_time}` 代表管線的開始時間。
- `{console_link}` 是 Google Cloud 控制台中管線工作的超連結。
