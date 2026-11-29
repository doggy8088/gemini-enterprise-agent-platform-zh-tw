---
title: "設定模型監控"
original_title: "Set up model monitoring"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring"
lastmod: "2026-11-20T00:25:38+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

開始監控模型之前，您必須先在 Gemini Enterprise Agent Platform Model Registry 註冊模型，然後建立模型監控器來設定監控詳細資訊。本頁說明如何註冊模型，並解釋您可以在監控設定中定義的所有規格。

模型監控 v2 僅支援表格模型。這些模型可以在 Agent Platform 或其他推論基礎架構上提供服務。

## 註冊模型

您可以監控部署在任何推論基礎架構上的模型，例如 Agent Platform 端點、GKE 或 BigQuery。若要註冊在 Agent Platform 中提供服務的模型，請參閱[匯入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。

對於在 Agent Platform 以外提供服務的模型，您可以註冊*參照*模型，也就是在其他資源上提供服務的模型的預留位置。註冊參照模型時，您需要註冊模型的名稱，如下列範例所示：

### Python SDK

```python
model = aiplatform.Model.upload(
 display_name="MODEL_NAME"
)
```

對於參照模型，模型監控可以支援來自 Cloud Storage 或 BigQuery 的資料集。您無法監控參照模型的特徵歸因。

## 資料來源

您可以監控儲存在下列來源的資料中的指標。不支援巢狀特徵。若要分析巢狀資料，請先將其扁平化。如果您的資料位於 BigQuery 中，您可以使用 SQL 來轉換巢狀特徵。

BigQuery
:   您可以提供 BigQuery 資料表 URI 或 SQL 查詢。若要指定時間範圍或設定持續監控，您的資料表必須包含時間戳記欄位，您可以在資料集中將其指定為 `timestamp_field`。

Cloud Storage
:   資料必須以 CSV 或 JSONL 格式儲存。對於 CSV 檔案，請將欄位名稱標頭放在檔案的第一列。

Agent Platform 批次預測工作
:   提供完整限定的批次預測工作資源名稱，即可監控批次預測工作。您可以在建立批次預測工作後立即執行監控工作，不必等到批次工作完成。模型監控 v2 會在批次預測工作完成後不久執行您的監控工作。

Agent Platform 端點記錄

:   您必須先在端點上啟用請求-回應記錄，才能開始監控該端點。不支援私人端點，因為私人端點不支援請求-回應記錄。

:   模型監控 v2 預期 Agent Platform 端點請求與回應的 JSON 格式遵循 [`predict` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)所使用的格式。`instances` 物件會以陣列形式插入記錄資料表的 `request_payload` 欄位：`[INSTANCE_1, INSTANCE_2]`。同樣地，`predictions` 物件會以陣列形式插入記錄資料表的 `response_payload` 欄位：`[PREDICTION_1, PREDICTION_2]`。

:   也支援其他方法（例如 raw predict），但您的資料必須遵循 API 參考文件中針對 [`predict` 方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)記載的請求與回應 JSON 格式。

Agent Platform 代管資料集

:   在 Agent Platform 中代管的資料集。如需更多資訊，請參閱[表格資料集格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets.md.txt#tabular_datasets)。

### 持續監控

持續監控（也稱為排程執行）可讓您按照自己設定的排程執行監控工作。使用[時間規格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring#time-spec)的持續模型監控僅支援 BigQuery 和 Agent Platform 端點記錄做為資料來源。

若要使用 BigQuery 做為持續監控的來源並搭配時間規格，您的資料表必須有時間戳記欄位。對於由 Agent Platform 端點記錄產生的 BigQuery 資料表，這些資料表已經包含 `logging_time` 時間戳記欄位。

做為一般性的 BigQuery 最佳化技巧，我們建議您依時間戳記[分割資料表](https://docs.cloud.google.com/bigquery/docs/partitioned-tables.md.txt)，以提升查詢效能並透過減少查詢讀取的位元組數來控制成本。

### 支援的資料類型

數值特徵與類別特徵皆受支援。您可以加入含有陣列的欄位，例如布林值、類別、字串或整數值的陣列。模型監控 v2 會將陣列扁平化，讓陣列中的每個元素成為一個獨立的值。

數值特徵對應至下列資料類型：

- Float
- Integer

類別特徵對應至下列資料類型：

- Boolean
- String
- Categorical

## 模型結構描述

模型監控 v2 會使用模型結構描述來解析您的資料。建立模型監控器時必須提供這個結構描述。對於 AutoML Tables，您不需要指定模型結構描述；Gemini Enterprise Agent Platform 模型監控會自動擷取。

以下範例顯示預期結構描述的一般結構：

### Python SDK

```python
ml_monitoring.spec.ModelMonitoringSchema(
  feature_fields=[
      ml_monitoring.spec.FieldSchema(
          name="FEATURE_NAME",
          data_type="DATA_TYPE",
          repeated=BOOLEAN
      )
  ],
    prediction_fields = [
      ml_monitoring.spec.FieldSchema(
          name="PREDICTION_NAME",
          data_type="DATA_TYPE",
          repeated=BOOLEAN
      )
  ],
  ground_truth_fields = [
      ml_monitoring.spec.FieldSchema(
          name="GROUND_TRUTH_NAME",
          data_type="DATA_TYPE",
          repeated=BOOLEAN
      )
  ]
)
```

如果欄位包含值的陣列，請將 `repeated` 設定為 `true`。

對於 AutoML Tables，當模型監控 v2 擷取模型結構描述時，它會使用訓練資料集中的特徵做為輸入特徵，並排除目標欄位。預測輸出會設定為 `predicted_{target_column}` 欄位。此外，模型監控 v2 擷取預測輸出值的方法取決於模型類型。對於 AutoML Tables 分類模型，Gemini Enterprise Agent Platform 模型監控會監控 argmax 標籤分佈。對於 AutoML Tables 迴歸模型，Gemini Enterprise Agent Platform 模型監控會監控值分佈。

## 基準資料集與目標資料集

基準資料集是您用來隨時間衡量指標的參照點。目標資料集包含較新的資料，可用來與基準資料集比較。模型監控 v2 會計算兩個資料集之間的指標，協助您追蹤模型的品質。基準資料集與目標資料集可以來自任何支援的資料來源。

做為目標與基準的範例，您可以將推論資料集（目標）與模型的訓練資料集（基準）比較，或將推論資料集（目標）與較早時期的推論資料集（基準）比較。

### 目標資料集

選取目標資料集時，模型監控 v2 可以處理整個資料集，或者您可以設定*時間範圍*，指定要讓模型監控 v2 檢查的資料量。例如，如果您指定 24 小時時間範圍，模型監控 v2 只會將最近 24 小時的資料與基準資料集比較。

對於資料漂移分析，如果處理的資料量不足，漂移可能會不穩定。較大的時間範圍有助於避免因樣本數過低而觸發的警示。

### 基準資料集

您可以將基準資料集設定為任何支援的資料來源，例如包含模型訓練資料的 Agent Platform 代管資料集。與目標資料集類似，您可以選擇讓模型監控 v2 處理整個資料集或特定時間範圍。

### 時間規格

您可以透過兩種方法設定監控時間規格：

- 時間範圍，包含開始時間與結束時間配對。
- 時間範圍與位移，指定要納入的資料量，以及比較資料集之間的時間間隔。

例如，當您想將最近的資料與先前收集的資料比較時，可以設定*位移*。位移指定目標資料集與基準資料集之間的時間間隔。舉例來說，假設您的目標資料集設定為一天的時間範圍，而基準設定為一週的位移，同樣搭配一天的時間範圍。

在這種情況下，目標資料集包含監控工作開始時間前 24 小時的資料。基準資料集包含完全一週前同一 24 小時期間的資料。

## 建立模型監控器

建立模型監控器可將監控詳細資訊與已在 Gemini Enterprise Agent Platform Model Registry 註冊的模型版本建立關聯。產生的資源稱為*模型監控器*。每個模型版本只能建立一個模型監控器。

建立模型監控器時，請指定模型名稱、版本及其結構描述。對於某些模型（例如 AutoML 模型），系統會為您提供結構描述。

您可以在模型監控器中選擇性設定[監控目標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#v2-objectives)、訓練資料集、監控輸出位置和通知設定。執行監控工作時，模型監控 v2 會將這些設定做為預設值使用。

> [!NOTE]
> **注意：**如果您指定輸出位置，監控服務代理程式（`service-PROJECT_NUMBER@gcp-sa-vertex-mm.iam.gserviceaccount.com`）必須對該位置具有寫入權限。如果您未指定位置，模型監控會在您的專案中建立預設的 Cloud Storage 值區來儲存監控結果；您不需要修改服務代理程式的權限。

### Console

1. 在 Google Cloud console 中，前往**監控**頁面。

   [前往監控](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 按一下**設定監控**。

3. 選取要監控的模型及其版本。

4. 如適用，請定義輸入特徵的結構描述、預測輸出，以及（如有）真值。

5. 選用：若要監控與訓練資料集之間的漂移，請指定資料集的位置。

6. 選用：若要指定用於匯出監控結果的現有 Cloud Storage 值區，請展開**進階選項**，然後選取值區。

7. 若要設定監控目標，請按一下**繼續**，或按一下**設定**以建立模型監控器。

   此設定會做為執行工作時的預設值。
8. 選取要監控的目標。針對每個目標，您可以設定要監控的指標和警示的閾值。

9. 指定電子郵件地址，以及（選用）在 Cloud Monitoring 中的通知管道，用於監控警示與通知。

### Python SDK

```python
from vertexai.resources.preview import ml_monitoring
from google.cloud.aiplatform_v1beta1.types import ExplanationSpec, ExplanationParameters, ExplanationMetadata

# Define Monitoring Schema. For AutoML models, this is optional if the schema information is available.
MONITORING_SCHEMA=ml_monitoring.spec.ModelMonitoringSchema(
  feature_fields=[
      ml_monitoring.spec.FieldSchema(
          name="sepal_length_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="sepal_width_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="petal_length_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="petal_width_cm",
          data_type="float"
      )
  ],
  prediction_fields = [
      ml_monitoring.spec.FieldSchema(
          name="predicted_species",
          data_type="categorical"
      )
  ]
)

TRAINING_DATASET = ml_monitoring.spec.MonitoringInput(
  gcs_uri=GCS_INPUT_URI,
  data_format=DATA_FORMAT,
)

DEFAULT_FEATURE_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.1,
  default_numeric_alert_threshold=0.1,
)

DEFAULT_PREDICTION_OUTPUT_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.1,
  default_numeric_alert_threshold=0.1,
)

DEFAULT_FEATURE_ATTRIBUTION_SPEC=ml_monitoring.spec.FeatureAttributionSpec(
  default_alert_threshold=0.0003,
  feature_alert_thresholds={"sepal_length_cm":0.0001},
)

EXPLANATION_SPEC=ExplanationSpec(
  parameters=ExplanationParameters(
      {"sampled_shapley_attribution": {"path_count": 2}}
  ),
  metadata=ExplanationMetadata(
      inputs={
          "sepal_length_cm": ExplanationMetadata.InputMetadata({
              "input_tensor_name": "sepal_length_cm",
              "encoding": "IDENTITY",
              "modality": "numeric",
          }),
          ...
      },
      ...
  )
)

DEFAULT_OUTPUT_SPEC = ml_monitoring.spec.output.OutputSpec(
  gcs_base_dir=GCS_OUTPUT_BASE_DIR
)

DEFAULT_NOTIFICATION_SPEC = ml_monitoring.spec.NotificationSpec(
  user_emails=['email@example.com']
)

my_model_monitor = ml_monitoring.ModelMonitor.create(
  display_name=MONITORING_JOB_DISPLAY_NAME,
  model_name=MODEL_RESOURCE_NAME,
  model_version_id=MODEL_VERSION_ID,
  model_monitoring_schema=MONITORING_SCHEMA,
  # The following fields are optional for creating the model monitor.
  training_dataset=TRAINING_DATASET,
  tabular_objective_spec=ml_monitoring.spec.TabularObjective(
      feature_drift_spec=DEFAULT_FEATURE_DRIFT_SPEC,
      prediction_output_drift_spec=DEFAULT_PREDICTION_OUTPUT_DRIFT_SPEC,
      feature_attribution_spec=DEFAULT_FEATURE_ATTRIBUTION_SPEC,
  ),
  explanation_spec=DEFAULT_FEATURE_ATTRIBUTION_SPEC,
  output_spec=DEFAULT_OUTPUT_SPEC,
  notification_spec=DEFAULT_NOTIFICATION_SPEC
)
```
