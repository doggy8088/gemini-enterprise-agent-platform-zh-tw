---
title: "使用預測表格工作流程訓練模型"
original_title: "Forecasting Train"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> 如要查看訓練預測模型的範例，
> 請在下列任一環境中執行「Tabular Workflow for Forecasting」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_forecasting_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_forecasting_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/automl_forecasting_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_forecasting_on_vertex_pipelines.ipynb)

本頁說明如何使用預測用表格工作流程，從表格資料集訓練預測模型。

如要瞭解此工作流程使用的服務帳戶，請參閱
[表格工作流程的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#forecasting)。

如果在執行預測用表格工作流程時收到配額錯誤，您可能需要申請提高配額。詳情請參閱
[管理表格工作流程的配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/quotas.md.txt)。

預測用表格工作流程不支援模型匯出。

## 工作流程 API

此工作流程使用下列 API：

- Agent Platform
- Dataflow
- Compute Engine
- Cloud Storage

## 取得先前超參數調校結果的 URI

如果您先前已完成一次預測用表格工作流程執行作業，可以使用先前執行作業的超參數調校結果來節省訓練時間與資源。請使用 Google Cloud 控制台，或透過 API 以程式設計方式載入，找出先前的超參數調校結果。

### Google Cloud 控制台

如要使用 Google Cloud 控制台找出超參數調校結果 URI，請執行下列步驟：

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往
   **Pipelines** 頁面。

   [前往 Pipelines 頁面](https://console.cloud.google.com/agent-platform/pipelines)
2. 選取 **Runs** 分頁。

3. 選取要使用的管道執行作業。

4. 選取 **Expand Artifacts**。

5. 按一下元件 **exit-handler-1**。

6. 按一下元件 **stage_1_tuning_result_artifact_uri_empty**。

7. 找出元件 **automl-forecasting-stage-1-tuner**。

8. 按一下相關聯的構件 **tuning_result_output**。

9. 選取 **Node Info** 分頁。

10. 複製 URI，以在[訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt#train-model)步驟中使用。

![預測調校結果](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/forecasting-tuning-result.png)

### API：Python

以下範例程式碼示範如何使用 API 載入超參數調校結果。變數 `job` 指的是先前的模型訓練管道執行作業。

```python

def get_task_detail(
  task_details: List[Dict[str, Any]], task_name: str
) -> List[Dict[str, Any]]:
  for task_detail in task_details:
      if task_detail.task_name == task_name:
          return task_detail

pipeline_task_details = job.gca_resource.job_detail.task_details

stage_1_tuner_task = get_task_detail(
    pipeline_task_details, "automl-forecasting-stage-1-tuner"
)
stage_1_tuning_result_artifact_uri = (
    stage_1_tuner_task.outputs["tuning_result_output"].artifacts[0].uri
)
```

## 訓練模型

以下範例程式碼示範如何執行模型訓練管道：

    job = aiplatform.PipelineJob(
        ...
        template_path=template_path,
        parameter_values=parameter_values,
        ...
    )
    job.run(service_account=SERVICE_ACCOUNT)

`job.run()` 中選用的 `service_account` 參數可讓您將 Gemini Enterprise Agent Platform Pipelines 服務帳戶設定為您選擇的帳戶。

Agent Platform 支援下列模型訓練方法：

- **時間序列密集編碼器 (Time series Dense Encoder, TiDE)**。如要使用此模型訓練方法，請使用下列函式定義管道與參數值：

      template_path, parameter_values = automl_forecasting_utils.get_time_series_dense_encoder_forecasting_pipeline_and_parameters(...)

- **時序融合轉換器 (Temporal Fusion Transformer, TFT)**。如要使用此模型訓練方法，請使用下列函式定義管道與參數值：

      template_path, parameter_values = automl_forecasting_utils.get_temporal_fusion_transformer_forecasting_pipeline_and_parameters(...)

- **AutoML (L2L)**。如要使用此模型訓練方法，請使用下列函式定義管道與參數值：

      template_path, parameter_values = automl_forecasting_utils.get_learn_to_learn_forecasting_pipeline_and_parameters(...)

- **Seq2Seq+**。如要使用此模型訓練方法，請使用下列函式定義管道與參數值：

      template_path, parameter_values = automl_forecasting_utils.get_sequence_to_sequence_forecasting_pipeline_and_parameters(...)

詳情請參閱[模型訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#training-methods)。

訓練資料可以是 Cloud Storage 中的 CSV 檔案，或是 BigQuery 中的資料表。

以下是模型訓練參數的子集：

| 參數名稱 | 類型 | 定義 |
|---|---|---|
| `optimization_objective` | String | 根據預設，Agent Platform 會最小化均方根誤差 (RMSE)。如果想為預測模型選擇不同的最佳化目標，請從[預測模型的最佳化目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#optimization-objectives)中選擇其中一個選項。如果選擇最小化分位數損失，您還必須為 `quantiles` 指定一個值。 |
| `enable_probabilistic_inference` | Boolean | 如果設為 `true`，Agent Platform 會對預測的機率分布進行建模。機率推論可以透過處理雜訊資料並量化不確定性來提高模型品質。如果指定了 `quantiles`，Agent Platform 也會傳回該分布的分位數。機率推論僅與時間序列密集編碼器 (TiDE) 及 AutoML (L2L) 訓練方法相容。機率推論與 `minimize-quantile-loss` 最佳化目標不相容。 |
| `quantiles` | List\[float\] | 用於 `minimize-quantile-loss` 最佳化目標與機率推論的分位數。請提供最多五個介於 `0` 與 `1` 之間（不含端點）的相異數字清單。 |
| `time_column` | String | 時間資料欄。詳情請參閱[資料結構需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)。 |
| `time_series_identifier_columns` | List\[str\] | 時間序列識別碼資料欄。詳情請參閱[資料結構需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)。 |
| `weight_column` | String | （選用）權重資料欄。詳情請參閱[為訓練資料加上權重](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#weight)。 |
| `time_series_attribute_columns` | List\[str\] | （選用）屬於時間序列屬性的資料欄名稱。詳情請參閱[特徵類型與預測時可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。 |
| `available_at_forecast_columns` | List\[str\] | （選用）預測時已知值的共變數資料欄名稱。詳情請參閱[特徵類型與預測時可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。 |
| `unavailable_at_forecast_columns` | List\[str\] | （選用）預測時未知值的共變數資料欄名稱。詳情請參閱[特徵類型與預測時可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。 |
| `forecast_horizon` | Integer | （選用）預測範圍決定模型針對推論資料的每一列，預測目標值到未來多遠。詳情請參閱[預測範圍、上下文視窗與預測視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。 |
| `context_window` | Integer | （選用）上下文視窗設定模型在訓練期間（以及進行預測時）往回看多遠。換句話說，對於每個訓練資料點，上下文視窗決定模型往回看多遠以尋找預測模式。詳情請參閱[預測範圍、上下文視窗與預測視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。 |
| `window_max_count` | Integer | （選用）Agent Platform 會使用滾動視窗策略，從輸入資料產生預測視窗。預設策略為 **Count**。視窗數量上限的預設值為 `100,000,000`。請設定此參數，為視窗數量上限提供自訂值。詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。 |
| `window_stride_length` | Integer | （選用）Agent Platform 會使用滾動視窗策略，從輸入資料產生預測視窗。如要選取 **Stride** 策略，請將此參數設定為步幅長度的值。詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。 |
| `window_predefined_column` | String | （選用）Agent Platform 會使用滾動視窗策略，從輸入資料產生預測視窗。如要選取 **Column** 策略，請將此參數設定為含有 `True` 或 `False` 值的資料欄名稱。詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。 |
| `holiday_regions` | List\[str\] | （選用）您可以選取一或多個地理區域，以啟用假日效應建模。在訓練期間，Agent Platform 會根據 `time_column` 的日期與指定的地理區域，在模型內建立假日類別特徵。根據預設，假日效應建模為停用狀態。詳情請參閱[假日區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#holiday-regions)。 |
| `predefined_split_key` | String | （選用）根據預設，Agent Platform 會使用時間順序拆分演算法，將預測資料分成三個資料拆分。如果想控制哪些訓練資料列用於哪個拆分，請提供含有資料拆分值（`TRAIN`、`VALIDATION`、`TEST`）的資料欄名稱。詳情請參閱[預測的資料拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)。 |
| `training_fraction` | Float | （選用）根據預設，Agent Platform 會使用時間順序拆分演算法，將預測資料分成三個資料拆分。80% 的資料會指派給訓練集，10% 指派給驗證拆分，10% 指派給測試拆分。如果想自訂指派給訓練集的資料比例，請設定此參數。詳情請參閱[預測的資料拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)。 |
| `validation_fraction` | Float | （選用）根據預設，Agent Platform 會使用時間順序拆分演算法，將預測資料分成三個資料拆分。80% 的資料會指派給訓練集，10% 指派給驗證拆分，10% 指派給測試拆分。如果想自訂指派給驗證集的資料比例，請設定此參數。詳情請參閱[預測的資料拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)。 |
| `test_fraction` | Float | （選用）根據預設，Agent Platform 會使用時間順序拆分演算法，將預測資料分成三個資料拆分。80% 的資料會指派給訓練集，10% 指派給驗證拆分，10% 指派給測試拆分。如果想自訂指派給測試集的資料比例，請設定此參數。詳情請參閱[預測的資料拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)。 |
| `data_source_csv_filenames` | String | Cloud Storage 中儲存的 CSV 的 URI。 |
| `data_source_bigquery_table_path` | String | BigQuery 資料表的 URI。 |
| `dataflow_service_account` | String | （選用）用於執行 Dataflow 工作的自訂服務帳戶。您可以設定 Dataflow 工作使用私人 IP 與特定的 VPC 子網路。此參數會覆寫預設的 Dataflow 工作站服務帳戶。 |
| `run_evaluation` | Boolean | 如果設為 `True`，Agent Platform 會在測試拆分上評估集成模型。 |
| `evaluated_examples_bigquery_path` | String | 模型評估期間使用的 BigQuery 資料集路徑。此資料集是預測範例的目的地。如果 `run_evaluation` 設為 `True`，您必須設定此參數值，且格式必須如下：`bq://[PROJECT].[DATASET]`。 |

**轉換**

您可以提供一個字典對應，將自動或類型解析對應至特徵資料欄。支援的類型包括：auto、numeric、categorical、text 與 timestamp。

| 參數名稱 | 類型 | 定義 |
|---|---|---|
| `transformations` | Dict\[str, List\[str\]\] | 自動或類型解析的字典對應 |

以下程式碼提供了一個輔助函式，用於填入 `transformations` 參數。它也示範如何使用這個函式，對由 `features` 變數定義的一組資料欄套用自動轉換。

    def generate_transformation(
          auto_column_names: Optional[List[str]]=None,
          numeric_column_names: Optional[List[str]]=None,
          categorical_column_names: Optional[List[str]]=None,
          text_column_names: Optional[List[str]]=None,
          timestamp_column_names: Optional[List[str]]=None,
        ) -> List[Dict[str, Any]]:
        if auto_column_names is None:
          auto_column_names = []
        if numeric_column_names is None:
          numeric_column_names = []
        if categorical_column_names is None:
          categorical_column_names = []
        if text_column_names is None:
          text_column_names = []
        if timestamp_column_names is None:
          timestamp_column_names = []
        return {
            "auto": auto_column_names,
            "numeric": numeric_column_names,
            "categorical": categorical_column_names,
            "text": text_column_names,
            "timestamp": timestamp_column_names,
        }

    transformations = generate_transformation(auto_column_names=features)

如要進一步瞭解轉換，請參閱[資料類型與轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)。

**工作流程自訂選項**

您可以透過定義在管道定義期間傳入的引數值，來自訂預測用表格工作流程。您可以透過下列方式自訂工作流程：

- 設定硬體
- 略過架構搜尋

**設定硬體**

下列模型訓練參數可讓您設定用於訓練的機器類型與機器數量。如果您的資料集很大，且想據此最佳化機器硬體，這是個不錯的選擇。

| 參數名稱 | 類型 | 定義 |
|---|---|---|
| `stage_1_tuner_worker_pool_specs_override` | Dict\[String, Any\] | （選用）用於訓練的機器類型與機器數量的自訂設定。此參數會設定管道的 `automl-forecasting-stage-1-tuner` 元件。 |

以下程式碼示範如何為 TensorFlow 主要節點設定 `n1-standard-8` 機器類型，並為 TensorFlow 評估器節點設定 `n1-standard-4` 機器類型：

    worker_pool_specs_override = [
      {"machine_spec": {"machine_type": "n1-standard-8"}}, # override for TF chief node
      {},  # override for TF worker node, since it's not used, leave it empty
      {},  # override for TF ps node, since it's not used, leave it empty
      {
        "machine_spec": {
            "machine_type": "n1-standard-4" # override for TF evaluator node
        }
      }
    ]

**略過架構搜尋**

下列模型訓練參數可讓您在不進行架構搜尋的情況下執行管道，並改為提供一組
[來自先前管道執行作業的超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt#previous-result)。

| 參數名稱 | 類型 | 定義 |
|---|---|---|
| `stage_1_tuning_result_artifact_uri` | String | （選用）先前管道執行作業的超參數調校結果 URI。 |

## 後續步驟

- 瞭解預測模型的[批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-batch-predictions.md.txt)。
- 瞭解[模型訓練的定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data)。
