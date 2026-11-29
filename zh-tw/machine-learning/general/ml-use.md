---
title: "ML 用途"
original_title: "ML Use"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明 Gemini Enterprise Agent Platform 如何使用您資料的訓練集、驗證集與測試集來訓練 AutoML 模型，以及您可以如何控制資料在這三個集合之間的分割方式。AutoML 會依訓練資料的資料類型，以不同方式使用資料分割。

本頁說明圖片資料的資料分割。如需表格資料的資料分割資訊，請參閱[表格資料的資料分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)。

對於圖片資料集，AutoML 使用訓練集來訓練模型，並使用驗證集來驗證模型在訓練期間傳回的結果。訓練完成後，AutoML 使用測試集提供最終評估指標。

您可以讓 Gemini Enterprise Agent Platform 自動分割您的資料。您的資料會依百分比隨機分割成三個集合。這是分割資料最簡單的方式，在大多數情況下都能運作良好。

| Set | Percentage |
|---|---|
| Training | 80 |
| Validation | 10 |
| Test | 10 |

如要使用預設的資料分割，請在 Google Cloud 主控台中接受預設值，或在 API 中將 [split](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#inputdataconfig) 欄位留空。

如果您想控制資料如何分割成各個集合，可以使用下列選項：

- [手動分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt#ml-use-unstructured)
- [資料篩選分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt#filter)
- [數學分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use.md.txt#percentages)

請只選擇其中一個選項；在訓練模型時做出選擇。部分選項需要變更訓練資料（例如 `ml_use` 標籤）。在資料或標籤中加入資料分割選項的內容，並不代表您必須使用這些選項；訓練模型時，您仍可選擇其他選項。

## 非結構化資料的手動分割

手動分割也稱為「預先定義分割」。

如要使用 `ml_use` 標籤控制資料分割，您必須在資料上設定 `ml_use` 標籤。

### 為 ml_use 標籤設定值

您可以於匯入資料時（針對每個資料項目或整個匯入檔案），或在匯入資料後使用 Google Cloud 主控台，為圖片資料設定 `ml_use` 標籤。

#### 在匯入時為個別資料項目設定 ml_use

在您的 [JSON Lines](https://jsonlines.org/) 資料中，為 `aiplatform.googleapis.com/ml_use` 欄位加入值，或設定 CSV 檔案第一欄的值，即可為每個資料項目設定 `ml_use` 標籤。詳情請參閱與您的資料類型相關的資料準備資訊。

如果您的任何資料項目在資料中重複出現（如果同一個圖片片段在匯入檔案中出現多次），Agent Platform 會使用它遇到的第一個資料項目的 `ml_use` 值，並忽略後續的任何 `ml_use` 值。第一個遇到的項目，不一定是上傳檔案中較靠近開頭的項目。

#### 為整個上傳檔案設定 ml_use

如果您的資料可以依 `ml_use` 值分類到不同的上傳檔案，您可以使用 Google Cloud 主控台上傳檔案時的逐檔下拉式選單，為整個上傳檔案設定 `ml_use` 值，或使用 [datasets.import](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/import.md.txt) 方法中的 [`dataItemLabels`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/import.md.txt#ImportDataConfig) 對應欄位。

如果您為上傳檔案設定了 `ml_use`，而該檔案也包含 `ml_use` 值，則檔案內的 `ml_use` 值優先於全檔案適用的值。

#### 在匯入後設定 ml_use

上傳資料後，您可以在 Google Cloud 主控台的清單檢視中選取一或多個項目，並使用 **Assign ML use** 下拉式選單，為特定資料項目設定或更新 `ml_use` 值。

如果您再次上傳資料檔案，即使 ml_use 值已變更，也不會更新 `ml_use` 值。您無法在匯入後使用 Agent Platform API 更新 `ml_use` 值。

### 使用 ml_use 標籤

訓練模型時，請在 Google Cloud 主控台中為資料分割指定 **Manual (Advanced)**。如果您使用 Agent Platform API 進行訓練，請使用 [FilterSplit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#filtersplit) 物件，將訓練篩選器指定為 `labels.aiplatform.googleapis.com/ml_use=training`，驗證篩選器指定為 `labels.aiplatform.googleapis.com/ml_use=validation`，測試篩選器指定為 `labels.aiplatform.googleapis.com/ml_use=test`。例如：

```python
model = job.run(
dataset=dataset,
model_display_name=_name,
training_filter_split="labels.aiplatform.googleapis.com/ml_use=training",
validation_filter_split="labels.aiplatform.googleapis.com/ml_use=validation",
test_filter_split="labels.aiplatform.googleapis.com/ml_use=test")
```

任何具有 `ml_use` 值的資料項目，都會被指派到指定的集合。未設定 `ml_use` 的資料項目，則會被排除在訓練程序之外。

## 資料篩選分割

您可以使用其他標籤（ml-use 以外）與其他欄位，透過 Agent Platform API 中的 [FilterSplit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#filtersplit) 物件來分割資料。例如，您可以將 `trainingFilter` 設為 `labels.flower=rose`，`validationFilter` 設為 `labels.flower=daisy`，`testFilter` 設為 `labels.flower=dahlia`。此設定會將所有標記為 `rose` 的資料加入訓練集，所有標記為 `daisy` 的資料加入驗證集，所有標記為 `dahlia` 的資料加入測試集。

如果您依多個欄位篩選，一個資料項目可能符合多個篩選器。在這種情況下，訓練集優先，其次是驗證集，再其次是測試集。換句話說，一個項目只有在符合測試集篩選器、但不符合訓練或驗證篩選器時，才會被放入測試集。如果一個項目不符合任何集合的篩選器，它會被排除在訓練之外。

請勿使用與模型將要預測的內容相關的類別來進行資料分割；您的每個集合都必須反映模型用來進行預測的資料範圍。（例如，對於預期依花卉類型分類圖片的模型，請勿使用先前所述的篩選器。）

如果您不想讓某個篩選器符合任何項目，請將其設為 "`-`"（減號）。

## 數學分割

數學分割也稱為「比例分割」。

依預設，您的資料會依您的資料類型的預設百分比，隨機分割成各個集合。您可以將百分比變更為任何總和為 100 的值（對於 Agent Platform API，請使用總和為 1.0 的比例）。

如要變更百分比（比例），請使用 [FractionSplit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#FractionSplit) 物件來定義您的比例。對於圖片資料類型，您也可以在訓練模型時，使用 Google Cloud 主控台更新分割百分比。
