---
title: "比較與分析執行作業"
original_title: "Compare Analyze Runs"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs"
lastmod: "2026-11-20T00:25:38+00:00"
---

您可以使用 Agent Platform SDK for Python 查看 Vertex AI Experiments
的執行資料，並比較各次執行。

- [取得執行資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#api-analyze-runs)
- [比較執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#api-compare-runs)

Google Cloud console 提供與這些執行相關聯資料的視覺化呈現。

- [查看實驗執行資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#view-experiment-run-data)
- [比較實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#compare-experiment-runs)

## 取得實驗執行資料

這些範例涉及取得特定實驗執行的執行指標、執行參數、執行階段時間序列
指標、構件與分類指標。

### 摘要指標

### Python

    from typing import Dict, Union

    from google.cloud import aiplatform


    def get_experiment_run_metrics_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> Dict[str, Union[float, int]]:
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        return experiment_run.get_metrics()

- `run_name`：為這個工作階段指定適當的執行名稱。
- `experiment`：這個實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

### 參數

### Python

    from typing import Dict, Union

    from google.cloud import aiplatform


    def get_experiment_run_params_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> Dict[str, Union[float, int, str]]:
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        return experiment_run.get_params()

- `run_name`：為這個工作階段指定適當的執行名稱。
- `experiment`：這個實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

### 時間序列指標

### Python

    from typing import Union

    from google.cloud import aiplatform


    def get_experiment_run_time_series_metric_data_frame_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> "pd.DataFrame":  # noqa: F821
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        return experiment_run.get_time_series_data_frame()

- `run_name`：為這個工作階段指定適當的執行名稱。
- `experiment`：這個實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

### 構件

### Python

    from typing import List, Union

    from google.cloud import aiplatform
    from google.cloud.aiplatform.metadata import artifact


    def get_experiment_run_artifacts_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> List[artifact.Artifact]:
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name,
            experiment=experiment,
            project=project,
            location=location,
        )

        return experiment_run.get_artifacts()

- `run_name`：為這個工作階段指定適當的執行名稱。
- `experiment`：這個實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

### 分類指標

### Python

    from typing import Dict, List, Union

    from google.cloud import aiplatform


    def get_experiment_run_classification_metrics_sample(
        run_name: str,
        experiment: Union[str, aiplatform.Experiment],
        project: str,
        location: str,
    ) -> List[Dict[str, Union[str, List]]]:
        experiment_run = aiplatform.ExperimentRun(
            run_name=run_name, experiment=experiment, project=project, location=location
        )

        return experiment_run.get_classification_metrics()

- `run_name`：為這個工作階段指定適當的執行名稱。
- `experiment`：這個實驗的名稱或執行個體。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些資訊。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

## 比較執行

使用 Agent Platform SDK for Python，您可以擷取與
您的實驗相關聯的資料。實驗執行的資料會以 DataFrame 形式傳回。

### 比較執行


實驗執行的資料會以 DataFrame 形式傳回。

### Python

    from google.cloud import aiplatform


    def get_experiments_data_frame_sample(
        experiment: str,
        project: str,
        location: str,
    ):
        aiplatform.init(experiment=experiment, project=project, location=location)

        experiments_df = aiplatform.get_experiment_df()

        return experiments_df

- `experiment_name`：為實驗提供名稱。您可以在 Google Cloud console 的區段導覽中選取 **Experiments**，找到您的實驗清單。
- `project`：。您可以在 Google Cloud console 的 [welcome](https://console.cloud.google.com/welcome) 頁面中找到這些 ID。
- `location`：請參閱[可用位置清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt)。

## Google Cloud console

使用 Google Cloud console 查看您的詳細資訊

並將各次實驗執行相互比較。

### 查看實驗執行資料

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)。   
   畫面會顯示與專案相關聯的實驗清單。
2. 選取包含您要查看之執行的實驗。  
   畫面會顯示執行清單、時間序列資料圖表，以及指標與參數資料表。請注意，在這個案例中選取了三次執行，但時間序列資料圖表中只出現兩條線。之所以沒有第三條線，是因為第三次實驗執行沒有任何時間序列資料可供顯示。  
   ![Agent Platform 執行清單、時間序列資料，以及指標與參數表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/runs-timeseries-charts-metrics-params.png)  
3. 按一下執行的名稱，前往其詳細資訊頁面。  
   ![Agent Platform 實驗執行導覽](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-specific-run-details.png)  
   畫面會顯示導覽列與時間序列資料圖表。   
   ![Agent Platform 含時間序列資料圖表的導覽列](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-run-details.png)
4. 如要查看所選執行的指標、參數、構件與詳細資訊，請按一下導覽列中對應的按鈕。
   - Metrics  
     ![Agent Platform 實驗執行指標](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-metrics.png)
   - Parameters  
     ![Agent Platform 實驗執行參數](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-parameters.png)
   - Artifacts  
     ![Agent Platform 實驗執行構件](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-artifacts.png)  
     如要查看構件譜系，請按一下 **Open artifact in Metadata Store** 連結。畫面會顯示與該執行相關聯的譜系圖。  
     ![Agent Platform 構件譜系圖](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/artifact-lineage-graph.png)
   - Details  
     ![Agent Platform 實驗執行詳細資訊](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-details.png)

如要與他人分享資料，請使用與各檢視畫面相關聯的 URL。例如，分享
與實驗相關聯的實驗執行清單：
![Agent Platform 分享執行清單](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/share-list-of-runs.png)

### 比較實驗執行

您可以選取同一個實驗內以及跨實驗的執行來進行比較。

1. 在 Google Cloud console 中，前往 **Experiments** 頁面。  
   [前往 Experiments](https://console.cloud.google.com/agent-platform/experiments)。   
   畫面會顯示實驗清單。
2. 選取包含您要比較之執行的實驗。畫面會顯示執行清單。 ![Agent Platform 執行清單](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/list-of-runs.png)
3. 選取您要比較的實驗執行。按一下 **Compare**。  
   ![Agent Platform 選取執行](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/select-runs.png)  
   依預設，畫面會顯示比較所選實驗執行時間序列指標的圖表。 ![Agent Platform 執行圖表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/run-charts.png)
4. 如要從專案中的任何實驗加入其他執行，請按一下 **Add run**。 ![Agent Platform 加入執行](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/add-runs.png)

如要與他人分享資料，請使用與各檢視畫面相關聯的 URL。例如，分享
時間序列指標資料的比較檢視畫面：
![Agent Platform 分享資料](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-share-data.png)


如要瞭解如何更新執行的狀態，請參閱[建立及管理實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt)。

## 後續步驟

- [追蹤執行與構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts.md.txt)
