---
title: "BigQuery 整合"
original_title: "BigQuery Integration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/bigquery-integration"
lastmod: "2026-11-20T00:25:09+00:00"
---

在 Gemini Enterprise Agent Platform 上執行 Ray 應用程式時，請使用 [BigQuery](https://docs.cloud.google.com/bigquery/docs/introduction.md.txt) 做為雲端資料庫。本節說明如何從 Gemini Enterprise Agent Platform 讀取及寫入 BigQuery 資料庫。本節的步驟假設您使用 Agent Platform SDK for Python。

如要從 BigQuery 資料集讀取資料，請[建立新的 BigQuery 資料集](https://docs.cloud.google.com/bigquery/docs/datasets)或使用現有資料集。

## 匯入並初始化 Ray on Agent Platform 用戶端

如果您已連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，請重新啟動核心並執行下列程式碼。`runtime_env` 變數是連線時執行 BigQuery 指令所必需的。

```python
import ray
from google.cloud import aiplatform

# The CLUSTER_RESOURCE_NAME is the one returned from vertex_ray.create_ray_cluster.
address = 'vertex_ray://{}'.format(CLUSTER_RESOURCE_NAME)

runtime_env = {
    "pip":
       ["google-cloud-aiplatform[ray]","ray==2.47.1"]
  }

ray.init(address=address, runtime_env=runtime_env)
```

## 從 BigQuery 讀取資料

從您的 BigQuery 資料集讀取資料。執行讀取作業時必須使用 [Ray 工作](https://docs.ray.io/en/latest/ray-core/tasks.html)。

> [!NOTE]
> **注意：**查詢回應大小上限為 10 GB。

```python
aiplatform.init(project=PROJECT_ID, location=LOCATION)

@ray.remote
def run_remotely():
    import vertex_ray
    dataset = DATASET
    parallelism = PARALLELISM
    query = QUERY

    ds = vertex_ray.data.read_bigquery(
        dataset=dataset,
        parallelism=parallelism,
        query=query
    )
    ds.materialize()
```

其中：

- **<var translate="no">PROJECT_ID</var>** ：Google Cloud 專案 ID。請在 Google Cloud 控制台的[歡迎](https://console.cloud.google.com/welcome)頁面中查看專案 ID。

- **<var translate="no">LOCATION</var>** ：`Dataset` 所在的區域。例如 `us-central1`。

- **<var translate="no">DATASET</var>** ：BigQuery 資料集。格式必須為 `dataset.table`。如果您提供查詢，請設為 `None`。

- **<var translate="no">PARALLELISM</var>**：整數，會影響平行建立的讀取工作數量。實際建立的讀取串流數量可能少於您要求的數量。

- **<var translate="no">QUERY</var>** ：包含 SQL 查詢的字串，用於從 BigQuery 資料庫讀取資料。如果不需要查詢，請設為 `None`。

## 轉換資料

使用 `pyarrow` 或 `pandas` 更新及刪除 BigQuery 資料表中的資料列與資料欄。如果您想使用 `pandas` 轉換，請將輸入類型保持為 pyarrow，並在使用者自訂函式 (UDF) 內轉換為 `pandas`，以便在 UDF 內捕捉任何 `pandas` 轉換類型錯誤。執行轉換時必須使用 [Ray 工作](https://docs.ray.io/en/latest/ray-core/tasks.html)。

```python
@ray.remote
def run_remotely():
    # BigQuery Read first
    import pandas as pd
    import pyarrow as pa

    def filter_batch(table: pa.Table) -> pa.Table:
        df = table.to_pandas(types_mapper={pa.int64(): pd.Int64Dtype()}.get)
        # PANDAS_TRANSFORMATIONS_HERE
        return pa.Table.from_pandas(df)

    ds = ds.map_batches(filter_batch, batch_format="pyarrow").random_shuffle()
    ds.materialize()

    # You can repartition before writing to determine the number of write blocks
    ds = ds.repartition(4)
    ds.materialize()
```

## 將資料寫入 BigQuery

將資料插入您的 BigQuery 資料集。執行寫入作業時必須使用 [Ray 工作](https://docs.ray.io/en/latest/ray-core/tasks.html)。

```python
@ray.remote
def run_remotely():
    # BigQuery Read and optional data transformation first
    dataset=DATASET
    vertex_ray.data.write_bigquery(
        ds,
        dataset=dataset
    )
```

其中：

- **<var translate="no">DATASET</var>** ：BigQuery 資料集。資料集的格式必須為 `dataset.table`。

## 後續步驟

- [在 Gemini Enterprise Agent Platform 上部署模型並取得預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/deploy-predict)

- [查看 Gemini Enterprise Agent Platform 上 Ray 叢集的記錄檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/view-logs.md.txt)

- [刪除 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/delete-cluster.md.txt)
