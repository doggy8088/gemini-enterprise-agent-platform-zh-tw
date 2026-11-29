---
title: "訓練預測模型"
original_title: "Train a forecast model"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁說明如何使用 Google Cloud 控制台或 Agent Platform API，
從表格資料集訓練預測模型。

## 開始之前

訓練預測模型之前，請先完成下列事項：

- [準備訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt)
- [建立 Agent Platform 資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset.md.txt)

## 訓練模型

### Google Cloud 控制台

1. 在 Google Cloud 控制台的 Agent Platform 區段中，前往
   **Datasets** 頁面。

   [前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 按一下要用來訓練模型的資料集名稱，開啟
   其詳細資訊頁面。

3. 如果您的資料類型使用註解集，請選取要用於這個模型的註解集。

4. 按一下 **Train new model**。

5. 選取 **Other**。

6. 在 **Training method** 頁面中，設定下列項目：


   1. 選取模型訓練方法。詳情請參閱[模型訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#training-methods)。

   2. 按一下 **Continue**。

   <br />

7. 在 **Model details** 頁面中，設定下列項目：


   1. 輸入新模型的顯示名稱。

   2. 選取目標欄位。

      目標欄位是模型要預測的值。
      進一步瞭解
      [目標欄位需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)。
   3. 如果您尚未在資料集上設定
      [**Series identifier** 與 **Timestamp** 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)，
      請立即選取。

   4. 選取 **Data granularity**。如果想使用假日效應建模，請選取 `Daily`。瞭解[如何選擇資料細微性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#granularity)。

   5. **選用**：在 **Holiday regions** 下拉式選單中，選擇一或多個
      地理區域以啟用假日效應建模。在訓練期間，
      Agent Platform 會根據 **Timestamp** 欄位中的日期與指定的
      地理區域，在模型內建立假日類別特徵。只有在 **Data granularity**
      設定為 `Daily` 時，才能選取這個選項。依預設，假日效應建模處於停用狀態。如需
      瞭解用於假日效應建模的地理區域，請參閱
      [假日區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#holiday-regions)。

   6. 輸入 **Context window** 與 **Forecast horizon**。


      預測範圍會決定模型針對推論資料的每一列，
      將目標值預測到未來多遠的位置。
      **Forecast horizon** 以 **Data granularity** 為單位指定。


      上下文視窗會設定模型在訓練期間（以及進行預測時）往回看多遠。
      換句話說，對於每個訓練資料點，
      上下文視窗會決定模型往回看多遠以尋找預測模式。
      **Context window** 以 **Data granularity** 為單位指定。

      進一步瞭解[預測視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。
   7. 如果想將測試資料集匯出至 BigQuery，
      請勾選 **Export test dataset to BigQuery** 並提供
      資料表的名稱。

   8. 如果想手動控制資料切分或設定預測
      視窗，請開啟 **Advanced options**。

   9. 預設資料切分是時間順序切分，標準比例為 80/10/10。
      如果想手動指定哪些列要指派給哪個切分，請選取 **Manual** 並指定資料切分欄位。

      進一步瞭解
      [資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)。
   10. 為預測視窗產生選取滾動視窗策略。預設策略為 **Count**。

       - **Count**：在提供的文字方塊中設定視窗數量的最大值。
       - **Stride**：在提供的文字方塊中設定步幅長度的值。
       - **Column**：從提供的下拉式選單中選取適當的欄位名稱。

       詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。
   11. 按一下 **Continue**。

   <br />

8. 在 **Training options** 頁面中，設定下列項目：


   1. 如果尚未執行，請按一下 **Generate statistics**。

      產生統計資料會填入 **Transformation** 下拉式
      選單。
   2. 檢閱欄位清單，並排除不應用於訓練模型的
      欄位。

      如果您使用資料切分欄位，應將其納入。
   3. 檢閱為納入的特徵選取的轉換方式，並視需要
      進行更新。

      包含所選轉換方式無效資料的列
      會從訓練中排除。進一步瞭解
      [轉換方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)。
   4. 針對納入訓練的每個欄位，指定 **Feature type**，
      說明該特徵與其時間序列的關係，以及在預測時是否可用。進一步瞭解
      [特徵類型與可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。

   5. 如果想指定權重欄位、變更最佳化
      目標，或啟用階層式預測，請開啟
      **Advanced options**。

   6. **選用**。如果想指定權重欄位，請從
      下拉式清單中選取。進一步瞭解
      [權重欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#weight)。

   7. **選用**。如果想選取最佳化目標，請從清單中選取。進一步瞭解
      [最佳化目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#optimization-objectives)。

   8. **選用**。如果想使用階層式預測，請選取 **Enable
      hierarchical forecasting**。您可以在三種分組選項中選擇：

      - `No grouping`
      - `Group by columns`
      - `Group all`

      您也可以選擇設定下列彙總損失權重：
      - `Group total weight`。只有在選取 `Group by columns` 或 `Group all` 選項時，才能設定這個欄位。
      - `Temporal total weight`。
      - `Group temporal total weight`。只有在選取 `Group by columns` 或 `Group all` 選項時，才能設定這個欄位。

      進一步瞭解
      [階層式預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical.md.txt)。
   9. 按一下 **Continue**。

   <br />

9. 在 **Compute and pricing** 頁面中，設定下列項目：


   1. 輸入您希望模型訓練的最長時數。這項
      設定有助於為訓練成本設定上限。實際
      經過的時間可能比這個值長，因為建立新模型還涉及
      其他操作。

      建議的訓練時間與預測範圍的大小
      以及訓練資料有關。
      下表提供一些預測訓練執行的範例，以及
      訓練出高品質模型所需的訓練時間範圍。

      | 列數 | 特徵 | 預測範圍 | 訓練時間 |
      |---|---|---|---|
      | 12 million | 10 | 6 | 3-6 hours |
      | 20 million | 50 | 13 | 6-12 hours |
      | 16 million | 30 | 365 | 24-48 hours |

      如需瞭解訓練定價資訊，請參閱
      [定價頁面](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data)。
   2.
      按一下 **Start Training**。

      模型訓練可能需要數小時，視資料的大小與複雜度以及
      訓練預算（如果有指定）而定。您可以關閉這個分頁，
      稍後再回來。當模型完成訓練時，您會收到一封電子郵件。

      <br />


      > [!NOTE]
      > 存放於 Cloud Storage 或 BigQuery 中的表格訓練資料不會匯入 Agent Platform。（從本機檔案匯入時，檔案會匯入 Cloud Storage。）建立含有表格資料的資料集時，資料會與資料集建立關聯。建立資料集之後，您對 Cloud Storage 或 BigQuery 中的資料來源所做的變更，會納入後續使用該資料集訓練的模型。開始模型訓練時，會拍攝資料集的快照。

      <br />

   <br />

### API

> [!NOTE]
> 存放於 Cloud Storage 或 BigQuery 中的表格訓練資料不會匯入 Agent Platform。（從本機檔案匯入時，檔案會匯入 Cloud Storage。）建立含有表格資料的資料集時，資料會與資料集建立關聯。建立資料集之後，您對 Cloud Storage 或 BigQuery 中的資料來源所做的變更，會納入後續使用該資料集訓練的模型。開始模型訓練時，會拍攝資料集的快照。

請選取適用於您的語言或環境的分頁：

### REST


您可以使用
[trainingPipelines.create](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines/create.md.txt) 指令
來訓練模型。


在使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">LOCATION</var>：您的區域。
- <var translate="no">PROJECT</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。
- <var translate="no">TRAINING_PIPELINE_DISPLAY_NAME</var>：為這項操作建立的訓練管線的顯示名稱。
- <var translate="no">TRAINING_TASK_DEFINITION</var>：模型訓練方法。
  - Time series Dense Encoder (TiDE)  
    `gs://google-cloud-aiplatform/schema/trainingjob/definition/time_series_dense_encoder_forecasting_1.0.0.yaml`
  - Temporal Fusion Transformer (TFT)  
    `gs://google-cloud-aiplatform/schema/trainingjob/definition/temporal_fusion_transformer_time_series_forecasting_1.0.0.yaml`
  - AutoML (L2L)  
    `gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_forecasting_1.0.0.yaml`
  - Seq2Seq+  
    `gs://google-cloud-aiplatform/schema/trainingjob/definition/seq2seq_plus_time_series_forecasting_1.0.0.yaml`

  詳情請參閱[模型訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#training-methods)。
- <var translate="no">TARGET_COLUMN</var>：您希望這個模型預測的欄位（值）。
- <var translate="no">TIME_COLUMN</var>：時間欄位。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)。
- <var translate="no">TIME_SERIES_IDENTIFIER_COLUMN</var>：時間序列識別碼欄位。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)。
- <var translate="no">WEIGHT_COLUMN</var>：（選用）權重欄位。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#weight)。
- <var translate="no">TRAINING_BUDGET</var>：您希望模型訓練的最長時間，以毫節點小時為單位（1,000 毫節點小時等於一節點小時）。
- <var translate="no">GRANULARITY_UNIT</var>：用於訓練資料細微性以及預測範圍與上下文視窗的單位。可以是 `minute`、`hour`、`day`、`week`、`month` 或 `year`。如果想使用假日效應建模，請選取 `day`。[瞭解如何選擇資料細微性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#granularity)。
- <var translate="no">GRANULARITY_QUANTITY</var>：構成訓練資料中觀測值間隔的細微性單位數量。所有單位都必須為 1，只有分鐘可以是 1、5、10、15 或 30。[瞭解如何選擇資料細微性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#granularity)。
- <var translate="no">GROUP_COLUMNS</var>：訓練輸入資料表中用於識別階層層級分組的欄位名稱。這些欄位必須是 \`time_series_attribute_columns\`。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical.md.txt)。
- <var translate="no">GROUP_TOTAL_WEIGHT</var>：群組彙總損失相對於個別損失的權重。如果設為 \`0.0\` 或未設定，則會停用。如果未設定群組欄位，所有時間序列都會被視為同一群組的一部分，並彙總所有時間序列。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical.md.txt)。
- <var translate="no">TEMPORAL_TOTAL_WEIGHT</var>：時間彙總損失相對於個別損失的權重。如果設為 \`0.0\` 或未設定，則會停用。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical.md.txt)。
- <var translate="no">GROUP_TEMPORAL_TOTAL_WEIGHT</var>：總彙總損失（群組 x 時間）相對於個別損失的權重。如果設為 \`0.0\` 或未設定，則會停用。如果未設定群組欄位，所有時間序列都會被視為同一群組的一部分，並彙總所有時間序列。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/hierarchical.md.txt)。
- <var translate="no">HOLIDAY_REGIONS</var>：（選用）您可以選取一或多個地理區域以啟用假日效應建模。在訓練期間，Agent Platform 會根據 <var translate="no">TIME_COLUMN</var> 中的日期與指定的地理區域，在模型內建立假日類別特徵。如要啟用，請將 <var translate="no">GRANULARITY_UNIT</var> 設為 `day`，並在 <var translate="no">HOLIDAY_REGIONS</var> 欄位中指定一或多個區域。依預設，假日效應建模處於停用狀態。詳情請參閱[假日區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#holiday-regions)。
- <var translate="no">FORECAST_HORIZON</var>：預測範圍會決定模型針對推論資料的每一列，將目標值預測到未來多遠的位置。預測範圍以資料細微性 (<var translate="no">GRANULARITY_UNIT</var>) 為單位指定。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。
- <var translate="no">CONTEXT_WINDOW</var>：上下文視窗會設定模型在訓練期間（以及進行預測時）往回看多遠。換句話說，對於每個訓練資料點，上下文視窗會決定模型往回看多遠以尋找預測模式。上下文視窗以資料細微性 (<var translate="no">GRANULARITY_UNIT</var>) 為單位指定。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)。
- <var translate="no">OPTIMIZATION_OBJECTIVE</var>：依預設，Agent Platform 會將均方根誤差 (RMSE) 降至最低。如果想為預測模型選擇不同的最佳化目標，請從[預測模型的最佳化目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#optimization-objectives)中選擇一個選項。如果選擇將分位數損失降至最低，也必須為 <var translate="no">QUANTILES</var> 指定一個值。
- <var translate="no">PROBABILISTIC_INFERENCE</var>：（選用）如果設為 `true`，Agent Platform 會為預測的機率分佈建模。機率推論可以透過處理雜訊資料並量化不確定性來提高模型品質。如果指定了 <var translate="no">QUANTILES</var>，Agent Platform 也會傳回機率分佈的分位數。機率推論僅與 `Time series Dense Encoder (TiDE)` 及 `AutoML (L2L)` 訓練方法相容。機率推論與階層式預測及 `minimize-quantile-loss` 最佳化目標不相容。
- <var translate="no">QUANTILES</var>：用於 `minimize-quantile-loss` 最佳化目標與機率推論的分位數。請提供最多五個介於 `0` 與 `1` 之間（不含端點）的不重複數字。
- <var translate="no">TIME_SERIES_ATTRIBUTE_COL</var>：做為時間序列屬性的欄位名稱。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。
- <var translate="no">AVAILABLE_AT_FORECAST_COL</var>：在預測時已知值的共變數欄位名稱。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。
- <var translate="no">UNAVAILABLE_AT_FORECAST_COL</var>：在預測時未知值的共變數欄位名稱。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。
- <var translate="no">TRANSFORMATION_TYPE</var>：為用於訓練模型的每個欄位提供的轉換類型。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)。
- <var translate="no">COLUMN_NAME</var>：具有指定轉換類型的欄位名稱。用於訓練模型的每個欄位都必須指定。
- <var translate="no">MODEL_DISPLAY_NAME</var>：新訓練模型的顯示名稱。
- <var translate="no">DATASET_ID</var>：訓練資料集的 ID。
- 您可以提供 `Split` 物件來控制資料切分。如需瞭解如何控制資料切分，請參閱[使用 REST 控制資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#data-split)。
- 您可以提供 `windowConfig` 物件來設定滾動視窗策略，以便產生預測視窗。詳情請參閱[使用 REST 設定滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt#rolling-window)。
- <var translate="no">PROJECT_NUMBER</var>：您的專案自動產生的[專案編號](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines
```


請求 JSON 主體：

```
{
    "displayName": "TRAINING_PIPELINE_DISPLAY_NAME",
    "trainingTaskDefinition": "TRAINING_TASK_DEFINITION",
    "trainingTaskInputs": {
        "targetColumn": "TARGET_COLUMN",
        "timeColumn": "TIME_COLUMN",
        "timeSeriesIdentifierColumn": "TIME_SERIES_IDENTIFIER_COLUMN",
        "weightColumn": "WEIGHT_COLUMN",
        "trainBudgetMilliNodeHours": TRAINING_BUDGET,
        "dataGranularity": {"unit": "GRANULARITY_UNIT", "quantity": GRANULARITY_QUANTITY},
        "hierarchyConfig": {"groupColumns": GROUP_COLUMNS, "groupTotalWeight": GROUP_TOTAL_WEIGHT, "temporalTotalWeight": TEMPORAL_TOTAL_WEIGHT, "groupTemporalTotalWeight": GROUP_TEMPORAL_TOTAL_WEIGHT}
        "holidayRegions" : ["HOLIDAY_REGIONS_1", "HOLIDAY_REGIONS_2", ...]
        "forecast_horizon": FORECAST_HORIZON,
        "context_window": CONTEXT_WINDOW,
        "optimizationObjective": "OPTIMIZATION_OBJECTIVE",
        "quantiles": "QUANTILES",
        "enableProbabilisticInference": "PROBABILISTIC_INFERENCE",
        "time_series_attribute_columns": ["TIME_SERIES_ATTRIBUTE_COL_1", "TIME_SERIES_ATTRIBUTE_COL_2", ...]
        "available_at_forecast_columns": ["AVAILABLE_AT_FORECAST_COL_1", "AVAILABLE_AT_FORECAST_COL_2", ...]
        "unavailable_at_forecast_columns": ["UNAVAILABLE_AT_FORECAST_COL_1", "UNAVAILABLE_AT_FORECAST_COL_2", ...]
        "transformations": [
            {"TRANSFORMATION_TYPE_1":  {"column_name" : "COLUMN_NAME_1"} },
            {"TRANSFORMATION_TYPE_2":  {"column_name" : "COLUMN_NAME_2"} },
            ...
    },
    "modelToUpload": {"displayName": "MODEL_DISPLAY_NAME"},
    "inputDataConfig": {
      "datasetId": "DATASET_ID",
    }
}
```

如要傳送請求，請展開下列其中一個選項：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：**下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/trainingPipelines/TRAINING_PIPELINE_ID",
  "displayName": "myModelName",
  "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_tabular_1.0.0.yaml",
  "modelToUpload": {
    "displayName": "myModelName"
  },
  "state": "PIPELINE_STATE_PENDING",
  "createTime": "2020-08-18T01:22:57.479336Z",
  "updateTime": "2020-08-18T01:22:57.479336Z"
}
```

### Python

如需瞭解如何安裝或更新 Vertex AI SDK for Python，請參閱[安裝 Vertex AI SDK for Python](https://docs.cloud.google.com/vertex-ai/docs/start/use-vertex-ai-python-sdk)。

詳情請參閱
[Python API 參考文件](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)。

    def create_training_pipeline_forecasting_time_series_dense_encoder_sample(
        project: str,
        display_name: str,
        dataset_id: str,
        location: str = "us-central1",
        model_display_name: str = "my_model",
        target_column: str = "target_column",
        time_column: str = "date",
        time_series_identifier_column: str = "time_series_id",
        unavailable_at_forecast_columns: List[str] = [],
        available_at_forecast_columns: List[str] = [],
        forecast_horizon: int = 1,
        data_granularity_unit: str = "week",
        data_granularity_count: int = 1,
        training_fraction_split: float = 0.8,
        validation_fraction_split: float = 0.1,
        test_fraction_split: float = 0.1,
        budget_milli_node_hours: int = 8000,
        timestamp_split_column_name: str = "timestamp_split",
        weight_column: str = "weight",
        time_series_attribute_columns: List[str] = [],
        context_window: int = 0,
        export_evaluated_data_items: bool = False,
        export_evaluated_data_items_bigquery_destination_uri: Optional[str] = None,
        export_evaluated_data_items_override_destination: bool = False,
        quantiles: Optional[List[float]] = None,
        enable_probabilistic_inference: bool = False,
        validation_options: Optional[str] = None,
        predefined_split_column_name: Optional[str] = None,
        sync: bool = True,
    ):
        aiplatform.init(project=project, location=location)

        # Create training job
        forecasting_tide_job = aiplatform.TimeSeriesDenseEncoderForecastingTrainingJob(
            display_name=display_name,
            optimization_objective="minimize-rmse",
        )

        # Retrieve existing dataset
        dataset = aiplatform.TimeSeriesDataset(dataset_id)

        # Run training job
        model = forecasting_tide_job.run(
            dataset=dataset,
            target_column=target_column,
            time_column=time_column,
            time_series_identifier_column=time_series_identifier_column,
            unavailable_at_forecast_columns=unavailable_at_forecast_columns,
            available_at_forecast_columns=available_at_forecast_columns,
            forecast_horizon=forecast_horizon,
            data_granularity_unit=data_granularity_unit,
            data_granularity_count=data_granularity_count,
            training_fraction_split=training_fraction_split,
            validation_fraction_split=validation_fraction_split,
            test_fraction_split=test_fraction_split,
            predefined_split_column_name=predefined_split_column_name,
            timestamp_split_column_name=timestamp_split_column_name,
            weight_column=weight_column,
            time_series_attribute_columns=time_series_attribute_columns,
            context_window=context_window,
            export_evaluated_data_items=export_evaluated_data_items,
            export_evaluated_data_items_bigquery_destination_uri=export_evaluated_data_items_bigquery_destination_uri,
            export_evaluated_data_items_override_destination=export_evaluated_data_items_override_destination,
            quantiles=quantiles,
            enable_probabilistic_inference=enable_probabilistic_inference,
            validation_options=validation_options,
            budget_milli_node_hours=budget_milli_node_hours,
            model_display_name=model_display_name,
            sync=sync,
        )

        model.wait()

        print(model.display_name)
        print(model.resource_name)
        print(model.uri)
        return model

## 使用 REST 控制資料切分

您可以控制訓練資料在訓練集、驗證集與測試集之間的切分方式。使用切分欄位手動指定每一列的資料切分，並在 JSON 請求的 `inputDataConfig` 中將其做為 `PredefinedSplit` [`Split` 物件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#InputDataConfig)提供。

<var translate="no">DATA_SPLIT_COLUMN</var> 是包含資料切分值
(`TRAIN`、`VALIDATION`、`TEST`) 的欄位。

```json
"predefinedSplit": {
  "key": DATA_SPLIT_COLUMN
},
```

進一步瞭解[資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)。

## 使用 REST 設定滾動視窗策略

提供 `windowConfig` 物件來設定滾動視窗策略，以便產生預測視窗。預設策略為 `maxCount`。

- 如要使用 `maxCount` 選項，請將下列內容新增至 JSON 請求的 `trainingTaskInputs`。 <var translate="no">MAX_COUNT_VALUE</var> 是指視窗數量的最大值。

  ````json
    "windowConfig": {
      "maxCount": MAX_COUNT_VALUE
    },
    ```
  ````
- 如要使用 `strideLength` 選項，請將下列內容新增至 JSON 請求的 `trainingTaskInputs`。 <var translate="no">STRIDE_LENGTH_VALUE</var> 是指步幅長度的值。

  ````json
    "windowConfig": {
      "strideLength": STRIDE_LENGTH_VALUE
    },
    ```
  ````
- 如要使用 `column` 選項，請將下列內容新增至 JSON 請求的 `trainingTaskInputs`。 <var translate="no">COLUMN_NAME</var> 是指具有 `True` 或 `False` 值的欄位名稱。

  ````json
    "windowConfig": {
      "column": "COLUMN_NAME"
    },
    ```
  ````

詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。

## 後續步驟

- [評估模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt).
