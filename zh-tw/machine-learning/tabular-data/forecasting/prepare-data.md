---
title: "為預測模型準備資料"
original_title: "Prepare data for forecasting"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data"
lastmod: "2026-11-20T00:25:38+00:00"
---

本頁說明如何為訓練預測模型準備表格資料。

本頁涵蓋下列主題：

1. [資料結構需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#data-structure)
2. [準備匯入來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#import-source)
3. [為訓練資料加上權重](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data.md.txt#weight)

依預設，Agent Platform 會使用
[時間順序切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting-default)
演算法，將預測資料分成三個資料切分。
或者，您也可以使用
[手動切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#forecasting-manual)，但
這需要您準備一個資料切分欄位。
進一步瞭解[資料切分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)。

## 資料結構需求

對於預測模型，您的訓練資料必須符合下列
基本需求：

| 需求類型 | 需求 |
|---|---|
| 大小 | 資料集必須為 100 GB 或更小。 |
| 欄位數量 | 資料集必須至少有 3 個欄位，最多 100 個欄位。資料集中的每個觀測值都必須有目標值與時間，這兩者都做為特徵。此外，每個觀測值都必須有時間序列 ID，用於識別該觀測值所屬的時間序列。理想情況下，訓練資料的欄位數應遠多於 3 個。欄位數上限包含特徵欄位與非特徵欄位。 |
| 目標欄位 | 指定一個目標欄位。目標欄位可讓 Gemini Enterprise Agent Platform 將訓練資料與期望的結果建立關聯。目標欄位不得包含空值，且必須為數值型別。 |
| 時間欄位 | 您必須指定一個時間欄位，且每一列都必須有值。時間欄位表示進行某次觀測的時間。 |
| 時間序列識別碼欄位 | 您必須指定一個時間序列識別碼欄位，且每一列都必須有值。預測訓練資料通常包含多個時間序列，識別碼可告訴 Agent Platform 訓練資料中的某個觀測值屬於哪個時間序列。同一時間序列中的所有列，在時間序列識別碼欄位中都有相同的值。常見的時間序列識別碼可能是產品 ID、商店 ID 或地區。您可以只用單一時間序列訓練預測模型，此時時間序列識別碼欄位中所有列的值都相同。不過，Agent Platform 更適合用於包含兩個以上時間序列的訓練資料。為獲得最佳結果，請為用來訓練模型的每個欄位使用至少 10 個時間序列。 |
| 欄位名稱格式 | 欄位名稱可以包含任何英數字元或底線（`_`）。欄位名稱不得以底線開頭。 |
| 列數 | 資料集必須至少有 1,000 列，最多 100,000,000 列。如果超過 100,000,000 列，請考慮進行降採樣。詳情請參閱[滾動視窗策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting-parameters.md.txt#rolling-window-strategies)。視資料集的特徵數量而定，1,000 列可能不足以訓練出高效能的模型。進一步瞭解[需要多少列](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#how-many-rows)。 |
| 資料格式 | 使用窄格式（有時稱為長格式）[資料格式](https://en.wikipedia.org/wiki/Wide_and_narrow_data)。在窄格式中，每一列代表時間序列識別碼所指定的項目在特定時間點的狀態，以及該項目在該時間點的所有資料。瞭解[如何選擇資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-format)。 |
| 列之間的間隔 | 訓練列之間的間隔必須一致。這就是您的資料*細微性*；它會影響模型的訓練方式以及推論結果的頻率。瞭解[如何選擇資料細微性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#granularity)。 |
| 時間序列長度 | 時間序列的長度不得超過 3000 個時間步。 |

## 準備匯入來源

您可以透過兩種格式向 Gemini Enterprise Agent Platform 提供模型訓練資料：

- BigQuery 資料表
- 逗號分隔值 (CSV)

使用的來源取決於資料的儲存方式，以及資料的大小與
複雜度。如果資料集很小，且不需要更複雜的資料類型，CSV 可能比較容易使用。對於包含陣列與
結構體的較大型資料集，請使用 BigQuery。

### BigQuery

您的 BigQuery 資料表或檢視表必須符合
[BigQuery 位置需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#bq-locations)。

如果您的 BigQuery 資料表或檢視表位於與
建立 Agent Platform 資料集的專案不同的專案中，或您的
BigQuery 資料表或檢視表由外部資料來源支援，請為
Agent Platform Service Agent 新增
一或多個角色。請參閱
[BigQuery 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles)。

您不需要為 BigQuery 資料表指定結構描述。
Agent Platform 會在您匯入資料時自動推斷資料表的結構描述。

您的 BigQuery URI（指定訓練資料的位置）
必須符合下列格式：

```
bq://<project_id>.<dataset_id>.<table_id>
```

URI 不得包含任何其他特殊字元。

如需瞭解 BigQuery 資料類型及其如何對應至
Agent Platform，請參閱[BigQuery 資料表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)。如需
進一步瞭解如何使用 BigQuery 外部資料來源，請參閱
[外部資料來源簡介](https://docs.cloud.google.com/bigquery/external-data-sources)。

### CSV

CSV 檔案可以存放在 Cloud Storage 或您的本機電腦上。檔案必須
符合下列需求：

- 第一個檔案的第一行必須是標頭，包含欄位名稱。如果後續檔案的第一列與標頭相同，則也會被視為標頭，否則會被視為資料。
- 欄位名稱可以包含任何英數字元或底線 (_)。欄位名稱不得以底線開頭。
- 每個檔案不得大於 10 GB。

  您可以納入多個檔案，最多總計 100 GB。
- 分隔符號必須是逗號 (",")。

您不需要為 CSV 資料指定結構描述。Agent Platform
會在您匯入資料時自動推斷資料表的結構描述，並
使用標頭列做為欄位名稱。

如需進一步瞭解 CSV 檔案格式與資料類型，請參閱
[CSV 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#introduction)。

如果您從 Cloud Storage 匯入資料，資料必須存放在
符合下列需求的值區中：

- 符合 [Agent Platform 值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。
- 如果值區不在與 Agent Platform 相同的專案中，請為 Agent Platform Service Agent 新增一或多個角色。請參閱[Cloud Storage 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles)。

如果您從本機電腦匯入資料，您必須擁有一個
符合下列需求的 Cloud Storage 值區：

- 符合 [Agent Platform 值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。
- 如果值區不在與 Agent Platform 相同的專案中，
  請為 Agent Platform Service Agent 新增一或多個角色。
  請參閱[Cloud Storage 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles)。

  Agent Platform 會在匯入資料之前，將這個值區做為暫存區使用。

## 為訓練資料加上權重

依預設，Agent Platform 會對訓練資料的每一列
給予相同的權重。就訓練而言，沒有任何一列被視為比
另一列更重要。

有時候，您可能希望某些列對訓練更重要。舉例來說，
如果您使用消費資料，您可能希望與高消費客戶相關的資料
對模型產生較大的影響。如果您特別想避免
錯過某個特定結果，請為具有該結果的列
加上較高的權重。

在資料集中新增權重欄位，為各列賦予相對權重。
權重欄位必須是數值欄位。權重值可以是 0 到 10,000。
較高的值表示該列在訓練模型時更重要。權重
為 0 時，該列會被忽略。如果您納入權重欄位，
每一列都必須有值。

稍後訓練模型時，請將這個欄位指定為 `Weight`
欄位。

自訂加權配置僅用於訓練模型；不會影響
用於模型評估的測試集。

## 後續步驟

- [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset.md.txt)。
- 瞭解[建立表格訓練資料的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt)。
- 瞭解 [Agent Platform 如何處理不同類型的表格資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)。
