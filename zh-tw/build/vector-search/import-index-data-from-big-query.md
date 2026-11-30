---
title: "從 BigQuery 匯入索引資料"
original_title: "Import Index Data From Big Query"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/import-index-data-from-big-query"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本指南說明如何使用 `ImportIndex` API，將索引資料從 BigQuery 匯入
Vector Search，簡化
直接從包含向量嵌入的 BigQuery 資料表填入 Vector Search 索引的流程。

## 準備要匯入的 BigQuery 資料

匯入索引資料之前，您的 BigQuery 資料表必須具有
下列資料欄：

- **唯一識別碼**：此資料欄包含每個
  資料點的唯一識別碼。它會對應至 Vector Search 中的 `id` 欄位。

- **向量嵌入**：此資料欄包含向量嵌入，
  以重複的 `FLOAT` 欄位表示。它會對應至 Vector Search 中的 embedding
  欄位。

您可以視需要加入下列資料欄：

- **Restricts**：這些是字串與數值限制的資料欄，讓您
  在搜尋期間篩選資料。

- **中繼資料**：這些是中繼資料資料欄，會隨
  Vector Search 索引查詢結果一併傳回。

## 準備要匯入的 Vector Search 索引

準備好 BigQuery 資料之後，請確認目標
Vector Search 索引：

- **存在於您專案的 Vector Search 中**：此索引
  作為您匯入資料的目的地。索引必須建立
  在您的專案內。

- **設為覆寫或附加資料**：在匯入過程中，您
  可以選擇覆寫 Vector Search 索引內的現有資料，或附加從
  BigQuery 匯入的資料。覆寫會以匯入的資料取代目前的資料點
  。附加則是將新資料新增至現有
  索引。

- **維度相符**：儲存在
  BigQuery 資料中的嵌入維度，必須與為您的 Vector Search 索引所設定的
  維度完全相同。

## 指定 `ImportIndexRequest`

從 BigQuery 匯入資料之前，請建立一個
`ImportIndexRequest` 物件，指定目標索引、是否
覆寫現有資料，以及連線至
BigQuery 的設定。將此請求物件傳送至 `ImportIndex`
API。

以下是一個 JSON 格式的 `ImportIndexRequest` 範例：

```json
{
  "name": "projects/[PROJECT_ID]/locations/[LOCATION]/indexes/[INDEX_ID]",
  "isCompleteOverwrite": true,
  "config": {
    "bigQuerySourceConfig": {
      "tablePath": "bq://[PROJECT_ID].[DATASET_ID].[TABLE_ID]",
      "datapointFieldMapping": {
        "idColumn": "[ID_COLUMN_NAME]",
        "embeddingColumn": "[EMBEDDING_COLUMN_NAME]",
        "restricts": [
          {
            "namespace": "[RESTRICT_NAMESPACE]",
            "allowColumn": ["[RESTRICT_ALLOW_COLUMN_NAME]"],
            "denyColumn": ["[RESTRICT_DENY_COLUMN_NAME]"]
          }
        ],
        "numericRestricts": [
          {
            "namespace": "[RESTRICT_NAMESPACE]",
            "valueColumn": "[RESTRICT_VALUE_COLUMN_NAME]",
            "valueType": "INT"
          }
        ],
        "metadataColumns": ["METADATA_COLUMN1", "METADATA_COLUMN2", ...]
      }
    }
  }
}
```

- **`name`**：您要匯入資料的 Vector Search 索引
  的完整資源名稱。

- **`isCompleteOverwrite`**：一個布林值，表示是否要覆寫索引中
  的現有資料。設為 `true` 可取代現有資料。

- **`config`**：包含 BigQuery 來源的設定。

  - **`bigquerySourceConfig`**：指定連線至您的
    BigQuery 資料表的詳細資料。

  - **`tablePath`**：您 BigQuery 資料表的完整路徑，
    格式為 `bq://[PROJECT_ID].[DATASET_ID].[TABLE_ID]`。

  - **`datapointFieldMapping`**：將您
    BigQuery 資料表中的資料欄對應至 Vector Search 中的欄位。

    - **`idColumn`**：包含唯一識別碼的資料欄名稱。

    - **`embeddingColumn`**：包含向量
      嵌入的資料欄名稱。

    - **`restricts`**：（選用）指定字串限制。

    - **`namespace`**：限制的 namespace。

    - **`allowColumn`**：包含限制允許值
      的資料欄名稱陣列。

    - **`denyColumn`**：包含限制拒絕值
      的資料欄名稱陣列。

    - **`numericRestricts`**：（選用）指定數值限制。

    - **`namespace`**：數值限制的 namespace。

    - **`value_column`**：包含數值的資料欄名稱。

    - **`value_type`**：數值的型別，例如 `INT`、
      `FLOAT` 或 `DOUBLE`。

    - **`metadataColumns`**：（選用）要隨
      特徵嵌入一併加入的中繼資料欄位。這些中繼資料欄位可以從索引
      搜尋結果中擷取，但不會影響搜尋本身。例如，
      無法對中繼資料欄位執行篩選。

## 執行匯入

建立 `ImportIndexRequest` 之後，將它傳送至 `ImportIndex` API
端點。這會觸發匯入程序，將資料從
BigQuery 匯出並擷取至您的 Vector Search
索引。`ImportIndex` 會傳回長時間執行的作業。您可以使用作業
ID 來監控匯入作業的進度。

匯入的資料儲存之後，就會位於您的
Vector Search 索引內，與使用
其他方法擷取的資料無法區分。索引可以繼續使用標準
Vector Search API 來管理。

下列程式碼範例示範一個查詢結果，其中
`return_full_datapoint` 設為 true，且 BigQuery 連接器
設定指定了 `genre` 限制、`year` 數值限制，
以及中繼資料資料欄 `title` 與 `description`。

```javascript
nearest_neighbors {
  neighbors {
    datapoint {
      datapoint_id: "4"
      feature_vector: 0.7
      feature_vector: 0.8
      restricts {
        namespace: "genre"
        allow_list: "Drama"
      }
      embedding_metadata {
        title: "A Movie"
        description: "The story of A Movie..."
      }
      crowding_tag {
        crowding_attribute: "0"
      }
      numeric_restricts {
        namespace: "year"
        value_int: 1942
      }
    }
    distance: 0.75
  }
}
```
