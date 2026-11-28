---
title: "將 Pipeline 執行作業加入實驗"
original_title: "Add Pipelinerun Experiment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用 Google Cloud console 或 Agent Platform SDK for Python，將管線執行作業加入實驗或
。

### Google Cloud console

請依照下列說明，使用 Google Cloud console 執行 ML 管線，並將管線與實驗建立關聯，也可以選擇與實驗執行建立關聯。實驗執行只能透過 Agent Platform SDK for Python 建立（請參閱[建立及管理實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt#vertex-ai-sdk-for-python)）。

1. 在 Google Cloud console 的 Agent Platform 區段中，前往 **Pipelines** 頁面。  
   [前往 Pipelines](https://console.cloud.google.com/agent-platform/pipelines)
2. 在 **Region** 下拉式清單中，選取您要建立管線執行作業的區域。
3. 按一下 **Create run**，開啟 **Create pipeline run** 窗格。
4. 指定下列 **Run** 詳細資訊。
   - 在 **File** 欄位中，按一下 **Choose** 開啟檔案選取器。前往您要執行的已編譯管線 JSON 檔案，選取該管線，然後按一下 **Open**。
   - **Pipeline name** 預設為您在管線定義中指定的名稱。您可以視需要指定不同的 **Pipeline name**。
   - 指定 **Run name**，以便唯一識別這次管線執行作業。
5. 如要指定這次管線執行作業使用自訂服務帳戶、客戶管理的加密金鑰或對等互連的 VPC 網路，請按一下 **Advanced options**（選用）。  
   請依照下列說明設定進階選項，例如自訂服務帳戶。
   - 如要指定 ，請從 **Service account** 下拉式清單中選取服務帳戶。  
     如果您未指定服務帳戶，Agent Platform Pipelines 會使用預設的 Compute Engine 服務帳戶執行您的管線。  
     進一步瞭解[為 Agent Platform Pipelines 設定服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-project#service-account)。
   - 如要使用 (CMEK)，請選取 **Use a
     customer-managed encryption key**。畫面隨即顯示 **Select a customer-managed
     key** 下拉式清單。在 **Select a customer-managed
     key** 下拉式清單中，選取您要使用的金鑰。
   - 如要在這次管線執行作業中使用對等互連的 VPC 網路，請在 **Peered VPC network** 方塊中輸入 VPC 網路名稱。
6. 按一下 **Continue**。  
   畫面隨即顯示 **Cloud Storage** 位置與 **Pipeline parameters** 窗格。
   - 必填：輸入 Cloud Storage 輸出目錄，例如：gs://*location_of_directory*。
   - 選用：指定您要用於這次管線執行作業的參數。
7. 按一下 **Submit**，建立您的管線執行作業。
8. 管線提交後，會出現在管線的 Google Cloud console 表格中。
9. 在與您的管線相關聯的那一列中，按一下 **View more \> Add to Experiment**
   - 選取現有的實驗，或建立新的實驗。
   - 選用：如果實驗有關聯的實驗執行，這些執行會出現在下拉式清單中。選取現有的實驗執行。
10. 按一下 **Save**。

#### 使用 Google Cloud console 將管線執行作業與實驗執行進行比較

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)。   
   **Experiments** 頁面會顯示實驗清單。
2. 選取您要加入管線執行作業的實驗。  
   畫面會顯示執行清單。
3. 選取您要比較的執行，然後按一下 **Compare**   
4. 按一下 **Add run** 按鈕。畫面會顯示執行清單
5. 選取您要加入的管線執行作業。該執行隨即加入。

### Agent Platform SDK for Python {:#sdk-add-pipeline-run}

下列範例使用 [PipelineJob](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) API。

### 將管線執行作業與實驗建立關聯

這個範例示範如何將管線執行作業與實驗建立關聯。當您想比較
Pipeline 執行作業時，應將您的管線執行作業與實驗建立關聯。請參閱
Agent Platform SDK for Python 參考文件中的
[`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init)。

### Python

    from typing import Any, Dict, Optional

    from google.cloud import aiplatform


    def log_pipeline_job_to_experiment_sample(
        experiment_name: str,
        pipeline_job_display_name: str,
        template_path: str,
        pipeline_root: str,
        project: str,
        location: str,
        parameter_values: Optional[Dict[str, Any]] = None,
    ):
        aiplatform.init(project=project, location=location)

        pipeline_job = aiplatform.PipelineJob(
            display_name=pipeline_job_display_name,
            template_path=template_path,
            pipeline_root=pipeline_root,
            parameter_values=parameter_values,
        )

        pipeline_job.submit(experiment=experiment_name)

- `experiment_name`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `pipeline_job_display_name`：使用者為這個 Pipeline 定義的名稱。
- `template_path`：PipelineJob 或 PipelineSpec JSON 或 YAML 檔案的路徑。可以是本機路徑或 Cloud Storage URI。範例："gs://project.name"
- `pipeline_root`：管線輸出的根目錄。預設為暫存值區。
- `parameter_values`：執行階段參數名稱與其值的對應關係，用來控制管線執行作業。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。

### 將管線執行作業與實驗執行建立關聯

提供的範例包含將管線執行作業與
建立關聯。


使用案例：

- 在本機進行模型訓練，然後對該模型執行評估（評估是透過管線完成）。在這種情況下，您會想把管線執行作業的評估指標寫入 ExperimentRun
- 多次重新執行同一個管線。例如，當您變更輸入參數時，或某個元件失敗、需要再次執行時。


將管線執行作業與實驗執行建立關聯時，參數與指標不會
自動呈現，必須使用
[記錄 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt) 手動記錄。

注意：當選用的 `resume` 參數指定為 `TRUE` 時，
先前啟動的執行會繼續執行。未指定時，`resume` 預設為
`FALSE`，並會建立新的執行。

請參閱 Agent Platform SDK for Python 參考文件中的
[`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init)、
[`start_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatformm#google_cloud_aiplatform_start_run) 與
[`log`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_log)。

### Python

    from google.cloud import aiplatform


    def log_pipeline_job_sample(
        experiment_name: str,
        run_name: str,
        pipeline_job: aiplatform.PipelineJob,
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.log(pipeline_job=pipeline_job)

- `experiment_name`：為您的實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `run_name`：指定執行名稱。
- `pipeline_job`：Agent Platform PipelineJob
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

## 在 Google Cloud console 中查看管線執行作業清單

1. 在 Google Cloud console 的 Agent Platform 區段中，前往
   **Pipelines** 頁面。

   [前往 Pipelines 頁面](https://console.cloud.google.com/agent-platform/pipelines)
2. 確認您位於正確的專案中。

3. 與您專案的管線執行作業相關聯的實驗與執行清單，會分別出現在 **Experiment** 與 **Experiment run** 欄中。  

![Agent Platform實驗清單](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/pipeline-exp-run.png)

## Codelab

- [Make the Most of Experimentation: Manage Machine Learning Experiments with Agent Platform](https://codelabs.developers.google.com/vertex_experiments_pipelines_intro#0)

  這個 codelab 會使用 Gemini Enterprise Agent Platform 建構一條管線，訓練
  TensorFlow 中的自訂 Keras 模型。Vertex AI Experiments 用於
  追蹤並比較實驗執行，以找出哪一組超參數組合能帶來最佳成效。

## 後續步驟

- [將資料記錄到實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt)

## 相關筆記本範例

- [比較管線執行作業](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs.md.txt)
