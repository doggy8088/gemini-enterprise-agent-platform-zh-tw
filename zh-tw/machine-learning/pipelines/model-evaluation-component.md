---
title: "模型評估元件"
original_title: "Model Evaluation Component"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component"
lastmod: "2026-11-20T00:25:24+00:00"
---

模型評估元件會將真實標籤資料與[批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component.md.txt)
結果做為輸入，並產生評估指標。真實標籤資料是指經人工判定為「正確標示」的資料，通常以您用來訓練模型的測試資料集中的目標欄位形式提供。如要進一步瞭解，請參閱 [Agent Platform 中的模型評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction.md.txt)。

Agent Platform 提供下列模型評估元件：


- [`ModelEvaluationClassificationOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationClassificationOp)
- [`ModelEvaluationForecastingOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationForecastingOp)
- [`ModelEvaluationRegressionOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationRegressionOp)

<br />

## 模型類型支援

下表列出各個模型評估元件支援的模型類型：

| 模型評估元件 | 支援的模型類型 |
|---|---|
| `ModelEvaluationClassificationOp` | - AutoML 表格或圖片 - 自訂表格 |
| `ModelEvaluationRegressionOp` | - AutoML 表格 - 自訂表格 |
| `ModelEvaluationForecastingOp` | - AutoML 表格 |

## 移除目標欄位

對於某些模型類型，[`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component.md.txt) 元件
要求您從資料集中排除目標欄（真實標籤資料）。

## 為表格資料集設定及格式化切片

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

切片是指具有指定特徵的表格資料子集。切片指標可為 AutoML 表格與自訂訓練分類模型提供更細緻的評估指標。

例如，假設有一個寵物領養資料集，模型經過訓練，可預測寵物是否會在一週內被領養。雖然查看整個資料集的指標很有用，但您可能也想瞭解與寵物品種和年齡相關的指標。換言之，您感興趣的是資料集的以下子集：

| 特徵 | 值 |
|---|---|
| `age (in years)` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| `species` | "dog", "cat", "rabbit" |

這種細緻的分析有助於找出模型最容易出錯的地方，或確保模型在關鍵資料子集上表現良好。

### 設定切片

如要設定切片，請建立包含下列設定的 JSON 檔案：

```
{
  "FEATURE": {
    "KIND": {
      CONFIG
    }
  }
}
```

其中：

- <var translate="no">FEATURE</var> 是您要為其建立切片的特徵。例如 `age`。

- <var translate="no">KIND</var> 是下列其中一種：

  - `value`

    `value` 會針對特徵的單一值建立單一切片。請將
    <var translate="no">CONFIG</var> 指定為鍵值組合，其中鍵為 `float_value` 或
    `string_value`。例如 `"float_value": 1.0`。

    下列範例設定會建立單一切片，其中包含 `age` 為 `1` 的資料：

    ```
    {
      "age": {
        "value": {
          "float_value": 1.0
        }
      }
    }
    ```
  - `range`

    `range` 會建立單一切片，其中包含指定範圍內的資料。請將
    <var translate="no">CONFIG</var> 指定為兩個鍵值組合，其中鍵為 `low`
    和 `high`。

    下列範例設定會建立單一切片，其中包含 `age` 介於 `1` 至 `3` 之間任何值的資料：

    ```
    {
      "age": {
        "range": {
          "low": 1,
          "high": 3
        }
      }
    }
    ```
  - `all_values`

    `all_values` 會針對特徵的每個可能標籤分別建立切片。請將
    <var translate="no">CONFIG</var> 指定為 `"value": true`。

    下列範例設定會建立三個切片，分別對應
    `"dog"`、`"cat"` 和 `"rabbit"`：

    ```
    {
      "species": {
        "all_values": {
          "value": true
        }
      }
    }
    ```

您也可以使用多個特徵來建立一或多個切片。

下列設定會建立單一切片，其中包含 `age` 介於 `1` 至 `3` 之間且 `species` 為 `"dog"` 的資料：

```
{
  "age": {
    "range": {
      "low": 1,
      "high": 3
    }
  },
  "species": {
    "value": {
      "string_value": "dog"
    }
  }
}
```

下列設定會建立多個切片，針對資料集中每個不重複的品種各建立一個切片，且 `age` 為 `1`。

```
{
  "species": {
    "all_values": {
      "value": true
    }
  },
  "age": {
    "value": {
      "float_value": 1.0
    }
  }
}
```

產生的切片包含範例資料集中的下列資料：

