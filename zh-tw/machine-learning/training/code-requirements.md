---
title: "程式碼需求"
original_title: "Code requirements"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements"
lastmod: "2026-11-20T00:25:16+00:00"
---

在 Gemini Enterprise Agent Platform 上執行無伺服器訓練，即可在雲端執行您自己的機器學習 (ML) 訓練程式碼，而不使用 AutoML。本文件說明撰寫訓練程式碼時應考慮的最佳做法。

> [!NOTE]
> **注意：** 本文件說明 Agent Platform 專屬的訓練程式碼最佳做法，但不會完整說明如何設計 ML 模型或撰寫 ML 訓練程式碼。這些細節會因模型的用途與訓練所用的 ML 架構而異。如果您剛開始建立自訂 ML 模型，建議先完成 Google 的 [Machine Learning Crash Course with TensorFlow APIs](https://developers.google.com/machine-learning/crash-course)。

## 選擇訓練程式碼結構

首先，請決定 ML 訓練程式碼要採用何種結構。您可以透過下列其中一種形式，將訓練程式碼提供給 Agent Platform：

- **搭配預先建置容器的 Python 指令碼。**使用 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt) [建立自訂工作](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.CustomJob.md.txt#google_cloud_aiplatform_CustomJob_from_local_script)。這個方法可讓您以單一 Python 指令碼的形式提供訓練應用程式。

- **搭配預先建置容器的 Python 訓練應用程式。**建立 [Python 來源發佈套件](https://packaging.python.org/en/latest/overview/#python-source-distributions)，其中包含可訓練 ML 模型並將其匯出至 Cloud Storage 的程式碼。這個訓練應用程式可以使用您計畫搭配使用的預先建置容器所含的任何相依性。

  > [!NOTE]
  > **注意：** 如果您使用 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries.md.txt) 建立 [`TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline#custom-job-model-upload)，則可以將訓練應用程式以單一 Python 指令碼的形式提供，而非 Python 來源發佈套件。

  如果其中一個 Agent Platform [訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers) 包含您訓練所需的所有相依性，請使用這個選項。例如，如果您想使用 PyTorch、scikit-learn、TensorFlow 或 XGBoost 進行訓練，這可能是較好的選項。

  如需瞭解這個選項專屬的最佳做法，請閱讀[建立 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)指南。
- **自訂容器映像檔。**建立 [Docker 容器映像檔](https://docs.docker.com/get-started/overview/#docker-objects)，其中包含可訓練 ML 模型並將其匯出至 Cloud Storage 的程式碼。請在容器映像檔中加入程式碼所需的所有相依性。

  如果您想使用的相依性未包含在任何一個 Agent Platform [訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers) 中，請使用這個選項。例如，如果您想使用預先建置容器中沒有的 Python ML 架構進行訓練，或是想使用 Python 以外的程式語言進行訓練，這就是較好的選項。

  如需瞭解這個選項專屬的最佳做法，請閱讀[建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt)指南。

本文件其餘部分說明的最佳做法適用於上述兩種訓練程式碼結構。

## 所有無伺服器訓練程式碼的最佳做法

為 Agent Platform 撰寫無伺服器訓練程式碼時，請記住程式碼會在 Google Cloud 管理的一部或多部虛擬機器 (VM) 執行個體上執行。本節說明適用於所有自訂訓練程式碼的最佳做法。

### 在程式碼中存取 Google Cloud 服務

以下數節會說明如何從程式碼存取其他 Google Cloud 服務。若要存取 Google Cloud 服務，請撰寫訓練程式碼，使用 [Application Default Credentials (ADC)](https://docs.cloud.google.com/docs/authentication.md.txt#adc)。許多 Google Cloud 用戶端程式庫預設會使用 ADC 進行驗證。您不需要設定任何環境變數；Agent Platform 會自動設定 ADC，以您的專案的 [Gemini Enterprise Agent Platform Custom Code Service Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)（預設）或[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)（如果您已設定）身分進行驗證。

> [!NOTE]
> **注意：** 如果您想在 Agent Platform 上執行訓練程式碼之前，先在本機環境中執行程式碼，可以為 ADC 設定本機環境。您可以[下載服務帳戶金鑰](https://docs.cloud.google.com/docs/authentication/production#manually)，或使用 [`gcloud auth application-default login` 指令](https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login)來完成設定。

不過，在程式碼中使用 Google Cloud 用戶端程式庫時，Agent Platform 不一定每次都會預設連線至正確的 Google Cloud 專案。如果您遇到權限錯誤，問題可能就是連線到錯誤的專案。

發生這個問題的原因是 Agent Platform 不會直接在您的 Google Cloud 專案中執行程式碼。相反地，Agent Platform 會在 Google 管理的數個獨立專案之一執行程式碼。Agent Platform 專門使用這些專案執行與您的專案相關的作業。因此，請勿嘗試在訓練或推論程式碼中從環境推斷專案 ID；請明確指定專案 ID。

如果您不想在訓練程式碼中寫死專案 ID，可以參照 `CLOUD_ML_PROJECT_ID` 環境變數：Agent Platform 會在每個無伺服器訓練容器中設定這個環境變數，內容為您啟動無伺服器訓練的專案的[專案編號](https://docs.cloud.google.com/docs/overview.md.txt#projects)。許多 Google Cloud 工具在接受專案 ID 的地方也可以接受專案編號。

例如，如果您想使用 [BigQuery 的 Python 用戶端](https://github.com/googleapis/python-bigquery) 存取同一專案中的 BigQuery 資料表，請勿嘗試在訓練程式碼中推斷專案：

不正確

```python
from google.cloud import bigquery

client = bigquery.Client()
```

請改用明確選取專案的程式碼：

正確

```python
import os

from google.cloud import bigquery

project_number = os.environ["CLOUD_ML_PROJECT_ID"]

client = bigquery.Client(project=project_number)
```

如果您以這種方式設定程式碼後仍遇到權限錯誤，請閱讀下一節[程式碼可以存取哪些資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#which-resources)，調整訓練程式碼可用的權限。

#### 程式碼可以存取哪些資源

根據預設，您的訓練應用程式可以存取您的專案的 [Gemini Enterprise Agent Platform Custom Code Service Agent (CCSA)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents) 可用的任何 Google Cloud 資源。您可以按照 [授與 Gemini Enterprise Agent Platform 服務代理程式存取其他資源的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#grant_service_agents_access_to_other_resources) 中的操作說明，授與 CCSA（進而授與您的訓練應用程式）存取有限數量的其他資源。如果您的訓練應用程式需要超出讀取層級的權限，才能存取該頁面未列出的 Google Cloud 資源，則需要取得具有 <https://www.googleapis.com/auth/cloud-platform> 範圍的 OAuth 2.0 access token，而這只能透過使用[自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)來完成。

例如，請考慮您的訓練程式碼對 Cloud Storage 資源的存取權：

根據預設，Agent Platform 可以存取您執行無伺服器訓練的 Google Cloud 專案中的任何 Cloud Storage 值區。您也可以[授與 Agent Platform 存取其他專案中 Cloud Storage 值區的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#different-project)，或透過[使用自訂服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/custom-service-account.md.txt)精確自訂特定工作可以存取哪些值區。

#### 使用 Cloud Storage FUSE 讀寫 Cloud Storage 檔案

在所有無伺服器訓練工作中，Agent Platform 會將您有權存取的 Cloud Storage 值區掛載至每個訓練節點檔案系統的 `/gcs/` 目錄。做為使用 Cloud Storage 的 Python 用戶端或其他程式庫存取 Cloud Storage 的便利替代方案，您可以直接讀寫本機檔案系統，以便從 Cloud Storage 讀取資料或將資料寫入 Cloud Storage。例如，若要從 `gs://BUCKET/data.csv` 載入資料，可以使用下列 Python 程式碼：

```python
file = open('/gcs/BUCKET/data.csv', 'r')
```

Agent Platform 會使用 [Cloud Storage FUSE](https://docs.cloud.google.com/storage/docs/gcs-fuse) 掛載儲存空間值區。請注意，[Cloud Storage FUSE 掛載的目錄不符合 POSIX 規範](https://docs.cloud.google.com/storage/docs/gcs-fuse#notes)。

您用於無伺服器訓練的憑證會決定您可以透過這種方式存取哪些值區。前一節[程式碼可以存取哪些資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#which-resources)會詳細說明您預設可以存取哪些值區，以及如何自訂這項存取權。

### 載入輸入資料

ML 程式碼通常會處理訓練資料以訓練模型。請勿將訓練資料與程式碼存放在一起，無論您是建立 Python 訓練應用程式還是自訂容器映像檔。將資料與程式碼存放在一起可能導致專案組織不佳、難以在不同資料集上重複使用程式碼，並對大型資料集造成錯誤。

您可以從 [Agent Platform 代管資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets.md.txt) 載入資料，或自行撰寫程式碼，從 Agent Platform 以外的來源（例如 BigQuery 或 Cloud Storage）載入資料。

為獲得從 Cloud Storage 載入資料的最佳效能，請使用位於[您執行無伺服器訓練的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)中的值區。如需瞭解如何在 Cloud Storage 中儲存資料，請參閱 [建立儲存空間值區](https://docs.cloud.google.com/storage/docs/creating-buckets) 與 [上傳物件](https://docs.cloud.google.com/storage/docs/uploading-objects)。

如需瞭解您可以從哪些 Cloud Storage 值區載入資料，請參閱前一節[程式碼可以存取哪些資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#which-resources)。

若要在訓練程式碼中從 Cloud Storage 載入資料，請使用[前一節所述的 Cloud Storage FUSE 功能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#fuse)，或使用任何支援 ADC 的程式庫。您不需要在程式碼中明確提供任何驗證憑證。

例如，您可以使用 Cloud Storage 指南中 [下載物件](https://docs.cloud.google.com/storage/docs/downloading-objects#storage-download-object-python) 所示的其中一個用戶端程式庫。[Cloud Storage 的 Python 用戶端](https://docs.cloud.google.com/python/docs/reference/storage/latest)（特別是）已包含在預先建置容器中。TensorFlow 的 [`tf.io.gfile.GFile` 類別](https://www.tensorflow.org/api_docs/python/tf/io/gfile/GFile)也支援 ADC。

#### 載入大型資料集

視您計畫在無伺服器訓練期間使用的[機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#specifying_machine_types)而定，您的 VM 可能無法將整個大型資料集載入記憶體。

如果您需要讀取過大而無法放入記憶體的資料，請以串流方式讀取資料，或以遞增方式讀取。不同的 ML 架構有不同的最佳做法。例如，TensorFlow 的 [`tf.data.Dataset` 類別](https://www.tensorflow.org/api_docs/python/tf/data/Dataset) 可以從 Cloud Storage 串流 TFRecord 或文字資料。

在多部 VM 上使用資料平行處理執行無伺服器訓練，是減少每部 VM 載入記憶體的資料量的另一種方式。請參閱本文件的[編寫分散式訓練程式碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements#distributed)一節。

### 匯出已訓練的 ML 模型

ML 程式碼通常會在訓練結束時，以一或多個模型構件的形式匯出已訓練的模型。接著，您可以使用這些模型構件取得推論。

無伺服器訓練完成後，您將無法再存取執行訓練程式碼的 VM。因此，您的訓練程式碼必須將模型構件匯出至 Agent Platform 以外的位置。

建議您將模型構件匯出至 Cloud Storage 值區。如前一節[程式碼可以存取哪些資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#which-resources)所述，Agent Platform 可以存取您執行無伺服器訓練的 Google Cloud 專案中的任何 Cloud Storage 值區。請使用支援 ADC 的程式庫匯出模型構件。例如，[用於儲存 Keras 模型的 TensorFlow API](https://www.tensorflow.org/guide/keras/serialization_and_saving) 可以直接將構件匯出至 Cloud Storage 路徑。

> [!NOTE]
> **注意：** 您無法從訓練程式碼匯出模型構件，讓它直接建立 [`Model` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt)。不過，如果您透過建立 [`TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines) 執行無伺服器訓練，`TrainingPipeline` 可以將模型構件匯出至 Cloud Storage，接著立即將相同的模型構件匯回 Agent Platform 做為 `Model`。詳情請參閱[建立訓練管線指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)。

如果您想使用已訓練的模型在 Agent Platform 上提供推論，程式碼必須以與其中一個[推論用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers)相容的格式匯出模型構件。詳情請參閱[匯出用於推論與解釋的模型構件指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts)。

### 特殊 Cloud Storage 目錄的環境變數

> [!NOTE]
> 如需查看在更全面的工作流程中使用 `AIP_MODEL_DIR` 匯出模型構件的範例，請在下列其中一個環境中執行「Custom training and online prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fcustom%2Fsdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)

如果您指定 [`baseOutputDirectory` API 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)，Agent Platform 會在執行您的訓練程式碼時設定下列環境變數：

- `AIP_MODEL_DIR`：用於[儲存模型構件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#export)的目錄的 Cloud Storage URI。
- `AIP_CHECKPOINT_DIR`：用於[儲存檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/code-requirements.md.txt#resilience)的目錄的 Cloud Storage URI。
- `AIP_TENSORBOARD_LOG_DIR`：用於儲存 [TensorBoard](https://www.tensorflow.org/tensorboard) 記錄的目錄的 Cloud Storage URI。請參閱 [將 Vertex AI TensorBoard 用於自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training)。

這些環境變數的值會因您是否使用超參數調校而略有不同。詳情請參閱 [`baseOutputDirectory` 的 API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/CustomJobSpec#FIELDS.base_output_directory)。

使用這些環境變數可以更輕鬆地重複使用相同的訓練程式碼多次（例如使用不同的資料或設定選項），並只需變更 `baseOutputDirectory` API 欄位，即可將模型構件與檢查點儲存至不同位置。不過，如果您不願意，不必在程式碼中使用這些環境變數。例如，您也可以寫死儲存檢查點與匯出模型構件的位置。

此外，如果您[使用 `TrainingPipeline` 進行自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline)，且未指定 [`modelToUpload.artifactUri` 欄位](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models#Model.FIELDS.artifact_uri)，Agent Platform 會使用 `AIP_MODEL_DIR` 環境變數的值做為 `modelToUpload.artifactUri`。（對於超參數調校，Agent Platform 會使用最佳試驗的 `AIP_MODEL_DIR` 環境變數值。）

### 確保能應對重新啟動

執行訓練程式碼的 VM 偶爾會重新啟動。例如，Google Cloud 可能需要為了維護而重新啟動 VM。當 VM 重新啟動時，Agent Platform 會從頭開始重新執行您的程式碼。

如果您預期訓練程式碼會執行超過四小時，請在程式碼中加入數種行為，使其能應對重新啟動：

- 經常將訓練進度匯出至 Cloud Storage，至少每四小時一次，以免 VM 重新啟動時遺失進度。

- 在訓練程式碼開始時，檢查匯出位置是否已存在任何訓練進度。如果有，請載入已儲存的訓練狀態，而不是從頭開始訓練。

四小時只是一項指導原則，而非硬性限制。如果確保能應對重新啟動是優先事項，即使您不預期程式碼會執行那麼久，也請考慮在程式碼中加入這些行為。

如何實現這些行為取決於您使用的 ML 架構。例如，如果您使用 TensorFlow Keras，[請瞭解如何為此用途使用 `ModelCheckpoint` 回呼](https://www.tensorflow.org/guide/keras/writing_your_own_callbacks)。

如需進一步瞭解 Agent Platform 如何管理 VM，請參閱 [瞭解自訂訓練服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/understanding-training-service.md.txt)。

## 選用無伺服器訓練功能的最佳做法

如果您想使用某些選用的無伺服器訓練功能，可能需要對訓練程式碼進行額外變更。本節說明超參數調校、GPU、分散式訓練與 Vertex AI TensorBoard 的程式碼最佳做法。

### 撰寫程式碼以啟用自動記錄

您可以使用 Agent Platform SDK for Python 啟用自動記錄，在提交自訂工作時自動擷取參數與效能指標。詳情請參閱 [使用實驗追蹤執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/run-training-job-experiments.md.txt)。

> [!NOTE]
> 如需查看如何建立已啟用自動記錄的自訂工作的範例，請在下列其中一個環境中執行「 Experiments: Autologging」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fexperiments%2Fget_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/experiments/get_started_with_vertex_experiments_autologging.ipynb)

### 撰寫程式碼以傳回容器記錄

當您從服務或工作寫入記錄時，只要記錄寫入下列任何位置，Cloud Logging 就會自動擷取這些記錄：

- [標準輸出 (`stdout`) 或標準錯誤 (`stderr`) 串流](https://en.wikipedia.org/wiki/Standard_streams)
- 遵循 `output*.log` 命名慣例、位於 `/var/log-storage/` 中的記錄檔。
- syslog (`/dev/log`)
- 使用 [Cloud Logging 用戶端程式庫](https://docs.cloud.google.com/logging/docs/reference/libraries.md.txt) 寫入的記錄，這類程式庫適用於許多熱門語言

大多數開發人員預期會使用標準輸出與標準錯誤來寫入記錄。

寫入這些支援位置的容器記錄會自動與 Gemini Enterprise Agent Platform 無伺服器訓練服務、修訂版本和位置，或與無伺服器訓練工作建立關聯。這些記錄中包含的例外狀況會由 [Error Reporting](https://docs.cloud.google.com/run/docs/error-reporting.md.txt) 擷取並回報。

#### 在記錄中使用純文字與結構化 JSON

寫入記錄時，您可以傳送純文字字串，或傳送單行序列化 JSON（也稱為「結構化」資料）。Cloud Logging 會擷取並剖析這類資料，然後放入 `jsonPayload`。相對地，純文字訊息會放入 `textPayload`。

#### 寫入結構化記錄

您可以透過多種方式傳遞結構化 JSON 記錄。最常見的方式是使用 [Python Logging 程式庫](https://docs.python.org/3/library/logging.html)，或使用 `print` 傳遞原始 JSON。

### Python Logging 程式庫

```python
import json
import logging
from pythonjsonlogger import jsonlogger

class CustomJsonFormatter(jsonlogger.JsonFormatter):
 """Formats log lines in JSON."""
  def process_log_record(self, log_record):
    """Modifies fields in the log_record to match Cloud Logging's expectations."""
    log_record['severity'] = log_record['levelname']
    log_record['timestampSeconds'] = int(log_record['created'])
    log_record['timestampNanos'] = int(
        (log_record['created'] % 1) * 1000 * 1000 * 1000)

    return log_record

def configure_logger():
  """Configures python logger to format logs as JSON."""
  formatter = CustomJsonFormatter(
        '%(name)s|%(levelname)s|%(message)s|%(created)f'
        '|%(lineno)d|%(pathname)s', '%Y-%m-%dT%H:%M:%S')
  root_logger = logging.getLogger()
  handler = logging.StreamHandler()
  handler.setFormatter(formatter)
  root_logger.addHandler(handler)
  root_logger.setLevel(logging.WARNING)

logging.warning("This is a warning log")
```

### 原始 JSON

```python
import json

def log(severity, message):
  global_extras = {"debug_key": "debug_value"}
  structured_log = {"severity": severity, "message": message, **global_extras}
  print(json.dumps(structured_log))

def main(args):
  log("DEBUG", "Debugging the application.")
  log("INFO", "Info.")
  log("WARNING", "Warning.")
  log("ERROR", "Error.")
  log("CRITICAL", "Critical.")
```

#### 訊息中的特殊 JSON 欄位

當您以 JSON 字典的形式提供結構化記錄時，部分特殊欄位會從 `jsonPayload` 中移除，並寫入所產生 [LogEntry](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt) 中的對應欄位，如 [特殊欄位](https://docs.cloud.google.com/logging/docs/agent/configuration#special-fields) 說明文件所述。

例如，如果您的 JSON 包含 `severity` 屬性，系統會將其從 `jsonPayload` 中移除，改為做為記錄項目的 `severity` 顯示。如果存在 `message` 屬性，則會做為記錄項目的主要顯示文字。

#### 將容器記錄與請求記錄建立關聯（僅限服務）

在 Logs Explorer 中，具有相同 `trace` 的相關記錄會以「父子」格式顯示：當您按一下請求記錄項目左側的三角形圖示時，與該請求相關的容器記錄會以巢狀方式顯示在請求記錄下方。

除非您使用 [Cloud Logging 用戶端程式庫](https://docs.cloud.google.com/logging/docs/reference/libraries.md.txt)，否則容器記錄不會自動與請求記錄建立關聯。若要在不使用用戶端程式庫的情況下將容器記錄與請求記錄建立關聯，您可以使用包含 `logging.googleapis.com/trace` 欄位的結構化 JSON 記錄行，其中含有從 `X-Cloud-Trace-Context` 標頭擷取的追蹤識別碼。

#### 查看記錄

如要在 Google Cloud 控制台中查看容器記錄，請執行下列操作：

1. 在 Google Cloud 控制台中，前往 **Gemini Enterprise Agent Platform 自訂工作**頁面。


   [前往自訂工作](https://console.cloud.google.com/vertex-ai/training/custom-jobs)

   <br />

2. 按一下您想查看記錄的自訂工作名稱。

3. 按一下 **查看記錄**。

### 撰寫超參數調校程式碼

Agent Platform 可以對您的 ML 訓練程式碼執行超參數調校。進一步瞭解 [Agent Platform 上的超參數調校如何運作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview) 以及[如何設定 `HyperparameterTuningJob` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning)。

如果您想使用超參數調校，訓練程式碼必須執行下列操作：

- 剖析代表您想調校的超參數的指令列引數，並使用剖析後的值設定訓練的超參數。

- 間歇性地向 Agent Platform 回報超參數調校指標。

#### 剖析指令列引數

在超參數調校中，Agent Platform 會多次執行您的訓練程式碼，每次使用不同的指令列引數。您的訓練程式碼必須剖析這些指令列引數，並將其做為訓練的超參數。例如，若要調校最佳化工具的[學習率](https://developers.google.com/machine-learning/glossary#learning-rate)，您可以剖析名為 `--learning_rate` 的指令列引數。瞭解[如何設定 Agent Platform 提供的指令列引數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning#command-line-arguments)。

建議您使用 Python 的 [`argparse` 程式庫](https://docs.python.org/3/library/argparse.html) 剖析指令列引數。

#### 回報超參數調校指標

您的訓練程式碼必須間歇性地向 Agent Platform 回報您嘗試最佳化的超參數指標。例如，如果您想最大化模型的準確度，可以在每個訓練週期結束時回報這個指標。Agent Platform 會使用這項資訊來決定下一個訓練試驗要使用的超參數。進一步瞭解[選取及指定超參數調校指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview#what_hyperparameter_tuning_optimizes)。

請使用 `cloudml-hypertune` Python 程式庫回報超參數調校指標。這個程式庫已包含在所有[訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)中，您也可以使用 `pip` 將其安裝在自訂容器中。

如需瞭解如何安裝及使用這個程式庫，請參閱 [`cloudml-hypertune` GitHub 存放區](https://github.com/GoogleCloudPlatform/cloudml-hypertune)，或參閱 [Agent Platform：Hyperparameter Tuning 程式碼研究室](https://codelabs.developers.google.com/vertex_hyperparameter_tuning#0)。

### 撰寫 GPU 程式碼

您可以選取配備圖形處理器 (GPU) 的 VM 來執行自訂訓練程式碼。進一步瞭解[如何設定無伺服器訓練以使用支援 GPU 的 VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/configure-compute#specifying_gpus)。

如果您想使用 GPU 進行訓練，請確保訓練程式碼能夠善用 GPU。視您使用的 ML 架構而定，這可能需要變更程式碼。例如，如果您使用 TensorFlow Keras，[只有在想使用多部 GPU 時才需要調整程式碼](https://www.tensorflow.org/guide/gpu)。部分 ML 架構完全無法使用 GPU。

此外，請確保容器支援 GPU：選取支援 GPU 的[訓練用預先建置容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers)，或在自訂容器上安裝 [NVIDIA CUDA Toolkit](https://developer.nvidia.com/cuda-toolkit) 與 [NVIDIA cuDNN](https://developer.nvidia.com/cudnn)。其中一種做法是使用 [`nvidia/cuda` Docker 存放區](https://hub.docker.com/r/nvidia/cuda/) 的基礎映像檔；另一種做法是[使用 Deep Learning Containers 執行個體做為基礎映像檔](https://docs.cloud.google.com/deep-learning-containers/docs/derivative-container)。

### 撰寫分散式訓練程式碼

若要在大型資料集上進行訓練，您可以在 Agent Platform 管理的分散式叢集中，於多部 VM 上執行程式碼。瞭解如何[為訓練設定多部 VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training)。

部分 ML 架構（例如 [TensorFlow](https://www.tensorflow.org/guide/distributed_training#multiworkermirroredstrategy) 與 [PyTorch](https://pytorch.org/tutorials/intermediate/ddp_tutorial.html)）可讓您在多部機器上執行相同的訓練程式碼，並根據每部機器上設定的環境變數自動協調如何分工。請確認 Agent Platform 是否[設定環境變數，讓您的 ML 架構能夠做到這一點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/distributed-training#cluster-variables)。

或者，您可以在數個 *工作站集區* 中的每一個上執行不同的容器。工作站集區是指一組 VM，您可以設定這些 VM 使用相同的運算選項與容器。在這種情況下，您可能仍想依賴 Agent Platform 設定的環境變數來協調 VM 之間的通訊。您可以自訂每個工作站集區的訓練程式碼，執行任何您想要的任意工作；具體做法取決於您的目標與使用的 ML 架構。

### 使用 Vertex AI TensorBoard 追蹤及視覺化無伺服器訓練實驗

[Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) 是 [TensorBoard](https://www.tensorflow.org/tensorboard/get_started)（Google 的開放原始碼專案，用於視覺化機器學習實驗）的代管版本。使用 Vertex AI TensorBoard，您可以追蹤、視覺化及比較 ML 實驗，然後與團隊分享。您也可以使用 [Cloud Profiler](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt) 找出並修正效能瓶頸，以更快、更便宜的方式訓練模型。

如要將 Vertex AI TensorBoard 用於無伺服器訓練，您必須執行下列操作：

- 在專案中建立 Vertex AI TensorBoard 執行個體來儲存實驗（請參閱 [建立 TensorBoard 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#create-tensorboard-instance)）。

- 設定服務帳戶，以適當的權限執行無伺服器訓練工作。

- 調整無伺服器訓練程式碼，將與 TensorBoard 相容的記錄寫入 Cloud Storage（請參閱 [訓練指令碼的變更](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#script_changes)）

如需逐步指南，請參閱 [將 Vertex AI TensorBoard 用於無伺服器訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt)。

## 後續步驟

- 瞭解 [建立搭配預先建置容器使用的 Python 訓練應用程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container) 或 [建立自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-container.md.txt) 的詳細資訊。

- 如果您不確定是否要執行無伺服器訓練，請閱讀[無伺服器訓練與 AutoML 的比較](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods)。