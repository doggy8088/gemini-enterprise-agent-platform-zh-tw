---
title: "執行監控工作"
original_title: "Run a monitoring job"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/run-monitoring-job"
lastmod: "2026-11-20T00:25:30+00:00"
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

執行工作時，Model Monitoring v2 會使用目標資料集與基準資料集的資料、計算指標，並可能產生快訊。Model Monitoring v2 提供隨選工作（用於臨時監控）或排程工作（用於持續監控）。無論選擇哪種方式，每個工作都是一次批次執行。

如需進一步瞭解監控目標與受支援的模型，請參閱 [Model Monitoring v2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt#v2)與[設定模型監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring.md.txt)。

## 隨選執行工作

執行一次性的監控工作。請設定目標資料集與基準資料集，以及要監控的目標監控規格。您的設定會覆寫模型監控器所定義的任何預設值（如果已設定）。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按您要執行監控工作的模型監控器。

3. 在模型監控器詳細資料頁面中，點按「Run now」以設定監控工作。

4. 設定工作，或使用模型監控器中定義的預設值。

5. 點按「Run」。

### Python SDK

```python
from vertexai.resources.preview import ml_monitoring

FEATURE_THRESHOLDS = {
  "culmen_length_mm": 0.001,
  "body_mass_g": 0.002,
}

FEATURE_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.001,
  default_numeric_alert_threshold=0.002,
  feature_alert_thresholds=FEATURE_THRESHOLDS,
)

PREDICTION_OUTPUT_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.001,
  default_numeric_alert_threshold=0.001,
)

FEATURE_ATTRIBUTION_SPEC=ml_monitoring.spec.FeatureAttributionSpec(
  default_alert_threshold=0.0003,
  feature_alert_thresholds={"cnt_ad_reward":0.0001},
)

EXPLANATION_SPEC=ExplanationSpec(
  parameters=ExplanationParameters(
      {"sampled_shapley_attribution": {"path_count": 2}}
  ),
  metadata=ExplanationMetadata(
      inputs={
          "cnt_ad_reward": ExplanationMetadata.InputMetadata({
              "input_tensor_name": "cnt_ad_reward",
              "encoding": "IDENTITY",
              "modality": "numeric"
          }),
          ...
      },
      ...
  )
)

TRAINING_DATASET=ml_monitoring.spec.MonitoringInput(
  gcs_uri=TRAINING_URI,
  data_format="csv"
)

TARGET_DATASET=ml_monitoring.spec.MonitoringInput(
  table_uri=BIGQUERY_URI
)

model_monitoring_job=my_model_monitor.run(
  display_name=JOB_DISPLAY_NAME,
  baseline_dataset=TRAINING_DATASET,
  target_dataset=TARGET_DATASET,
  tabular_objective_spec=ml_monitoring.spec.TabularObjective(
      # Optional: set to monitor input feature drift.
      feature_drift_spec=FEATURE_DRIFT_SPEC,

      # Optional: set to monitor prediction output drift.
      prediction_output_drift_spec=PREDICTION_OUTPUT_DRIFT_SPEC,

      # Optional: set to monitor feature attribution drift.
      feature_attribution_spec=FEATURE_ATTRIBUTION_SPEC
  ),

  # Optional: additional configurations to override default values.
  explanation_config=EXPLANATION_SPEC,
  notification_spec=NOTIFICATION_SPEC,
  output_spec=OUTPUT_SPEC
)
```

## 排程持續執行

您可以為模型監控器設定一或多個排程執行。若要使用附有時間規格的持續監控，您的資料集必須含有時間戳記資料欄，以便 Model Monitoring v2 能夠從指定時間範圍擷取資料。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按您要設定持續監控的模型監控器。

3. 點按「Schedule a recurring run」。

4. 設定目標資料集與基準資料集，然後點按「Continue」。

5. 設定要監控的目標、其閾值，以及產生快訊時的通知設定。

6. 點按「Continue」。

7. 為定期工作設定排程：

   1. 為排程器指定名稱。
   2. 在「Start time」欄位中，指定第一個工作開始的時間。
   3. 在「Frequency」欄位中，使用 [cron 運算式](https://docs.cloud.google.com/scheduler/docs/configuring/cron-job-schedules.md.txt)設定頻率，然後設定時區。
   4. 在「Ends」欄位中，指定排程器結束的時間。
8. 點按「Create」。

### Python SDK

若要設定監控工作的頻率，請使用 [cron 運算式](https://docs.cloud.google.com/scheduler/docs/configuring/cron-job-schedules.md.txt)。

```python
my_model_monitoring_schedule=my_model_monitor.create_schedule(
  display_name=SCHEDULE_DISPLAY_NAME,
  # Every day at 0:00(midnight)
  cron='"0 * * * *"',
  baseline_dataset=ml_monitoring.spec.MonitoringInput(
      endpoints=[ENDPOINT_RESOURCE_NAME],
      offset="24h",
      window="24h",
  ),
  target_dataset=ml_monitoring.spec.MonitoringInput(
      endpoints=[ENDPOINT_RESOURCE_NAME],
      window="24h"
  ),
  tabular_objective_spec=ml_monitoring.spec.TabularObjective(
      # Optional: set to monitor input feature drift.
      feature_drift_spec=FEATURE_DRIFT_SPEC,

      # Optional: set to monitor prediction output drift.
      prediction_output_drift_spec=PREDICTION_OUTPUT_DRIFT_SPEC,

      # Optional: set to monitor feature attribution drift.
      feature_attribution_spec=FEATURE_ATTRIBUTION_SPEC
  ),

  # Optional: additional configurations to override default values.
  explanation_config=EXPLANATION_SPEC,
  output_spec=OUTPUT_SPEC,
  notification_spec=NOTIFICATION_SPEC,
)
```

### 暫停或繼續排程

您可以暫停與繼續排程，以跳過或暫時停止監控工作執行。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按含有要修改的排程的模型監控器。

3. 在詳細資料頁面中，前往「Schedules」分頁。

4. 點按要修改的排程。

5. 點按「Pause」或「Resume」以暫停或繼續排程。

### Python SDK

```python
# Pause schedule
my_model_monitor.pause_schedule(my_monitoring_schedule.name)

# Resume schedule
my_model_monitor.resume_schedule(my_monitoring_schedule.name)
```

### 刪除排程

如果您不再使用某個排程，請將其刪除。您現有的資料以及先前建立的任何工作都會保留。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按含有要修改的排程的模型監控器。

3. 在詳細資料頁面中，前往「Schedules」分頁。

4. 點按要修改的排程。

5. 點按「Delete」，再點按一次「Delete」以確認。

### Python SDK

```python
my_model_monitor.delete_schedule(my_monitoring_schedule.name)
```

## 分析監控工作結果

您可以使用 Google Cloud console 將每個監控目標的資料分佈視覺化，並瞭解哪些變化導致了漂移。

視覺化呈現會顯示直方圖，比較目標資料與基準資料之間的資料分佈。根據您的容忍程度，您可以決定調整特徵產生管線或重新訓練模型。

### 查看工作詳細資料

查看監控工作執行的詳細資料，例如受監控特徵清單，以及哪些特徵產生了快訊。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按含有要分析的工作的模型監控器。

3. 在「Monitor details」頁面中，點按「Runs」分頁。

4. 在執行清單中，點按某次執行以查看其詳細資料，例如執行中包含的所有特徵。

   下列範例顯示 **country** 特徵的分佈比較，來自批次預測工作。Google Cloud console 也會根據指標提供比較的詳細資料，例如不重複值數量、平均值與標準差。

   ![顯示目標資料集與基準資料集的特徵分佈範例直方圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/job-details.png)

### 查看特徵詳細資料

查看特徵資訊以及包含該特徵的監控工作清單。

### Console

1. 在 Google Cloud console 中，前往「Monitoring」頁面。

   [前往 Monitoring](https://console.cloud.google.com/agent-platform/model-monitoring/model-monitors)
2. 點按含有要分析的工作的模型監控器。

3. 在「Overview」分頁中，您可以查看摘要，其中包括所有受監控目標的漂移趨勢（如果您已設定持續監控）。您也可以深入瞭解特定目標，查看詳細資料，例如受監控的特徵名稱與監控執行清單。

   下列範例顯示 **country** 特徵的分佈比較。直方圖下方，您可以看到哪些執行產生了快訊，或選取另一個含有該特徵監控資料的監控工作。

   ![顯示目標資料集與基準資料集的輸入資料分佈範例直方圖。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/model-monitoring/images/feature-drift.png)