- **切片 1：**`age:1` 與 `species:"dog"`

- **切片 2：**`age:1` 與 `species:"cat"`

- **切片 3：**`age:1` 與 `species:"rabbit"`

### 格式化切片

如要為 `ModelEvaluationClassificationOp` 元件格式化切片，請執行下列步驟：

1. 建立 `slicing_spec`。例如：

   ```
   from google.cloud.aiplatform_v1.types.ModelEvaluationSlice.Slice import SliceSpec
   from google.cloud.aiplatform_v1.types.ModelEvaluationSlice.Slice.SliceSpec import SliceConfig

   slicing_spec = SliceSpec(configs={ 'feature_a': SliceConfig(SliceSpec.Value(string_value='label_a') ) })
   ```
2. 建立清單來儲存切片設定。例如：

   ```
   slicing_specs = []
   ```
3. 將每個 `slicing_spec` 格式化為 JSON 或字典。例如：

   ```
   slicing_spec_json = json_format.MessageToJson(slicing_spec)

   slicing_spec_dict = json_format.MessageToDict(slicing_spec)
   ```
4. 將每個 `slicing_spec` 合併為清單。例如：

   ```
   slicing_specs.append(slicing_spec_json)
   ```
5. 將 `slicing_specs` 做為參數傳遞給 `ModelEvaluationClassificationOp`
   元件。例如：

   ```
   ModelEvaluationClassificationOp(slicing_specs=slicing_specs)
   ```

### 格式化公平性指標設定切片

如要評估模型的[公平性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/intro-evaluation-fairness.md.txt)，請使用下列元件：

