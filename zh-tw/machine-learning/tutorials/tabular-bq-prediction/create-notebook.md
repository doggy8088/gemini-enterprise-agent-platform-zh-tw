---
title: "建立筆記本"
original_title: "Create Notebook"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook"
lastmod: "2026-11-20T00:25:24+00:00"
---

在本教學中，您將在 [Jupyter](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html) 筆記本中使用 Agent Platform SDK，透過 Gemini Enterprise Agent Platform Workbench 執行個體取得預測結果。

<br />

本節說明如何在 Agent Platform Workbench 執行個體中建立 Jupyter 筆記本。Agent Platform Workbench 執行個體是適用於整個資料科學工作流程的 Jupyter 筆記本式開發環境。Agent Platform Workbench 執行個體已預先封裝 JupyterLab，並預先安裝一套深度學習套件，包括對 TensorFlow 與 PyTorch 框架的支援。詳情請參閱[Agent Platform Workbench 執行個體簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/introduction)。

在 Agent Platform Workbench 中建立筆記本後，您可以依序執行 Python 程式碼片段，完成產生預測結果所需的大部分工作。

## 開始之前

<br />

## 建立 Agent Platform Workbench 執行個體

如要建立 Agent Platform Workbench 執行個體，請執行下列操作：

1. 在 Google Cloud 控制台中，開啟您的 Google Cloud 專案（如果尚未開啟）。

2. 在 Google Cloud 控制台中，前往 Agent Platform Workbench **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
3. 如果出現啟用 **Notebooks API** 的選項，請按一下 **Enable**。啟用程序可能需要一點時間才能完成。

4. 按一下 **Create new**。

5. 在 **New instance** 對話方塊中，於 **Name** 欄位輸入執行個體的名稱。

6. 在 **Region** 欄位中，選取 **us-central1 (Iowa)**。

7. 在 **Zone** 欄位中，選取 **us-central1-a**。

8. 按一下 **Create**。如果您想進一步瞭解執行個體，請在執行個體出現在清單中後，按一下其名稱查看屬性。

## 準備筆記本

您的 Agent Platform Workbench 執行個體已通過驗證，可使用您的 Google Cloud 專案。不過，您必須安裝並初始化 Agent Platform SDK for Python。本節將逐步說明這些步驟。

建立筆記本後，您可以在其中輸入並執行本教學中的連續程式碼片段。每個程式碼片段都必須個別依序執行。

### 建立並開啟筆記本

筆記本是您執行本教學程式碼的地方。它是副檔名為 `.ipynb` 的檔案。建立時尚未命名，您可以在開啟後重新命名。如要建立並開啟筆記本，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Instances** 頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances)
2. 在執行個體名稱旁，按一下 **Open JupyterLab**。

   您的 Agent Platform Workbench 執行個體會開啟 JupyterLab 環境。
3. 在 JupyterLab 中，依序選取
   **File \> New \> Notebook**。

   新的筆記本檔案隨即開啟，並出現 **Select kernel** 對話方塊。
4. 在 **Select kernel** 對話方塊中，選取 **Python 3** 核心。

5. 在 JupyterLab 的左側導覽窗格中，找到您的新筆記本，其名稱為 *Untitled.ipynb*。如要重新命名，請以滑鼠右鍵按一下筆記本名稱，按一下 **Rename**，然後輸入新名稱。

### 安裝 Agent Platform SDK for Python

