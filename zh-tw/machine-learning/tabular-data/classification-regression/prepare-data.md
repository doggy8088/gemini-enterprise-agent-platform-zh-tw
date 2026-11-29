---
title: "準備資料"
original_title: "Prepare data"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁說明如何為訓練分類與迴歸模型準備表格資料，以便在 Gemini Enterprise Agent Platform 中使用。訓練資料的品質會影響您所建立模型的成效。

本文件涵蓋下列主題：

1. [資料結構需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#data-structure)
2. [準備匯入來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#import-source)
3. [為訓練資料加上權重](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt#weight)

根據預設，Agent Platform 會使用[隨機拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-random)演算法，將您的資料分成三個資料拆分。Agent Platform 會隨機選取 80% 的資料列做為訓練集、10% 做為驗證集、10% 做為測試集。或者，您也可以使用[手動拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-manual)或[時間順序拆分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt#classification-time)，但這需要您準備資料拆分資料欄或時間資料欄。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/data-splits.md.txt)關於資料拆分的資訊。

## 資料結構需求

您的訓練資料必須符合下列基本需求：

| 需求類型 | 需求 |
|---|---|
| 大小 | 資料集必須在 100 GB 以下。 |
| 資料欄數 | 資料集必須至少有 2 個資料欄，且不得超過 1,000 個資料欄。資料集必須有一個目標資料欄，以及至少一個用於訓練模型的特徵。理想情況下，您的訓練資料應有遠多於兩個資料欄。資料欄數上限包括特徵資料欄與非特徵資料欄。 |
| 目標資料欄 | 您必須指定一個目標資料欄。目標資料欄可讓 Gemini Enterprise Agent Platform 將訓練資料與期望的結果建立關聯。目標資料欄不得包含空值，且必須是「類別」或「數值」類型。如果是「類別」類型，必須至少有 2 個且不得超過 500 個相異值。 |
| 資料欄名稱格式 | 資料欄名稱可包含任何英數字元或底線（`_`）。資料欄名稱不得以底線開頭。 |
| 資料列數 | 資料集必須至少有 1,000 列，且不得超過 100,000,000 列。視資料集的特徵數量而定，1,000 列可能不足以訓練出高效能的模型。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#how-many-rows)。 |
| 資料格式 | 請依據您的目標使用適當的[資料格式](https://en.wikipedia.org/wiki/Wide_and_narrow_data)（寬格式或窄格式）。一般來說，寬格式最佳，每一列代表一個訓練資料項目（產品、人員等）。[瞭解如何選擇資料格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt#data-format)。 |

## 準備匯入來源

您可以透過下列兩種格式，將模型訓練資料提供給 Gemini Enterprise Agent Platform：

- BigQuery 資料表
- 逗號分隔值（CSV）

使用哪種來源取決於您的資料儲存方式，以及資料的大小與複雜度。如果資料集較小，且不需要更複雜的資料類型，CSV 可能比較容易使用。對於包含陣列與結構體的大型資料集，請使用 BigQuery。

### BigQuery

您的 BigQuery 資料表或檢視表必須符合[BigQuery 位置需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#bq-locations)。

如果您的 BigQuery 資料表或檢視表位於與建立 Agent Platform 資料集的專案不同的專案中，或您的 BigQuery 資料表或檢視表由外部資料來源支援，請為 Agent Platform 服務代理新增一或多個角色。請參閱[適用於 BigQuery 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#bq-roles)。

您不需要為 BigQuery 資料表指定結構定義。Agent Platform 會在您匯入資料時自動推斷資料表的結構定義。

您的 BigQuery URI（指定訓練資料的位置）必須符合下列格式：

```
bq://<project_id>.<dataset_id>.<table_id>
```

URI 不得包含任何其他特殊字元。

如需 BigQuery 資料類型，以及這些類型如何對應至 Agent Platform 的資訊，請參閱 [BigQuery 資料表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#transformations)。如需使用 BigQuery 外部資料來源的詳細資訊，請參閱[外部資料來源簡介](https://docs.cloud.google.com/bigquery/external-data-sources)。

### CSV

CSV 檔案可以位於 Cloud Storage 或您的本機電腦中，且必須符合下列需求：

- 第一個檔案的第一行必須是標頭，包含資料欄名稱。如果後續檔案的第一列與標頭相同，該列也會被視為標頭，否則該列會被視為資料。
- 資料欄名稱可包含任何英數字元或底線 (_)。資料欄名稱不得以底線開頭。
- 每個檔案不得大於 10 GB。

  您可以納入多個檔案，總量上限為 100 GB。
- 分隔符號必須是逗號 (",")。

您不需要為 CSV 資料指定結構定義。Agent Platform 會在您匯入資料時自動推斷資料表的結構定義，並使用標頭列做為資料欄名稱。

如需 CSV 檔案格式與資料類型的詳細資訊，請參閱 [CSV 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt#introduction)。

如果您從 Cloud Storage 匯入資料，資料必須位於符合下列需求的值區中：

- 符合 [Agent Platform 值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。
- 如果該值區不在與 Agent Platform 相同的專案中，請為 Agent Platform 服務代理新增一或多個角色。請參閱[適用於 Cloud Storage 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles)。

如果您從本機電腦匯入資料，您必須擁有一個符合下列需求的 Cloud Storage 值區：

- 符合 [Agent Platform 值區需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#buckets)。
- 如果該值區不在與 Agent Platform 相同的專案中，請為 Agent Platform 服務代理新增一或多個角色。請參閱[適用於 Cloud Storage 的角色新增需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#storage-roles)。

  Agent Platform 會在匯入資料之前，將此值區做為暫存區使用。

## 為訓練資料加上權重

根據預設，Agent Platform 會為訓練資料的每一列賦予相同的權重。就訓練而言，沒有任何一列被視為比其他列更重要。

有時候，您可能會希望某些資料列對訓練更重要。例如，如果您使用消費資料，您可能會希望消費金額較高的資料對模型產生更大的影響。如果您想避免遺漏特定結果，請為具有該結果的資料列賦予較高的權重。

請在資料集中新增權重資料欄，為資料列賦予相對權重。權重資料欄必須是數值資料欄。權重值可以是 0‑10,000。數值越高，表示該列在訓練模型時越重要。權重為 0 時，該列會被忽略。如果您納入權重資料欄，每一列都必須有一個值。

之後，訓練模型時，請將此資料欄指定為 `Weight` 資料欄。

自訂加權方案僅用於訓練模型，不會影響用於模型評估的測試集。

## 後續步驟

- [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset.md.txt)。
- 瞭解[建立表格訓練資料的最佳作法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt)。
- 瞭解 [Agent Platform 如何處理不同類型的表格資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)。
