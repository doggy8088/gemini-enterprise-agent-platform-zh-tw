---
title: "預測類別"
original_title: "Prediction classes"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/prediction-classes"
lastmod: "2026-11-20T00:25:24+00:00"
---

Agent Platform SDK 包含下列預測類別。其中一個類別用於批次預測，其他類別則與線上預測或 Vector Search 預測相關。如需進一步瞭解，請參閱 [Gemini Enterprise Agent Platform 取得預測總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。

## 批次預測類別

批次預測是一組非同步預測請求。您可以直接向模型資源請求批次預測，不需要將模型部署至端點。當您不需要立即取得回應，且想透過單一請求處理資料時，批次預測相當適合。[`BatchPredictionJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt) 是 Agent Platform SDK 中專用於批次預測的唯一類別。

### [`BatchPredictionJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt)

[`BatchPredictionJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt) 類別代表一組非同步預測請求。建立批次預測工作有兩種方式：

1. 建立批次預測工作的建議方式，是在已訓練的 [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 上使用 [`batch_predict`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_batch_predict) 方法。這個方法需要下列參數：

   - `instances_format`：批次預測請求檔案的格式：`jsonl`、`csv`、`bigquery`、`tf-record`、`tf-record-gzip` 或 `file-list`。
   - `prediction_format`：批次預測回應檔案的格式：`jsonl`、`csv`、`bigquery`、`tf-record`、`tf-record-gzip` 或 `file-list`。
   - `gcs_source:`：一或多個指向批次預測請求的 Cloud Storage 路徑所組成的清單。
   - `gcs_destination_prefix`：Gemini Enterprise Agent Platform 寫入預測結果的 Cloud Storage 路徑。

   下列程式碼是呼叫 [`Model.batch_predict`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_batch_predict) 的範例：

   ```python
   batch_prediction_job = model.batch_predict(
       instances_format="jsonl",
       predictions_format="jsonl",
       job_display_name="your_job_display_name_string",
       gcs_source=['gs://path/to/my/dataset.csv'],
       gcs_destination_prefix='gs://path/to/my/destination',
       model_parameters=None,
       starting_replica_count=1,
       max_replica_count=5,
       machine_type="n1-standard-4",
       sync=True
   )
   ```
2. 建立批次預測工作的第二種方式，是呼叫 [`BatchPredictionJob.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt#google_cloud_aiplatform_BatchPredictionJob_create) 方法。[`BatchPredictionJob.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt#google_cloud_aiplatform_BatchPredictionJob_create) 方法需要四個參數：

   - `job_display_name`：您指派給批次預測工作的名稱。請注意，`job_display_name` 是 [`BatchPredictionJob.create`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.BatchPredictionJob.md.txt#google_cloud_aiplatform_BatchPredictionJob_create) 的必填項目，但對 [`Model.batch_predict`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_batch_predict) 而言則為選用項目。
   - `model_name`：用於批次預測工作的已訓練 [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 的完整名稱或 ID。
   - `instances_format`：批次預測請求檔案的格式：`jsonl`、`csv`、`bigquery`、`tf-record`、`tf-record-gzip` 或 `file-list`。
   - `predictions_format`：批次預測回應檔案的格式：`jsonl`、`csv`、`bigquery`、`tf-record`、`tf-record-gzip` 或 `file-list`。

## 線上預測類別

線上預測是向模型端點發出的同步請求。您必須先將模型部署至端點，才能發出線上預測請求。當您希望根據應用程式輸入產生預測，或需要快速取得預測回應時，請使用線上預測。

### [`Endpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt)

如要從模型取得線上預測，您必須先將模型部署至端點。將模型部署至端點時，您會將實體機器資源與模型建立關聯，使模型能夠提供線上預測。

您可以將多個模型部署至同一個端點，也可以將一個模型部署至多個端點。如需進一步瞭解，請參閱[部署模型的考量事項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

如要建立 [`Endpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt) 資源，請部署您的模型。當您呼叫 [`Model.deploy`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelModel#google_cloud_aiplatform_Model_deploy) 方法時，該方法會建立並傳回 [`Endpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt)。

下列範例程式碼片段示範如何建立自訂訓練工作、建立並訓練模型，然後將模型部署至端點。

```python
# Create your custom training job

job = aiplatform.CustomTrainingJob(
    display_name="my_custom_training_job",
    script_path="task.py",
    container_uri="us-docker.pkg.dev/vertex-ai/training/tf-cpu.2-8:latest",
    requirements=["google-cloud-bigquery>=2.20.0", "db-dtypes"],
    model_serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/tf2-cpu.2-8:latest"
)

# Start the training and create your model
model = job.run(
    dataset=dataset,
    model_display_name="my_model_name",
    bigquery_destination=f"bq://{project_id}"
)

# Create an endpoint and deploy your model to that endpoint
endpoint = model.deploy(deployed_model_display_name="my_deployed_model")

# Get predictions using test data in a DataFrame named 'df_my_test_data'
predictions = endpoint.predict(instances=df_my_test_data)
```

### [`PrivateEndpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.PrivateEndpoint.md.txt)

私人端點類似 [`Endpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt) 資源，差別在於預測是透過安全網路傳送至 Gemini Enterprise Agent Platform 線上預測服務。如果您的機構希望所有流量都保持私人，請使用私人端點。

如要使用私人端點，您必須設定 Gemini Enterprise Agent Platform 與 Virtual Private Cloud (VPC) 對等互連。私人預測端點需要 VPC 才能直接連線至 Gemini Enterprise Agent Platform。如需進一步瞭解，請參閱[設定 VPC 網路對等互連](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering.md.txt)與[將私人端點用於線上預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt)。

### [`ModelDeploymentMonitoringJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelDeploymentMonitoringJob.md.txt)

使用 [`ModelDeploymentMonitoringJob`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.ModelDeploymentMonitoringJob.md.txt) 資源監控模型，並在模型出現可能影響預測品質的偏差時收到快訊。

當輸入資料偏離用來訓練模型的資料時，即使模型本身沒有改變，模型的效能也可能下降。模型監控會分析輸入日期中特徵的 *skew* 與 *drift*：

- *Skew* 是指實際工作環境中的特徵資料分佈偏離用來訓練模型的特徵資料。
- *Drift* 是指實際工作環境中的特徵資料隨著時間大幅變化。

如需進一步瞭解，請參閱 [Gemini Enterprise Agent Platform 模型監控簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)。如需瞭解如何使用 Agent Platform SDK 實作 Gemini Enterprise Agent Platform 監控，請參閱 GitHub 上的 [Gemini Enterprise Agent Platform 模型監控與可解釋 AI 特徵歸因](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_monitoring/model_monitoring.ipynb) 筆記本。

## Vector Search 預測類別

Vector Search 是一項代管服務，可建立相似度索引（即向量）來執行相似度比對。執行相似度比對有兩個高階步驟：

1. 為您的資料建立向量表示法。資料可以是文字、圖片、影片、音訊或表格資料。

2. Vector Search 會使用您建立的向量端點，執行大規模、低延遲的相似向量搜尋。

如需進一步瞭解，請參閱 [Vector Search 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt)以及 GitHub 上的 [建立 Vector Search 索引](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/vector_search/sdk_vector_search_for_indexing.ipynb) 筆記本。

### [`MatchingEngineIndex`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt)

[`MatchingEngineIndex`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt) 類別代表您建立的索引（即向量），Vector Search 會使用這些索引執行相似度搜尋。

您的索引可以使用兩種搜尋演算法：

1. `TreeAhConfig` 使用淺層 tree-AH 演算法（使用非對稱雜湊的淺層樹狀結構）。使用 [`MatchingEngineIndex.create_tree_ah_index`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt#google_cloud_aiplatform_MatchingEngineIndex_create_tree_ah_index) 建立使用 tree-AH 演算法演算法的索引。
2. `BruteForceConfig` 使用標準線性搜尋）使用 [`MatchingEngineIndex.create_brute_force_index`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndex.md.txt#google_cloud_aiplatform_MatchingEngineIndex_create_brute_force_index) 建立使用標準線性搜尋的索引。

如需進一步瞭解如何設定索引，請參閱[設定索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/configuring-indexes.md.txt)。

下列程式碼是建立使用 tree-AH 演算法的索引的範例：

```python
my_tree_ah_index = aiplatform.Index.create_tree_ah_index(
    display_name="my_display_name",
    contents_delta_uri="gs://my_bucket/embeddings",
    dimensions=1,
    approximate_neighbors_count=150,
    distance_measure_type="SQUARED_L2_DISTANCE",
    leaf_node_embedding_count=100,
    leaf_nodes_to_search_percent=50,
    description="my description",
    labels={ "label_name": "label_value" }
)
```

下列程式碼是建立使用暴力搜尋法演算法的索引的範例：

```python
my_brute_force_index = aiplatform.Index.create_brute_force_index(
    display_name="my_display_name",
    contents_delta_uri="gs://my_bucket/embeddings",
    dimensions=1,
    approximate_neighbors_count=150,
    distance_measure_type="SQUARED_L2_DISTANCE",
    description="my description",
    labels={ "label_name": "label_value" }
)
```

### [`MatchingEngineIndexEndpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndexEndpoint.md.txt)

使用 [`MatchingEngineIndexEndpoint`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.MatchingEngineIndexEndpoint.md.txt) 類別建立並擷取端點。將模型部署至端點後，您會取得 IP 位址，可用來執行查詢。

下列程式碼是建立比對引擎索引端點，然後將比對引擎索引部署至該端點的範例：

```python
my_index_endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
    display_name="sample_index_endpoint",
    description="index endpoint description",
    network="projects/123456789123/global/networks/my_vpc"
)

my_index_endpoint = my_index_endpoint.deploy_index(
    index=my_tree_ah_index, deployed_index_id="my_matching_engine_index_id"
)
```

## 後續步驟

- 瞭解 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)。
