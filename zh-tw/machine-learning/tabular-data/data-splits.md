---
title: "資料分割"
original_title: "Data splits"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits"
lastmod: "2026-11-20T00:25:24+00:00"
---

使用資料集訓練 AutoML 模型時，Gemini Enterprise Agent Platform
會將您的資料分割為三個集合：訓練集、驗證集和測試集。建立資料分割時，關鍵目標是確保測試集能準確代表正式環境的資料。如此一來，評估指標才能準確反映模型在真實資料上的表現。

本頁說明 Gemini Enterprise Agent Platform 如何使用您的資料的訓練集、驗證集與測試集來訓練 AutoML 模型，並說明您可以如何控制資料在這三個集合之間的分割方式。分類與迴歸的資料分割演算法，與預測的資料分割演算法不同。

## 分類與迴歸的資料分割

### 資料分割的使用方式

資料分割在訓練過程中的使用方式如下：

1. 模型試驗

   訓練集用於訓練採用不同前處理、架構與超參數選項組合的模型。Gemini Enterprise Agent Platform 會在驗證集上評估這些模型的品質，以引導後續選項組合的探索。驗證集也用於從訓練期間的定期評估中選出最佳檢查點。Gemini Enterprise Agent Platform 會使用平行調校階段決定的最佳參數與架構，訓練兩個集成模型，如下所述。
2. 模型評估

   Agent Platform 會訓練一個評估模型，使用訓練集與
   驗證集作為訓練資料。Agent Platform 會使用測試集，在這個模型上產生最終的
   [模型評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model.md.txt)。
   這是整個過程中第一次使用測試集。這種做法可確保最終評估指標能不偏不倚地反映最終訓練模型在正式環境中的表現。
3. 服務模型

   Agent Platform 會使用訓練集、驗證集與測試集訓練一個模型，以最大化訓練資料量。使用這個模型來請求
   [線上預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)
   或 [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt)。

### 預設資料分割

依預設，Agent Platform 會使用[隨機分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-random)
演算法，將您的資料分割為三個資料集。Agent Platform
會隨機選取 80% 的資料列作為訓練集、10% 作為
驗證集、10% 作為測試集。我們建議下列資料集使用預設分割：

- 不隨時間變化。
- 相對均衡。
- 分布與正式環境中用於預測的資料相似。

