---
title: "建立訓練指令碼"
original_title: "Create Training Script"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-training-script"
lastmod: "2026-11-20T00:25:24+00:00"
---

如要建立自訂模型，您需要一個 Python 訓練指令碼，用來建立並訓練自訂模型。您可以使用 Python 訓練指令碼初始化訓練工作，然後呼叫訓練工作的 [`run`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt#google_cloud_aiplatform_CustomTrainingJob_run) 方法來執行指令碼。

<br />

在本主題中，您要建立訓練指令碼，然後為訓練指令碼指定指令引數。

## 建立訓練指令碼

在本節中，您要建立訓練指令碼。這個指令碼是筆記本環境中的新檔案，名稱為 `task.py`。在本教學稍後，您會將這個指令碼傳遞給 [`aiplatform.CustomTrainingJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomTrainingJob.md.txt) 建構函式。指令碼執行時會執行下列操作：

- 載入您建立的 BigQuery 資料集中的資料。

- 使用 [TensorFlow Keras API](https://www.tensorflow.org/api_docs/python/tf/keras) 建構、編譯並訓練模型。

- 指定在呼叫 Keras [`Model.fit`](https://www.tensorflow.org/api_docs/python/tf/keras/Model#fit) 方法時要使用的 epoch 數與批次大小。

- 使用 `AIP_MODEL_DIR` 環境變數指定儲存模型構件的位置。`AIP_MODEL_DIR` 由 Gemini Enterprise Agent Platform 設定，包含用於儲存模型構件的目錄 URI。詳情請參閱[特殊 Cloud Storage 目錄的環境變數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#environment-variables)。

- 將 TensorFlow [`SavedModel`](https://www.tensorflow.org/api_docs/python/tf/saved_model) 匯出到模型目錄。詳情請參閱 TensorFlow 網站上的[使用 `SavedModel` 格式](https://www.tensorflow.org/guide/saved_model#the_savedmodel_format_on_disk)。

如要建立訓練指令碼，請在筆記本中執行下列程式碼：

    %%writefile task.py

    import argparse
    import numpy as np
    import os

    import pandas as pd
    import tensorflow as tf

    from google.cloud import bigquery
    from google.cloud import storage

    # Read environmental variables
    training_data_uri = os.getenv("AIP_TRAINING_DATA_URI")
    validation_data_uri = os.getenv("AIP_VALIDATION_DATA_URI")
    test_data_uri = os.getenv("AIP_TEST_DATA_URI")

    # Read args
    parser = argparse.ArgumentParser()
    parser.add_argument('--label_column', required=True, type=str)
    parser.add_argument('--epochs', default=10, type=int)
    parser.add_argument('--batch_size', default=10, type=int)
    args = parser.parse_args()

    # Set up training variables
    LABEL_COLUMN = args.label_column

    # See https://cloud.google.com/gemini-enterprise-agent-platform/machine-learning/workbench/managed/executor#explicit-project-selection for issues regarding permissions.
    PROJECT_NUMBER = os.environ["CLOUD_ML_PROJECT_ID"]
    bq_client = bigquery.Client(project=PROJECT_NUMBER)


    # Download a table
    def download_table(bq_table_uri: str):
        # Remove bq:// prefix if present
        prefix = "bq://"
        if bq_table_uri.startswith(prefix):
            bq_table_uri = bq_table_uri[len(prefix) :]

        # Download the BigQuery table as a dataframe
        # This requires the "BigQuery Read Session User" role on the custom training service account.
        table = bq_client.get_table(bq_table_uri)
        return bq_client.list_rows(table).to_dataframe()

    # Download dataset splits
    df_train = download_table(training_data_uri)
    df_validation = download_table(validation_data_uri)
    df_test = download_table(test_data_uri)

    def convert_dataframe_to_dataset(
        df_train: pd.DataFrame,
        df_validation: pd.DataFrame,
    ):
        df_train_x, df_train_y = df_train, df_train.pop(LABEL_COLUMN)
        df_validation_x, df_validation_y = df_validation, df_validation.pop(LABEL_COLUMN)

        y_train = tf.convert_to_tensor(np.asarray(df_train_y).astype("float32"))
        y_validation = tf.convert_to_tensor(np.asarray(df_validation_y).astype("float32"))

        # Convert to numpy representation
        x_train = tf.convert_to_tensor(np.asarray(df_train_x).astype("float32"))
        x_test = tf.convert_to_tensor(np.asarray(df_validation_x).astype("float32"))

        # Convert to one-hot representation
        num_species = len(df_train_y.unique())
        y_train = tf.keras.utils.to_categorical(y_train, num_classes=num_species)
        y_validation = tf.keras.utils.to_categorical(y_validation, num_classes=num_species)

        dataset_train = tf.data.Dataset.from_tensor_slices((x_train, y_train))
        dataset_validation = tf.data.Dataset.from_tensor_slices((x_test, y_validation))
        return (dataset_train, dataset_validation)

    # Create datasets
    dataset_train, dataset_validation = convert_dataframe_to_dataset(df_train, df_validation)

    # Shuffle train set
    dataset_train = dataset_train.shuffle(len(df_train))

    def create_model(num_features):
        # Create model
        Dense = tf.keras.layers.Dense
        model = tf.keras.Sequential(
            [
                Dense(
                    100,
                    activation=tf.nn.relu,
                    kernel_initializer="uniform",
                    input_dim=num_features,
                ),
                Dense(75, activation=tf.nn.relu),
                Dense(50, activation=tf.nn.relu),
                Dense(25, activation=tf.nn.relu),
                Dense(3, activation=tf.nn.softmax),
            ]
        )

        # Compile Keras model
        optimizer = tf.keras.optimizers.RMSprop(lr=0.001)
        model.compile(
            loss="categorical_crossentropy", metrics=["accuracy"], optimizer=optimizer
        )

        return model

    # Create the model
    model = create_model(num_features=dataset_train._flat_shapes[0].dims[0].value)

    # Set up datasets
    dataset_train = dataset_train.batch(args.batch_size)
    dataset_validation = dataset_validation.batch(args.batch_size)

    # Train the model
    model.fit(dataset_train, epochs=args.epochs, validation_data=dataset_validation)

    tf.saved_model.save(model, os.getenv("AIP_MODEL_DIR"))

建立指令碼後，它會出現在筆記本的根目錄資料夾中：
![檢視訓練指令碼。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/training-script.png)

## 為訓練指令碼定義引數

您要將下列命令列引數傳遞給訓練指令碼：

- `label_column` - 這個引數用來識別資料中包含您想預測內容的資料欄。在這個例子中，該資料欄是 `species`。您在處理資料時，已在名為 `LABEL_COLUMN` 的變數中定義了這個資料欄。詳情請參閱
  [下載、預處理並分割資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-dataset.md.txt#download-process-public-dataset)。

- `epochs` - 這是訓練模型時使用的 epoch 數。*epoch* 是訓練模型時對資料進行的一次迭代。本教學使用 20 個 epoch。

- `batch_size` - 這是模型更新前處理的樣本數。本教學使用的批次大小為 10。

如要定義傳遞給指令碼的引數，請執行下列程式碼：

    JOB_NAME = "custom_job_unique"

    EPOCHS = 20
    BATCH_SIZE = 10

    CMDARGS = [
        "--label_column=" + LABEL_COLUMN,
        "--epochs=" + str(EPOCHS),
        "--batch_size=" + str(BATCH_SIZE),
    ]
