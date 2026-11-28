---
title: "Vertex AI Experiments 簡介"
original_title: "Intro Vertex AI Experiments"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/intro-vertex-ai-experiments"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如需查看 Agent Platform Experiments 的入門範例，
> 請在下列任一環境中執行「Get started with 」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments.ipynb)

Gemini Enterprise Agent Platform Experiments 是一項工具，可協助您追蹤與分析不同的模型架構、超參數與訓練環境，讓您追蹤實驗執行的步驟、輸入與輸出。Gemini Enterprise Agent Platform Experiments 也能評估您的模型在整體上、針對測試資料集時，以及在訓練執行期間的表現。您接著可以運用這些資訊，為您的特定用途選出最佳模型。

實驗執行不會產生額外費用。您只需為實驗期間使用的資源付費，如 [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)所述。

| 您想做什麼？ | 查看筆記本範例 |
|---|---|
| 追蹤指標與參數 | [比較模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt) |
| 追蹤實驗譜系 | [模型訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-model-training.md.txt) |
| 追蹤管線執行 | [比較管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs.md.txt) |

## 追蹤步驟、輸入與輸出

Agent Platform Experiments 讓您可以追蹤：

- 的步驟，例如預先處理、訓練、
- 輸入，例如演算法、參數、資料集、
- 這些步驟的輸出，例如模型、檢查點、指標。

您接著可以找出哪些做法有效、哪些無效，並找出進一步實驗的方向。

如需使用者歷程範例，請查看：

- [模型訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-model-training.md.txt)
- [比較模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)

## 分析模型效能

Agent Platform Experiments 讓您可以追蹤與評估模型在整體上、針對測試資料集時，以及在訓練執行期間的表現。這項能力有助於瞭解模型的效能特性——特定模型整體運作得有多好、在哪些地方失敗，以及在哪些地方表現出色。

如需使用者歷程範例，請查看：

- [比較管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs.md.txt)
- [比較模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)

## 比較模型效能

Agent Platform Experiments 讓您可以跨
分組並比較多個模型。
每個模型都有各自指定的參數、建模技術、架構與輸入。這種做法有助於選出最佳模型。

如需使用者歷程範例，請查看：

- [比較管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs.md.txt)
- [比較模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)

## 搜尋實驗

Google Cloud console 提供實驗的集中式檢視、實驗執行的橫斷面檢視，以及每個執行的詳細資訊。Agent Platform SDK for Python 提供 API，可取用實驗、實驗執行、實驗執行參數、指標與構件。

Agent Platform Experiments 結合 [Gemini Enterprise Agent Platform ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)，提供一種方法來尋找實驗中追蹤的構件。這讓您可以快速查看構件的譜系，以及某次執行中各步驟所取用與產生的構件。

## 支援範圍

Gemini Enterprise Agent Platform Experiments 支援使用 Gemini Enterprise Agent Platform 自訂訓練、Gemini Enterprise Agent Platform Workbench 筆記本、Notebooks，以及大多數 ML 框架中的所有 Python ML 框架來開發模型。對於某些 ML 框架（例如 TensorFlow），Gemini Enterprise Agent Platform Experiments 提供與框架的深度整合，讓使用者體驗如魔法般自動化。對於其他 ML 框架，Gemini Enterprise Agent Platform Experiments 提供與框架無關的 Agent Platform SDK for Python 供您使用。（請參閱 TensorFlow、scikit-learn、PyTorch、XGBoost 的[預先建構容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)）。

## 資料模型與概念

Gemini Enterprise Agent Platform Experiments 是 [Agent Platform ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt) 中的一種 ，其中一個實驗除了可包含 *n* 個管線執行外，還可包含 *n* 個實驗執行。一次實驗執行由參數、摘要指標、時間序列指標，以及 [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt)、[`Artifact`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Artifact.md.txt) 與 [`Execution`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Execution.md.txt) 等 Gemini Enterprise Agent Platform 資源組成。[Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) 是開放原始碼 TensorBoard 的代管版本，用於儲存時間序列指標。管線執行的 Executions 與 可在 [Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/visualize-pipeline.md.txt#visualize_pipeline_runs_using) 中查看。

## Agent Platform Experiments 術語

### 實驗、實驗執行與管線執行


##### **experiment**

- 實驗是一種情境脈絡，除了管線執行外，還可包含一組 n 個實驗執行，使用者可以在其中以群組方式調查不同的設定，例如輸入構件或超參數。

請參閱[建立實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.md.txt)。

<br />


##### **experiment run**

- Vertex AI Experiment 中一次特定且可追蹤的執行，會記錄輸入（例如演算法、參數與資料集）與輸出（例如模型、檢查點與指標），以便監控與比較 ML 開發的迭代。如需更多資訊，請參閱[建立與管理實驗執行](https://cloud.google.com/vertex-ai/docs/experiments/create-manage-exp-run)。

請參閱[建立與管理實驗執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-manage-exp-run.md.txt)。

<br />


##### **pipeline run**

- 一個以上的 Vertex PipelineJob 可與一個實驗建立關聯，其中每個 PipelineJob 都表示為單一次執行。在此脈絡下，執行的參數是依據 PipelineJob 的參數推斷而來。指標是依據該 PipelineJob 產生的 system.Metric 構件推斷而來。執行的構件是依據該 PipelineJob 產生的構件推斷而來。

一個以上的 Gemini Enterprise Agent Platform [`PipelineJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt) 資源可與一個 [`ExperimentRun`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ExperimentRun.md.txt) 資源建立關聯。在此脈絡下，參數、指標與構件不會被推斷。

<br />

請參閱[將管線與實驗建立關聯](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/add-pipelinerun-experiment.md.txt)。

### 參數與指標


請參閱[記錄參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#parameters)。


##### **summary metrics**

- 摘要指標是實驗執行中每個指標鍵的單一值。例如，實驗的測試準確率是訓練結束時針對測試資料集計算出的準確率，可以擷取為單一值的摘要指標。

<br />

請參閱[記錄摘要指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#summary-metrics)。


##### **time series metrics**

- 時間序列指標是縱向的指標值，其中每個值代表執行中訓練程序部分的一個步驟。時間序列指標儲存在 Vertex AI TensorBoard 中。Vertex AI Experiments 儲存了對 Vertex TensorBoard 資源的參照。

<br />

請參閱[記錄時間序列指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/log-data.md.txt#time-series-metrics)。

### 資源類型


##### **pipeline job**

- 管線工作或管線執行對應 Vertex AI API 中的 PipelineJob 資源。它是您的 ML 管線定義的一次執行執行個體，該定義是由一組透過輸入輸出相依性相互連結的 ML 工作所定義。

<br />


##### **artifact**

- 構件是由機器學習工作流程產生與取用的離散實體或資料片段。構件的範例包括資料集、模型、輸入檔案與訓練記錄。

<br />

Agent Platform Experiments 讓您可以使用結構描述來定義構件的類型。例如，支援的結構描述類型包括 `system.Dataset`、`system.Model` 與 `system.Artifact`。如需更多資訊，請參閱[系統結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/system-schemas.md.txt)。

## 筆記本教學課程

- [開始使用 Agent Platform Experiments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-get-started-vertex-ai-experiments.md.txt)

## 後續步驟

- [設定以開始使用 Vertex AI Experiments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/setup.md.txt)
