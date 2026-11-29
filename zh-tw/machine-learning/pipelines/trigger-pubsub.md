---
title: "使用 Pub/Sub 觸發管線執行"
original_title: "Trigger Pub/Sub"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/trigger-pubsub"
lastmod: "2026-11-20T00:25:09+00:00"
---

本頁說明如何使用具備 [Cloud Pub/Sub 觸發條件](https://docs.cloud.google.com/functions/docs/calling/pubsub)的[事件驅動 Cloud Function](https://docs.cloud.google.com/functions/docs/writing#event-driven_functions)，撰寫、部署並觸發管線執行。請依照下列步驟操作：

1. 使用 Kubeflow Pipelines (KFP) SDK 定義機器學習管線，並將其編譯為 YAML 檔案。

2. 將編譯好的管線定義上傳到 Cloud Storage 值區。

3. 使用 Cloud Run functions 建立、設定並部署函式，由新的或現有的 Pub/Sub 主題觸發。

### 定義並編譯管線

使用 Kubeflow Pipelines SDK 建立排程管線，並將其編譯為 YAML 檔案。

範例 `hello-world-scheduled-pipeline`：

```python
from kfp import compiler
from kfp import dsl

# A simple component that prints and returns a greeting string
@dsl.component
def hello_world(message: str) -> str:
    greeting_str = f'Hello, {message}'
    print(greeting_str)
    return greeting_str

# A simple pipeline that contains a single hello_world task
@dsl.pipeline(
    name='hello-world-scheduled-pipeline')
def hello_world_scheduled_pipeline(greet_name: str):
    hello_world_task = hello_world(greet_name)

# Compile the pipeline and generate a YAML file
compiler.Compiler().compile(pipeline_func=hello_world_scheduled_pipeline,
                            package_path='hello_world_scheduled_pipeline.yaml')
```

### 將編譯好的管線 YAML 上傳到 Cloud Storage 值區

1. 在 Google Cloud 控制台中開啟 Cloud Storage 瀏覽器。

   [Cloud Storage Browser](https://console.cloud.google.com/storage/browser/)
2. 按一下您在[設定專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project.md.txt)時建立的 Cloud Storage 值區。

3. 使用現有資料夾或新資料夾，將編譯好的管線 YAML（本範例為 `hello_world_scheduled_pipeline.yaml`）上傳到所選資料夾。

4. 按一下已上傳的 YAML 檔案以查看詳細資料。複製 **gsutil URI** 以供稍後使用。

### 建立具有 Pub/Sub 觸發條件的 Cloud Run functions

1. 前往控制台中的 Cloud Run functions 頁面。

   [Go to the Cloud Run functions page](https://console.cloud.google.com/functions)
2. 按一下 **Create function** 按鈕。

3. 在 **Basics** 區段中，為函式命名（例如 `my-scheduled-pipeline-function`）。

4. 在 **Trigger** 區段中，選取 **Cloud Pub/Sub** 做為觸發條件類型。

   ![create function configuration choose pubsub as Trigger type image](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/trigger-type-cloud-pubsub.png)
5. 在 **Select a Cloud Pub/Sub topic** 清單中，按一下 **Create a topic**。

6. 在 **Create a topic** 方塊中，為新主題命名（例如 `my-scheduled-pipeline-topic`），然後選取 **Create topic**。

7. 其他所有欄位保持預設值，按一下 **Save** 以儲存 Trigger 區段設定。

8. 其他所有欄位保持預設值，按一下 **Next** 以繼續前往 Code 區段。

9. 在 **Runtime** 下方，選取 **Python 3.7**。

10. 在 **Entry** point 中，輸入「subscribe」（範例程式碼的進入點函式名稱）。

11. 在 **Source code** 下方，選取 **Inline Editor**（如果尚未選取）。

12. 在 `main.py` 檔案中，加入下列程式碼：

    ```python
      import base64
      import json
      from google.cloud import aiplatform

      PROJECT_ID = 'your-project-id'                     # <---CHANGE THIS
      REGION = 'your-region'                             # <---CHANGE THIS
      PIPELINE_ROOT = 'your-cloud-storage-pipeline-root' # <---CHANGE THIS

      def subscribe(event, context):
        """Triggered from a message on a Cloud Pub/Sub topic.
        Args:
              event (dict): Event payload.
              context (google.cloud.functions.Context): Metadata for the event.
        """
        # decode the event payload string
        payload_message = base64.b64decode(event['data']).decode('utf-8')
        # parse payload string into JSON object
        payload_json = json.loads(payload_message)
        # trigger pipeline run with payload
        trigger_pipeline_run(payload_json)

      def trigger_pipeline_run(payload_json):
        """Triggers a pipeline run
        Args:
              payload_json: expected in the following format:
                {
                  "pipeline_spec_uri": "<path-to-your-compiled-pipeline>",
                  "parameter_values": {
                    "greet_name": "<any-greet-string>"
                  }
                }
        """
        pipeline_spec_uri = payload_json['pipeline_spec_uri']
        parameter_values = payload_json['parameter_values']

        # Create a PipelineJob using the compiled pipeline from pipeline_spec_uri
        aiplatform.init(
            project=PROJECT_ID,
            location=REGION,
        )
        job = aiplatform.PipelineJob(
            display_name='hello-world-pipeline-cloud-function-invocation',
            template_path=pipeline_spec_uri,
            pipeline_root=PIPELINE_ROOT,
            enable_caching=False,
            parameter_values=parameter_values
        )

        # Submit the PipelineJob
        job.submit()
    ```

    請替換下列項目：
    - <var translate="no">PROJECT_ID</var>：這條管線執行所在的 Google Cloud 專案。
    - <var translate="no">REGION</var>：這條管線執行所在的區域。
    - <var translate="no">PIPELINE_ROOT</var>：指定管線服務帳戶可以存取的 Cloud Storage URI。管線執行的成品會儲存在管線根目錄中。
13. 在 `requirements.txt` 檔案中，將內容替換為下列套件需求：

        google-api-python-client>=1.7.8,<2
        google-cloud-aiplatform

14. 按一下 **deploy** 以部署函式。

## 後續步驟

- 進一步瞭解 [Google Cloud Pub/Sub](https://docs.cloud.google.com/pubsub/docs.md.txt)。
- [將管線結果視覺化並加以分析](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt)。
- 瞭解如何[透過 Pub/Sub 事件在 Cloud Run 中建立觸發條件](https://docs.cloud.google.com/functions/docs/calling/pubsub)。
- 如要查看使用 Pub/Sub 的程式碼範例，請參閱 [Google Cloud 範例瀏覽器](https://docs.cloud.google.com/docs/samples.md.txt?p=pubsub)。
