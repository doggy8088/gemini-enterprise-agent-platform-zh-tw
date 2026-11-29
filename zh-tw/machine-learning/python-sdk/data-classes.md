---
title: "資料類別"
original_title: "Data classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/data-classes"
lastmod: "2026-11-20T00:24:58+00:00"
---

Agent Platform SDK 包含可儲存及讀取用於訓練模型之資料的類別。每個與資料相關的類別都代表一個 Gemini Enterprise Agent Platform 代管資料集，其中包含結構化資料、非結構化資料或 Gemini Enterprise Agent Platform Feature Store 資料。建立資料集之後，您可以使用該資料集來訓練模型。

下列主題簡要說明 Agent Platform SDK 中每個與資料相關的類別。每個類別的主題都包含一個程式碼範例，說明如何建立該類別的執行個體。建立資料集之後，您可以使用其 ID 來擷取資料集：

```python
dataset = aiplatform.ImageDataset('projects/my-project/location/my-region/datasets/{DATASET_ID}')
```

## 結構化資料類別

下列類別適用於結構化資料，結構化資料以資料列與資料欄的形式組織。結構化資料常用於儲存數字、日期、值和字串。

### [`TabularDataset`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TabularDataset.md.txt)

使用這個類別處理表格資料集。您可以使用 CSV 檔案、BigQuery 或 pandas [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html) 來建立表格資料集。如需使用分頁瀏覽 BigQuery 資料的詳細資訊，請參閱[使用分頁功能搭配 BigQuery API 讀取資料](https://docs.cloud.google.com/bigquery/docs/paging-results.md.txt)。如需表格資料的詳細資訊，請參閱[表格資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt)。

下列程式碼說明如何透過匯入 CSV 檔案來建立表格資料集。

```python
my_dataset = aiplatform.TabularDataset.create(
    display_name="my-dataset", gcs_source=['gs://path/to/my/dataset.csv'])
```

下列程式碼說明如何分兩個不同步驟，透過匯入 CSV 檔案來建立表格資料集。

```python
my_dataset = aiplatform.TextDataset.create(
    display_name="my-dataset")

my_dataset.import(
    gcs_source=['gs://path/to/my/dataset.csv'],
    import_schema_uri=aiplatform.schema.dataset.ioformat.text.multi_label_classification
)
```

如果您使用 pandas [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html) 建立表格資料集，則需要使用 BigQuery 資料表來為 Gemini Enterprise Agent Platform 預備資料：

```python
my_dataset = aiplatform.TabularDataset.create_from_dataframe(
    df_source=my_pandas_dataframe,
    staging_path=f"bq://{bq_dataset_id}.table-unique"
)
```

### [`TimeSeriesDataset`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TimeSeriesDataset.md.txt)

使用這個類別處理時間序列資料集。時間序列是指包含在不同時間間隔記錄之資料的資料集。資料集包含時間，以及至少一個與時間相依的變數。您可以將時間序列資料集用於預測推論。詳情請參閱[預測總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/overview.md.txt)。

您可以從 Cloud Storage 值區中的 CSV 檔案或 BigQuery 資料表建立代管時間序列資料集。

下列程式碼說明如何透過匯入包含時間序列資料集的 CSV 資料來源檔案來建立 `TimeSeriesDataset`：

```python
my_dataset = aiplatform.TimeSeriesDataset.create(
    display_name="my-dataset", gcs_source=['gs://path/to/my/dataset.csv'])
```

下列程式碼說明如何透過匯入包含時間序列資料集的 BigQuery 資料表檔案來建立 `TimeSeriesDataset`：

```python
my_dataset = aiplatform.TimeSeriesDataset.create(
    display_name="my-dataset", bq_source=['bq://path/to/my/bigquerydataset.train'])
```

## 非結構化資料類別

下列類別適用於非結構化資料，非結構化資料無法儲存在傳統的關聯式資料庫中。這類資料通常儲存為音訊、文字、影片檔案，或儲存為 NoSQL 資料庫。

### [`ImageDataset`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ImageDataset.md.txt)

使用這個類別處理代管映像資料集。如要建立代管映像資料集，您需要 CSV 格式的資料來源檔案，以及 YAML 格式的結構描述檔案。對於自訂模型，結構描述為選用項目。CSV 檔案與結構描述可透過 Cloud Storage 值區存取。

映像資料適用於下列目標：

- 單一標籤分類。詳情請參閱[準備用於單一標籤分類的映像訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt#single-label-classification)。
- 多重標籤分類。詳情請參閱[準備用於多重標籤分類的映像訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt#multi-label-classification)。
- 物件偵測。詳情請參閱[準備用於物件偵測的映像訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/prepare-data.md.txt)。

下列程式碼說明如何透過匯入 CSV 資料來源檔案與 YAML 結構描述檔案來建立映像資料集。您使用的結構描述檔案取決於映像資料集是用於單一標籤分類、多重標籤分類或物件偵測。

```python
my_dataset = aiplatform.ImageDataset.create(
    display_name="my-image-dataset",
    gcs_source=['gs://path/to/my/image-dataset.csv'],
    import_schema_uri=['gs://path/to/my/schema.yaml']
    )
```

## Gemini Enterprise Agent Platform Feature Store 資料類別

Gemini Enterprise Agent Platform Feature Store 是代管服務，用於大規模儲存、提供、管理及共用 ML 特徵。

Gemini Enterprise Agent Platform Feature Store 使用時間序列資料模型，由三個類別組成，這些類別會在特徵隨時間變化時加以維護。這三個類別依下列階層順序組織：

![Gemini Enterprise Agent Platform Feature Store 類別階層](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/images/FeatureStore-class-hierarchy.svg "Gemini Enterprise Agent Platform Feature Store class hierarchy diagram")

如需 Gemini Enterprise Agent Platform Feature Store 資料模型的詳細資訊，請參閱[資料模型與資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt)。如要瞭解 Gemini Enterprise Agent Platform Feature Store 資料來源需求，請參閱[來源資料需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/prepare-data-source)。

下列類別適用於 Gemini Enterprise Agent Platform Feature Store 資料：

### [`Featurestore`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt)

由 [`Featurestore`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt) 類別代表的 featurestore 資源，是 Gemini Enterprise Agent Platform Feature Store 資料模型階層中的最上層類別。資料模型中的下一層資源是實體類型，也就是您建立的語義相關特徵集合。下列是部分可處理實體類型的 [`Featurestore`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt) 方法：

#### 建立實體類型

使用 [`Featurestore`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt).[`create_entity_type`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatformFeaturestore#google_cloud_aiplatform_Featurestore_create_entity_type) 方法搭配 `entity_type_id` 來建立實體類型資源。實體類型資源由 `EntityType` 類別代表。`entity_type_id` 為英數字元，且在 featurestore 中必須是唯一的。以下是建立實體類型的方法範例：

```python
entity_type = aiplatform.featurestore.create_entity_type(
        entity_type_id=my_entity_type_name, description=my_entity_type_description
        )
```

#### 提供實體類型

使用三種 [`Featurestore`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt) 方法之一來提供實體資料項目：

- [`batch_serve_to_bq`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt#google_cloud_aiplatform_Featurestore_batch_serve_to_bq) 可將資料提供至 BigQuery 資料表。

- [`batch_serve_to_df`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt#google_cloud_aiplatform_Featurestore_batch_serve_to_df) 可將資料提供至 pandas [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html)。

- [`batch_serve_to_gcs`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Featurestore.md.txt#google_cloud_aiplatform_Featurestore_batch_serve_to_gcs) 可將資料提供至 CSV 檔案或 TensorFlow [`TFRecord`](https://www.tensorflow.org/tutorials/load_data/tfrecord#tfrecords_format_details) 檔案。

### [`EntityType`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.EntityType.md.txt)

[`EntityType`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.EntityType.md.txt) 類別代表實體類型資源，也就是您定義的語義相關特徵集合。例如，音樂服務可能有 `musical_artist` 與 `user` 等實體類型。您可以使用使用 [`FeatureStore.create_entity_type`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/data-classes.md.txt#feature-store-create-entity-type) 方法或 [`EntityType.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.EntityType.md.txt#google_cloud_aiplatform_EntityType_create) 方法來建立實體類型。下列程式碼說明如何使用 [`EntityType.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.EntityType.md.txt#google_cloud_aiplatform_EntityType_create)：

```python
entity_type = aiplatform.EntityType.create(
        entity_type_id=my_entity_type_name, featurestore_name=featurestore_name
    )
```

### [`Feature`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Feature.md.txt)

[`Feature`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Feature.md.txt) 類別代表特徵資源，也就是實體類型的可量測屬性或屬性。例如，`musical_artist` 實體類型可能具有 `date_of_birth` 與 `last_name` 等特徵，用於追蹤音樂藝人的各種屬性。特徵在實體類型內必須是唯一的，但不需要全域唯一。

建立 [`Feature`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Feature.md.txt) 時，您必須指定其值類型（例如 `BOOL_ARRAY`、`DOUBLE`、`DOUBLE_ARRAY` 或 `STRING`）。下列程式碼提供如何如何建立特徵的範例：

```python
my_feature = aiplatform.Feature.create(
    feature_id='my_feature_id',
    value_type='INT64',
    entity_type_name='my_entity_type_id',
    featurestore_id='my_featurestore_id',
)
```

## 後續步驟

- 瞭解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
