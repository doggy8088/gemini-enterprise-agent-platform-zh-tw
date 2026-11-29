---
title: "在 Ray 上執行 Spark"
original_title: "Run Spark on Ray"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/run-spark-on-ray"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!NOTE]
> 如要查看在 Agent Platform 上開始使用 Spark on Ray 的範例，請在下列其中一個環境中執行「Spark on Ray on Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/spark_on_ray_on_vertex_ai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fray_on_vertex_ai%2Fspark_on_ray_on_vertex_ai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/ray_on_vertex_ai/spark_on_ray_on_vertex_ai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/ray_on_vertex_ai/spark_on_ray_on_vertex_ai.ipynb)

> [!NOTE]
> **注意：** 雖然 [Managed Service for Apache Spark](https://cloud.google.com/dataproc) 是執行 Spark 的首選服務，但當您需要統一堆疊以同時處理 ETL 與 ML 時，建議使用 RayDP。RayDP 會在您的 Ray 叢集上執行 Spark，讓您能從 Spark 資料處理無縫且高效地轉換至 Ray ML，而無需在不同環境之間儲存與重新載入資料的額外負擔。

[RayDP](https://github.com/oap-project/raydp) Python 程式庫可讓您在 Ray 叢集上執行 Spark。本文件說明如何在 Ray on Agent Platform（Gemini Enterprise Agent Platform 上的 Ray 叢集）上安裝、設定與執行 RayDP。

## 安裝

Ray on Agent Platform 可讓使用者使用開放原始碼 [Ray 框架](https://docs.ray.io/en/latest/ray-overview/index.html)執行應用程式。RayDP 提供在 Ray 上執行 Spark 的 API。可用來建立 Gemini Enterprise Agent Platform 上 Ray 叢集的預先建置容器映像並未預先安裝 RayDP。也就是說，您必須建立[自訂的 Gemini Enterprise Agent Platform 上的 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/create-cluster.md.txt#custom-image)映像，才能在 Gemini Enterprise Agent Platform 上的 Ray 叢集上執行 RayDP 應用程式。下一節說明如何建置 RayDP 自訂映像。

### 建置 Ray on Gemini Enterprise Agent Platform 自訂容器映像

使用這個 Dockerfile，為已安裝 RayDP 的 Ray on Gemini Enterprise Agent Platform 建立自訂容器映像。

```bash
FROM us-docker.pkg.dev/vertex-ai/training/ray-cpu.2-9.py310:latest

RUN apt-get update -y \
    && pip install --no-cache-dir raydp pyarrow==14.0
```

您可以使用最新的 Ray on Gemini Enterprise Agent Platform 預先建置映像來建立 RayDP 自訂映像。您也可以安裝預期會在應用程式中使用的其他 Python 套件。`pyarrow==14.0` 是因為 Ray 2.9.3 的相依性限制。

### 建置並推送自訂容器映像

在建置自訂映像之前，請先在 [Artifact Registry](https://docs.cloud.google.com/artifact-registry/docs/overview.md.txt) 中建立 Docker 存放區（如何建立與設定 Docker 存放區，請參閱[使用容器映像](https://docs.cloud.google.com/artifact-registry/docs/docker.md.txt)）。建立 Docker 存放區後，請使用 Dockerfile 建置並推送自訂容器映像。

```bash
docker build . -t [LOCATION]-docker.pkg.dev/[PROJECT_ID]/[DOCKER_REPOSITORY]/[IMAGE_NAME]
docker push [LOCATION]-docker.pkg.dev/[PROJECT_ID]/[DOCKER_REPOSITORY]/[IMAGE_NAME]
```

其中：

- `LOCATION`：您在 Artifact Registry 中建立的 Cloud Storage 位置（例如 us-central1）。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。
- `DOCKER_REPOSITORY`：您建立的 Docker 存放區名稱。
- `IMAGE_NAME`：您的自訂容器映像名稱。

### 建立 Gemini Enterprise Agent Platform 上的 Ray 叢集

使用上一步建置的自訂容器映像建立 Gemini Enterprise Agent Platform 上的 Ray 叢集。您可以使用 Agent Platform Python SDK 建立 Gemini Enterprise Agent Platform 上的 Ray 叢集。

如果您尚未安裝，請先安裝必要的 Python 程式庫。

```bash
pip install --quiet google-cloud-aiplatform \
             ray[all]==2.9.3 \
             google-cloud-aiplatform[ray]
```

使用 Agent Platform Python SDK 設定頭節點與工作站節點並建立叢集。例如：

```bash
import logging
import ray
from google.cloud import aiplatform
from google.cloud.aiplatform import vertex_ray
from vertex_ray import Resources

head_node_type = Resources(
    machine_type="n1-standard-16",
    node_count=1,
    custom_image=[CUSTOM_CONTAINER_IMAGE_URI],
)

worker_node_types = [Resources(
    machine_type="n1-standard-8",
    node_count=2,
    custom_image=[CUSTOM_CONTAINER_IMAGE_URI],
)]

ray_cluster_resource_name = vertex_ray.create_ray_cluster(
    head_node_type=head_node_type,
    worker_node_types=worker_node_types,
    cluster_name=[CLUSTER_NAME],
)
```

其中：

- `CUSTOM_CONTAINER_IMAGE_URI`：推送至 Artifact Registry 的自訂容器映像 URI。
- `CLUSTER_NAME`：您的 Gemini Enterprise Agent Platform 上的 Ray 叢集名稱。

## Gemini Enterprise Agent Platform 上的 Ray 叢集上的 Spark

執行 Spark 應用程式之前，請使用 RayDP API 建立 Spark 工作階段。您可以互動式地使用 Ray 用戶端，或使用 Ray 工作 API。Ray 工作 API 是建議的做法，尤其適用於正式環境與長時間執行的應用程式。RayDP API 提供設定 Spark 工作階段的參數，並支援 [Spark 設定](https://spark.apache.org/docs/latest/configuration.html)。如要進一步瞭解用於建立 Spark 工作階段的 RayDP API，請參閱 [Spark master actors node affinity](https://github.com/oap-project/raydp/blob/master/doc/spark_on_ray.md)。

### 使用 Ray 用戶端的 RayDP

您可以使用 Ray [工作](https://docs.ray.io/en/latest/ray-core/tasks.html#ray-remote-functions)或 [Actor](https://docs.ray.io/en/latest/ray-core/actors.html)，在 Gemini Enterprise Agent Platform 上的 Ray 叢集上建立 Spark 叢集與工作階段。使用 [Ray Client](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/ray-client.html) 在 Gemini Enterprise Agent Platform 上的 Ray 叢集上建立 Spark 工作階段時，必須使用 Ray 工作或 Actor。下列程式碼說明 Ray Actor 如何使用 RayDP，在 Gemini Enterprise Agent Platform 上的 Ray 叢集上建立 Spark 工作階段、執行 Spark 應用程式，並停止 Spark 叢集。

如要互動式地連線至 Gemini Enterprise Agent Platform 上的 Ray 叢集，請參閱[透過 Ray Client 連線至 Ray 叢集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray/develop-application.md.txt#sdk)

```bash
@ray.remote
class SparkExecutor:
  import pyspark

  spark: pyspark.sql.SparkSession = None

  def __init__(self):

    import ray
    import raydp

    self.spark = raydp.init_spark(
      app_name="RAYDP ACTOR EXAMPLE",
      num_executors=1,
      executor_cores=1,
      executor_memory="500M",
    )

  def get_data(self):
    df = self.spark.createDataFrame(
        [
            ("sue", 32),
            ("li", 3),
            ("bob", 75),
            ("heo", 13),
        ],
        ["first_name", "age"],
    )
    return df.toJSON().collect()

  def stop_spark(self):
    import raydp
    raydp.stop_spark()

s = SparkExecutor.remote()
data = ray.get(s.get_data.remote())
print(data)
ray.get(s.stop_spark.remote())
```

### 使用 Ray Job API 的 RayDP

Ray 用戶端適用於需要與 Ray 叢集互動連線的小型實驗。[Ray Job API](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html#ray-jobs-api)是在 Ray 叢集上執行長時間執行與正式環境工作的建議方式。這也適用於在 Gemini Enterprise Agent Platform 上的 Ray 叢集上執行 Spark 應用程式。

建立包含 Spark 應用程式程式碼的 Python 指令碼。例如：

```bash
import pyspark
import raydp

def get_data(spark: pyspark.sql.SparkSession):
    df = spark.createDataFrame(
        [
            ("sue", 32),
            ("li", 3),
            ("bob", 75),
            ("heo", 13),
        ],
        ["first_name", "age"],
    )
    return df.toJSON().collect()

def stop_spark():
    raydp.stop_spark()

if __name__ == '__main__':
    spark = raydp.init_spark(
      app_name="RAYDP JOB EXAMPLE",
        num_executors=1,
        executor_cores=1,
        executor_memory="500M",
    )
    print(get_data(spark))
    stop_spark()
```

使用 Ray Job API 提交工作以執行 Python 指令碼。例如：

```bash
from ray.job_submission import JobSubmissionClient

client = JobSubmissionClient(RAY_ADDRESS)

job_id = client.submit_job(
  # Entrypoint shell command to execute
  entrypoint="python [SCRIPT_NAME].py",
  # Path to the local directory that contains the python script file.
  runtime_env={
    "working_dir": ".",
  }
)
```

其中：

- `SCRIPT_NAME`：您建立的指令碼檔案名稱。

## 從 Spark 應用程式讀取 Cloud Storage 檔案

常見的做法是將資料檔案儲存在 Cloud Storage 值區中。您可以透過多種方式，從在 Gemini Enterprise Agent Platform 上的 Ray 叢集上執行的 Spark 應用程式讀取這些檔案。本節說明兩種從在 Ray 叢集上執行的 Spark 應用程式讀取 Cloud Storage 檔案的技術。

### 使用 Cloud Storage 連接器

您可以使用 Google Cloud Connector for Hadoop，從 Spark 應用程式讀取 Cloud Storage 值區中的檔案。使用 RayDP 建立 Spark 工作階段後，您可以使用幾個設定參數來讀取檔案。下列程式碼說明如何從 Gemini Enterprise Agent Platform 上的 Ray 叢集上的 Spark 應用程式，讀取儲存在 Cloud Storage 值區中的 CSV 檔案。

```bash
import raydp

spark = raydp.init_spark(
  app_name="RayDP Cloud Storage Example 1",
  configs={
      "spark.jars": "https://storage.googleapis.com/hadoop-lib/gcs/gcs-connector-hadoop3-2.2.22.jar",
      "spark.hadoop.fs.AbstractFileSystem.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFS",
      "spark.hadoop.fs.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFileSystem",
  },
  num_executors=2,
  executor_cores=4,
  executor_memory="500M",
)

spark_df = spark.read.csv([GCS_FILE_URI], header = True, inferSchema = True)
```

其中：

- `GCS_FILE_URI`：儲存在 Cloud Storage 值區中的檔案 URI。例如：gs://my-bucket/my-file.csv。

### 使用 Ray data

Google Cloud 連接器提供從 Google Cloud 值區讀取檔案的方式，對大多數使用情境而言可能已足夠。當您需要使用 Ray 的分散式處理來讀取 Google Cloud 值區中的資料，或在使用 Google Cloud 連接器讀取 Google Cloud 檔案時遇到問題，就可能想使用 Ray Data 來讀取 Google Cloud 值區中的檔案。這可能是因為使用 `spark.jars.packages` 或 `spark.jars` 將其他應用程式相依套件新增至 Spark Java 類別路徑時，發生 Java 相依性衝突所致。

```bash
import raydp
import ray

spark = raydp.init_spark(
  app_name="RayDP Cloud Storage Example 2",
  configs={
      "spark.jars.packages": "com.microsoft.azure:synapseml_2.12:0.11.4-spark3.3",
      "spark.jars.repositories": "https://mmlspark.azureedge.net/maven",
      "spark.jars": "https://storage.googleapis.com/hadoop-lib/gcs/gcs-connector-hadoop3-2.2.22.jar",
      "spark.hadoop.fs.AbstractFileSystem.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFS",
      "spark.hadoop.fs.gs.impl": "com.google.cloud.hadoop.fs.gcs.GoogleHadoopFileSystem",
  },
  num_executors=2,
  executor_cores=4,
  executor_memory="500M",
)

# This doesn't work even though the Cloud Storage connector Jar and other parameters have
been added to the Spark configuration.
#spark.read.csv([GCS_FILE_URI], header = True, inferSchema = True)

ray_dataset = ray.data.read_csv(GCS_FILE_URI)
spark_df = ray_dataset.to_spark(spark)
```

## Gemini Enterprise Agent Platform 上的 Ray 叢集上的 Pyspark Pandas UDF

[Pyspark Pandas UDF](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.pandas_udf.html) 在 Gemini Enterprise Agent Platform 上的 Ray 叢集上執行的 Spark 應用程式中使用時，有時需要額外的程式碼。當 Pandas UDF 使用的 Python 程式庫在 Gemini Enterprise Agent Platform 上的 Ray 叢集上無法使用時，通常就需要這麼做。您可以使用 Ray Job API 的執行階段環境，為應用程式封裝 [Python 相依套件](https://docs.ray.io/en/latest/cluster/running-applications/job-submission/sdk.html#dependency-management)。將 Ray 工作提交至叢集後，Ray 會在為執行工作而建立的 Python 虛擬環境中安裝這些相依套件。不過，[Pandas UDF](https://spark.apache.org/docs/latest/api/python/user_guide/python_packaging.html)並不使用相同的虛擬環境，而是使用預設的 Python 系統環境。如果該相依套件在系統環境中無法使用，您可能需要在 Pandas UDF 中安裝它。在下列範例中，請在 UDF 中安裝 `statsmodels` 程式庫。

```bash
import pandas as pd
import pyspark
import raydp
from pyspark.sql.functions import pandas_udf
from pyspark.sql.types import StringType

def test_udf(spark: pyspark.sql.SparkSession):
    import pandas as pd

    df = spark.createDataFrame(pd.read_csv("https://www.datavis.ca/gallery/guerry/guerry.csv"))
    return df.select(func('Lottery','Literacy', 'Pop1831')).collect()

@pandas_udf(StringType())
def func(s1: pd.Series, s2: pd.Series, s3: pd.Series) -> str:
    import numpy as np
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "statsmodels"])
    import statsmodels.api as sm
    import statsmodels.formula.api as smf

    d = {'Lottery': s1,
         'Literacy': s2,
         'Pop1831': s3}
    data = pd.DataFrame(d)

    # Fit regression model (using the natural log of one of the regressors)
    results = smf.ols('Lottery ~ Literacy + np.log(Pop1831)', data=data).fit()
    return results.summary().as_csv()

if __name__ == '__main__':

    spark = raydp.init_spark(
      app_name="RayDP UDF Example",
      num_executors=2,
      executor_cores=4,
      executor_memory="1500M",
    )

    print(test_udf(spark))

    raydp.stop_spark()
```
