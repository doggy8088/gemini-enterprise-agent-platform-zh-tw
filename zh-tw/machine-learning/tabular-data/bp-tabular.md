---
title: "表格資料最佳作法"
original_title: "Best practices for tabular data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular"
lastmod: "2026-11-20T00:25:30+00:00"
---

設計良好的資料可以提高機器學習模型的品質。請使用本頁的指南，提高訓練資料與模型的品質。

涵蓋以下主題：

- [所有表格資料模型的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#general)
- [表格 AutoML 模型的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#automl)
- [表格預測模型的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#forecasting)
- [資料格式的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-format)

## 所有表格資料模型的最佳作法

以下最佳作法無論是建立 AutoML 模型，還是使用表格資料的自訂訓練模型，都適用。

### 避免資料外洩

當訓練資料包含推論時無法取得的預測資訊，就會發生資料外洩。資料外洩可能讓模型呈現極佳的評估指標，卻在真實資料上表現不佳。

舉例來說，假設您想知道商店明天會賣出多少冰淇淋。您不能把目標當天的氣溫納入訓練資料，因為您還不知道氣溫（它尚未發生）。不過，您可以使用前一天的*預測*氣溫，並將其納入推論請求。

如果您在多個資料分割中使用相同的資料，也可能發生資料外洩。如果您使用時間序列資料，請確保同一日期的資料只用於三個資料分割中的其中一個。

### 避免訓練與服務不一致

當您產生訓練資料的方式，與產生用來請求推論的資料的方式不同時，就會發生訓練與服務不一致。

舉例來說，如果您使用平均值，訓練時取 10 天的平均值，但請求推論時卻取上個月的平均值。

一般而言，請檢查產生訓練資料的方式與服務資料（用來產生推論的資料）的方式之間有任何差異，以防止訓練與服務不一致。

#### 訓練與服務不一致及資料分布

訓練與服務不一致也可能源自訓練、驗證與測試資料分割中的資料分布。模型部署到正式環境時所見的資料分布，與訓練模型所用的資料集分布之間，經常存在差異。舉例來說，在正式環境中，模型可能套用在與訓練期間完全不同的使用者族群上，或者模型可能在最後一筆訓練資料記錄後 30 天才用來進行推論。

為了獲得最佳結果，請確保用來建立模型的資料分割分布，能準確反映訓練資料與您在正式環境中進行推論的資料之間的差異。Agent Platform 可能產生非單調推論，如果正式環境資料取自與訓練資料非常不同的分布，非單調推論就不是很可靠。

此外，正式環境資料與訓練資料之間的差異，必須反映在驗證資料分割與訓練資料分割之間的差異，以及測試資料分割與驗證資料分割之間的差異。

舉例來說，如果您計畫推論未來 30 天的使用者終身價值（LTV），請確保驗證資料分割中的資料，來自訓練資料分割中資料的 30 天之後，而測試資料分割中的資料，來自驗證資料分割的 30 天之後。

同樣地，如果您希望模型經過調校，能對新使用者做出通用推論，請確保特定使用者的資料只包含在訓練資料的單一分割中。舉例來說，所有屬於 `user1` 的資料列都在訓練資料分割中，所有屬於 `user2` 的資料列都在驗證資料分割中，所有屬於 `user3` 的資料列都在測試資料分割中。

### 提供時間信號

對於分類與迴歸模型，如果資料中的底層模式可能隨時間推移（在時間上不是隨機分布），請將該資訊提供給 Agent Platform。您可以透過以下幾種方式提供時間信號：

- 如果每列資料都有時間戳記，請確保該資料欄已納入、轉換類型為 `Timestamp`，並在訓練模型時設為**時間**資料欄。這個順序會用來分割資料，最新的資料為測試資料，最早的資料為訓練資料。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-time)。

- 如果您的時間資料欄沒有太多相異值，請改用手動分割，而不要使用時間資料欄來分割資料。否則，每個資料集可能沒有足夠的資料列，導致訓練失敗。

- 如果時間資訊不在單一資料欄中，您可以使用[手動資料分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)，將最新的資料用作測試資料，最早的資料用作訓練資料。

### 在需要的地方明確提供資訊

對於某些資料基本型別，您可以透過特徵工程來提高模型品質。

舉例來說，如果您的資料包含經度與緯度，這些資料欄會被視為數值，不做特殊計算。如果位置或距離對您的問題有信號作用，請設計一個能明確提供該資訊的特徵。

可能需要特徵工程的資料類型包括：

- 經度／緯度
- 網址
- IP 位址
- 電子郵件地址
- 電話號碼
- 其他地理代碼（例如郵遞區號）

### 在資料列中納入計算或彙總資料

Agent Platform 只使用單一資料列中的輸入資料，來預測該資料列的目標值。如果您有來自其他資料列或來源的計算或彙總資料，對判斷某資料列的預測值很有價值，請將該資料與來源資料列一併納入。請小心，新增的資料欄不得造成[資料外洩](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-leakage)或[訓練與服務不一致](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#training-serving-skew)。

舉例來說，如果您想預測某產品下週的需求，可以納入含有以下值的資料欄，以提高推論品質：

- 與該產品同類別的庫存商品總數。
- 與該產品同類別的庫存商品平均價格。
- 請求推論時距離已知假日的天數。

另一個例子是，如果您想預測特定使用者是否會購買某產品，可以納入含有以下值的資料欄，以提高推論品質：

- 該特定使用者的平均歷史轉換率或點擊率。
- 使用者購物車中目前的商品數量。

### 避免偏誤

請確保訓練資料能代表您要進行推論的所有潛在資料。例如，如果您的客戶遍布世界各地，就不要只使用單一國家的訓練資料。

## 表格 AutoML 模型的最佳作法

以下最佳作法適用於建立表格 AutoML 模型的表格訓練資料。

### 適當表示空值

如果從 CSV 匯入，請使用空字串表示空值。從 BigQuery 匯入時，請使用 NULL 值。

如果您的資料使用特殊字元或數字（包括零）表示空值，這些值會被誤解，進而降低模型品質。

### 盡可能避免缺失值

請檢查資料是否有缺失值，並盡可能修正。否則，您可以將值留空，它會被視為[空值](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)。

### 使用空格分隔文字

Agent Platform 會對文字字串進行斷詞，並可從個別單字中取得訓練信號。它使用空格分隔單字；以其他字元分隔的單字會被視為單一實體。

舉例來說，如果您提供的文字是「red/green/blue」，它不會被斷詞為「red」、「green」和「blue」。如果這些個別單字對訓練模型可能很重要，請先將文字轉換為「red green blue」，再納入訓練資料。

### 確保類別特徵準確且乾淨

資料不一致可能導致類別被錯誤分割。舉例來說，如果您的資料同時包含「Brown」和「brown」，Agent Platform 會將這些值視為不同的類別，但您可能原本希望它們是同一類別。拼寫錯誤也可能造成類似影響。在建立訓練資料之前，請務必清除類別資料中的這類不一致。

### 分類模型的不平衡類別要格外小心

如果您的類別不平衡（分類問題中有一或多個結果很少出現），請參考以下提示。

#### 為少數類別提供足夠的訓練資料

某一類別的資料列太少會降低模型品質。如果可能，請為每個類別提供至少 100 列資料。

#### 考慮使用手動分割

Agent Platform 會隨機（但具決定性）選取測試資料集的資料列。對於不平衡類別，測試資料集中的少數類別可能只有少量資料列，甚至完全沒有，導致訓練失敗。

如果您的類別不平衡，您可能想指定[手動分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)，以確保每個分割都納入足夠的少數結果資料列。

### 提供足夠的訓練資料

如果您提供的訓練資料不足，產生的模型可能表現不佳。用來訓練模型的資料欄越多，需要提供的資料就越多。

您的資料集必須始終包含至少 1,000 列。

下表提供一些經驗法則，說明依目標應提供多少訓練資料。

| 目標 | 建議的訓練資料量下限 |
|---|---|
| 分類 | 至少為資料欄數的 10 倍列數。 |
| 預測 | 用來訓練模型的每個資料欄，至少要有 10 條時間序列。 |
| 迴歸 | 至少為資料欄數的 50 倍列數。 |

### 其餘預處理與轉換一律交給 Agent Platform

除非另有說明，否則訓練 AutoML 模型時，請讓 Agent Platform 為您進行特徵工程。當 AutoML 能存取您的底層資料時，效果最佳。如需依轉換類型查看 AutoML 執行的所有轉換清單，請參閱
[Agent Platform 轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)。

## 表格預測模型的最佳作法

預測模型的訓練資料有一些特殊考量。

### 選擇資料粒度的考量

訓練預測模型時，您要指定資料*粒度*，也就是訓練資料列之間的時間間隔。可以是每小時、每天、每週、每月或每年。此外，也可以是每 1、5、10、15 或 30 分鐘。

資料粒度在整個訓練資料及所有批次推論資料中必須一致。如果您指定每日粒度，而兩列訓練資料之間相隔 2 天，Agent Platform 會將中間那天視為[缺失資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#null-values)，可能降低模型效能。同一時間序列中具有相同時間戳記（依粒度判定）的多列資料，在訓練時會被視為驗證錯誤。

一般而言，您的資料收集做法決定了資料粒度。

### 如何找到合適的上下文視窗值

如果您預期會有大量推論資料沒有延伸到過去（冷啟動），請先將上下文視窗設為 0。否則，介於預測範圍大小到預測範圍大小 10 倍之間的上下文視窗應該效果不錯。

您可以嘗試以下步驟，為您的資料找到合適的值：

1. 第一次訓練迭代時，將上下文視窗與預測範圍設為相同值，並將訓練預算設為至少 6 小時。

2. 再次訓練模型，使用相同的訓練預算，但將上下文視窗的大小加倍為預測範圍大小的 2 倍。

3. 如果第二個模型的評估指標顯示大幅改善，請再次訓練模型，將上下文視窗增加為預測範圍大小的 5 倍。請考慮按比例增加訓練預算（如果第一次訓練用了 10 小時，請將訓練預算增加到 50 小時）。

4. 繼續增加上下文視窗，直到不再看到評估指標改善，或您對結果感到滿意為止。恢復為能產生可接受結果的最低上下文視窗值。

增加上下文視窗會產生以下影響：

- 增加訓練時間

  上下文視窗越大，模型在訓練時使用的資料點越多，導致訓練時間增加。
- 增加推論資料所需的歷史資料量

  您的推論資料應提供與上下文視窗值一樣多的歷史資料點。

## 資料格式的最佳作法

您可以採用[寬格式或窄格式](https://en.wikipedia.org/wiki/Wide_and_narrow_data)建立訓練資料。對於迴歸與分類模型，寬格式廣泛使用，且可能更容易組裝與檢閱。對於使用窄格式的預測模型，可以幫助您避免在資料與目標之間建立非預期的關聯（[資料外洩](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-leakage)）。

建立訓練資料來訓練預測模型時，每列應代表*單一時間序列上的單一觀測值* 。您必須有一個代表[時間序列識別碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)的資料欄（用來區分各時間序列），以及一個代表您要預測的值（目標）的資料欄。接著，資料列中用來訓練模型的每一個其他值，在您為目標請求推論時都必須已存在。

請參考以下（簡化且節錄的）訓練資料範例：

| Date | Widget_1_Demand | Widget_2_Demand | Widget_3_Demand | Promo | Region |
|---|---|---|---|---|---|
| 01/01/2019 | 112 | 241 | 0 | 0 | CA |
| 01/02/2019 | 141 | 219 | 0 | 1 | CA |
| 01/03/2019 | 149 | 244 | 0 | 0 | CA |
| 01/01/2019 | 52 | 0 | 43 | 0 | IL |
| 01/02/2019 | 81 | 0 | 26 | 1 | IL |
| 01/03/2019 | 89 | 0 | 86 | 0 | IL |

這張以寬格式呈現的表格按日期顯示業務資料，但以目前的形式無法用於預測模型。沒有單一目標資料欄、沒有時間序列 ID 資料欄，而且對於任何給定日期，您在推論時不會知道其他小工具的需求。

您可以將這張表格轉換為以下格式：

| Date | Product | Region_CA_Demand | Region_IL_Demand | Promo |
|---|---|---|---|---|
| 01/01/2019 | Widget_1 | 112 | 52 | 0 |
| 01/02/2019 | Widget_1 | 141 | 81 | 1 |
| 01/03/2019 | Widget_1 | 149 | 89 | 0 |
| 01/01/2019 | Widget_2 | 241 | 0 | 0 |
| 01/02/2019 | Widget_2 | 219 | 0 | 1 |
| 01/03/2019 | Widget_2 | 244 | 0 | 0 |
| 01/01/2019 | Widget_3 | 0 | 43 | 0 |
| 01/02/2019 | Widget_3 | 0 | 26 | 1 |
| 01/03/2019 | Widget_3 | 0 | 86 | 0 |

現在我們有一個潛在的時間序列 ID 資料欄 Product。不過，這種格式只能用來預測其中一個地區，而另一個地區的資料在推論時必須已知。

解決方法是轉換為窄格式，讓每列代表單一觀測值。任何與時間序列無關的資料，都會在每列重複出現：

| Date | Demand | ID | Promo |
|---|---|---|---|
| 01/01/2019 | 112 | Widget_1_CA | 0 |
| 01/02/2019 | 141 | Widget_1_CA | 1 |
| 01/03/2019 | 149 | Widget_1_CA | 0 |
| 01/01/2019 | 52 | Widget_1_IL | 0 |
| 01/02/2019 | 81 | Widget_1_IL | 1 |
| 01/03/2019 | 89 | Widget_1_IL | 0 |
| 01/01/2019 | 241 | Widget_2_CA | 0 |
| 01/02/2019 | 219 | Widget_2_CA | 1 |
| 01/03/2019 | 244 | Widget_2_CA | 0 |
| 01/01/2019 | 0 | Widget_2_IL | 0 |
| 01/02/2019 | 0 | Widget_2_IL | 1 |
| 01/03/2019 | 0 | Widget_2_IL | 0 |
| 01/01/2019 | 0 | Widget_3_CA | 0 |
| 01/02/2019 | 0 | Widget_3_CA | 1 |
| 01/03/2019 | 0 | Widget_3_CA | 0 |
| 01/01/2019 | 43 | Widget_3_IL | 0 |
| 01/02/2019 | 26 | Widget_3_IL | 1 |
| 01/03/2019 | 86 | Widget_3_IL | 0 |

現在我們有一個時間序列識別碼（ID）、一個目標資料欄（Demand），以及一個時間資料欄（Date）。此外，每列都以單一觀測值為基礎，可用來預測目標值。Promo 資料欄則用作訓練模型的特徵。

實際上，您的資料列與資料欄會比這些範例多得多。但您必須遵循此處的指南來建構資料，以避免[資料外洩](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-leakage)。

## 後續步驟

- [Is My Data Any Good? A Pre-ML Checklist](http://services.google.com/fh/files/blogs/data-prep-checklist-ml-bd-wp-v2.pdf)
- [Preparing and curating your data for machine learning](https://cloud.google.com/blog/products/gcp/preparing-and-curating-your-data-for-machine-learning)
