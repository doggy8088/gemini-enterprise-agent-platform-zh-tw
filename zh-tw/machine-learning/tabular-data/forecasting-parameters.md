---
title: "預測參數"
original_title: "Forecasting parameters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁提供關於預測模型訓練所用參數的詳細資訊。如要瞭解如何訓練預測模型，請參閱
[訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt)與
[使用 Tabular Workflow for Forecasting 訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/tabular-workflows/forecasting-train.md.txt)。

## 模型訓練方法

請從下列方法中選擇一種來訓練模型：

**Time series Dense Encoder (TiDE)**：
經過最佳化的密集 [DNN](https://developers.google.com/machine-learning/glossary#deep-neural-network) 架構
編碼器-解碼器模型。模型品質優異，訓練與推論速度快，
特別適合長上下文與長預測範圍。[瞭解詳情](https://arxiv.org/abs/2304.08424)。

**Temporal Fusion Transformer (TFT)**：
以注意力為基礎的 [DNN](https://developers.google.com/machine-learning/glossary#deep-neural-network)
模型，透過將模型與一般的多時域預測任務對齊，來產生高準確度與可解釋性。[瞭解詳情](https://ai.googleblog.com/2021/12/interpretable-deep-learning-for-time.html)。

**AutoML (L2L)**：
適合各種使用情境的良好選擇。[瞭解詳情](https://ai.googleblog.com/2020/12/using-automl-for-time-series-forecasting.html)。

**Seq2Seq+**：
適合實驗的良好選擇。由於架構較簡單且使用的搜尋空間較小，這個演算法的收斂速度可能比
AutoML 更快。我們的實驗發現，Seq2Seq+ 在訓練預算較小且
資料集小於 1 GB 時表現良好。

## 特徵類型與預測時的可用性


用於訓練預測模型的每個資料欄都必須有一個類型：*屬性*或
*共變量*。共變量會進一步標示為在預測時可用或不可用。

| 序列類型 | 預測時是否可用 | 說明 | 範例 | API 欄位 |
|---|---|---|---|---|
| 屬性 | 可用 | 屬性是不隨時間變化的靜態特徵。 | 商品顏色、產品說明。 | `time_series_attribute_columns` |
| 共變量 | 可用 | 預期會隨時間變化的外生變數。在預測時可用的共變量是領先指標。您必須為預測範圍中的每個時間點，提供這個資料欄的推論資料。 | 假日、計畫中的促銷或活動。 | `available_at_forecast_columns` |
| 共變量 | 不可用 | 在預測時*不*可用的共變量。建立預測時，您不需要為這些特徵提供值。 | 實際天氣。 | `unavailable_at_forecast_columns` |

<br />

進一步瞭解特徵可用性與[預測範圍、上下文視窗與預測視窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#forecast-window)之間的關係。

## 預測範圍、上下文視窗與預測視窗

預測特徵不是靜態屬性，就是隨時間變化的共變量。
請參閱[特徵類型與預測時的可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#feature-type)。


訓練預測模型時，您必須指定哪些共變量訓練
資料最重要，以利擷取。這會以
**預測視窗**的形式表示，也就是由下列項目組成的一系列資料列：

- 上下文或歷史資料，截至推論時間為止。
- 預測範圍或用於推論的資料列。

這些資料列合在一起，會定義一個時間序列執行個體，做為
模型輸入：Agent Platform 會用它來訓練、
評估並進行推論。用來產生視窗的資料列是
預測範圍的第一列，可在時間序列中唯一識別該視窗。


預測範圍決定模型針對推論資料的每一列，
將目標值預測到未來多遠。


上下文視窗設定模型在訓練期間（以及進行預測時）
回顧多遠。換句話說，對於每個訓練資料點，
上下文視窗決定模型回顧多遠來尋找預測
模式。
[瞭解最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#context-window)，為上下文視窗找到合適的值。

例如，如果 **上下文視窗** = `14` 且 **預測範圍** = `7`，
則每個視窗範例會有 `14 + 7 = 21` 列。

<br />

### 預測時的可用性


預測共變量可分為預測時可用與預測時不可用兩類。

處理預測時*可用*的共變量時，
Agent Platform 在訓練、評估與推論時，會同時考量上下文視窗
與預測範圍中的共變量值。處理預測時*不可用*的共變量時，Agent Platform
會考量上下文視窗中的共變量值，但明確排除
預測範圍中的共變量值。

<br />

### 滾動視窗策略


Agent Platform 會使用滾動視窗策略，從輸入資料產生**預測視窗**。預設策略為 **Count**。

- **Count**。Agent Platform 產生的視窗數量不得超過使用者提供的最大值。如果輸入資料集的資料列數小於視窗數量上限，系統會使用每一列來產生視窗。否則，Agent Platform 會執行隨機抽樣來選取資料列。視窗數量上限的預設值為 `100,000,000`。視窗數量上限不得超過 `100,000,000`。
- **Stride**。Agent Platform 會每隔 X 列輸入資料列取一列來產生視窗，最多產生 100,000,000 個視窗。這個選項適用於季節性或週期性推論。例如，您可以將步幅長度值設為 `7`，將預測限制為每週的某一天。這個值可以介於 `1` 與 `1000` 之間。
- **Column**。您可以在輸入資料中新增一個資料欄，其值為 `True` 或 `False`。Agent Platform 會針對該資料欄值為 `True` 的每個輸入資料列產生視窗。`True` 與 `False` 值可以任何順序設定，只要 `True` 資料列的總數少於 `100,000,000` 即可。建議使用布林值，但也接受字串值。字串值不區分大小寫。

產生少於預設值 `100,000,000` 個視窗，可以減少
前處理與模型評估所需的時間。此外，視窗
降採樣可讓您更精確地控制訓練期間所見視窗的分布。
如果使用得當，可能會產生更優異且更一致的結果。

<br />

### 上下文視窗與預測範圍在訓練與預測期間的使用方式


假設您的資料是按月收集，上下文視窗為 5
個月，預測範圍為 5 個月。使用 12
個月的資料訓練模型，會產生下列幾組輸入與預測：

- `[1-5]:[6-10]`
- `[2-6]:[7-11]`
- `[3-7]:[8-12]`

訓練完成後，模型可用於預測第 13 到 17 個月：

- `[8-12]:[13-17]`

模型只會使用落在上下文視窗內的資料來進行
預測。您提供的任何落在上下文視窗之外的資料都會被忽略。

收集到第 13 個月的資料後，即可用於預測到
第 18 個月：

- `[9-13]:[14-18]`

只要結果良好，這種做法可以持續延伸到未來。
最終，您可以使用新資料重新訓練模型。例如，如果您
在新增 6 個月的資料後重新訓練模型，訓練資料的使用方式如下：

- `[2-6]:[7-11]`
- `[3-7]:[8-12]`
- `[4-8]:[9-13]`
- `[5-9]:[10-14]`
- `[6-10]:[11-15]`
- `[7-11]:[12-16]`
- `[8-12]:[13-17]`
- `[9-13]:[14-18]`

接著，您可以使用模型來預測第 19 到 23 個月：

- `[14-18]:[19-23]`

<br />

## 預測模型的最佳化目標


訓練模型時，Agent Platform 會根據您的模型類型與
目標欄的資料類型，選取預設的最佳化目標。下表提供關於預測模型最適合解決哪些
問題的一些詳細資訊：

| 最佳化目標 | API 值 | 如果您想要...，請使用這個目標 |
|---|---|---|
| RMSE | `minimize-rmse` | 最小化均方根誤差 (RMSE)。能更準確地擷取較極端的值，在彙總推論時偏差較小。預設值。 |
| MAE | `minimize-mae` | 最小化平均絕對誤差 (MAE)。將極端值視為影響較小的離群值。 |
| RMSLE | `minimize-rmsle` | 最小化均方根對數誤差 (RMSLE)。依相對大小而非絕對值來懲罰誤差。適用於預測值與實際值都可能很大的情況。 |
| RMSPE | `minimize-rmspe` | 最小化均方根百分比誤差 (RMSPE)。能準確擷取大範圍的值。與 RMSE 類似，但相對於目標量級。適用於值的範圍很大的情況。 |
| WAPE | `minimize-wape-mae` | 最小化加權絕對百分比誤差 (WAPE) 與平均絕對誤差 (MAE) 的組合。適用於實際值較低的情況。 |
| 分位數損失 | `minimize-quantile-loss` | 最小化已定義分位數的縮放 pinball 損失，以量化估計值的不確定性。分位數推論可量化推論的不確定性，用來衡量推論落在某個範圍內的可能性。 |

<br />

## 假日地區


對於某些使用情境，預測資料在對應地區假日的日期上
可能出現不規則的行為。如果您希望模型將這種效應
納入考量，請選取與您的輸入資料對應的地理區域。訓練期間，Agent Platform 會根據時間欄的日期與
指定的地理區域，在模型中建立假日類別
特徵。

以下是美國的日期與假日類別特徵摘錄。請注意，類別特徵會指派給主要日期、
一個或多個假日前天數，以及一個或多個假日後天數。例如，
2013 年美國母親節的主要日期為 5 月 12 日。母親節
特徵會指派給主要日期、六個假日前天數與一個
假日後天數。

| 日期 | 假日類別特徵 |
|---|---|
| 2013-05-06 | MothersDay |
| 2013-05-07 | MothersDay |
| 2013-05-08 | MothersDay |
| 2013-05-09 | MothersDay |
| 2013-05-10 | MothersDay |
| 2013-05-11 | MothersDay |
| 2013-05-12 | MothersDay |
| 2013-05-13 | MothersDay |
| 2013-05-26 | US_MemorialDay |
| 2013-05-27 | US_MemorialDay |
| 2013-05-28 | US_MemorialDay |

假日地區可接受的值包括下列項目：

- `GLOBAL`：偵測所有世界地區的假日。
- `NA`：偵測北美洲的假日。
- `JAPAC`：偵測日本與亞太地區的假日。
- `EMEA`：偵測歐洲、中東與非洲的假日。
- `LAC`：偵測拉丁美洲與加勒比海地區的假日。
- [ISO 3166-1 國家代碼](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series.md.txt#holiday_region)：偵測個別國家的假日。

如要查看每個地理區域的完整假日日期清單，請參閱
BigQuery 中的 `holidays_and_events_for_forecasting` 資料表。您可以透過 Google Cloud 主控台，
使用下列步驟開啟這個資料表：

1. 在 Google Cloud 主控台的 BigQuery 區段中，前往 **BigQuery Studio** 頁面。

   [前往 BigQuery Studio](https://console.cloud.google.com/bigquery)
2. 在 [Explorer 面板](https://docs.cloud.google.com/bigquery/docs/bigquery-web-ui.md.txt#explorer_panel)中，開啟 `bigquery-public-data` 專案。如果您找不到這個專案，或想進一步瞭解，請參閱[開啟公開資料集](https://docs.cloud.google.com/bigquery/docs/quickstarts/query-public-dataset-console#open_a_public_dataset)。
3. 開啟 `ml_datasets` 資料集。
4. 開啟 `holidays_and_events_for_forecasting` 資料表。

以下是 `holidays_and_events_for_forecasting` 資料表的摘錄：
![預測用假日範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tabular-data/images/holidays.png)

<br />
