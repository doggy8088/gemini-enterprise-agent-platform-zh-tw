---
title: "結構描述"
original_title: "Schemas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/schemas"
lastmod: "2026-11-20T00:25:24+00:00"
---

要開始執行監控工作，模型監控需要知道表格資料集的結構描述，才能正確解析輸入承載。

- 對於 AutoML 模型，模型監控會自動解析結構描述，因為 Gemini Enterprise Agent Platform 已經可以存取您的訓練資料。

- 對於自訂訓練模型：

  - 模型監控可以自動解析使用標準鍵值輸入格式的模型的結構描述。

  - 對於不使用鍵值輸入格式的自訂訓練模型，您可能需要在[建立監控工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring)時提供結構描述。

  結構描述的產生方式取決於您是為線上推論端點還是批次推論啟用模型監控。

## 線上推論端點的結構描述解析

對於線上推論端點，您可以讓模型監控自動解析結構描述，或在建立監控工作時上傳結構描述。

### 自動結構描述解析

為線上端點啟用偏斜或漂移偵測後，模型監控通常可以自動解析輸入結構描述。進行自動結構描述解析時，模型監控會分析前 1,000 個輸入請求來判斷結構描述。

自動結構描述解析在輸入請求採用鍵值對格式時效果最佳，其中 `"key"` 是特徵名稱，`"value"` 是特徵值。例如：

```
"key":"value"
```

```
{"TenYearCHD":"0", "glucose":"5.4", "heartRate":"1", "age":"30",
"prevalentStroke":"0", "gender":"f", "ethnicity":"latin american"}
```

如果輸入不是 `"key":"value"` 格式，模型監控會嘗試識別每個特徵的資料類型，並自動為每個輸入指派預設特徵名稱。

### 自訂執行個體結構描述

您可以在[建立模型監控工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring)時提供自己的輸入結構描述，以確保模型監控正確解析模型的輸入。

這個結構描述稱為*分析執行個體結構描述*。結構描述檔案會指定輸入承載的格式、每個特徵的名稱，以及每個特徵的類型。

結構描述必須以 [Open API](https://swagger.io/specification/#schema) 格式寫成 YAML 檔案。以下範例是採用 `object` 格式的推論請求：

```yaml
type: object
properties:
  age:
    type: string
  BMI:
    type: number
  TenYearCHD:
    type: string
  cigsPerDay:
    type: array
    items:
      type: string
  BPMeds:
    type: string
required:
- age
- BMI
- TenYearCHD
- cigsPerDay
- BPMeds
```

- `type` 表示您的推論請求屬於下列哪一種格式：

  - `object`：鍵值對
  - `array`：陣列形式
  - `string`：csv 字串
- `properties` 表示每個個別特徵的類型。

- 如果請求採用陣列或 csv 字串格式，請在 `required` 欄位中指定每個請求所列特徵的順序。

如果您的推論請求採用陣列或 csv 字串格式，請將任何缺少的特徵表示為空值。例如，假設有一個包含五個特徵的推論請求：

`[feature_a, feature_b, feature_c, feature_d, feature_e]`

如果 `feature_c` 允許缺少值，缺少 `feature_c` 的請求範例會是：`{[1, 2, , 4, 6]}`。清單長度仍為 5，中間有一個空值。

## 批次推論的結構描述解析

對於批次推論，您可以讓模型監控自動解析結構描述，或在建立監控工作時上傳結構描述。

### 自動結構描述解析

如果您在建立監控工作時沒有提供結構描述，模型監控會推斷特徵的資料類型，並根據您的訓練資料產生結構描述。

模型監控還需要知道哪個特徵是目標欄位，也就是要預測的特徵。目標欄位會從結構描述和特徵偏斜指標中排除。您可以在建立監控工作時指定目標欄位。

#### 目標欄位指定

如果您在建立監控工作時沒有指定目標欄位，模型監控會將訓練資料中最後一個特徵名稱標示為目標欄位。

例如，模型監控會將這份 CSV 訓練資料中的 `column_c` 標示為目標欄位，因為 `column_c` 位於第一列的末尾：

```yaml
column_a, column_b, column_d, column_c
1,"a", 2, "c"
2,"b", 342, "d"
```

同樣地，模型監控會將這個 JSONL 檔案中的 `column_c` 標示為目標欄位，因為 `column_c` 位於第一列的末尾：

```yaml
{"column_a": 1, "column_b": "a", "column_d": 2, "column_c": "c" }
{"column_a": 2, "column_b": "b", "column_c": "d",  "column_d": 342}
```

在這兩個範例中，最終的結構描述只包含 `column_a`、`column_b` 和 `column_d`。

### 自訂結構描述

您的自訂結構描述會指定輸入承載的格式、每個特徵的名稱，以及每個特徵的類型。

結構描述必須以 [Open API](https://swagger.io/docs/specification/data-models/data-types/#object) 語法寫成 YAML 檔案。以下範例是採用 `object` 格式的推論請求：

```yaml
type: object
properties:
  age:
    type: string
  BMI:
    type: number
  TenYearCHD:
    type: string
  cigsPerDay:
    type: array
    items:
      type: string
  BPMeds:
    type: string
required:
- age
- BMI
- TenYearCHD
- cigsPerDay
- BPMeds
```

模型監控會根據 JSON Lines [批次推論輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-batch-predictions.md.txt#input_data_requirements)計算特徵偏斜。如果您的資料類型包含陣列，輸入資料中陣列的長度必須等於 yaml 檔案中指定的特徵數量。否則，模型監控會將陣列長度不正確的推論執行個體排除在特徵偏斜計算之外。

例如，下列資料類型中的陣列包含兩個特徵：

- Array：`{[[1, 2]]}`

- "Key"/"Value"：`{"key": 0, "values": [[1, 2]]}`

對應的結構描述也必須指定兩個特徵：

```yaml
type: object
properties:
  name:
    type: string
  age:
    type: number
required:
- name
- age
```

## 後續步驟

- 為您的模型[啟用偏斜與漂移偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/using-model-monitoring.md.txt)。
- 在 Colab 中試用範例筆記本[（在 Colab 中開啟）](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)，或[在 GitHub 上查看](https://www.github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb)。