如要使用預設資料分割，請在 Google Cloud 主控台中接受預設值，
或在 API 中將 [split](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#inputdataconfig) 欄位
留空。

### 控制資料分割的選項

您可以使用下列其中一種方法，控制哪些資料列被選入哪個分割：

- **[隨機分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-random)**：設定分割百分比，並隨機指派資料列。
- **[手動分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-manual)**：在資料分割欄中選取要用於訓練、驗證與測試的特定資料列。
- **[依時間順序分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-time)**：依時間欄中的時間分割資料。

請只選擇其中一個選項；在訓練模型時做出選擇。
部分選項需要變更訓練資料（例如資料分割欄或時間欄）。在資料中加入資料分割選項的內容，
並不代表您必須使用這些選項；訓練模型時，您仍可選擇其他選項。

如果出現下列情況，預設分割不是最佳選擇：

- 您不是在訓練預測模型，但您的資料具有時間敏感性。

  在這種情況下，請使用[依時間順序分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-time)，或使用
  [手動分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-manual)，讓最新資料用作測試集。
- 您的測試資料包含正式環境中不會出現的族群資料。

  舉例來說，假設您使用多家商店的購買資料訓練模型。然而，您知道這個模型主要會用於為訓練資料中沒有的商店進行預測。為確保模型能泛化到未見過的商店，請依商店區隔資料集。換句話說，測試集應只包含與驗證集不同的商店，驗證集也應只包含與訓練集不同的商店。
- 您的類別不均衡。

  如果訓練資料中某一類別的數量遠多於另一類別，您可能需要[手動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-manual)在測試資料中加入更多少數類別的範例。Agent Platform 不會執行
  分層抽樣，因此測試集可能包含過少甚至完全沒有少數類別的範例。

### 隨機分割

隨機分割也稱為「數學分割」或「比例分割」。

依預設，訓練資料用於訓練集、驗證集與測試集的百分比，分別為 80、10 與 10。如果您使用 Google Cloud 主控台，
可以將百分比變更為任何總和為 100 的值。如果您使用
Agent Platform API，請使用總和為 1.0 的比例。

如要變更百分比（比例），請使用
[FractionSplit](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt#FractionSplit) 物件來定義
您的比例。

Agent Platform 會隨機但確定性地為資料分割選取資料列。如果您對產生的
資料分割組成不滿意，請使用手動分割或變更訓練資料。使用相同的訓練資料訓練新模型，
會產生相同的資料分割。

### 手動分割

手動分割也稱為「預先定義分割」。

資料分割欄可讓您選取要用於
訓練、驗證與測試的特定資料列。建立訓練資料時，請新增一個資料欄，該欄可包含下列其中一個（區分大小寫）值：

- `TRAIN`
- `VALIDATE`
- `TEST`
- `UNASSIGNED`

這個資料欄中的值必須是下列其中一種組合：

- 全部包含 `TRAIN`、`VALIDATE` 與 `TEST`
- 僅包含 `TEST` 與 `UNASSIGNED`

每一列都必須有這個資料欄的值；不得為空字串。

例如，指定所有集合的情況：

```
"TRAIN","John","Doe","555-55-5555"
"TEST","Jane","Doe","444-44-4444"
"TRAIN","Roger","Rogers","123-45-6789"
"VALIDATE","Sarah","Smith","333-33-3333"
```

僅指定測試集的情況：

```
"UNASSIGNED","John","Doe","555-55-5555"
"TEST","Jane","Doe","444-44-4444"
"UNASSIGNED","Roger","Rogers","123-45-6789"
"UNASSIGNED","Sarah","Smith","333-33-3333"
```

資料分割欄可以使用任何有效的資料欄名稱；其
[轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)類型可以是 Categorical、Text 或 Auto。

如果資料分割欄的值為 `UNASSIGNED`，Agent Platform
會自動將該列指派給訓練集或驗證集。

請在模型訓練期間，將某個資料欄指定為資料分割欄。

### 依時間順序分割

依時間順序分割也稱為「時間戳記分割」。

如果您的資料與時間相關，您可以指定一個
資料欄作為時間欄。Agent Platform 會使用時間欄來分割
您的資料，最早的資料列用於訓練，接著的資料列用於
驗證，最晚的資料列用於測試。

Agent Platform 會將
每一列視為獨立且同分布的訓練範例；設定
時間欄並不會改變這一點。時間欄僅用於分割
資料集。

如果您指定時間欄，請為資料集中的
每一列加入時間欄的值。請確保時間欄有足夠多不同的
值，讓驗證集與測試集不為空。通常，至少
有 20 個不同的值就已足夠。

時間欄中的資料必須符合
[時間戳記轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#timestamp)支援的其中一種格式。然而，時間欄可以使用任何支援的
[轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)，因為轉換只會
影響該資料欄在訓練中的使用方式；轉換不會影響資料
分割。

您也可以指定指派給
每個集合的訓練資料百分比。

請在模型訓練期間，將某個資料欄指定為時間欄。

## 預測的資料分割

依預設，Agent Platform 會使用[依時間順序分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting-default)
演算法，將您的預測資料分割為三個資料集。我們
建議使用預設分割。不過，如果您想控制哪些訓練
資料列用於哪個分割，請使用[手動分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting-manual)。

### 資料分割的使用方式

資料分割在訓練過程中的使用方式如下：

1. 模型試驗

   訓練集用於訓練採用不同前處理、架構與超參數選項組合的模型。Gemini Enterprise Agent Platform 會在驗證集上評估這些模型的品質，以引導後續選項組合的探索。驗證集也也用於從訓練期間的定期評估中選出最佳檢查點。Gemini Enterprise Agent Platform 會使用平行調校階段決定的最佳參數與架構，訓練兩個集成模型，如下所述。
2. 模型評估

   Agent Platform 會訓練一個評估模型，使用
   訓練集與驗證集作為訓練資料。Agent Platform
   會在這個模型上產生最終的
   [模型評估指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/evaluate-model.md.txt)。
   這是整個過程中第一次使用測試集。這種做法可確保最終評估指標能不偏不倚地反映最終訓練模型在正式環境中的表現。
3. 服務模型

   Agent Platform 會使用訓練集與驗證集訓練一個模型。這個
   模型會使用測試集進行驗證（以選出最佳檢查點）。測試集
   絕不會用於訓練，因為損失不是根據測試集計算的。您可以使用這個模型來
   [取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt)。

### 預設分割

預設（依時間順序）資料分割的運作方式如下：

1. Agent Platform 會依日期排序訓練資料。
2. Agent Platform 使用預先決定的集合百分比 (80/10/10)，將訓練資料涵蓋的時間範圍分割為三個區塊，每個訓練集一個區塊。
3. Agent Platform 會在每個時間序列的開頭加入空白資料列，讓模型能從沒有足夠歷史資料（上下文視窗）的資料列中學習。加入的資料列數為訓練時設定的上下文視窗大小。
4. Agent Platform 使用預測範圍大小（依訓練時設定），
   將未來資料（預測範圍）完全落在其中一個資料集的每一列用於該集合。(Agent Platform 會捨棄預測範圍橫跨兩個集合的資料列，以避免資料外洩。)

   ![依時間順序分割圖表，說明如何依時間將資料分為訓練集、驗證集與測試集。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/tabular-chronological-split.png)

### 手動分割

資料分割欄可讓您選取要用於
訓練、驗證與測試的特定資料列。建立訓練資料時，請新增一個資料欄，該欄可包含下列其中一個（區分大小寫）值：

- `TRAIN`
- `VALIDATE`
- `TEST`

每一列都必須有這個資料欄的值；不得為空字串。

例如：

```
"TRAIN","sku_id_1","2020-09-21","10"
"TEST","sku_id_1","2020-09-22","23"
"TRAIN","sku_id_2","2020-09-22","3"
"VALIDATE","sku_id_2","2020-09-23","45"
```

資料分割欄可以使用任何有效的資料欄名稱；其
[轉換](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)類型可以是 Categorical、Text 或 Auto。

請在模型訓練期間，將某個資料欄指定為資料分割欄。

請務必小心，避免時間序列之間發生[資料外洩](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-leakage)。
