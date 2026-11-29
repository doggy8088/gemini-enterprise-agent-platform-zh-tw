---
title: "超參數微調總覽"
original_title: "Hyperparameter Tuning Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview"
lastmod: "2026-11-20T00:25:09+00:00"
---
超參數微調會利用 Google Cloud 的處理基礎架構，在訓練模型時測試不同的超參數設定。它可以為超參數提供最佳化值，進而讓模型的預測準確度達到最高。

## 什麼是超參數？

超參數包含用來控管訓練流程本身的資料。

訓練應用程式在訓練模型時會處理三種類型的資料：

- *輸入資料*（也稱為訓練資料）是個別記錄（執行個體）的集合，包含對您的機器學習問題很重要的特徵。在訓練期間，系統會使用這些資料來設定模型，使其能針對類似資料的新執行個體做出準確的推論。不過，輸入資料中的值絕不會直接成為模型的一部分。

- 模型的 *參數*是您選擇的機器學習技術用來適應資料的變數。舉例來說，深度神經網路 (DNN) 是由處理節點（神經元）組成，每個節點都會在資料流經網路時對資料執行運算。當 DNN 接受訓練時，每個節點都有一個權重值，代表該節點對最終推論的影響程度。這些權重就是模型參數的例子。在許多方面，模型的參數*就是*模型本身——正是這些參數讓您的特定模型有別於處理類似資料的同類型其他模型。

- *超參數*是控管訓練流程本身的變數。舉例來說，在設計 DNN 時，部分工作是決定要在輸入層和輸出層之間使用多少個節點隱藏層，以及每個隱藏層應使用多少個節點。這些變數與訓練資料沒有直接關係，而是設定變數。請注意，參數會在訓練工作期間改變，而超參數在工作期間通常維持不變。

模型的 *參數*是由訓練流程最佳化（也可以說是「微調」）：您讓資料通過模型的運算，將產生的推論與每個資料執行個體的實際值進行比較、評估準確度，並調整直到找到最佳值。*超參數*則是透過執行整個訓練工作、查看整體準確度並加以調整來微調。在這兩種情況下，您都是在修改模型的組成，以找到最適合處理問題的最佳組合。

如果沒有 Agent Platform 超參數微調這類自動化技術，您必須在多次訓練執行過程中手動調整超參數，才能得到最佳值。超參數微調可以讓您更輕鬆、更省力地找出最佳超參數設定。

## 超參數微調的運作方式

超參數微調的運作方式，是使用您為所選超參數指定的值（在您指定的範圍內），執行訓練應用程式的多個 *試驗*。Agent Platform 會追蹤每次試驗的結果，並為後續試驗做出調整。工作完成後，您可以取得所有試驗的摘要，以及根據您指定的條件所得到的最有效值設定。

超參數微調需要 Agent Platform 與您的訓練應用程式之間進行明確的溝通。您的訓練應用程式會定義模型所需的所有資訊。您可以定義要調整的超參數（變數），以及用來評估每次試驗的目標變數。

