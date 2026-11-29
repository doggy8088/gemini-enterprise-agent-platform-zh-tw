---
title: "持續訓練教學課程"
original_title: "Continuous training tutorial"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/continuous-training-tutorial"
lastmod: "2026-11-20T00:25:30+00:00"
---

本文件將逐步引導您完成建立管線的必要步驟，該管線會使用 Gemini Enterprise Agent Platform Pipelines 和 Cloud Run 函式，定期或在新資料插入資料集時，自動訓練自訂模型。

> [!NOTE]
> 本教學課程需要 60 到 120 分鐘才能完成。

## 目標

下列步驟涵蓋這個流程：

1. 在 BigQuery 中取得並準備資料集。

2. 建立並上傳自訂訓練套件。執行時，套件會從資料集讀取資料並訓練模型。

3. 建立 Gemini Enterprise Agent Platform 管線。此管線會執行自訂訓練套件、將模型上傳至 Gemini Enterprise Agent Platform Model Registry、執行評估工作，並傳送電子郵件通知。

4. 手動執行管線。

5. 建立具有 Eventarc 觸發條件的 Cloud Function，每當新資料插入 BigQuery 資料集時，就會執行管線。

## 事前準備

設定專案和筆記本。

### 專案設定

1. 在 Google Cloud 控制台中，前往專案選取器頁面。

   [前往專案選取器](https://console.cloud.google.com/projectselector2/home/dashboard)
2. 選取或建立 Google Cloud 專案。

   **選取或建立專案所需的角色**
   - **選取專案**：選取專案不需要特定的 IAM 角色，您可以選取任何已授予您角色的專案。
   - **建立專案**：如要建立專案，您需要 Project Creator 角色 (`roles/resourcemanager.projectCreator`)，其中包含 `resourcemanager.projects.create` 權限。[瞭解如何授予角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access)。
3.
   [確認已為 Google Cloud 專案啟用帳單功能](https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.md.txt#confirm_billing_is_enabled_on_a_project)。

### 建立筆記本

我們會使用 [Colab Enterprise 筆記本](https://docs.cloud.google.com/colab/docs/create-console-quickstart.md.txt) 執行
本教學課程中的部分程式碼。

1. 如果您不是專案擁有者，請請專案擁有者授予您
   `roles/resourcemanager.projectIamAdmin` 和 `roles/aiplatform.colabEnterpriseUser` IAM 角色。

   您需要
   具備這些角色，才能使用 Colab Enterprise，並授予自己和服務帳戶 IAM 角色與權限。

   [前往 IAM](https://console.cloud.google.com/iam-admin/iam)
2. 在 Google Cloud 控制台中，前往 Colab Enterprise Notebooks 頁面。

   如果尚未啟用下列必要的 API，Colab Enterprise 會請您啟用這些 API。
   - Gemini Enterprise API
   - Dataform API
   - Compute Engine API

   [前往 Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/notebooks)
3. 在**區域**選單中，選取您要建立筆記本的區域。如果不確定，請使用 **us-central1** 做為區域。

   請為本教學課程中的所有資源使用相同的區域。
4. 按一下**建立新筆記本**。

新的筆記本會顯示在**我的筆記本**分頁中。如要在筆記本中執行程式碼，請新增程式碼儲存格，然後按一下 ![](https://docs.cloud.google.com/static/colab/images/icon-run-cell.png) **執行儲存格**按鈕。

### 設定開發環境

1. 在筆記本中，安裝下列 Python3 套件。

       ! pip3 install  google-cloud-aiplatform==1.34.0 \
                       google-cloud-pipeline-components==2.6.0 \
                       kfp==2.4.0 \
                       scikit-learn==1.0.2 \
                       mlflow==2.10.0

2. 執行下列指令，設定 Google Cloud CLI 專案：

       PROJECT_ID = "PROJECT_ID"

       # Set the project id
       ! gcloud config set project {PROJECT_ID}

   請將 <var translate="no">PROJECT_ID</var> 替換為您的專案 ID。如有需要，您可以
   在 Google Cloud 控制台中找到專案 ID。

   <br />

3. 授予您的 Google 帳戶下列角色：

       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/bigquery.admin
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/aiplatform.user
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/storage.admin
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/pubsub.editor
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/cloudfunctions.admin
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/logging.viewer
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/logging.configWriter
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/iam.serviceAccountUser
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/eventarc.admin
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/aiplatform.colabEnterpriseUser
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/artifactregistry.admin
       ! gcloud projects add-iam-policy-binding PROJECT_ID --member="user:"EMAIL_ADDRESS"" --role=roles/serviceusage.serviceUsageAdmin

4. 啟用下列 API

   - Artifact Registry API
   - BigQuery API
   - Cloud Build API
   - Cloud Functions API
   - Cloud Logging API
   - Pub/Sub API
   - Cloud Run Admin API
   - Cloud Storage API
   - Eventarc API
   - Service Usage API
   - Gemini Enterprise API

       ! gcloud services enable artifactregistry.googleapis.com bigquery.googleapis.com cloudbuild.googleapis.com cloudfunctions.googleapis.com logging.googleapis.com pubsub.googleapis.com run.googleapis.com storage-component.googleapis.com  eventarc.googleapis.com serviceusage.googleapis.com aiplatform.googleapis.com

   <br />

5. 授予專案的服務帳戶下列角色：

   1. 查看服務帳戶的名稱

          ! gcloud iam service-accounts list

      請記下 Compute 服務代理的名稱，格式應為 `xxxxxxxx-compute@developer.gserviceaccount.com`。
   2. 授予服務代理必要的角色。

          ! gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:"SA_ID-compute@developer.gserviceaccount.com"" --role=roles/aiplatform.serviceAgent
          ! gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:"SA_ID-compute@developer.gserviceaccount.com"" --role=roles/eventarc.eventReceiver

## 取得並準備資料集

在本教學課程中，您要建立一個模型，根據搭乘時間、地點和距離等特徵，預測計程車車資。我們會使用公開的 [Chicago Taxi Trips](https://console.cloud.google.com/marketplace/product/city-of-chicago-public-data/chicago-taxi-trips) 資料集。這個資料集包含 2013 年至今、向芝加哥市（以監管機構的身分）回報的計程車行程。為了同時保護駕駛和乘客的隱私，並讓彙整者能夠分析資料，計程車 ID 對於任何特定的計程車執照號碼都會保持一致，但不會顯示該號碼，部分情況下會隱藏人口普查區，時間則會四捨五入到最接近的 15 分鐘。

如要進一步瞭解，請參閱 [Marketplace 上的 Chicago Taxi Trips](https://console.cloud.google.com/marketplace/product/city-of-chicago-public-data/chicago-taxi-trips)。

### 建立 BigQuery 資料集

1. 在 Google Cloud 控制台中，前往 BigQuery Studio。

   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 在**總管**面板中，找到您的專案，按一下
   Actions，然後按一下
   **建立資料集**。

3. 在**建立資料集**頁面中：

   - 在**資料集 ID**欄位中，輸入 `mlops`。如要進一步瞭解，請參閱[資料集命名](https://docs.cloud.google.com/bigquery/docs/datasets.md.txt#dataset-naming)。

   - 在**位置類型**欄位中，選擇您的多區域。例如，如果您使用
     `us-central1`，請選擇
     **US (multiple regions in the United States)**。資料集建立後，位置便無法
     變更。

   - 按一下**建立資料集**。

如要進一步瞭解，請參閱[如何建立資料集](https://docs.cloud.google.com/bigquery/docs/datasets.md.txt#create-dataset)。

### 建立並填入 BigQuery 資料表

在本節中，您要建立資料表，並將公開資料集一年的資料匯入專案的資料集中。

1. 前往 BigQuery Studio

   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 按一下**建立 SQL 查詢**，然後按一下**執行**，執行
   下列 SQL 查詢。

   ```sql
   CREATE OR REPLACE TABLE `PROJECT_ID.mlops.chicago`
   AS (
       WITH
         taxitrips AS (
         SELECT
           trip_start_timestamp,
           trip_end_timestamp,
           trip_seconds,
           trip_miles,
           payment_type,
           pickup_longitude,
           pickup_latitude,
           dropoff_longitude,
           dropoff_latitude,
           tips,
           tolls,
           fare,
           pickup_community_area,
           dropoff_community_area,
           company,
           unique_key
         FROM
           `bigquery-public-data.chicago_taxi_trips.taxi_trips`
         WHERE pickup_longitude IS NOT NULL
         AND pickup_latitude IS NOT NULL
         AND dropoff_longitude IS NOT NULL
         AND dropoff_latitude IS NOT NULL
         AND trip_miles > 0
         AND trip_seconds > 0
         AND fare > 0
         AND EXTRACT(YEAR FROM trip_start_timestamp) = 2019
       )

       SELECT
         trip_start_timestamp,
         EXTRACT(MONTH from trip_start_timestamp) as trip_month,
         EXTRACT(DAY from trip_start_timestamp) as trip_day,
         EXTRACT(DAYOFWEEK from trip_start_timestamp) as trip_day_of_week,
         EXTRACT(HOUR from trip_start_timestamp) as trip_hour,
         trip_seconds,
         trip_miles,
         payment_type,
         ST_AsText(
             ST_SnapToGrid(ST_GeogPoint(pickup_longitude, pickup_latitude), 0.1)
         ) AS pickup_grid,
         ST_AsText(
             ST_SnapToGrid(ST_GeogPoint(dropoff_longitude, dropoff_latitude), 0.1)
         ) AS dropoff_grid,
         ST_Distance(
             ST_GeogPoint(pickup_longitude, pickup_latitude),
             ST_GeogPoint(dropoff_longitude, dropoff_latitude)
         ) AS euclidean,
         CONCAT(
             ST_AsText(ST_SnapToGrid(ST_GeogPoint(pickup_longitude,
                 pickup_latitude), 0.1)),
             ST_AsText(ST_SnapToGrid(ST_GeogPoint(dropoff_longitude,
                 dropoff_latitude), 0.1))
         ) AS loc_cross,
         IF((tips/fare >= 0.2), 1, 0) AS tip_bin,
         tips,
         tolls,
         fare,
         pickup_longitude,
         pickup_latitude,
         dropoff_longitude,
         dropoff_latitude,
         pickup_community_area,
         dropoff_community_area,
         company,
         unique_key,
         trip_end_timestamp
       FROM
         taxitrips
       LIMIT 1000000
   )
   ```

   這個查詢會建立 `<PROJECT_ID>.mlops.chicago` 資料表，並以公開 `bigquery-public-data.chicago_taxi_trips.taxi_trips` 資料表的資料填入該表。
3. 如要查看資料表的結構描述，請按一下**前往資料表**，然後按一下**結構描述**分頁。

4. 如要查看資料表內容，請按一下**預覽**分頁。

## 建立並上傳自訂訓練套件

在本節中，您要建立 Python 套件，其中包含讀取資料集、將資料拆分為訓練集和測試集，以及訓練自訂模型的程式碼。這個套件會做為管線中的其中一項工作執行。如要進一步瞭解，請參閱
[為預先建構的容器建立 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container.md.txt)。

### 建立自訂訓練套件

1. 在 Colab 筆記本中，為訓練應用程式建立父資料夾：

       !mkdir -p training_package/trainer

   > [!TIP]
   > **提示：**如果您已在 BigQuery 總管頁面的另一個分頁中開啟筆記本，可以按一下清單圖示 ()，然後按一下其下方的資料夾圖示 (folder)，查看筆記本的目錄。

2. 使用下列指令，在每個資料夾中建立 [`__init__.py` 檔案](https://docs.python.org/3/reference/import.html#regular-packages)，使其成為套件：

       ! touch training_package/__init__.py
       ! touch training_package/trainer/__init__.py

   您可以在**檔案**資料夾面板中看到新的檔案和資料夾。
3. 在**檔案**面板中，於
   **training_package/trainer** 資料夾內建立名為 `task.py` 的檔案，內容如下。

   > [!TIP]
   > **提示：**如要建立並編輯檔案，請按一下 `training_package/trainer` 資料夾，按一下「Actions」，然後按一下**新增檔案**。為檔案命名，然後按兩下檔案將其開啟。

   ```python
   # Import the libraries
   from sklearn.model_selection import train_test_split, cross_val_score
   from sklearn.preprocessing import OneHotEncoder, StandardScaler
   from google.cloud import bigquery, bigquery_storage
   from sklearn.ensemble import RandomForestRegressor
   from sklearn.compose import ColumnTransformer
   from sklearn.pipeline import Pipeline
   from google import auth
   from scipy import stats
   import numpy as np
   import argparse
   import joblib
   import pickle
   import csv
   import os

   # add parser arguments
   parser = argparse.ArgumentParser()
   parser.add_argument('--project-id', dest='project_id',  type=str, help='Project ID.')
   parser.add_argument('--training-dir', dest='training_dir', default=os.getenv("AIP_MODEL_DIR"),
                       type=str, help='Dir to save the data and the trained model.')
   parser.add_argument('--bq-source', dest='bq_source',  type=str, help='BigQuery data source for training data.')
   args = parser.parse_args()

   # data preparation code
   BQ_QUERY = """
   with tmp_table as (
   SELECT trip_seconds, trip_miles, fare,
       tolls,  company,
       pickup_latitude, pickup_longitude, dropoff_latitude, dropoff_longitude,
       DATETIME(trip_start_timestamp, 'America/Chicago') trip_start_timestamp,
       DATETIME(trip_end_timestamp, 'America/Chicago') trip_end_timestamp,
       CASE WHEN (pickup_community_area IN (56, 64, 76)) OR (dropoff_community_area IN (56, 64, 76)) THEN 1 else 0 END is_airport,
   FROM `{}`
   WHERE
     dropoff_latitude IS NOT NULL and
     dropoff_longitude IS NOT NULL and
     pickup_latitude IS NOT NULL and
     pickup_longitude IS NOT NULL and
     fare > 0 and
     trip_miles > 0
     and MOD(ABS(FARM_FINGERPRINT(unique_key)), 100) between 0 and 99
   ORDER BY RAND()
   LIMIT 10000)
   SELECT *,
       EXTRACT(YEAR FROM trip_start_timestamp) trip_start_year,
       EXTRACT(MONTH FROM trip_start_timestamp) trip_start_month,
       EXTRACT(DAY FROM trip_start_timestamp) trip_start_day,
       EXTRACT(HOUR FROM trip_start_timestamp) trip_start_hour,
       FORMAT_DATE('%a', DATE(trip_start_timestamp)) trip_start_day_of_week
   FROM tmp_table
   """.format(args.bq_source)
   # Get default credentials
   credentials, project = auth.default()
   bqclient = bigquery.Client(credentials=credentials, project=args.project_id)
   bqstorageclient = bigquery_storage.BigQueryReadClient(credentials=credentials)
   df = (
       bqclient.query(BQ_QUERY)
       .result()
       .to_dataframe(bqstorage_client=bqstorageclient)
   )
   # Add 'N/A' for missing 'Company'
   df.fillna(value={'company':'N/A','tolls':0}, inplace=True)
   # Drop rows containing null data.
   df.dropna(how='any', axis='rows', inplace=True)
   # Pickup and dropoff locations distance
   df['abs_distance'] = (np.hypot(df['dropoff_latitude']-df['pickup_latitude'], df['dropoff_longitude']-df['pickup_longitude']))*100

   # Remove extremes, outliers
   possible_outliers_cols = ['trip_seconds', 'trip_miles', 'fare', 'abs_distance']
   df=df[(np.abs(stats.zscore(df[possible_outliers_cols].astype(float))) < 3).all(axis=1)].copy()
   # Reduce location accuracy
   df=df.round({'pickup_latitude': 3, 'pickup_longitude': 3, 'dropoff_latitude':3, 'dropoff_longitude':3})

   # Drop the timestamp col
   X=df.drop(['trip_start_timestamp', 'trip_end_timestamp'],axis=1)

   # Split the data into train and test
   X_train, X_test = train_test_split(X, test_size=0.10, random_state=123)

   ## Format the data for batch predictions
   # select string cols
   string_cols = X_test.select_dtypes(include='object').columns
   # Add quotes around string fields
   X_test[string_cols] = X_test[string_cols].apply(lambda x: '\"' + x + '\"')
   # Add quotes around column names
   X_test.columns = ['\"' + col + '\"' for col in X_test.columns]
   # Save DataFrame to csv
   X_test.to_csv(os.path.join(args.training_dir,"test.csv"),index=False,quoting=csv.QUOTE_NONE, escapechar=' ')
   # Save test data without the target for batch predictions
   X_test.drop('\"fare\"',axis=1,inplace=True)
   X_test.to_csv(os.path.join(args.training_dir,"test_no_target.csv"),index=False,quoting=csv.QUOTE_NONE, escapechar=' ')

   # Separate the target column
   y_train=X_train.pop('fare')
   # Get the column indexes
   col_index_dict = {col: idx for idx, col in enumerate(X_train.columns)}
   # Create a column transformer pipeline
   ct_pipe = ColumnTransformer(transformers=[
       ('hourly_cat', OneHotEncoder(categories=[range(0,24)], sparse = False), [col_index_dict['trip_start_hour']]),
       ('dow', OneHotEncoder(categories=[['Mon', 'Tue', 'Sun', 'Wed', 'Sat', 'Fri', 'Thu']], sparse = False), [col_index_dict['trip_start_day_of_week']]),
       ('std_scaler', StandardScaler(), [
           col_index_dict['trip_start_year'],
           col_index_dict['abs_distance'],
           col_index_dict['pickup_longitude'],
           col_index_dict['pickup_latitude'],
           col_index_dict['dropoff_longitude'],
           col_index_dict['dropoff_latitude'],
           col_index_dict['trip_miles'],
           col_index_dict['trip_seconds']])
   ])
   # Add the random-forest estimator to the pipeline
   rfr_pipe = Pipeline([
       ('ct', ct_pipe),
       ('forest_reg', RandomForestRegressor(
           n_estimators = 20,
           max_features = 1.0,
           n_jobs = -1,
           random_state = 3,
           max_depth=None,
           max_leaf_nodes=None,
       ))
   ])

   # train the model
   rfr_score = cross_val_score(rfr_pipe, X_train, y_train, scoring = 'neg_mean_squared_error', cv = 5)
   rfr_rmse = np.sqrt(-rfr_score)
   print ("Crossvalidation RMSE:",rfr_rmse.mean())
   final_model=rfr_pipe.fit(X_train, y_train)
   # Save the model pipeline
   with open(os.path.join(args.training_dir,"model.joblib"), 'wb') as model_file:
       pickle.dump(final_model, model_file)
   ```

   這段程式碼會完成下列工作：
   1. 特徵選取。
   2. 將上車和下車資料的時間從世界標準時間轉換為芝加哥當地時間。
   3. 從上車日期時間擷取日期、小時、星期、月份和年份。
   4. 使用開始和結束時間計算行程持續時間。
   5. 根據社區區域，識別並標記在機場開始或結束的行程。
   6. 使用 [scikit-learn](https://scikit-learn.org/stable/index.html) 架構訓練隨機森林迴歸模型，以預測計程車行程的車資。
   7. 訓練完成的模型會儲存到 pickle 檔案 `model.joblib` 中。

      所選的方法和特徵工程，是以 [Predicting Chicago Taxi Fare](https://github.com/v-loves-avocados/chicago-taxi) 中的資料探索與分析為基礎。
4. 在**檔案**面板中，於
   **training_package** 資料夾內建立名為 `setup.py` 的檔案，內容如下。

   ```python
   from setuptools import find_packages
   from setuptools import setup

   REQUIRED_PACKAGES=["google-cloud-bigquery[pandas]","google-cloud-bigquery-storage"]
   setup(
       name='trainer',
       version='0.1',
       install_requires=REQUIRED_PACKAGES,
       packages=find_packages(),
       include_package_data=True,
       description='Training application package for chicago taxi trip fare prediction.'
   )
   ```
5. 在筆記本中執行 `setup.py`，為訓練應用程式建立來源發佈版本：

       ! cd training_package && python setup.py sdist --formats=gztar && cd ..

在本節結束時，**檔案**面板在 `training-package` 底下應包含下列檔案和資料夾。

```console
dist
  trainer-0.1.tar.gz
trainer
  __init__.py
  task.py
trainer.egg-info
__init__.py
setup.py
```

### 將自訂訓練套件上傳至 Cloud Storage

1. 建立 Cloud Storage 值區。

       REGION="REGION"
       BUCKET_NAME = "BUCKET_NAME"
       BUCKET_URI = f"gs://{BUCKET_NAME}"

       ! gcloud storage buckets create gs://$BUCKET_URI --location=$REGION --project=$PROJECT_ID

   請替換下列參數值：
   - `REGION`：選擇與建立 Colab 筆記本時相同的區域。

   - `BUCKET_NAME`：值區名稱。

2. 將訓練套件上傳至 Cloud Storage 值區。

       # Copy the training package to the bucket
       ! gcloud storage cp training_package/dist/trainer-0.1.tar.gz $BUCKET_URI/

## 建立管線

管線是 MLOps 工作流程的描述，以稱為**管線工作**的步驟圖表示。

在本節中，您要定義管線工作、將其編譯為 YAML，並在 Artifact Registry 中註冊管線，以便進行版本控管，並由單一使用者或多位使用者多次執行。

以下是管線中各項工作的視覺化呈現，包括模型訓練、模型上傳、模型評估和電子郵件通知：

![管線視覺化呈現](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/pipeline-tutorial.png)

如要進一步瞭解，請參閱[建立管線範本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/create-pipeline-template.md.txt)。

### 定義常數並初始化用戶端

1. 在筆記本中，定義後續步驟會使用的常數：

   ```python
   import os

   EMAIL_RECIPIENTS = [ "NOTIFY_EMAIL" ]
   PIPELINE_ROOT = "{}/pipeline_root/chicago-taxi-pipe".format(BUCKET_URI)
   PIPELINE_NAME = "vertex-pipeline-datatrigger-tutorial"
   WORKING_DIR = f"{PIPELINE_ROOT}/mlops-datatrigger-tutorial"
   os.environ['AIP_MODEL_DIR'] = WORKING_DIR
   EXPERIMENT_NAME = PIPELINE_NAME + "-experiment"
   PIPELINE_FILE = PIPELINE_NAME + ".yaml"
   ```

   請將 `NOTIFY_EMAIL` 替換為電子郵件地址。無論管線工作成功或失敗，完成時都會傳送電子郵件到該地址。
2. 使用專案、暫存值區、位置和實驗，初始化 Vertex AI SDK。

   ```python
   from google.cloud import aiplatform

   aiplatform.init(
       project=PROJECT_ID,
       staging_bucket=BUCKET_URI,
       location=REGION,
       experiment=EXPERIMENT_NAME)

   aiplatform.autolog()
   ```

### 定義管線工作

在筆記本中，定義管線 `custom_model_training_evaluation_pipeline`：

```python
from kfp import dsl
from kfp.dsl import importer
from kfp.dsl import OneOf
from google_cloud_pipeline_components.v1.custom_job import CustomTrainingJobOp
from google_cloud_pipeline_components.types import artifact_types
from google_cloud_pipeline_components.v1.model import ModelUploadOp
from google_cloud_pipeline_components.v1.batch_predict_job import ModelBatchPredictOp
from google_cloud_pipeline_components.v1.model_evaluation import ModelEvaluationRegressionOp
from google_cloud_pipeline_components.v1.vertex_notification_email import VertexNotificationEmailOp
from google_cloud_pipeline_components.v1.endpoint import ModelDeployOp
from google_cloud_pipeline_components.v1.endpoint import EndpointCreateOp
from google.cloud import aiplatform

# define the train-deploy pipeline
@dsl.pipeline(name="custom-model-training-evaluation-pipeline")
def custom_model_training_evaluation_pipeline(
    project: str,
    location: str,
    training_job_display_name: str,
    worker_pool_specs: list,
    base_output_dir: str,
    prediction_container_uri: str,
    model_display_name: str,
    batch_prediction_job_display_name: str,
    target_field_name: str,
    test_data_gcs_uri: list,
    ground_truth_gcs_source: list,
    batch_predictions_gcs_prefix: str,
    batch_predictions_input_format: str="csv",
    batch_predictions_output_format: str="jsonl",
    ground_truth_format: str="csv",
    parent_model_resource_name: str=None,
    parent_model_artifact_uri: str=None,
    existing_model: bool=False

):
    # Notification task
    notify_task = VertexNotificationEmailOp(
                    recipients= EMAIL_RECIPIENTS
                    )
    with dsl.ExitHandler(notify_task, name='MLOps Continuous Training Pipeline'):
        # Train the model
        custom_job_task = CustomTrainingJobOp(
                                    project=project,
                                    display_name=training_job_display_name,
                                    worker_pool_specs=worker_pool_specs,
                                    base_output_directory=base_output_dir,
                                    location=location
                            )

        # Import the unmanaged model
        import_unmanaged_model_task = importer(
                                        artifact_uri=base_output_dir,
                                        artifact_class=artifact_types.UnmanagedContainerModel,
                                        metadata={
                                            "containerSpec": {
                                                "imageUri": prediction_container_uri,
                                            },
                                        },
                                    ).after(custom_job_task)

        with dsl.If(existing_model == True):
            # Import the parent model to upload as a version
            import_registry_model_task = importer(
                                        artifact_uri=parent_model_artifact_uri,
                                        artifact_class=artifact_types.VertexModel,
                                        metadata={
                                            "resourceName": parent_model_resource_name
                                        },
                                    ).after(import_unmanaged_model_task)
            # Upload the model as a version
            model_version_upload_op = ModelUploadOp(
                                    project=project,
                                    location=location,
                                    display_name=model_display_name,
                                    parent_model=import_registry_model_task.outputs["artifact"],
                                    unmanaged_container_model=import_unmanaged_model_task.outputs["artifact"],
                                )

        with dsl.Else():
            # Upload the model
            model_upload_op = ModelUploadOp(
                                    project=project,
                                    location=location,
                                    display_name=model_display_name,
                                    unmanaged_container_model=import_unmanaged_model_task.outputs["artifact"],
                                )
        # Get the model (or model version)
        model_resource = OneOf(model_version_upload_op.outputs["model"], model_upload_op.outputs["model"])

        # Batch prediction
        batch_predict_task = ModelBatchPredictOp(
                            project= project,
                            job_display_name= batch_prediction_job_display_name,
                            model= model_resource,
                            location= location,
                            instances_format= batch_predictions_input_format,
                            predictions_format= batch_predictions_output_format,
                            gcs_source_uris= test_data_gcs_uri,
                            gcs_destination_output_uri_prefix= batch_predictions_gcs_prefix,
                            machine_type= 'n1-standard-2'
                            )
        # Evaluation task
        evaluation_task = ModelEvaluationRegressionOp(
                            project= project,
                            target_field_name= target_field_name,
                            location= location,
                            # model= model_resource,
                            predictions_format= batch_predictions_output_format,
                            predictions_gcs_source= batch_predict_task.outputs["gcs_output_directory"],
                            ground_truth_format= ground_truth_format,
                            ground_truth_gcs_source= ground_truth_gcs_source
                            )
    return
```

您的管線由工作圖組成，會使用下列
[Google Cloud Pipeline Components](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/components-introduction.md.txt)：

- [`CustomTrainingJobOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.6.0/api/v1/custom_job.html#v1.custom_job.CustomTrainingJobOp)：
  在 Gemini Enterprise Agent Platform 中執行自訂訓練工作。

- [`ModelUploadOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.6.0/api/v1/model.html#v1.model.ModelUploadOp)：
  將訓練完成的機器學習模型上傳至模型登錄檔。

- [`ModelBatchPredictOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.6.0/api/v1/batch_predict_job.html#v1.batch_predict_job.ModelBatchPredictOp)：
  建立批次預測工作。

- [`ModelEvaluationRegressionOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.6.0/api/v1/model_evaluation.html#v1.model_evaluation.ModelEvaluationRegressionOp)：
  評估迴歸批次工作。

- [`VertexNotificationEmailOp`](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.6.0/api/v1/vertex_notification_email.html#v1.vertex_notification_email.VertexNotificationEmailOp)：
  傳送電子郵件通知。

### 編譯管線

使用 [Kubeflow Pipelines (KFP) 編譯器](https://www.kubeflow.org/docs/components/pipelines/v2/compile-a-pipeline/)
將管線編譯為 YAML 檔案，其中包含管線的密封表示法。

```python
from kfp import dsl
from kfp import compiler

compiler.Compiler().compile(
    pipeline_func=custom_model_training_evaluation_pipeline,
    package_path="{}.yaml".format(PIPELINE_NAME),
)
```

您應該會在工作目錄中看到名為 `vertex-pipeline-datatrigger-tutorial.yaml` 的 YAML 檔案。

### 將管線做為範本上傳

1. 在 Artifact Registry 中建立類型為 `KFP` 的存放區。

       REPO_NAME = "mlops"
       # Create a repo in the artifact registry
       ! gcloud artifacts repositories create $REPO_NAME --location=$REGION --repository-format=KFP

2. 將已編譯的管線上傳至存放區。

   ```python
   from kfp.registry import RegistryClient

   host = f"https://{REGION}-kfp.pkg.dev/{PROJECT_ID}/{REPO_NAME}"
   client = RegistryClient(host=host)
   TEMPLATE_NAME, VERSION_NAME = client.upload_pipeline(
   file_name=PIPELINE_FILE,
   tags=["v1", "latest"],
   extra_headers={"description":"This is an example pipeline template."})
   TEMPLATE_URI = f"https://{REGION}-kfp.pkg.dev/{PROJECT_ID}/{REPO_NAME}/{TEMPLATE_NAME}/latest"
   ```
3. 在 Google Cloud 控制台中，確認範本出現在**管線範本**中。

   [前往管線範本](https://console.cloud.google.com/agent-platform/pipelines/templates)

## 手動執行管線

如要確認管線可正常運作，請手動執行管線。

1. 在筆記本中，指定以工作形式執行管線所需的參數。

   ```python
   DATASET_NAME = "mlops"
   TABLE_NAME = "chicago"

   worker_pool_specs = [{
                           "machine_spec": {"machine_type": "e2-highmem-2"},
                           "replica_count": 1,
                           "python_package_spec":{
                                   "executor_image_uri": "us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest",
                                   "package_uris": [f"{BUCKET_URI}/trainer-0.1.tar.gz"],
                                   "python_module": "trainer.task",
                                   "args":["--project-id",PROJECT_ID, "--training-dir",f"/gcs/{BUCKET_NAME}","--bq-source",f"{PROJECT_ID}.{DATASET_NAME}.{TABLE_NAME}"]
                           },
   }]

   parameters = {
       "project": PROJECT_ID,
       "location": REGION,
       "training_job_display_name": "taxifare-prediction-training-job",
       "worker_pool_specs": worker_pool_specs,
       "base_output_dir": BUCKET_URI,
       "prediction_container_uri": "us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-0:latest",
       "model_display_name": "taxifare-prediction-model",
       "batch_prediction_job_display_name": "taxifare-prediction-batch-job",
       "target_field_name": "fare",
       "test_data_gcs_uri": [f"{BUCKET_URI}/test_no_target.csv"],
       "ground_truth_gcs_source": [f"{BUCKET_URI}/test.csv"],
       "batch_predictions_gcs_prefix": f"{BUCKET_URI}/batch_predict_output",
       "existing_model": False
   }
   ```

   > [!NOTE]
   > **注意：**如要選擇將模型做為新模型版本（而非新模型）上傳至 Gemini Enterprise Agent Platform Model Registry，請將 `existing_model` 設為 `True`。此外，如果 `existing_model` 為 `True`，您還必須設定 `parent_model_resource_name` 和 `parent_model_artifact_uri`。例如：
   >
   > ```python
   >     parameters = {
   >         ...
   >         "existing_model": True,
   >         "parent_model_resource_name": f"projects/{PROJECT_ID}/locations/{REGION}/models/1234567890123472",
   >         "parent_model_artifact_uri": "gs://my-bucket"
   >     }
   >     
   > ```

2. 建立並執行管線工作。

   ```python
   # Create a pipeline job
   job = aiplatform.PipelineJob(
       display_name="triggered_custom_regression_evaluation",
       template_path=TEMPLATE_URI ,
       parameter_values=parameters,
       pipeline_root=BUCKET_URI,
       enable_caching=False
   )
   # Run the pipeline job
   job.run()
   ```

   這項工作大約需要 30 分鐘才能完成。
3. 在控制台中，您應該會在**管線**頁面中看到新的管線執行：

   [前往管線執行](https://console.cloud.google.com/agent-platform/pipelines/runs)
4. 管線執行完成後，您應該會在 Gemini Enterprise Agent Platform Model Registry 中看到名為 `taxifare-prediction-model` 的新模型或新模型版本：

   [前往 Model Registry](https://console.cloud.google.com/agent-platform/models)
5. 您還應該會看到新的批次預測工作：

   [前往批次預測](https://console.cloud.google.com/agent-platform/batch-predictions)

## 自動執行管線

自動執行管線有兩種方式：依排程執行，或在新資料插入資料集時執行。

### 依排程執行管線

1. 在筆記本中，呼叫 [`PipelineJob.create_schedule`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PipelineJob.md.txt#google_cloud_aiplatform_PipelineJob_create_schedule)。

   ```python
   job_schedule = job.create_schedule(
     display_name="mlops tutorial schedule",
     cron="0 0 1 * *", #
     max_concurrent_run_count=1,
     max_run_count=12,
   )
   ```

   [`cron`](https://en.wikipedia.org/wiki/Cron) 運算式會將工作排程為每月 1 日世界標準時間凌晨 12:00 執行。

   在本教學課程中，我們不希望多個工作同時執行，因此將 `max_concurrent_run_count` 設為 1。
2. 在 Google Cloud 控制台中，確認 [`schedule`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.schedules.md.txt)
   出現在**管線排程**中。

   [前往管線排程](https://console.cloud.google.com/agent-platform/pipelines/schedules)

### 有新資料時執行管線

**使用 Eventarc 觸發條件建立函式**

建立 [Cloud Function (2nd gen)](https://docs.cloud.google.com/functions/docs/concepts/version-comparison)
，每當新資料插入 BigQuery 資料表時，就會執行管線。

具體來說，我們會使用 Eventarc，在發生
`google.cloud.bigquery.v2.JobService.InsertJob` 事件時觸發函式。函式接著會執行管線範本。

如要進一步瞭解，請參閱 [Eventarc 觸發條件](https://docs.cloud.google.com/functions/docs/calling/eventarc)
和[支援的事件類型](https://docs.cloud.google.com/eventarc/docs/reference/supported-events.md.txt)。

1. 在 Google Cloud 控制台中，前往 Cloud Run 函式。

   [前往 Cloud Run 函式](https://console.cloud.google.com/functions)
2. 按一下**建立函式**按鈕。在**設定**頁面中：

   1. 選取 **2nd gen** 做為環境。

   2. 在**函式名稱**欄位中，使用 **mlops**。

   3. 在**區域**欄位中，選取與 Cloud Storage 值區
      和 Artifact Registry 存放區相同的區域。

   4. 在**觸發條件**欄位中，選取**其他觸發條件**。**Eventarc
      觸發條件**窗格隨即開啟。

      1. 在**觸發條件類型**欄位中，選擇 **Google Sources**。

      2. 在**事件供應商**欄位中，選擇 **BigQuery**。

      3. 在**事件類型**欄位中，選擇 `google.cloud.bigquery.v2.JobService.InsertJob`。

      4. 在**資源**欄位中，選擇**特定資源**，並指定
         BigQuery 資料表

             projects/PROJECT_ID/datasets/mlops/tables/chicago

      5. 在**區域**欄位中，視需要為 Eventarc
         觸發條件選取位置。如要進一步瞭解，請參閱[觸發條件位置](https://docs.cloud.google.com/functions/docs/calling/eventarc#trigger-location)。

      6. 按一下**儲存觸發條件**。

   5. 如果系統要求您授予服務帳戶角色，請按一下**全部授予**。

3. 按一下**下一步**，前往**程式碼**頁面。在**程式碼**頁面中：

   1. 將**執行階段**設為 python 3.12。

   2. 將**進入點**設為 `mlops_entrypoint`。

   3. 使用內嵌編輯器開啟 `main.py` 檔案，並將內容
      替換為下列內容：

      請將 `PROJECT_ID`、`REGION`、`BUCKET_NAME` 替換為您先前使用的值。

      ```python
      import json
      import functions_framework
      import requests
      import google.auth
      import google.auth.transport.requests
      # CloudEvent function to be triggered by an Eventarc Cloud Audit Logging trigger
      # Note: this is NOT designed for second-party (Cloud Audit Logs -> Pub/Sub) triggers!
      @functions_framework.cloud_event
      def mlops_entrypoint(cloudevent):
          # Print out the CloudEvent's (required) `type` property
          # See https://github.com/cloudevents/spec/blob/v1.0.1/spec.md#type
          print(f"Event type: {cloudevent['type']}")

          # Print out the CloudEvent's (optional) `subject` property
          # See https://github.com/cloudevents/spec/blob/v1.0.1/spec.md#subject
          if 'subject' in cloudevent:
              # CloudEvent objects don't support `get` operations.
              # Use the `in` operator to verify `subject` is present.
              print(f"Subject: {cloudevent['subject']}")

          # Print out details from the `protoPayload`
          # This field encapsulates a Cloud Audit Logging entry
          # See https://cloud.google.com/logging/docs/audit#audit_log_entry_structure

          payload = cloudevent.data.get("protoPayload")
          if payload:
              print(f"API method: {payload.get('methodName')}")
              print(f"Resource name: {payload.get('resourceName')}")
              print(f"Principal: {payload.get('authenticationInfo', dict()).get('principalEmail')}")
              row_count = payload.get('metadata', dict()).get('tableDataChange',dict()).get('insertedRowsCount')
              print(f"No. of rows: {row_count} !!")
              if row_count:
                  if int(row_count) > 0:
                      print ("Pipeline trigger Condition met !!")
                      submit_pipeline_job()
              else:
                  print ("No pipeline triggered !!!")

      def submit_pipeline_job():
          PROJECT_ID = 'PROJECT_ID'
          REGION = 'REGION'
          BUCKET_NAME = "BUCKET_NAME"
          DATASET_NAME = "mlops"
          TABLE_NAME = "chicago"

          base_output_dir = BUCKET_NAME
          BUCKET_URI = "gs://{}".format(BUCKET_NAME)
          PIPELINE_ROOT = "{}/pipeline_root/chicago-taxi-pipe".format(BUCKET_URI)
          PIPELINE_NAME = "vertex-mlops-pipeline-tutorial"
          EXPERIMENT_NAME = PIPELINE_NAME + "-experiment"
          REPO_NAME ="mlops"
          TEMPLATE_NAME="custom-model-training-evaluation-pipeline"
          TRAINING_JOB_DISPLAY_NAME="taxifare-prediction-training-job"
          worker_pool_specs = [{
                              "machine_spec": {"machine_type": "e2-highmem-2"},
                              "replica_count": 1,
                              "python_package_spec":{
                                      "executor_image_uri": "us-docker.pkg.dev/vertex-ai/training/sklearn-cpu.1-0:latest",
                                      "package_uris": [f"{BUCKET_URI}/trainer-0.1.tar.gz"],
                                      "python_module": "trainer.task",
                                      "args":["--project-id",PROJECT_ID,"--training-dir",f"/gcs/{BUCKET_NAME}","--bq-source",f"{PROJECT_ID}.{DATASET_NAME}.{TABLE_NAME}"]
                              },
          }]

          parameters = {
              "project": PROJECT_ID,
              "location": REGION,
              "training_job_display_name": "taxifare-prediction-training-job",
              "worker_pool_specs": worker_pool_specs,
              "base_output_dir": BUCKET_URI,
              "prediction_container_uri": "us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-0:latest",
              "model_display_name": "taxifare-prediction-model",
              "batch_prediction_job_display_name": "taxifare-prediction-batch-job",
              "target_field_name": "fare",
              "test_data_gcs_uri": [f"{BUCKET_URI}/test_no_target.csv"],
              "ground_truth_gcs_source": [f"{BUCKET_URI}/test.csv"],
              "batch_predictions_gcs_prefix": f"{BUCKET_URI}/batch_predict_output",
              "existing_model": False
          }
          TEMPLATE_URI = f"https://{REGION}-kfp.pkg.dev/{PROJECT_ID}/{REPO_NAME}/{TEMPLATE_NAME}/latest"
          print("TEMPLATE URI: ", TEMPLATE_URI)
          request_body = {
              "name": PIPELINE_NAME,
              "displayName": PIPELINE_NAME,
              "runtimeConfig":{
                  "gcsOutputDirectory": PIPELINE_ROOT,
                  "parameterValues": parameters,
              },
              "templateUri": TEMPLATE_URI
          }
          pipeline_url = "https://us-central1-aiplatform.googleapis.com/v1/projects/{}/locations/{}/pipelineJobs".format(PROJECT_ID, REGION)
          creds, project = google.auth.default()
          auth_req = google.auth.transport.requests.Request()
          creds.refresh(auth_req)
          headers = {
          'Authorization': 'Bearer {}'.format(creds.token),
          'Content-Type': 'application/json; charset=utf-8'
          }
          response = requests.request("POST", pipeline_url, headers=headers, data=json.dumps(request_body))
          print(response.text)
      ```
   4. 開啟 `requirements.txt` 檔案，並將內容替換為下列內容：

          requests==2.31.0
          google-auth==2.25.1

4. 按一下**部署**，部署函式。

**插入資料以觸發管線**

1. 在 Google Cloud 控制台中，前往 BigQuery Studio。

   [前往 BigQuery](https://console.cloud.google.com/bigquery)
2. 按一下**建立 SQL 查詢**，然後按一下**執行**，執行
   下列 SQL 查詢。

   ```sql
   INSERT INTO `PROJECT_ID.mlops.chicago`
   (
       WITH
         taxitrips AS (
         SELECT
           trip_start_timestamp,
           trip_end_timestamp,
           trip_seconds,
           trip_miles,
           payment_type,
           pickup_longitude,
           pickup_latitude,
           dropoff_longitude,
           dropoff_latitude,
           tips,
           tolls,
           fare,
           pickup_community_area,
           dropoff_community_area,
           company,
           unique_key
         FROM
           `bigquery-public-data.chicago_taxi_trips.taxi_trips`
         WHERE pickup_longitude IS NOT NULL
         AND pickup_latitude IS NOT NULL
         AND dropoff_longitude IS NOT NULL
         AND dropoff_latitude IS NOT NULL
         AND trip_miles > 0
         AND trip_seconds > 0
         AND fare > 0
         AND EXTRACT(YEAR FROM trip_start_timestamp) = 2022
       )

       SELECT
         trip_start_timestamp,
         EXTRACT(MONTH from trip_start_timestamp) as trip_month,
         EXTRACT(DAY from trip_start_timestamp) as trip_day,
         EXTRACT(DAYOFWEEK from trip_start_timestamp) as trip_day_of_week,
         EXTRACT(HOUR from trip_start_timestamp) as trip_hour,
         trip_seconds,
         trip_miles,
         payment_type,
         ST_AsText(
             ST_SnapToGrid(ST_GeogPoint(pickup_longitude, pickup_latitude), 0.1)
         ) AS pickup_grid,
         ST_AsText(
             ST_SnapToGrid(ST_GeogPoint(dropoff_longitude, dropoff_latitude), 0.1)
         ) AS dropoff_grid,
         ST_Distance(
             ST_GeogPoint(pickup_longitude, pickup_latitude),
             ST_GeogPoint(dropoff_longitude, dropoff_latitude)
         ) AS euclidean,
         CONCAT(
             ST_AsText(ST_SnapToGrid(ST_GeogPoint(pickup_longitude,
                 pickup_latitude), 0.1)),
             ST_AsText(ST_SnapToGrid(ST_GeogPoint(dropoff_longitude,
                 dropoff_latitude), 0.1))
         ) AS loc_cross,
         IF((tips/fare >= 0.2), 1, 0) AS tip_bin,
         tips,
         tolls,
         fare,
         pickup_longitude,
         pickup_latitude,
         dropoff_longitude,
         dropoff_latitude,
         pickup_community_area,
         dropoff_community_area,
         company,
         unique_key,
         trip_end_timestamp
       FROM
         taxitrips
       LIMIT 1000000
   )
   ```

   這個 SQL 查詢會在資料表中插入新資料列。

   > [!NOTE]
   > **注意：**如果您需要再次觸發事件，請先執行下列指令刪除資料列，再重新插入：
   >
   > ```sql
   >     DELETE `PROJECT_ID.mlops.chicago` where trip_start_timestamp > '2020-01-30 00:00:00'
   >     
   > ```

3. 如要確認事件是否已觸發，請在函式記錄中搜尋 `pipeline trigger condition met`。

   [前往 Cloud Run 函式](https://console.cloud.google.com/functions)
4. 如果函式成功觸發，您應該會在 Gemini Enterprise Agent Platform Pipelines 中看到新的管線執行。管線工作大約需要 30 分鐘才能完成。

   [前往 Gemini Enterprise Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines/runs)

## 清除資源

如要清除本專案使用的所有 Google Cloud 資源，您可以
[刪除](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
用於本教學課程的 Google Cloud 專案。

否則，您也可以逐一刪除為本教學課程建立的個別資源。

1. [刪除 Colab Enterprise 筆記本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/colab/create-console-quickstart.md.txt#delete-your-notebook)。

   [前往 Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/notebooks)
2. [刪除 BigQuery 中的資料集](https://docs.cloud.google.com/bigquery/docs/managing-datasets.md.txt#delete-datasets)。

   [前往 BigQuery](https://console.cloud.google.com/bigquery)
3. [刪除 Cloud Storage 值區](https://docs.cloud.google.com/storage/docs/deleting-buckets.md.txt)。

   [前往 Cloud Storage](https://console.cloud.google.com/storage)
4. 依下列方式刪除模型：

   1. 在 Agent Platform 部分中，前往
      **Model Registry** 頁面。

      [前往 Model Registry 頁面](https://console.cloud.google.com/agent-platform/models)
   2. 在模型名稱旁，按一下
      **動作**選單，然後
      選擇**刪除模型**。

5. 刪除管線執行：

   1. 前往**管線執行**頁面。

      [前往管線執行](https://console.cloud.google.com/agent-platform/pipelines/runs)
   2. 在每個管線執行的名稱旁，按一下
      **動作**選單，然後
      選擇**刪除管線執行**。

6. 刪除自訂訓練工作：

   1. [前往自訂訓練工作](https://console.cloud.google.com/agent-platform/training/custom-jobs)

   2. 在每個自訂訓練工作的名稱旁，按一下
      **動作**選單，然後
      選擇**刪除自訂訓練工作**。

7. 依下列方式刪除批次預測工作：

   1. [前往批次預測頁面](https://console.cloud.google.com/agent-platform/batch-predictions)

   2. 在每個批次預測工作的名稱旁，按一下
      **動作**選單，然後
      選擇**刪除批次預測工作**。

8. [從 Artifact Registry 刪除存放區](https://docs.cloud.google.com/artifact-registry/docs/repositories/delete-repos.md.txt)。

   [前往 Artifact Registry](https://console.cloud.google.com/artifacts)
9. [刪除 Cloud Function](https://docs.cloud.google.com/sdk/gcloud/reference/functions/delete)。

   [前往 Cloud Run 函式](https://console.cloud.google.com/functions)
