---
title: "建立資料集"
original_title: "Create Dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-dataset"
lastmod: "2026-11-20T00:25:30+00:00"
---

稍後在本教學中建立的模型需要 *dataset* 來訓練它。本教學使用的資料是公開資料集，包含三種企鵝的詳細資料。下列資料用於預測企鵝屬於三個物種中的哪一種。

<br />

- `island` - 企鵝物種所在的島嶼。
- `culmen_length_mm` - 企鵝喙頂部稜線的長度。
- `culmen_depth_mm` - 企鵝喙的高度。
- `flipper_length_mm` - 企鵝鰭狀翅膀的長度。
- `body_mass_g` - 企鵝的體重（以公克計）。
- `sex` - 企鵝的性別。

## 下載、預處理並分割資料

在本節中，您將下載公開的 BigQuery 資料集並準備其資料。如要準備資料，請執行下列操作：

- 將類別特徵（以字串而非數字描述的特徵）轉換為數值資料。例如，將三種企鵝的名稱轉換為數值 `0`、`1` 和 `2`。

- 移除資料集中未使用的任何資料欄。

- 移除任何無法使用的資料列。

- 將資料分割為兩個不同的資料集。每個資料集都儲存在
  [pandas `DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html)
  物件中。

  - `df_train` `DataFrame` 包含用來訓練模型的資料。

  - `df_for_prediction` `DataFrame` 包含用來產生預測結果的資料。

處理資料後，程式碼會將三個類別資料欄的數值對應回其字串值，然後印出這些值，讓您查看資料的樣貌。

如要下載並處理資料，請在筆記本中執行下列程式碼：

    import numpy as np
    import pandas as pd

    LABEL_COLUMN = "species"

    # Define the BigQuery source dataset
    BQ_SOURCE = "bigquery-public-data.ml_datasets.penguins"

    # Define NA values
    NA_VALUES = ["NA", "."]

    # Download a table
    table = bq_client.get_table(BQ_SOURCE)
    df = bq_client.list_rows(table).to_dataframe()

    # Drop unusable rows
    df = df.replace(to_replace=NA_VALUES, value=np.NaN).dropna()

    # Convert categorical columns to numeric
    df["island"], island_values = pd.factorize(df["island"])
    df["species"], species_values = pd.factorize(df["species"])
    df["sex"], sex_values = pd.factorize(df["sex"])

    # Split into a training and holdout dataset
    df_train = df.sample(frac=0.8, random_state=100)
    df_for_prediction = df[~df.index.isin(df_train.index)]

    # Map numeric values to string values
    index_to_island = dict(enumerate(island_values))
    index_to_species = dict(enumerate(species_values))
    index_to_sex = dict(enumerate(sex_values))

    # View the mapped island, species, and sex data
    print(index_to_island)
    print(index_to_species)
    print(index_to_sex)

下列是已印出的非數值特徵對應值：

    {0: 'Dream', 1: 'Biscoe', 2: 'Torgersen'}
    {0: 'Adelie Penguin (Pygoscelis adeliae)', 1: 'Chinstrap penguin (Pygoscelis antarctica)', 2: 'Gentoo penguin (Pygoscelis papua)'}
    {0: 'FEMALE', 1: 'MALE'}

前三個值是企鵝可能棲息的島嶼。第二組三個值很重要，因為它們會對應到您在本教學結束時收到的預測結果。第三列顯示 `FEMALE` 性別特徵對應到 `0`，而 `MALE` 性別特徵對應到 `1`。

## 建立用於訓練模型的表格資料集

在上一個步驟中，您已下載並處理資料。在這個步驟中，您要將儲存在 `df_train` `DataFrame` 中的資料載入 BigQuery 資料集。然後，使用 BigQuery 資料集建立 Gemini Enterprise Agent Platform 表格資料集。這個表格資料集用於訓練您的模型。詳情請參閱[使用代管資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets)。

### 建立 BigQuery 資料集

如要建立用於建立 Gemini Enterprise Agent Platform 資料集的 BigQuery 資料集，請執行下列程式碼。[`create_dataset`](https://cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.client.Client#google_cloud_bigquery_client_Client_create_dataset) 指令會傳回新的 BigQuery [`DataSet`](https://cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.dataset.Dataset)。

    # Create a BigQuery dataset
    bq_dataset_id = f"{project_id}.dataset_id_unique"
    bq_dataset = bigquery.Dataset(bq_dataset_id)
    bq_client.create_dataset(bq_dataset, exists_ok=True)

### 建立 Gemini Enterprise Agent Platform 表格資料集

如要將 BigQuery 資料集轉換為 Gemini Enterprise Agent Platform 表格資料集，請執行下列程式碼。您可以忽略關於使用表格資料進行訓練所需資料列數的警告。由於本教學的目的是快速向您展示如何取得預測結果，因此使用相對較小的資料集來示範如何產生預測結果。在實際情況下，表格資料集至少要有 1000 列資料。[`create_from_dataframe`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TabularDataset#google_cloud_aiplatform_TabularDataset_create_from_dataframe)
指令會傳回 Gemini Enterprise Agent Platform
[`TabularDataset`](https://cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.TabularDataset#google_cloud_aiplatform_TabularDataset)。

    # Create an Agent Platform tabular dataset
    dataset = aiplatform.TabularDataset.create_from_dataframe(
        df_source=df_train,
        staging_path=f"bq://{bq_dataset_id}.table-unique",
        display_name="sample-penguins",
    )

您現在已擁有用於訓練模型的 Gemini Enterprise Agent Platform 表格資料集。

## （選用）在 BigQuery 中查看公開資料集

如果您想查看本教學使用的公開資料，可以在 BigQuery 中開啟。

1. 在 Google Cloud 的 **Search** 中輸入 BigQuery，然後按下 return 鍵。

2. 在搜尋結果中，按一下 BigQuery

3. 在 **Explorer** 視窗中，展開 **bigquery-public-data**。

4. 在 **bigquery-public-data** 下，展開 **ml_datasets**，然後按一下 **penguins**。

5. 按一下 **Field name** 下的任一名稱，查看該欄位的資料。

![查看企鵝公開資料集。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/penguin-public-dataset.png)
