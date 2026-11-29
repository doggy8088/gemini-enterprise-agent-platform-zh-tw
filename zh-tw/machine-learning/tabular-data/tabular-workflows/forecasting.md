---
title: "預測表格工作流程"
original_title: "Forecasting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本文件概述預測用表格工作流程的[管道與元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting.md.txt#components)。如要瞭解如何訓練模型，請參閱[使用預測用表格工作流程訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt)。


預測用表格工作流程是適用於預測任務的完整管道。它類似於
[AutoML API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)，但可讓您選擇要控制的部分與要自動化的部分。您不必控制*整個*管道，而是可以控制管道中的*每個步驟*。這些管道控制項包括：

- 資料拆分
- 特徵工程
- 架構搜尋
- 模型訓練
- 模型整合

<br />

## 優點

以下是預測用表格工作流程的一些優點：


- 支援**大型資料集**，大小上限為 1TB、資料欄數量上限為 200。
- 限制架構類型的搜尋範圍或略過架構搜尋，可**提升穩定性並縮短訓練時間**。
- 手動選取用於訓練與架構搜尋的硬體，可**提升訓練速度**。
- 變更整合大小，可**縮小模型大小並改善延遲**。
- 每個元件都可以在功能強大的管道圖形介面中檢查，讓您查看轉換後的資料表、已評估的模型架構以及更多詳細資料。
- 每個元件都具備更高的彈性與透明度，例如可以自訂參數、硬體、查看處理狀態、記錄等。

<br />

## Gemini Enterprise Agent Platform 管道上的預測

預測用表格工作流程是 Gemini Enterprise Agent Platform 管道的代管執行個體。


[Gemini Enterprise Agent Platform 管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt)是執行 Kubeflow 管道的無伺服器服務。您可以使用管道自動執行並監控機器學習與資料準備工作。管道中的每個步驟都會執行管道工作流程的一部分。舉例來說，管道可以包含拆分資料、轉換資料類型與訓練模型等步驟。由於步驟是管道元件的執行個體，因此步驟具有輸入、輸出與容器映像檔。步驟輸入可以透過管道的輸入設定，也可以取決於同一管道內其他步驟的輸出。這些相依性會將管道的工作流程定義為有向無環圖。

## 管道與元件總覽

下圖顯示預測用表格工作流程的建模管道：

![預測管道](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/forecasting.svg)

管道元件如下：

1. **training-configurator-and-validator**：驗證訓練設定並產生訓練中繼資料。

   輸入：
   - `instance_schema`：OpenAPI 規格中的執行個體結構描述，描述推論資料的資料類型。
   - `dataset_stats`：描述原始資料集的統計資料。例如，`dataset_stats` 會提供資料集的資料列數。
   - `training_schema`：OpenAPI 規格中的訓練資料結構描述，描述訓練資料的資料類型。
2. **split-materialized-data**：將物化資料拆分為訓練集、評估集與測試集。

   輸入：
   - `materialized_data`：物化資料。

   輸出：
   - `materialized_train_split`：物化訓練拆分。
   - `materialized_eval_split`：物化評估拆分。
   - `materialized_test_split`：物化測試集。
3. **calculate-training-parameters-2** ：計算 **automl-forecasting-stage-1-tuner** 的預期執行階段持續時間。

4. **get-hyperparameter-tuning-results** - **選用**：如果您將管道設定為略過架構搜尋，請從先前的管道執行作業載入超參數調校結果。

5. 執行模型架構搜尋並調校超參數（**automl-forecasting-stage-1-tuner** ），或使用先前管道執行作業的超參數調校結果（**automl-forecasting-stage-2-tuner**）。

   - 架構是由一組超參數定義。
   - 超參數包括模型類型與模型參數。
   - 考量的模型類型為類神經網路與提升樹。
   - 系統會為每個考量的架構訓練一個模型。

   輸入：
   - `materialized_train_split`：物化訓練拆分。
   - `materialized_eval_split`：物化評估拆分。
   - `artifact` - 先前管道執行作業的超參數調校結果。只有在您將管道設定為略過架構搜尋時，這個成品才是輸入。

   輸出：
   - `tuning_result_output`：調校輸出。
6. **get-prediction-image-uri-2** ：根據[模型類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#training-methods)產生正確的推論映像檔 URI。

7. **automl-forecasting-ensemble-2**：整合最佳架構以產生最終模型。

   輸入：
   - `tuning_result_output`：調校輸出。

   輸出：
   - `unmanaged_container_model`：輸出模型。
8. **model-upload-2** - 上傳模型。

   輸入：
   - `unmanaged_container_model`：輸出模型。

   輸出：
   - `model`：Agent Platform 模型。
9. **should_run_model_evaluation** - **選用**：使用測試集計算評估指標。

## 後續步驟

- [使用預測用表格工作流程訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt)。