- [`DetectDataBiasOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.0.0/api/preview/model_evaluation.html#preview.model_evaluation.DetectDataBiasOp): 傳回您傳入此元件之切片的[資料偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/data-bias-metrics.md.txt)。

- [`DetectModelBiasOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.0.0/api/preview/model_evaluation.html#preview.model_evaluation.DetectModelBiasOp): 傳回您傳入此元件之切片的[模型偏差指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/model-bias-metrics.md.txt)。

如要為 `DetectDataBiasOp` 和 `DetectModelBiasOp` 元件格式化切片，請執行下列步驟：

1. 建立 `BiasConfig`。例如：

   ```
   from google.cloud.aiplatform_v1.types.ModelEvaluation import BiasConfig
   from google.cloud.aiplatform_v1.types.ModelEvaluationSlice.Slice import SliceSpec
   from google.cloud.aiplatform_v1.types.ModelEvaluationSlice.Slice.SliceSpec import SliceConfig

   bias_config = BiasConfig(bias_slices=SliceSpec(configs={ 'feature_a': SliceConfig(SliceSpec.Value(string_value='label_a') ) }))
   ```
2. 建立清單來儲存偏差設定。例如：

   ```
   bias_configs = []
   ```
3. 將每個 `bias_config` 格式化為 JSON 或字典。例如：

   ```
   bias_config_json = json_format.MessageToJson(bias_config)

   bias_config_dict = json_format.MessageToDict(bias_config)
   ```
4. 將每個 `bias_config` 合併為清單。例如：

   ```
   bias_configs.append(bias_config_json)
   ```
5. 將 `bias_configs` 做為參數傳遞給 `DetectDataBiasOp` 或 `DetectModelBiasOp`
   元件。例如：

   ```
   DetectDataBiasOp(bias_configs=bias_configs)

   DetectModelBiasOp(bias_configs=bias_configs)
   ```

## 必要的輸入參數

模型評估元件的必要輸入參數會因您評估的模型類型而異。

### AutoML 模型

訓練 AutoML 模型時，Gemini Enterprise Agent Platform 會使用預設結構定義。只有在您使用非預設結構定義訓練模型時，才需要提供模型評估元件的某些輸入參數。

您可以從下列 Cloud Storage 位置查看及下載結構定義檔案：  

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

下列分頁會顯示各個表格模型類型的批次預測輸出檔案範例與必要輸入參數：

### 分類


預設結構定義包含下列欄位：

- `scores`: array
- `classes`: array


下列是目標欄為 `male` 的批次預測輸出檔案範例：

```
{
  "instance": {
    "male": "1",
    "age": "49",
    "heartRate": "67",
    "education": "medium_high",
    "totChol": "282",
    "diaBP": "79",
    "BPMeds": "0",
    "currentSmoker": "current_high",
    "cigsPerDay": "25",
    "prevalentStroke": "stroke_0",
    "prevalentHyp": "hyp_0",
    "TenYearCHD": "FALSE",
    "diabetes": "0",
    "sysBP": "134",
    "BMI": "26.87",
    "glucose": "78"
    },
  "prediction": {
      "scores": [0.3666940927505493, 0.6333059072494507],
      "classes": ["0", "1"]
    }
}
          
```

下表說明 `ModelEvaluationClassificationOp` 元件搭配表格模型的必要參數：

| 評估元件參數 | 是否必要 |
|---|---|
| `target_field_name` | 是 |
| `prediction_label_column` | 預設結構定義不需要。如使用非預設結構定義，請使用 `prediction.classes`。 |
| `prediction_score_column` | 預設結構定義不需要。如使用非預設結構定義，請使用 `prediction.scores`。 |
| `evaluation_class_labels` | 預設結構定義不需要。如使用非預設結構定義，請使用 `["0","1"]`。 |

### 迴歸


預設結構定義包含下列欄位：

- `value`: float
- `lower_bound`: float
- `upper_bound`: float


下列是目標欄為 `age` 的批次預測輸出檔案範例：

```
{
  "instance": {
    "BPMeds": "0",
    "diabetes": "0",
    "diaBP": "65",
    "cigsPerDay": "45",
    "prevalentHyp": "hyp_0",
    "age": "46",
    "male": "1",
    "sysBP": "112.5",
    "glucose": "78",
    "BMI": "27.48",
    "TenYearCHD": "FALSE",
    "totChol": "209",
    "education": "high",
    "prevalentStroke": "stroke_0",
    "heartRate": "75",
    "currentSmoker": "current_high"
  },
  "prediction": {
    "value": 44.96103286743164,
    "lower_bound": 44.61349868774414,
    "upper_bound": 44.590206146240234
  }
}
          
```

下表說明 `ModelEvaluationRegressionOp` 元件搭配表格模型的必要參數：

| 評估元件參數 | 是否必要 |
|---|---|
| `target_field_name` | 是 |
| `prediction_label_column` | 迴歸模型不需要。 |
| `prediction_score_column` | 預設結構定義不需要。如使用非預設結構定義，請使用 `prediction.value`。 |
| `evaluation_class_labels` | 迴歸模型不需要。 |

### 預測

對於表格預測模型，`BatchPredictionJob`
元件要求您從資料集中排除目標欄（真實標籤資料）。


預設結構定義包含下列欄位：

- `id`: string
- `displayNames`: string
- `type`: enum
- `timeSegmentStart`: string
- `timeSegmentEnd`: string
- `confidence`: float


下列是目標欄為 `sale_dollars` 的 CSV 檔案範例：

```
date,store_name,city,zip_code,county,sale_dollars
2020-03-17,Thriftway,,,,774.08999999999992
2020-03-10,Thriftway,,,,1160.67
2020-03-03,Thriftway,,,,2247.24
2020-06-08,New Star / Fort Dodge,,,,753.98
2020-06-01,New Star / Fort Dodge,,,,967.73
2020-01-10,Casey's General Store #1280 / Fort Dodge,,,,1040.92
2020-10-30,KUM & GO #76 / ADAIR,Adair,50002,ADAIR,1387.02
          
```


`TargetFieldDataRemoverOp` 元件會在將檔案傳送至 `BatchPredictionJob`
元件之前移除目標欄：

```
date,store_name,city,zip_code,county
2020-03-17,Thriftway,nan,nan,nan
2020-03-10,Thriftway,nan,nan,nan
2020-03-03,Thriftway,nan,nan,nan
2020-06-08,New Star / Fort Dodge,nan,nan,nan
2020-06-01,New Star / Fort Dodge,nan,nan,nan
2020-01-10,Casey's General Store #1280 / Fort Dodge,nan,nan,nan
2020-10-30,KUM & GO #76 / ADAIR,Adair,50002.0,ADAIR
          
```


下列是不含目標欄 `sale_dollars` 的批次預測輸出檔案範例：

```
{
  "instance": {
    "content": "gs://kbn-us-central1-test/datasets/text/happy_11556.txt",
    "mimeType":"text/plain"
  },
  "prediction": {
    "ids":    ["7903916851837534208","3292230833410146304","986387824196452352","2139309328803299328","5598073842623840256","6750995347230687232","4559431178561519616"],
    "displayNames": ["affection","bonding","achievement","exercise","nature","enjoy_the_moment","leisure"],
    "confidences": [0.99483216,0.005162797,4.1117933E-6,3.9997E-7,2.4624453E-7,1.9969502E-7,1.16997434E-7]
  }
}
          
```

下表說明 `ModelEvaluationForecastingOp` 元件搭配表格模型的必要參數：

| 評估元件參數 | 是否必要 |
|---|---|
| `target_field_name` | 是 |
| `prediction_label_column` | 預測模型不需要。 |
| `prediction_score_column` | 預設結構定義不需要。如使用非預設結構定義，請使用 `"prediction.value"`。 |
| `evaluation_class_labels` | 預測模型不需要。 |
| `ground_truth_gcs_source` | 是：含有目標欄之原始資料集的 Cloud Storage 連結。 |
| `ground_truth_format` | 是：原始資料集的格式。例如 `"jsonl"`、`"csv"` 或 `"bigquery"`。 |

### 自訂訓練模型

對於自訂訓練模型，[`BatchPredictionJob`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component.md.txt) 元件
要求您從資料集中排除目標欄（真實標籤資料）。您可以使用 [`TargetFieldDataRemoverOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/google_cloud_pipeline_components.experimental.evaluation.html#google_cloud_pipeline_components.experimental.evaluation.TargetFieldDataRemoverOp) 元件，讓工作流程更有效率。

下列範例顯示自訂訓練表格分類模型的批次預測輸出檔案與必要輸入參數：

### 分類


典型的結構定義包含下列欄位：

- `instance`：輸入資料的陣列，順序與模型訓練資料集的欄相同。
- `prediction`：輸入資料的陣列，順序與模型訓練資料集的欄相同。


下列是目標欄為 `species` 的 CSV 資料集範例：

```
petal_length,petal_width,sepal_length,sepal_width,species
6.4,2.8,5.6,2.2,2
5.0,2.3,3.3,1.0,1
4.9,2.5,4.5,1.7,2
4.9,3.1,1.5,0.1,0
          
```


`TargetFieldDataRemoverOp` 元件會在將檔案傳送至批次預測元件之前移除目標欄：

```
petal_length,petal_width,sepal_length,sepal_width
6.4,2.8,5.6,2.2
5.0,2.3,3.3,1.0
4.9,2.5,4.5,1.7
4.9,3.1,1.5,0.1
          
```


下列是不含目標欄 `species` 的批次預測輸出檔案範例：

```
{
  "instance": [5.6, 2.5, 3.9, 1.1],
  "prediction": [0.0005816521588712931, 0.9989032745361328, 0.0005150380893610418]
}
{
  "instance": [5.0, 3.6, 1.4, 0.2],
  "prediction": [0.999255359172821, 0.000527293945197016, 0.00021737271163146943]
}
{
  "instance": [6.0, 2.9, 4.5, 1.5],
  "prediction": [0.00025063654175028205, 0.9994204044342041, 0.00032893591560423374]
}
          
```

下表說明 `ModelEvaluationClassificationOp` 元件搭配自訂訓練模型的必要參數：

| 評估元件參數 | 是否必要 |
|---|---|
| `target_field_name` | 是 |
| `prediction_label_column` | 必須為空；自訂訓練模型中不存在此欄。 |
| `prediction_score_column` | 預設結構定義不需要；`JSONL`、`CSV` 或 `BIGQUERY` 格式會自動設定。 |
| `evaluation_class_labels` | 是。長度必須與輸出預測陣列相同。 |
| `ground_truth_gcs_source` | 是：含有目標欄之原始資料集的 Cloud Storage 連結。 |
| `ground_truth_format` | 是：原始資料集的格式。例如 `"jsonl"`、`"csv"` 或 `"bigquery"`。 |

## 不使用 Agent Platform 產生的批次預測進行模型評估

您可以將模型評估管線元件與並非在 Agent Platform 中產生的批次預測搭配使用。不過請注意，模型評估管線元件的輸入必須是批次預測目錄，其中包含符合下列前置詞的檔案：

- `prediction.results-`

- `explanation.results-`

- `predictions_`

## API 參考資料

- 如要查看元件參考資料，請參閱
  [Google Cloud SDK 模型評估元件參考頁面](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/api/v1/model_evaluation.html)。

- 如要查看如何在 Gemini Enterprise Agent Platform 上使用模型評估元件的範例，請參閱 [建立評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/using-model-evaluation.md.txt#create-evaluation) 中列出的筆記本。

## 版本記錄與版本資訊

如要進一步瞭解 Google Cloud Pipeline Components SDK 的版本記錄與變更，請參閱 [Google Cloud Pipeline Components SDK 版本資訊](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.23.0/release.html)。