---
title: "表格資料類型"
original_title: "Data Types Tabular"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明 Agent Platform 如何處理 AutoML 模型的不同類型表格資料。

## Gemini Enterprise Agent Platform 中的轉換簡介

### 模型訓練

輸入的表格資料必須先經過轉換，才能用於模型訓練。轉換會指明特定資料特徵的功能。

支援以下轉換：

- [Categorical](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#categorical-transf)
- [Text](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#text-transf)
- [Numeric](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#numeric-transf)
- [Timestamp](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#timestamp)

如果您的資料來源是 Cloud Storage 中的 CSV 檔案，必須使用逗號 (",") 作為分隔符號。Agent Platform 使用 [RFC 4180](https://tools.ietf.org/html/rfc4180) CSV 格式。

如果您的資料來源是 BigQuery，且您正在執行分類或迴歸，您可以納入由多個資料基元組成的資料。這些複合資料類型必須先經過預處理，才能套用轉換。支援以下複合資料類型：

- [Struct](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#struct)
- [Array](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#array)

如果類型值遺失或為 null，Gemini Enterprise Agent Platform 會根據您的模型目標，以及套用於該特徵的轉換來處理。如需詳情，請參閱[遺失或 null 值的處理方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)。

### 推論

用於推論的資料格式必須與用於訓練的格式相符。如需詳情，請參閱[推論的資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#format-for-prediction)。

## Agent Platform 轉換

套用類別、文字、數值或時間戳記轉換，為 AutoML 模型訓練做好準備。

### Categorical

套用類別轉換會使該特徵代表某個類別中的值，也就是名目層級。這些值僅依名稱不同而有所區別，沒有順序。您可以使用數字來代表類別值，但這些值彼此之間沒有數值關係。也就是說，類別 1 並不「大於」類別 0。

以下是類別值的一些範例：

- Boolean - `true`、`false`。
- Country - 例如 `"USA"`、`"Canada"`、`"China"`。
- HTTP status code - 例如 `"200"`、`"404"`、`"500"`。

類別值會區分大小寫；拼字差異會被視為不同類別（例如「Color」與「Colour」不會合併）。

當您以具有類別轉換的特徵訓練模型時，Agent Platform 會對該特徵套用以下資料轉換，並使用任何能為訓練提供訊號的轉換：

- 類別字串維持原樣，不變更大小寫、標點符號、拼字或時態。
- 將類別名稱轉換為字典查詢索引，並為每個索引生成嵌入。
- 在訓練資料集中出現次數少於 5 次的類別，會被視為「unknown」類別。「unknown」類別有其專屬的特殊查詢索引與產生的嵌入。

類別轉換可套用於 CSV 檔案中的 STRING 資料，或下列 BigQuery 資料類型：

- INT64
- NUMERIC, BIGNUMERIC
- FLOAT64
- BOOL
- STRING
- DATE
- DATETIME
- TIME
- TIMESTAMP

### Text

文字轉換會使特徵被用作自由形式的文字，通常由文字 token 組成。

以下是文字值的一些範例：

- `"The quick brown fox"`
- `"This restaurant is the best! The food is delicious"`

對於預測模型，文字轉換不支援用於[共變量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)特徵。

當您以具有文字轉換的特徵訓練模型時，Agent Platform 會對該特徵套用以下資料轉換，並使用任何能為訓練提供訊號的轉換：

- 文字維持原樣，不變更大小寫、標點符號、拼字或時態。
-
  將文字 token 化為單字，並從單字生成 1-gram 與 2-gram。將每個 n-gram 轉換為字典查詢索引，並為每個索引生成嵌入。使用平均值，將所有元素的嵌入合併為單一嵌入。


  [Tokenization](https://www.tensorflow.org/text#unicodescripttokenizer) 是以 unicode script 邊界為基礎。
- 遺失值有其專屬的查詢索引與產生的嵌入。
- 停用詞不會受到特殊處理，也不會被移除。

文字轉換可套用於 CSV 檔案中的 STRING 資料，或下列 BigQuery 資料類型：

- STRING
- DATETIME

### Numeric

數值轉換會使資料欄被用作序數或定量數字。這些數字可以互相比較，也就是說，兩個不同的數字可以小於或大於彼此。

前置或尾隨的空白會被修剪。

下表顯示數值轉換的所有相容格式：

| Format | Examples | Notes |
|---|---|---|
| Numeric string | "101", 101.5" | The period character (".") is the only valid decimal delimiter. "101,5" and "100,000" are not valid numeric strings. |
| Scientific notation | "1.12345E+11", "1.12345e+11" | See note for numeric strings regarding decimal delimiters. |
| Not a number | "NAN", "nan", "+NAN" | Case is ignored. Prepended plus ("+") or minus ("-") characters are ignored. Interpreted as NULL value. |
| Infinity | "INF", "+inf" | Case is ignored. Prepended plus ("+") or minus ("-") characters are ignored. Interpreted as NULL value. |

如果具有數值轉換的資料欄中的值不符合這些格式之一，則整列會被排除在訓練之外，或該值會被視為 [null](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)。您在選取數值轉換時，可以在這兩種結果之間選擇。

當您以具有數值轉換的特徵訓練模型時，Agent Platform 會對該特徵套用以下資料轉換，並使用任何能為訓練提供訊號的轉換：

- 轉換為 float32 的值。
- 值的 z_score。
- 以分位數為基礎的值的值區索引。值區大小為 100。
- 當值大於或等於 0 時的 log(value+1)。否則，不套用此轉換，且該值被視為遺失值。
- 當值大於或等於 0 時 log(value+1) 的 z_score。否則，不套用此轉換，且該值被視為遺失值。
- 指出該值是否為 null 的布林值。
- 具有無效數值輸入的資料列（例如無法剖析為 float32 的字串）不會納入訓練與推論。
- 極端值／離群值不會受到任何特殊處理。

數值轉換可套用於 CSV 檔案中的 STRING 資料，或下列 BigQuery 資料類型：

- INT64
- NUMERIC, BIGNUMERIC
- FLOAT64
- STRING
- TIMESTAMP

### Timestamp

Timestamp 轉換會使特徵被用作時間點，以帶有時區的民用時間，或 Unix 時間戳記表示。只有具有 Timestamp 轉換的特徵，才能用於[時間欄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-time)。

如果民用時間未指定時區，預設為 UTC。

下表顯示所有相容的時間戳記字串格式：

| Format | Example | Notes |
|---|---|---|
| `%E4Y-%m-%d` | "2017-01-30" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%E4Y/%m/%d` | "2017/01/30" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%Y/%m/%d %H:%M:%E*S` | "2017/01/30 23:59:58" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%d-%m-%E4Y` | "30-11-2018" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%d/%m/%E4Y` | "30/11/2018" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%d-%B-%E4Y` | "30-November-2018" | See [the Abseil documentation](https://github.com/abseil/abseil-cpp/blob/8207907f4f7fbaeeaa2b7340c76875e06fd345ba/absl/time/time.h#L1264-L1313) for a description of this format. |
| `%Y-%m-%dT%H:%M:%E*S%Ez` | "2019-05-17T23:56:09.05+00:00" | RFC 3339. Specify the time zone offset (`z`) in the format: `±HH:MM[:SS[.ffffff]]` |
| Unix timestamp string in seconds | "1541194447" | Only for times between 01/Jan/1990 and 01/Jan/2030. |
| Unix timestamp string in milliseconds | "1541194447000" | Only for times between 01/Jan/1990 and 01/Jan/2030. |
| Unix timestamp string in microseconds | "1541194447000000" | Only for times between 01/Jan/1990 and 01/Jan/2030. |
| Unix timestamp string in nanoseconds | "1541194447000000000" | Only for times between 01/Jan/1990 and 01/Jan/2030. |

如果具有時間戳記轉換的資料欄中的值不符合這些格式之一，則整列會被排除在訓練之外，或該值會被視為 [null](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)。您在選取時間戳記轉換時，可以在這兩種結果之間選擇。

當您以具有時間戳記轉換的特徵訓練模型時，Agent Platform 會對該特徵套用以下資料轉換，並使用任何能為訓練提供訊號的轉換：

- 套用 **Numerical** 資料欄的轉換。
- 判定年、月、日與星期幾。將時間戳記的每個值視為 **Categorical** 資料欄。
- 無效的數值（例如超出典型時間戳記範圍的值，或極端值）不會受到特殊處理，也不會被移除。
- 具有無效時間戳記輸入的資料列（例如無效的時間戳記字串）不會納入訓練與推論。

時間戳記轉換可套用於 CSV 檔案中的 STRING 資料，或下列 BigQuery 資料類型：

- INT64
- STRING
- DATE
- DATETIME
- TIMESTAMP

## 複合資料類型

有時您需要納入由多個資料基元組成的資料，例如陣列或結構。複合資料類型僅在使用 BigQuery 作為資料來源時可用，且不支援用於預測模型。

### Struct

結構可用於表示一組已標記的欄位。結構具有欄位名稱清單，每個名稱都與一種資料類型相關聯。所有結構值的欄位清單及其資料類型必須相同。

以下是結構的一些範例：

- Blood pressure - `{"timestamp": 1535761416, "systolic": 110, "diastolic": 70}`
- Product - `{"name": "iPhone", price: 1000}`

您使用 BigQuery STRUCT 資料類型來表示結構。

結構值會自動展平為欄位。Agent Platform 會根據展平欄位的轉換類型，對其套用資料轉換。

### Array

陣列可用於表示值清單。所含的值必須接受相同的轉換類型。您可以在陣列中納入結構；陣列中的所有結構都必須具有相同的結構。

Agent Platform 將陣列處理為代表相對權重。換句話說，陣列中較後面出現的項目，權重比靠近開頭的項目更高。

以下是陣列的一些範例：

- Product categories:

  `["Clothing", "Women", "Dress", ...]`
- Most recent purchases:

  `["iPhone", "Laptop", "Suitcase", ...]`
- User records:

  `[{"name": "Joelle", ID: 4093}, {"name": "Chloe", ID: 2047}, {"name": "Neko", ID: 3432}, ...]`

您使用 BigQuery ARRAY 資料類型來表示陣列。

Agent Platform 套用的資料轉換，取決於套用於陣列的轉換類型：

| Array type | Transformation |
|---|---|
| **Numerical array** | - All transformations for **Numerical** types applied to the average of the last N items where N = {1, 2, 4, 8, all}. So the items most heavily emphasized are the ones towards the end of the array, not the beginning. - The average of empty arrays is treated as zero. |
| **Categorical array** | - For each element in the array of the last N items where N = {1, 2, 4, 8, all}, convert the category name to a dictionary lookup index and generate an embedding for each index. Combine the embedding of all elements into a single embedding using the mean. - Empty arrays treated as an embedding of zeroes. |
| **Text array** | - Concatenate all text values in the array into a single text value using a space (" ") as a delimiter, and then treat the result as a single text value. Apply the transformations for **Text** columns. - Empty arrays treated as an embedding of zeroes. |
| **Timestamp array** | - Apply the transformations for **Numerical** columns to the average of the last N items of the array. N = {1, 2, 4, 8, all}. This means that the items most heavily emphasized are the ones towards the end of the array. |
| **Struct array** | - The structs in the array are flattened into individual fields, and assembled into arrays by field. The array transformation (as described in this table) is applied, according to the field type for that array. |

## 遺失或 null 值的處理方式

遺失值的處理方式，取決於您的模型目標，以及套用於該特徵的轉換。

### Classification and Regression

對於分類與迴歸模型，null 值會為類別與文字轉換產生嵌入；對於其他轉換，null 值會維持為 null。

### Forecasting

對於預測模型，null 值會從周圍資料中填補。（沒有將 null 值維持為 null 的選項。）如果您偏好控制 null 值的填補方式，可以明確地填補它們。最適合使用的值，可能取決於您的資料與您的業務問題。

遺失的資料列（例如特定日期沒有資料列，資料粒度為每日）是允許的，但 Agent Platform 不會為遺失的資料填補值。由於遺失的資料列可能會降低模型品質，您應盡可能避免遺失資料列。例如，如果某列遺失是因為當天的銷售數量為零，請為當天新增一列，並明確將銷售資料設為 0。

### 哪些值會被視為 null 值

訓練 AutoML 表格模型時，Agent Platform 會將下列值視為 null 值：

- BigQuery [NULL 值](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types.md.txt)。

- NaN 或無限的數值。

- 空字串。Agent Platform 不會修剪字串中的空格。也就是說，「 」*不*被視為 null 值。

- 可[轉換為 NaN 或無限數值](https://en.cppreference.com/w/c/string/byte/strtof)的字串。

  - 對於「NAN」：忽略大小寫，可在前面加上正號或負號。
  - 對於「INF」：忽略大小寫，可在前面加上正號或負號。
- 遺失值。

- 具有 Numeric 或 Timestamp 轉換的資料欄中，不符合該資料欄轉換有效格式的值。在此情況下，如果您指定具有無效值的資料列應使用於訓練，則無效值會被視為 null。

## 推論的資料格式

用於推論的資料格式必須與用於訓練的格式相符。

如果您是在 Cloud Storage 的 CSV 檔案中的資料上訓練模型，您的資料類型為 STRING。如果您使用 JSON 物件傳送推論請求，請確保鍵值對中的所有值也都是 STRING 類型。

如果您是在儲存在 BigQuery 中的資料上訓練模型，且您使用 JSON 物件傳送推論請求，JSON 鍵值對中值的資料類型必須使用下表中的對映：

| BigQuery data type | JSON data type |
|---|---|
| INT64 | String |
| NUMERIC, BIGNUMERIC | Number |
| FLOAT64 | Number |
| BOOL | Boolean |
| STRING | String |
| DATE | String |
| DATETIME | String |
| TIME | String |
| TIMESTAMP | String |
| Array | Array |
| STRUCT | Object |

例如，如果您的訓練資料包含 FLOAT64 類型的 `length` 特徵，以下 JSON 鍵值對是正確的：

```bash
"length":3.6,
```

相反地，以下 JSON 鍵值對會擲出錯誤：

```bash
"length":"3.6",
```

## 後續步驟

- 進一步瞭解 [BigQuery 資料類型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types.md.txt)
- 瞭解如何[準備您的表格訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt)
- 瞭解[建立表格訓練資料的最佳做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt)