[進一步瞭解超參數微調的貝氏最佳化](https://cloud.google.com/blog/products/ai-machine-learning/hyperparameter-tuning-cloud-machine-learning-engine-using-bayesian-optimization)。

除了貝氏最佳化之外，Agent Platform 也會跨超參數微調工作進行最佳化。如果您針對類似模型執行超參數微調，只變更目標函式或新增輸入資料欄，Agent Platform 便能隨著時間改進，讓超參數微調更有效率。

### 超參數微調會最佳化什麼

超參數微調會最佳化您指定的目標變數，稱為超參數指標。模型準確度（根據評估程序計算得出）是常見的指標。指標必須是數值。

在設定超參數微調工作時，您需要定義每個指標的名稱與目標。目標會指定您希望微調模型以最大化或最小化該指標的值。

### Agent Platform 如何取得您的指標

使用 [`cloudml-hypertune` Python 套件](https://github.com/GoogleCloudPlatform/cloudml-hypertune)，將指標傳遞給 Agent Platform。這個程式庫提供輔助函式，可將指標回報給 Agent Platform。

[進一步瞭解如何回報超參數指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#hp-tuning-metric)。

### 超參數值的流動方式

如果不使用超參數微調，您可以在訓練應用程式中使用任何喜歡的方式設定超參數。例如，您可以透過將命令列引數傳遞給主要應用程式模組，或在設定檔中提供給應用程式，來設定超參數。

使用超參數微調時，您必須遵循下列程序來設定要微調的超參數值：

- 在主要訓練模組中，為每個經過微調的超參數定義一個命令列引數。

- 使用這些引數傳入的值，在應用程式的程式碼中設定對應的超參數。

在設定超參數微調工作時，您需要定義每個要微調的超參數、其資料類型，以及要嘗試的值範圍。您可以使用與主要模組中定義的對應引數相同的名稱來識別每個超參數。訓練服務在執行您的應用程式時，會加入使用這些名稱的命令列引數。

[進一步瞭解剖析命令列引數的需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#command-line-arguments)。

## 選取要微調的超參數

關於應該微調哪些超參數，幾乎沒有放諸四海皆準的建議。如果您對所使用的機器學習技術有經驗，或許能深入瞭解其超參數的行為。您也可以從機器學習社群中找到建議。

無論您如何選擇，瞭解其影響都很重要。您選擇微調的每個超參數，都有可能增加成功完成微調工作所需的試驗次數。在 Agent Platform 上執行超參數微調工作時，[收費金額是根據您的超參數微調工作所啟動的試驗持續時間計算](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。謹慎選擇要微調的超參數，可以縮短超參數微調工作的時間並降低成本。

### 超參數資料類型

在 [ParameterSpec](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec.md.txt#ParameterSpec) 物件中，您可以將超參數資料類型指定為參數值規格的執行個體。下表列出支援的參數值規格。

| 類型 | 資料類型 | 值範圍 | 值資料 |
|---|---|---|---|
| `DoubleValueSpec` | `DOUBLE` | `minValue` 與 `maxValue` | 浮點值 |
| `IntegerValueSpec` | `INTEGER` | `minValue` 與 `maxValue` | 整數值 |
| `CategoricalValueSpec` | `CATEGORICAL` | `categoricalValues` | 類別字串清單 |
| `DiscreteValueSpec` | `DISCRETE` | `discreteValues` | 依遞增順序排列的值清單 |

### 調整超參數的量級

在 [`ParameterSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec.md.txt#ParameterSpec) 物件中，您可以指定要對這個超參數執行量級調整。建議對 DOUBLE 和 INTEGER 資料類型進行量級調整。可用的[量級調整類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ScaleType.md.txt)如下：

- `SCALE_TYPE_UNSPECIFIED`：不對這個超參數套用量級調整。
- `UNIT_LINEAR_SCALE`：將可行空間以 0 到 1 的範圍線性調整。
- `UNIT_LOG_SCALE`：將可行空間以 0 到 1 的範圍對數調整。整個可行空間必須嚴格為正值。
- `UNIT_REVERSE_LOG_SCALE`：將可行空間以 0 到 1 的範圍「反向」對數調整。結果是，接近可行空間頂端的值會比接近底端的值分散得更開。整個可行空間必須嚴格為正值。

### 條件式超參數

[`ConditionalParameterSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec.md.txt#ConditionalParameterSpec) 物件可讓您在父項超參數的值符合您指定的條件時，為試驗新增超參數。

例如，您可以定義一個超參數微調工作，目標是使用線性迴歸或深度神經網路 (DNN)，找出最佳模型。為了讓微調工作指定訓練方法，您可以定義一個名為 `training_method` 的類別超參數，並提供下列選項：`LINEAR_REGRESSION` 和 `DNN`。當 `training_method` 為 `LINEAR_REGRESSION` 時，您的微調工作必須為*學習率*指定一個超參數。當 `training_method` 為 `DNN` 時，您的微調工作必須為*學習率*和*隱藏層數量*指定參數。

由於隱藏層數量只有在試驗的 `training_method` 為 `DNN` 時才適用，因此您可以定義一個條件式參數，在 `training_method` 為 `DNN` 時新增名為 `num_hidden_layers` 的超參數。

由於學習率同時用於 `training_method` 的兩個選項，您必須決定這個條件式超參數是否應該共用。如果超參數是共用的，微調工作會運用從 `LINEAR_REGRESSION` 和 `DNN` 試驗中學到的資訊來微調學習率。在這種情況下，為每個 `training_method` 設定不同的學習率會比較合理，因為使用 `LINEAR_REGRESSION` 訓練模型的學習率不應影響使用 `DNN` 訓練模型的學習率。因此，您可以定義下列條件式超參數：

- 當 `training_method` 為 `LINEAR_REGRESSION` 時新增的名為 `learning_rate` 的超參數。
- 當 `training_method` 為 `DNN` 時新增的名為 `learning_rate` 的超參數。

條件式超參數可讓您將微調工作的超參數定義為圖形。這樣一來，您就能使用不同的訓練技術來微調訓練流程，每種技術都有各自的超參數相依性。

## 搜尋演算法

您可以在 [`StudySpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/StudySpec.md.txt) 物件中指定搜尋演算法。如果您未指定演算法，工作會使用預設的 Agent Platform 演算法。預設演算法會套用貝氏最佳化，以更有效率地搜尋參數空間，找出最佳解決方案。

可用的值：

- `ALGORITHM_UNSPECIFIED`：與未指定演算法相同。Agent Platform 會在高斯程序強盜演算法、線性組合搜尋或其變體之間選擇最佳搜尋演算法。

- `GRID_SEARCH`：在可行空間內進行網格搜尋。如果您想指定的試驗數量大於可行空間中的點數，這個選項特別實用。在這種情況下，如果您未指定網格搜尋，Agent Platform 預設演算法可能會產生重複的建議。若要使用網格搜尋，所有參數都必須是 `INTEGER`、`CATEGORICAL` 或 `DISCRETE` 類型。

- `RANDOM_SEARCH`：在可行空間內進行隨機搜尋。

## 後續步驟

- 瞭解如何[為您的訓練工作實作超參數微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)
- 閱讀一篇關於[貝氏最佳化與超參數微調](https://cloud.google.com/blog/products/ai-machine-learning/hyperparameter-tuning-cloud-machine-learning-engine-using-bayesian-optimization)的網誌文章。
