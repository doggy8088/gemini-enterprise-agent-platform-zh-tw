---
title: "使用 Prophet 進行預測"
original_title: "Forecasting with Prophet"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!NOTE]
> 如要查看如何使用 Prophet 訓練模型的範例，請在下列其中一個環境中執行「Train a Prophet Model using Tabular Workflows」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/prophet_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Ftabular_workflows%2Fprophet_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/tabular_workflows/prophet_on_vertex_pipelines.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/tabular_workflows/prophet_on_vertex_pipelines.ipynb)


Prophet 是由 Meta 維護的預測模型。演算法詳細資訊請參閱 [Prophet 論文](https://peerj.com/preprints/3190/)，程式庫的更多資訊請參閱[文件](https://facebook.github.io/prophet/docs/quick_start.html)。

與 [BigQuery ML ARIMA_PLUS](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-arima/overview.md.txt) 類似，Prophet 會嘗試將每個時間序列分解為趨勢、季節性與假日，再彙總這些模型的推論結果來產生預測。不過，一個重要的差異是，BQML ARIMA+ 使用 ARIMA 來建立趨勢成分的模型，而 Prophet 則嘗試使用分段邏輯斯或線性模型來擬合曲線。

Google Cloud 提供用於訓練 Prophet 模型的管線，以及用於從 Prophet 模型取得批次推論的管線。這兩個管線都是 [Gemini Enterprise Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction.md.txt) 的執行個體，來自 [Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)（GCPC）。

將 Prophet 與 Agent Platform 整合後，您可以執行下列操作：

- 使用 Agent Platform 的[資料分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting)與[視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#forecast-window)。
- 從 BigQuery 資料表或儲存在 Cloud Storage 中的 CSV 讀取資料。Agent Platform 預期每個資料列都與 [Agent Platform Forecasting](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt) 具有相同的格式。

雖然 Prophet 是多變量模型，但 Agent Platform 僅支援其單變量版本。

如要瞭解這個工作流程使用的服務帳戶，請參閱[表格工作流程的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/service-accounts.md.txt#fte-workflow)。

## 工作流程 API

這個工作流程使用下列 API：

- Agent Platform
- Dataflow
- BigQuery
- Cloud Storage

## 使用 Prophet 訓練模型

Prophet 是針對單一時間序列設計的。Agent Platform 會依時間序列 ID 彙總資料，並為每個時間序列訓練一個 Prophet 模型。模型訓練管線會使用[網格搜尋](https://en.wikipedia.org/wiki/Hyperparameter_optimization#Grid_search)與 Prophet 內建的回測邏輯來執行超參數調校。

為了支援多個時間序列，管線會使用 Agent Platform [自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt)與 [Dataflow](https://cloud.google.com/dataflow/docs/about-dataflow)，以平行方式訓練多個 Prophet 模型。整體而言，訓練的模型數量等於時間序列數量乘以超參數調校試驗次數。

下列範例程式碼示範如何執行 Prophet 模型訓練管線：

    job = aiplatform.PipelineJob(
        ...
        template_path=train_job_spec_path,
        parameter_values=train_parameter_values,
        ...
    )
    job.run(service_account=SERVICE_ACCOUNT)

`job.run()` 中選用的 `service_account` 參數，可讓您將 Gemini Enterprise Agent Platform Pipelines 服務帳戶設為您選擇的帳戶。

管線與參數值是由下列函式定義。

    (
        train_job_spec_path,
        train_parameter_values,
    ) = utils.get_prophet_train_pipeline_and_parameters(
        ...
    )

以下是 `get_prophet_train_pipeline_and_parameters` 參數的子集：

| Parameter name | Type | Definition |
|---|---|---|
| `project` | String | 您的專案 ID。 |
| `location` | String | 您的區域。 |
| `root_dir` | String | 用來儲存輸出的 Cloud Storage 位置。 |
| `target_column` | String | 您希望模型預測的欄位（值）。 |
| `time_column` | String | 時間欄位。您必須指定時間欄位，且每個資料列都必須有值。時間欄位表示進行某次觀測的時間。 |
| `time_series_identifier_column` | String | 時間序列識別碼欄位。您必須指定時間序列識別碼欄位，且每個資料列都必須有值。預測訓練資料通常包含多個時間序列，識別碼會告訴 Agent Platform，訓練資料中的某次觀測屬於哪個時間序列。同一時間序列中的所有資料列，在時間序列識別碼欄位中都具有相同的值。常見的時間序列識別碼可能是產品 ID、門市 ID 或區域。您可以只用單一時間序列來訓練預測模型，此時時間序列識別碼欄位中所有資料列的值都相同。不過，Agent Platform 更適合包含兩個以上時間序列的訓練資料。為獲得最佳結果，請為您用來訓練模型的每個欄位使用至少 10 個時間序列。 |
| `data_granularity_unit` | String | 用於訓練資料粒度、預測範圍與上下文視窗的單位。可以是 `minute`、`hour`、`day`、`week`、`month` 或 `year`。[瞭解如何選擇資料粒度](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#granularity)。 |
| `data_source_csv_filenames` | String | 儲存在 Cloud Storage 中的 CSV 的 URI。 |
| `data_source_bigquery_table_path` | String | BigQuery 資料表的 URI。 |
| `forecast_horizon` | Integer | 預測範圍決定模型針對推論資料的每個資料列，將目標值預測到未來多遠的程度。預測範圍以資料粒度為單位來指定。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#forecast-window)。 |
| `optimization_objective` | String | 模型的最佳化目標。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#optimization-objectives)。 |
| `max_num_trials` | Integer | 每個時間序列最多執行的調校試驗次數。 |

### Dataflow 參數

以下是 `get_prophet_train_pipeline_and_parameters` 中用於自訂 Dataflow 的參數子集：

| Parameter name | Type | Definition |
|---|---|---|
| `trainer_dataflow_machine_type` | String | 用於訓練的 Dataflow 機器類型。 |
| `trainer_dataflow_max_num_workers` | Integer | 用於訓練的 Dataflow 工作站數量上限。 |
| `evaluation_dataflow_machine_type` | String | 用於評估的 Dataflow 機器類型。 |
| `evaluation_dataflow_max_num_workers` | Integer | 用於評估的 Dataflow 工作站數量上限。 |
| `dataflow_service_account` | String | 用來執行 Dataflow 工作的自訂服務帳戶。您可以將 Dataflow 工作設定為使用私人 IP 與特定的 VPC 子網路。這個參數會覆寫預設的 Dataflow 工作站服務帳戶。 |

由於 Prophet 訓練工作會在 Dataflow 上執行，因此一開始會有 5 到 7 分鐘的啟動時間。如要縮短額外的執行時間，您可以縱向擴充或橫向擴充。舉例來說，如要縱向擴充，請將機器類型從 `n1-standard-1` 改為 `e2-highcpu-8`。如要橫向擴充，請將工作站數量從 `1` 增加到 `200`。

### 資料分割參數

訓練管線提供下列分割資料的選項：

| Data split | Description | Parameters |
|---|---|---|
| Default split | Agent Platform 會隨機選取 80% 的資料列作為訓練集、10% 作為驗證集、10% 作為測試集。Agent Platform 會使用時間欄位來判斷資料列的時間先後順序。 | None |
| Fraction split | Agent Platform 會使用您提供的值，將資料分割為訓練集、驗證集與測試集。Agent Platform 會使用時間欄位來判斷資料列的時間先後順序。 | - `training_fraction` - `validation_fraction` - `test_fraction` |
| Timestamp split | Agent Platform 會使用 `training_fraction`、`validation_fraction` 與 `test_fraction` 的值，將資料分割為訓練集、驗證集與測試集。Agent Platform 會使用 `timestamp_split_key` 欄位來判斷資料列的時間先後順序。 | - `training_fraction` - `validation_fraction` - `test_fraction` - `timestamp_split_key` |
| Manual (predefined) split | Agent Platform 會使用 `predefined_split_key` 欄位中的 TRAIN、VALIDATE 或 TEST 值來分割資料。 | - `predefined_split_key` |

您可以在 `get_prophet_train_pipeline_and_parameters` 中定義資料分割參數，如下所示：

| Parameter name | Type | Definition |
|---|---|---|
| `predefined_split_key` | String | 包含 TRAIN、VALIDATE 或 TEST 值的欄位名稱。如果您使用手動（預先定義）分割，請設定這個值。 |
| `training_fraction` | Float | 要指派給訓練集的資料百分比。如果您使用比例分割或時間戳記分割，請設定這個值。 |
| `validation_fraction` | Float | 要指派給驗證集的資料百分比。如果您使用比例分割或時間戳記分割，請設定這個值。 |
| `test_fraction` | Float | 要指派給測試集的資料百分比。如果您使用比例分割或時間戳記分割，請設定這個值。 |
| `timestamp_split_key` | String | 包含資料分割用時間戳記的欄位名稱。如果您使用時間戳記分割，請設定這個值。 |

### 視窗參數

Gemini Enterprise Agent Platform 會使用滾動視窗策略，從輸入資料產生預測視窗。如果您未設定視窗參數，Agent Platform 會使用 Count 策略，預設最大值為 `100,000,000`。訓練管線提供下列滾動視窗策略：

| Rolling window strategy | Description | Parameters |
|---|---|---|
| Count | Agent Platform 產生的視窗數量不得超過使用者提供的最大值。如果輸入資料集的資料列數量少於視窗數量上限，系統會使用每個資料列來產生視窗。否則，Agent Platform 會執行隨機取樣來選取資料列。視窗數量的預設值為 `100,000,000`。視窗數量上限不得超過 `100,000,000`。 | `window_max_count` |
| Stride | Agent Platform 會每隔 X 個輸入資料列取用一個資料列來產生視窗，最多產生 100,000,000 個視窗。這個選項適用於季節性或週期性推論。舉例來說，您可以將步幅長度值設為 `7`，將預測限制為每週的單一天。值的範圍可以是 `1` 到 `1000`。 | `window_stride_length` |
| Column | 您可以在輸入資料中加入一個欄位，其值為 `True` 或 `False`。Agent Platform 會針對該欄位值為 `True` 的每個輸入資料列產生視窗。`True` 與 `False` 值可以按任何順序設定，只要 `True` 資料列的總數少於 `100,000,000` 即可。建議使用布林值，但也接受字串值。字串值不區分大小寫。 | `window_column` |

您可以在 `get_prophet_train_pipeline_and_parameters` 中定義視窗參數，如下所示：

| Parameter name | Type | Definition |
|---|---|---|
| `window_column` | String | 包含 `True` 與 `False` 值的欄位名稱。 |
| `window_stride_length` | Integer | 步幅長度的值。 |
| `window_max_count` | Integer | 視窗數量上限。 |

## 使用 Prophet 進行推論

Agent Platform 的 [Prophet 模型訓練管線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-prophet.md.txt#train)會為資料中的每個時間序列建立一個 Prophet 模型。推論管線會依時間序列 ID 彙總輸入資料，並分別計算每個時間序列的推論。接著，管線會將推論結果拆分，以符合 [Agent Platform Forecasting](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt) 的格式。

下列範例程式碼示範如何執行 Prophet 推論管線：

    job = aiplatform.PipelineJob(
        ...
        template_path=prediction_job_spec_path,
        parameter_values=prediction_parameter_values,
        ...
    )
    job.run(...)

管線與參數值是由下列函式定義。

    (
        prediction_job_spec_path,
        prediction_parameter_values,
    ) = utils.get_prophet_prediction_pipeline_and_parameters(
        ...
    )

以下是 `get_prophet_prediction_pipeline_and_parameters` 參數的子集：

| Parameter name | Type | Definition |
|---|---|---|
| `project` | String | 您的專案 ID。 |
| `location` | String | 您的區域。 |
| `model_name` | String | 模型資源的名稱。字串格式如下：`projects/{project}/locations/{location}/models/{model}`。 |
| `time_column` | String | 時間欄位。您必須指定時間欄位，且每個資料列都必須有值。時間欄位表示進行某次觀測的時間。 |
| `time_series_identifier_column` | String | 時間序列識別碼欄位。您必須指定時間序列識別碼欄位，且每個資料列都必須有值。預測訓練資料通常包含多個時間序列，識別碼會告訴 Agent Platform，訓練資料中的某次觀測屬於哪個時間序列。同一時間序列中的所有資料列，在時間序列識別碼欄位中都具有相同的值。常見的時間序列識別碼可能是產品 ID、門市 ID 或區域。您可以只用單一時間序列來訓練預測模型，此時時間序列識別碼欄位中所有資料列的值都相同。不過，Agent Platform 更適合包含兩個以上時間序列的訓練資料。為獲得最佳結果，請為您用來訓練模型的每個欄位使用至少 10 個時間序列。 |
| `target_column` | String | 您希望模型預測的欄位（值）。 |
| `data_source_csv_filenames` | String | 儲存在 Cloud Storage 中的 CSV 的 URI。 |
| `data_source_bigquery_table_path` | String | BigQuery 資料表的 URI。 |
| `bigquery_destination_uri` | String | 所選目的地資料集的 URI。如果未設定這個值，系統會在專案中建立新的資料集來存放資源。 |
| `machine_type` | String | 用於批次推論的機器類型。 |
| `max_num_workers` | Integer | 用於批次推論的工作站數量上限。 |
