---
title: "建立與管理實驗執行"
original_title: "Create Manage Exp Run"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run"
lastmod: "2026-11-20T00:25:24+00:00"
---

使用 Agent Platform SDK for Python 建立與管理您的實驗執行。您可以使用 Google Cloud console 刪除實驗執行。

### Agent Platform SDK for Python

下列範例使用 `aiplatform` [套件函式](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#functions)中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init)、[`start_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_start_run) 與 [`end_run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_end_run) 方法，以及 [`ExperimentClass`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 中的 [`delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt#google_cloud_aiplatform_ExperimentRun_delete)。

### 建立並啟動執行

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def create_experiment_run_sample(
        experiment_name: str,
        run_name: str,
        experiment_run_tensorboard: Optional[Union[str, aiplatform.Tensorboard]],
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, tensorboard=experiment_run_tensorboard)

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `run_name`：指定要與目前工作階段建立關聯的執行名稱。請參閱 Agent Platform SDK 參考文件中的 [`start_run`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_start_run)。
- `experiment_run_tensorboard`：選用。作為後盾的 TensorBoard 資源，用於啟用並儲存透過 [`log_time_series_metrics`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform#google_cloud_aiplatform_log_time_series_metrics) 記錄至此實驗執行的時間序列指標。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)

### 結束執行

### Python

    from google.cloud import aiplatform


    def end_experiment_run_sample(
        experiment_name: str,
        run_name: str,
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

        aiplatform.end_run()

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `run_name`：指定執行名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)

### 繼續執行

### Python

    from google.cloud import aiplatform


    def resume_experiment_run_sample(
        experiment_name: str,
        run_name: str,
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment_name, project=project, location=location)

        aiplatform.start_run(run=run_name, resume=True)

- `experiment_name`：提供您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `run_name`：指定您要繼續的執行名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)

### 刪除執行

### Python

    from typing import Union

    from google.cloud import aiplatform


    def delete_experiment_run_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
        delete_backing_tensorboard_run: bool = False,
    ):
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        experiment_run.delete(delete_backing_tensorboard_run=delete_backing_tensorboard_run)

- `experiment`：此實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取「Experiments」，找到您的實驗清單。
- `run_name`：指定您要刪除的執行名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)
- `delete_backing_tensorboard_run`：是否刪除作為後盾的 Vertex AI TensorBoard 執行，該執行儲存了此執行的時間序列指標。

### 管理狀態

### Python

    from typing import Union

    from google.cloud import aiplatform


    def update_experiment_run_state_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
        state: aiplatform.gapic.Execution.State,
    ) -> None:
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name,
            experiment=experiment,
            project=project,
            location=location,
        )

        experiment_run.update_state(state)

- `run_name`：與您的實驗建立關聯的執行名稱
- `experiment_name`：您的實驗名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面找到這些專案 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)
- `state`：`state` 的可能值（在 Google Cloud console 中顯示為「status」）如下：
  - `aiplatform.gapic.Execution.State.CACHED`
  - `aiplatform.gapic.Execution.State.CANCELLED`
  - `aiplatform.gapic.Execution.State.COMPLETE`
  - `aiplatform.gapic.Execution.State.FAILED`
  - `aiplatform.gapic.Execution.State.NEW`
  - `aiplatform.gapic.Execution.State.RUNNING`

### Google Cloud console

請按照下列步驟刪除 。

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)
2. 在實驗詳細資訊頁面中，按一下與您要刪除的實驗執行相關聯的實驗名稱。隨即會出現 **Experiment runs** 頁面，其中列出該實驗的所有實驗執行。
3. 選取與您要刪除的執行相關聯的核取方塊。隨即會出現 **Delete** 按鈕。
4. 按一下 **Delete**
   - 或者，您可以前往與該實驗執行位於同一列的選項選單，然後選取 **delete**。

## 查看實驗執行清單與執行詳細資訊

Google Cloud console 提供與這些執行相關聯的資料視覺化呈現。

- [查看實驗執行資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#view-experiment-run-data)
- [比較實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#compare-experiment-runs)

## 後續步驟

- [將管線執行加入實驗或實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment.md.txt)
