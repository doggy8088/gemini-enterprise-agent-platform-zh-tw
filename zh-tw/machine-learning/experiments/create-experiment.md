---
title: "建立實驗"
original_title: "Create Experiment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment"
lastmod: "2026-11-20T00:25:30+00:00"
---

您可以使用 Agent Platform SDK for Python 或 Google Cloud console
建立或刪除實驗。SDK 是一套 Python 程式碼程式庫，讓您
能以程式化方式建立及管理實驗。console 則是
以網頁為基礎的使用者介面，讓您能以視覺化方式建立及管理實驗。
第一次使用 Google Cloud console 建立實驗時，請確認已有 `default` Metadata Store。如要檢查，請在 Google Cloud console 中前往您專案的 **Metadata** 頁面。請參閱[設定您專案的中繼資料存放區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/configure.md.txt)

## 建立附有 TensorBoard 執行個體的實驗

### Agent Platform SDK for Python


使用 Agent Platform SDK for Python 建立實驗，並可選擇建立關聯
Vertex AI TensorBoard 執行個體。為
實驗加上說明，以記錄其用途。請參閱 Agent Platform SDK 參考文件中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init)。  

### Python

    from typing import Optional, Union

    from google.cloud import aiplatform


    def create_experiment_sample(
        experiment_name: str,
        experiment_description: str,
        experiment_tensorboard: Optional[Union[str, aiplatform.Tensorboard]],
        project: str,
        location: str,
    ):
        aiplatform.init(
            experiment=experiment_name,
            experiment_description=experiment_description,
            experiment_tensorboard=experiment_tensorboard,
            project=project,
            location=location,
        )

- `experiment_name`：為您的實驗提供名稱。
- `experiment_description`：為您的實驗提供說明。
- `experiment_tensorboard`：選用。用作所提供實驗之後援 TensorBoard 的 Vertex TensorBoard 執行個體。如果未提供 `experiment_tensorboard`，系統會建立預設的 TB 執行個體供這個實驗使用。注意：如果需要將 CMEK（加密金鑰）與 TensorBoard 執行個體建立關聯，則 `experiment_tensorboard` 不再是選用項目。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 ID。  
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt) 如果要建立 TensorBoard 執行個體，請務必使用支援 TensorBoard 的區域。

### Google Cloud console


請依照下列說明建立實驗。

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)
2. 確認您位於要建立實驗的專案中。  
   ![Agent Platform 選取專案](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/project-select.png)
3. 按一下 **Create**，開啟 **Experiment** 窗格。畫面隨即顯示 **Create experiment** 窗格。
4. 在 **Experiment name** 欄位中，提供名稱以唯一識別您的實驗。
5. 選用。在 **TensorBoard instance** 欄位中，從下拉式清單選取執行個體，或為您的新 TensorBoard 執行個體提供名稱。
6. 按一下 **Create**，建立您的實驗。

## 建立不附預設 TensorBoard 執行個體的實驗

### Agent Platform SDK for Python


建立實驗。為
實驗加上說明，以記錄其用途。請參閱 Agent Platform SDK 參考文件中的 [`init`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt#google_cloud_aiplatform_init)。  

### Python

    from google.cloud import aiplatform


    def create_experiment_without_default_tensorboard_sample(
        experiment_name: str,
        experiment_description: str,
        project: str,
        location: str,
    ):
        aiplatform.init(
            experiment=experiment_name,
            experiment_description=experiment_description,
            experiment_tensorboard=False,
            project=project,
            location=location,
        )

- `experiment_name`：為您的實驗提供名稱。
- `experiment_description`：為您的實驗提供說明。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 ID。  
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt) 如果要建立 TensorBoard 執行個體，請務必使用支援 TensorBoard 的區域。

## 刪除實驗

刪除實驗會一併刪除該實驗以及與該實驗相關聯的所有實驗執行。與實驗相關聯的 Vertex AI TensorBoard 實驗
不會被刪除。如要刪除 TensorBoard
實驗，請參閱
[刪除過時的 Vertex AI TensorBoard 實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-delete-outdated-tb-experiments.md.txt)。

此外，與被刪除實驗相關聯的任何管線執行作業、構件與執行項目都不會被移除。這些項目可以在 Google Cloud console 中找到。
對於構件與執行項目，每月每 GB 10 美元的費用由
Vertex ML Metadata 服務處理。

### Agent Platform SDK for Python

下列範例使用
[`ExperimentClass`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 中的
[`delete`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt#google_cloud_aiplatform_ExperimentRun_delete)
方法。

### Python

    from google.cloud import aiplatform


    def delete_experiment_sample(
        experiment_name: str,
        project: str,
        location: str,
        delete_backing_tensorboard_runs: bool = False,
    ):
        experiment = aiplatform.Experiment(
            experiment_name=experiment_name, project=project, location=location
        )

        experiment.delete(delete_backing_tensorboard_runs=delete_backing_tensorboard_runs)

- `experiment_name`：為您的實驗提供名稱。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)
- `delete_backing_tensorboard_runs`：如果為 True，也會一併刪除與這個實驗底下實驗執行相關聯、且用來儲存時間序列指標的 Vertex AI TensorBoard 執行。

### Console


請依照下列說明刪除實驗。

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。   
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)
2. 選取與您要刪除之實驗相關聯的核取方塊。畫面隨即顯示 **Delete** 選項。
3. 按一下 **Delete**。
   - 或者，您也可以前往與實驗同一列的選項選單，選取 **delete**。

## 在 Google Cloud console 中查看實驗清單

1. 在 Google Cloud console 的 Gemini Enterprise Agent Platform 區段中，前往
   **Experiments** 頁面。

   [前往 Experiments 頁面](https://console.cloud.google.com/agent-platform/experiments)
2. 確認您位於正確的專案中。

3. 您專案的實驗清單會出現在
   **Experiment tracking** 檢視畫面中。  

   如果您將 Vertex AI TensorBoard 執行個體與您的
   實驗建立關聯，它會以「*your-experiment* Backing
   TensorBoard Experiment」的形式出現在清單中。

![Agent Platform 實驗清單](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiments-list-console.png)

## 後續步驟

- [建立及管理實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt)
- [刪除過時的 Vertex AI TensorBoard 實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-delete-outdated-tb-experiments.md.txt)

### 相關筆記本範例

- [使用預先建構的資料預處理程式碼進行模型訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-model-training.md.txt)