開啟筆記本後，您必須安裝 Agent Platform SDK for Python。您可以使用 Agent Platform SDK for Python 進行 Agent Platform API 呼叫，以建立資料集、建立模型、訓練並部署模型，以及使用模型進行預測。詳情請參閱[使用 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。

安裝 Agent Platform SDK for Python 時，也會一併安裝其相依的其他 Google Cloud SDK。本教學會用到其中兩個 SDK：

- Cloud Storage - 當您使用 Agent Platform SDK for Python 進行 Agent Platform API 呼叫時，Gemini Enterprise Agent Platform 會將構件儲存在 Cloud Storage 值區中。該值區稱為*暫存值區*。您可以在[初始化 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook#initialize-vertex_sdk_python) 時指定暫存值區。詳情請參閱 [Google Cloud Storage API 的 Python 用戶端](https://docs.cloud.google.com/python/docs/reference/storage/latest)。

- BigQuery - Gemini Enterprise Agent Platform 使用 BigQuery 公開資料集訓練您的模型。必須安裝 BigQuery SDK，才能存取並下載本教學使用的資料集。詳情請參閱 [BigQuery API 用戶端程式庫](https://docs.cloud.google.com/bigquery/docs/reference/libraries)。

如要安裝 Agent Platform SDK for Python 及其相依 SDK，請執行下列程式碼。

```bash
# Install the Agent Platform SDK
! pip3 install --upgrade --quiet google-cloud-aiplatform
```

`--quiet` 旗標會抑制輸出，因此只有在發生錯誤時才會顯示輸出。驚嘆號 (`!`) 表示這是殼層指令。

由於這是您在新筆記本中執行的第一段程式碼，請將其輸入筆記本頂端的空白程式碼儲存格。輸入程式碼後，按一下 **Run the selected cells and advance**，或使用鍵盤快速鍵 `Shift + Enter` 執行程式碼。

![執行程式碼以安裝 SDK。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/run-code-to-install-sdks.png)

在本教學進行期間，請在最近執行的程式碼下方自動出現的空白程式碼儲存格中執行程式碼。如果您想手動新增程式碼儲存格，請按一下筆記本檔案的 **Insert a cell below** 按鈕。

![新增程式碼儲存格。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/images/add-new-code-cell.png)

### 設定您的專案 ID 與區域

在這個步驟中，您要將專案 ID 與區域指派給變數，以便在本教學稍後參照。

#### 設定您的專案 ID

如要設定專案 ID，請執行下列操作：

1. 找出您的 Google Cloud 專案 ID。詳情請參閱
   [尋找您的專案 ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/prerequisites.md.txt#find-project-id)。

2. 在筆記本的程式碼儲存格中執行下列程式碼。在程式碼中，將
   <var translate="no">PROJECT_ID</var> 替換為您剛才找到的專案 ID。這個指令產生的輸出是 `Updated property [core/project].`

   ```bash
   project_id = "PROJECT_ID"  # @param {type:"string"}
   ```

#### 設定您的區域

本教學使用 `us-central1` 區域。如要設定區域，請執行下列操作：

1. 執行下列程式碼，將 Gemini Enterprise Agent Platform 使用的 `region` 變數設為 `us-central1`。這個指令不會產生輸出。詳情請參閱[選擇您的位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations#choosing_your_location)。

   ```bash
   region = "us-central1"  # @param {type: "string"}
   ```

### 建立 Cloud Storage 值區

本教學需要一個 Cloud Storage 值區，供 Gemini Enterprise Agent Platform 用來暫存構件。Gemini Enterprise Agent Platform 會將與您建立的資料集和模型資源相關的資料儲存在暫存值區中。這些資料會保留下來，並可在不同工作階段中使用。在本教學中，Gemini Enterprise Agent Platform 也會將您的資料集儲存在暫存值區中。您可以在[初始化 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook.md.txt#initialize-vertex_sdk_python) 時指定暫存值區。

每個 Cloud Storage 值區名稱都必須是全域唯一的。如果您選擇的名稱已被使用，建立值區的指令將會失敗。下列程式碼使用日期時間戳記和您的專案名稱建立唯一的值區名稱。將值區名稱附加到 `gs://` 後面，即可建立 Cloud Storage 值區的 URI。`echo` 殼層指令會顯示 URI，讓您確認其已正確建立。

1. 如要設定值區名稱與 URI，請執行下列程式碼。最後一行會顯示 Cloud Storage 值區的 URI。

   ```bash
   bucket_name = "bucket-name-placeholder"  # @param {type:"string"}
   bucket_uri = f"gs://{bucket_name}"

   from datetime import datetime
   timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

   if bucket_name == "" or bucket_name is None or bucket_name == "bucket-name-placeholder":
       bucket_name = project_id + "aip-" + timestamp
       bucket_uri = "gs://" + bucket_name
   ! echo $bucket_uri
   ```
2. 如要使用 Cloud Storage 用戶端程式庫和值區 URI 建立值區，請執行下列程式碼。這段程式碼不會產生輸出。

   ```bash
   from google.cloud import storage
   client = storage.Client(project=project_id)

   # Create a bucket
   bucket = client.create_bucket(bucket_name, location=region)
   ```
3. 如要確認值區已成功建立，請執行下列程式碼：

   ```bash
   print("Bucket {} created.".format(bucket.name))
   ```

### 初始化 Agent Platform SDK for Python

如要初始化 Agent Platform SDK for Python，請先匯入其程式庫 `aiplatform`。接著，呼叫 `aiplatform.init` 並傳入下列參數的值：

- `project` - `project` 指定使用 Agent Platform SDK for Python 呼叫 Agent Platform API 時要使用的 Google Cloud 專案。在本教學中，您以專案名稱指定 Google Cloud 專案。您也可以使用專案編號指定專案。

- `location` - `location` 指定進行 API 呼叫時要使用的 Google Cloud 區域。如果您未指定位置，Agent Platform SDK for Python 會使用 `us-central1`。

- `staging_bucket` - `staging_bucket` 指定使用 Agent Platform SDK for Python 時用來暫存構件的 Cloud Storage 值區。您以開頭為 `gs://` 的 URI 指定值區。在本教學中，您使用稍早在[建立 Cloud Storage 值區](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-bq-prediction/create-notebook.md.txt#create-storage-bucket)中建立的 URI。

如要設定 Google Cloud 專案、區域與暫存值區，請執行下列指令。這個指令不會產生輸出。

```python
from google.cloud import aiplatform

# Initialize the Agent Platform SDK
aiplatform.init(project=project_id, location=region, staging_bucket=bucket_uri)
```

### 初始化 BigQuery

本教學使用企鵝的 BigQuery 公開資料集來訓練模型。Gemini Enterprise Agent Platform 訓練模型後，您可以指定代表企鵝特徵的參數，模型會使用這些特徵來預測企鵝的物種。詳情請參閱
[BigQuery 公開資料集](https://cloud.google.com/bigquery/public-data)。

在使用 BigQuery 資料集之前，您必須使用專案 ID 初始化 BigQuery。如要執行這項操作，請執行下列指令。這個指令不會產生輸出。

```python
from google.cloud import bigquery

# Set up BigQuery client
bq_client = bigquery.Client(project=project_id)
```
