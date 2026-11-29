---
title: "客戶管理的加密金鑰 (CMEK)"
original_title: "CMEK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 預設會加密靜止狀態的客戶內容。Agent Platform 會為您處理加密，您無需採取任何額外動作。這個選項稱為 *Google 預設加密*。

如果您想控制自己的加密金鑰，可以在 [Cloud KMS](https://docs.cloud.google.com/kms/docs.md.txt) 中使用客戶管理的加密金鑰 (CMEK)，搭配包括 Agent Platform 在內的 CMEK 整合服務。使用 Cloud KMS 金鑰可讓您控制其保護層級、位置、輪替排程、使用與存取權限，以及密碼學邊界。

使用 Cloud KMS 也可讓您[追蹤金鑰使用情況](https://docs.cloud.google.com/kms/docs/view-key-usage.md.txt)、查看稽核記錄，並控制金鑰生命週期。


您不再由 Google 擁有並管理保護您資料的對稱[金鑰加密金鑰 (KEK)](https://docs.cloud.google.com/kms/docs/envelope-encryption.md.txt#key_encryption_keys)，而是由您在 Cloud KMS 中控制並管理這些金鑰。

使用 CMEK 設定資源後，存取 Agent Platform 資源的體驗與使用 Google 預設加密相似。如需加密選項的詳細資訊，請參閱[客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。

本指南說明為 Gemini Enterprise Agent Platform 資源使用 CMEK 的部分好處，並逐步說明如何設定訓練工作使用 CMEK。

如需如何為 Colab Enterprise 使用 CMEK 的詳細資訊，請參閱 [Colab Enterprise CMEK 頁面](https://docs.cloud.google.com/colab/docs/cmek.md.txt)。如需如何為 Gemini Enterprise Agent Platform Workbench 執行個體使用 CMEK 的詳細資訊，請參閱 [Agent Platform Workbench 執行個體 CMEK 頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cmek)。

## Gemini Enterprise Agent Platform 資源的 CMEK

下列各節說明 Gemini Enterprise Agent Platform 資源 CMEK 的基本資訊，您在為工作設定 CMEK 之前必須先瞭解這些資訊。

### CMEK 的好處

一般而言，如果您需要完全控制用於加密資料的金鑰，CMEK 最為有用。透過 CMEK，您可以在 Cloud Key Management Service 中管理金鑰。例如，您可以輪替或停用金鑰，或使用 Cloud KMS API 設定輪替排程。如需 CMEK 的一般資訊，包括何時以及為何啟用 CMEK，請參閱 [Cloud KMS 文件](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。

當您執行 [AutoML](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl) 或[自訂](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt) **訓練**工作時，您的程式碼會在 Gemini Enterprise Agent Platform 管理的一或多個虛擬機器 (VM) 執行個體上執行。當您為 Gemini Enterprise Agent Platform 資源啟用 CMEK 時，會使用您指定的金鑰（而非 Google 管理的金鑰）來加密這些 VM 開機磁碟上的資料。CMEK 金鑰會加密下列種類的資料：

- VM 上您的程式碼副本。
- 您的程式碼載入的任何資料。
- 您的程式碼儲存到本機磁碟的任何暫存資料。
- Automl 訓練的模型。
- 上傳到媒體資料集的媒體檔案（資料）。

一般而言，CMEK 金鑰*不會*加密與您的操作相關聯的中繼資料，例如工作的名稱與區域，或資料集的顯示名稱。與操作相關聯的中繼資料一律使用 Google 的預設加密機制加密。

對於**資料集**，當使用者將資料匯入資料集時，資料項目與註解會以 CMEK 加密。資料集顯示名稱不會以 CMEK 加密。

對於**模型**，儲存在儲存系統（例如磁碟）中的模型會以 CMEK 加密。所有模型評估結果都會以 CMEK 加密。

對於**端點**，端點下用於模型部署的所有模型檔案都會以 CMEK 加密。這不包括任何記憶體中的資料。

對於**批次預測**，用於執行批次預測工作的任何暫存檔案（例如模型檔案、記錄、VM 磁碟）都會以 CMEK 加密。批次預測結果會儲存在使用者提供的目的地。因此，Agent Platform 會遵循目的地加密設定的預設值。否則，結果也會以 CMEK 加密。

對於**資料標記**，任何輸入檔案（圖片、文字、表格）、暫存討論（例如問題、意見回饋）與輸出（標記結果）都會以 CMEK 加密。註解規格顯示名稱不會以 CMEK 加密。

對於**代理程式**，CMEK 會加密用於代理程式開發的所有原始檔案。此外，代理程式的容器映像與已部署執行個體也會以 CMEK 加密。

### 外部金鑰

您可以使用 [Cloud External Key Manager (Cloud EKM)](https://docs.cloud.google.com/kms/docs/ekm.md.txt) 建立由您管理的外部金鑰，以加密 Google Cloud 中的資料。

當您使用 Cloud EKM 金鑰時，Google 無法控制您外部管理金鑰的可用性。如果您請求存取以外部管理金鑰加密的資源，而該金鑰無法使用，Gemini Enterprise Agent Platform 會拒絕該請求。金鑰變為可用後，最多可能延遲 10 分鐘您才能存取該資源。

如需使用外部金鑰時的更多考量，請參閱 [Cloud EKM](https://docs.cloud.google.com/kms/docs/ekm.md.txt#considerations)。

### 將 CMEK 與其他 Google Cloud 產品搭配使用

為 Gemini Enterprise Agent Platform 資源設定 CMEK，*不會*自動為您與 Gemini Enterprise Agent Platform 搭配使用的其他 Google Cloud 產品設定 CMEK。如要使用 CMEK 加密其他 Google Cloud 產品中的資料，需要額外的設定。例如：

- **Cloud Storage**：執行自訂訓練時，Agent Platform 通常會從 Cloud Storage 載入您的資料。當您[使用 Python 訓練應用程式與預先建構的容器進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-python-pre-built-container)時，Gemini Enterprise Agent Platform 也會從 Cloud Storage 值區載入您的程式碼。此外，部分訓練工作會將已訓練的模型構件（例如 TensorFlow SaveModel 目錄）匯出到 Cloud Storage 值區，作為其輸出的一部分。

  如要確保 Cloud Storage 中的資料以 CMEK 加密，請參閱 [Cloud Storage 使用客戶管理的加密金鑰指南](https://docs.cloud.google.com/storage/docs/encryption/using-customer-managed-keys.md.txt)。您可以將加密金鑰設定為您與 Gemini Enterprise Agent Platform 搭配使用的 Cloud Storage 值區的預設金鑰，或用它來加密特定物件。

  [進一步瞭解 Cloud Storage 如何使用 CMEK。](https://docs.cloud.google.com/storage/docs/encryption/customer-managed-keys)
- **Artifact Registry**：當您[使用自訂容器進行訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/containers-overview)時，您可以設定 Agent Platform 從 Artifact Registry 載入您的容器映像。

  如要確保您的容器映像以 CMEK 加密，請參閱 [Artifact Registry 的 CMEK 指南](https://docs.cloud.google.com/artifact-registry/docs/cmek.md.txt)。
- **Cloud Logging**：執行訓練工作時，Gemini Enterprise Agent Platform 訓練會將記錄儲存到 [Logging](https://docs.cloud.google.com/logging/docs.md.txt)。如要使用 CMEK 加密這些記錄，請參閱[為 Cloud Logging 設定 CMEK](https://docs.cloud.google.com/logging/docs/routing/managed-encryption.md.txt)。

### 目前支援 CMEK 的資源

目前受 CMEK 涵蓋的 Gemini Enterprise Agent Platform 資源如下。Preview 功能的 CMEK 支援也處於 Preview 狀態。

| 資源 | 加密的資料 | 文件連結 |
|---|---|---|
| [Dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets.md.txt) | - `DataItems` 與 `Annotations` 的所有使用者匯入資料（例如文字內容）。- 使用者建立的內容，例如 `AnnotationSpecs`、`ColumnSpecs`。 | - [建立用於訓練分類與迴歸模型的資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset.md.txt) - [建立用於訓練預測模型的資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset.md.txt) |
| [Model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt) | - 上傳的模型檔案。- 已訓練模型的評估結果。 | - [訓練分類或迴歸模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model.md.txt) - [訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt) - [使用 Google Cloud 控制台訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console.md.txt) - [使用 Agent Platform API 訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api.md.txt) - [建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt) - [將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt) |
| [Endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt) | - 端點下用於模型部署的所有模型檔案。這*不*包括任何記憶體中的資料，但如果金鑰遭停用，模型會自動取消部署。 | - [使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt) - [使用 Agent Platform API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt) |
| [CustomJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs.md.txt) | - 用於執行操作的 VM 上您的程式碼副本。- 您的程式碼載入的任何資料。- 您的程式碼儲存到本機磁碟的任何暫存資料。 | - [建立自訂訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job.md.txt) - [建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt) |
| [HyperparameterTuningJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs.md.txt) | - 用於執行操作的 VM 上您的程式碼副本。- 您的程式碼載入的任何資料。- 您的程式碼儲存到本機磁碟的任何暫存資料。 | - [使用超參數調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning.md.txt) |
| [TrainingPipeline](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines.md.txt) | - 用於執行操作的 VM 上您的程式碼副本。- 您的程式碼載入的任何資料。- 您的程式碼儲存到本機磁碟的任何暫存資料。- AutoML 訓練的模型。 | - [訓練分類或迴歸模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model.md.txt) - [訓練預測模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model.md.txt) - [使用 Google Cloud 控制台訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console.md.txt) - [使用 Agent Platform API 訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api.md.txt) - [建立訓練管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt) |
| [BatchPredictionJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs.md.txt) （不包括 AutoML 圖片 batchPrediction） | - 工作中用於執行批次預測工作的任何暫存檔案（例如模型檔案、記錄、VM 磁碟）。- 如果 BatchPrediction 的寫入結果儲存在使用者提供的目的地，它會遵循其預設值的加密設定。否則，它也會以 CMEK 加密。 | - [取得分類或迴歸模型的批次預測與說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions.md.txt) - [取得預測模型的預測結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions.md.txt) |
| [ModelDeploymentMonitoringJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs.md.txt) | - 工作中用於處理模型部署監控工作的任何暫存檔案（例如訓練資料集檔案、記錄、VM 磁碟）。- 用於偵測監控異常的任何資料。- 如果金鑰遭停用，模型部署監控工作會暫停。 | - [設定模型監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview.md.txt) |
| [PipelineJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs.md.txt) | - 管道工作及其所有子資源。 | - [執行管道](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline.md.txt) |
| [MetadataStore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.metadataStores.md.txt) | - 中繼資料儲存庫中的所有內容。 | - [設定專案的中繼資料儲存庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/configure.md.txt) |
| [TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tensorboards.md.txt) | - 上傳的 TensorBoard 記錄中的所有資料，包括純量、直方圖、圖形定義、圖片與文字。 | - [使用 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) |
| [Featurestore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores.md.txt) | - featurestore 與 featurestore 中的所有內容。 | - [建立使用 CMEK 的線上商店](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore.md.txt#create_fos_bigtable_cmek) |
| [Index](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes.md.txt) | - 用於 Vector Search 索引、儲存在 Cloud Storage、Pub/Sub 與內部儲存空間的所有資料檔案。Index 與 IndexEndpoint 必須以相同金鑰建立。 | - [管理索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index.md.txt) |
| [IndexEndpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes.md.txt) | - 用於 Vector Search 索引、儲存在 Cloud Storage、Pub/Sub 與內部儲存空間的所有資料檔案。Index 與 IndexEndpoint 必須以相同金鑰建立。 | - [部署與管理公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public.md.txt) - [在 VPC 網路中部署與管理索引端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc.md.txt) - [Vector Search Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect.md.txt) |
| [Colab Enterprise runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes.md.txt) | - 執行階段 VM 的開機磁碟與資料磁碟 | - [在 Colab Enterprise 中使用客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/colab/docs/cmek.md.txt) |
| Colab Enterprise notebook | - 筆記本檔案及其留言 | - [在 Colab Enterprise 中使用客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/colab/docs/cmek.md.txt) |
| [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.md.txt) | - 您的代理程式原始檔案副本，包括程式碼、指令碼與任何相依性檔案 - 由您的代理程式原始檔案建構的容器映像 - 由您的代理程式容器映像部署的執行中執行個體 | - [Agent Runtime 總覽](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview) |
| [Agent Platform sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sandboxEnvironments.md.txt) | - 執行中沙箱執行個體的記憶體檢查點狀態與磁碟儲存空間 - 自訂容器覆蓋層與環境設定 - 已儲存的沙箱快照與範本 | - [為沙箱設定客戶管理的加密金鑰 (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt) - [沙箱總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt) |
| `ServingProfile` | - 無資源（以請求為基礎）API 以靜止狀態儲存的資料——例如 Gemini Live API 工作階段恢復資料與 Interactions API 已儲存的互動。 | - [將 CMEK 與無資源 API 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profiles) |

### 生成式 AI 調整管道的 CMEK 支援

下列模型的調整管道提供 CMEK 支援：

- `BERT`
- `T5`
- `image-generation (GPU)`

### 限制

下列項目不提供 CMEK 支援：

- AutoML 圖片模型批次預測 (`BatchPredictionJob`)
- TPU 調整
- 設定為使用全域端點的 Agent Platform Memory Bank 或 Agent Platform Sessions。Cloud KMS 要求加密金鑰必須位於固定的地理資料落地邊界內。由於全域區域缺乏實體地理邊界，因此不得用它來加密本地化的區域或多區域資源。
- 無資源 API 的服務設定檔 CMEK 僅限 Gemini Live API 與 Interactions API，且僅限 `us` 與 `eu` 多區域。不支援全域區域。

## 為您的資源設定 CMEK

下列各節說明如何在 Cloud KMS 中建立金鑰環與金鑰、授予 Agent Platform 使用您的金鑰進行加密與解密的權限，以及建立使用 CMEK 的資源。

### 開始之前

本指南假設您使用兩個獨立的 Google Cloud 專案，為 Agent Platform 資料設定 CMEK：

- 用於管理加密金鑰的專案（稱為「Cloud KMS 專案」）。
- 用於存取 Cloud Storage 中的 Agent Platform 資料或輸出，並與您使用案例所需的任何其他 Google Cloud 產品互動的專案（稱為「AI Platform 專案」）。

這套建議的設定支援[*職責分離*](https://docs.cloud.google.com/kms/docs/separation-of-duties)。

或者，您也可以在整個指南中使用單一 Google Cloud 專案。如要這樣做，請在下列所有提及 Cloud KMS 專案的工作與提及 AI Platform 專案的工作中，使用同一個專案。

#### 設定 Cloud KMS 專案

<br />

#### 設定 AI Platform 專案

<br />

#### 設定 Google Cloud CLI

部分步驟需要 gcloud CLI，其他步驟則可選用。


[安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

安裝後，執行下列指令[初始化](https://docs.cloud.google.com/sdk/docs/initializing) Google Cloud CLI：

```bash
gcloud init
```


如果您使用外部身分提供者 (IdP)，您必須先[使用聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

> [!NOTE]
> **注意：** 您可以在 Google Cloud 控制台中執行 gcloud CLI，無需安裝 Google Cloud CLI。如要在 Google Cloud 控制台中執行 gcloud CLI，請[使用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)。

<br />

### 建立金鑰環與金鑰

請依照 [Cloud KMS 建立對稱金鑰指南](https://docs.cloud.google.com/kms/docs/creating-keys)建立金鑰環與金鑰。建立金鑰環時，請將[金鑰環的位置](https://docs.cloud.google.com/kms/docs/locations.md.txt)指定為[支援 Agent Platform 操作的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations)。Agent Platform 訓練僅在您的資源與金鑰使用相同區域時才支援 CMEK。您不得為金鑰環指定雙區域、多區域或全域位置。

> [!NOTE]
> **注意：** 這項要求不適用於無資源 API 的服務設定檔 CMEK，該功能改為要求金鑰位於 `us` 或 `eu` 多區域。詳情請參閱[將 CMEK 與無資源 API 搭配使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profiles)。

請務必在您的 Cloud KMS 專案中建立金鑰環與金鑰。

### 授予 Agent Platform 權限

如要為您的資源使用 CMEK，您必須授予 Agent Platform 使用您的金鑰加密與解密資料的權限。Agent Platform 使用 [Google 管理的服務代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#service-agents)來使用您的資源執行操作。這個服務帳戶以具有下列格式的電子郵件地址識別：

    `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`

如要尋找您 AI Platform 專案適用的服務帳戶，請前往 Google Cloud 控制台的 **IAM** 頁面，尋找符合此電子郵件地址格式的成員，其中以您 AI Platform 專案的[專案編號](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy#projects)取代 <var translate="no">AI_PLATFORM_PROJECT_NUMBER</var> 變數。該服務帳戶的名稱也為 `Agent Platform Service Agent`。

[前往 IAM 頁面](https://console.cloud.google.com/iam-admin/iam)

請記下這個服務帳戶的電子郵件地址，並在下列步驟中使用它，授予其使用您的金鑰加密與解密資料的權限。您可以使用 Google Cloud 控制台或 Google Cloud CLI 授予權限：

### Google Cloud console

1. 在 Google Cloud 控制台中，按一下 **Security** 並選取 **Key Management**。這會帶您前往 **Cryptographic Keys** 頁面，並選取您的 Cloud KMS 專案。

   [前往 Cryptographic Keys 頁面](https://console.cloud.google.com/security/kms?project=_)
2. 按一下您在[本指南前面章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#creating-key-ring-and-key)中建立的金鑰環名稱，前往 **Key ring details** 頁面。

3. 選取您在[本指南前面章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#creating-key-ring-and-key)中建立的金鑰的核取方塊。如果標示著您金鑰名稱的資訊面板尚未開啟，請按一下 **Show info panel**。

4. 在資訊面板中，按一下 **Add member** 開啟 **Add members to "<var translate="no">KEY_NAME</var>"** 對話框。在這個對話框中，執行下列步驟：

   1. 在 **New members** 方塊中，輸入您在上一節記下的服務帳戶電子郵件地址：`service-AI_PLATFORM_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`
   2. 在 **Select a role** 下拉式清單中，按一下 **Cloud KMS**，然後選取 **Cloud KMS CryptoKey Encrypter/Decrypter** 角色。

   3. 按一下 **Save**。

### gcloud

執行下列指令：

```bash
gcloud kms keys add-iam-policy-binding KEY_NAME \
  --keyring=KEY_RING_NAME \
  --location=REGION \
  --project=KMS_PROJECT_ID \
  --member=serviceAccount:service-AI_PLATFORM_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com \
  --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

在這個指令中，請替換下列預留位置：

- <var translate="no">KEY_NAME</var>：您在[本指南前面章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#creating-key-ring-and-key)中建立的金鑰名稱。
- <var translate="no">KEY_RING_NAME</var>：您在[本指南前面章節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#creating-key-ring-and-key)中建立的金鑰環。
- <var translate="no">REGION</var>：您建立金鑰環的區域。
- <var translate="no">KMS_PROJECT_ID</var>：您的 Cloud KMS 專案 ID。
- <var translate="no">AI_PLATFORM_PROJECT_NUMBER</var>：您 AI Platform 專案的專案編號，您在上一節已將其記下，作為服務帳戶電子郵件地址的一部分。

### 使用 Cloud KMS 金鑰建立資源

當您建立新的[支援 CMEK 的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#resource-list)時，您可以將金鑰指定為建立參數之一。

### Console

當您在 [Google Cloud 控制台的 Agent Platform 區段](https://console.cloud.google.com/agent-platform/)中建立新的[支援 CMEK 的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#resource-list)時，您可以在一般或進階選項區段中選取您的金鑰：

![Select encryption key for resource section](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/general/images/select-encryption-key.png)

### REST \& CMD Line

當您建立[支援的資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#resource-list)時，請在請求中加入 [`encryptionSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/EncryptionSpec.md.txt) 物件，並將 `encryptionSpec.kmsKeyName` 欄位設定為指向您的金鑰資源。

例如，當[建立 `dataset`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview.md.txt) 資源時，您會在請求主體中指定您的金鑰：

     {
       "displayName": DATASET_NAME,
       "metadataSchemaUri": METADATA_URI,"encryptionSpec": {
    "kmsKeyName": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME"
    }
     }

### Java

建立支援的資源時，請將 `EncryptionSpec` 設定為指向您的金鑰資源。詳情請參閱 [Agent Platform Java 用戶端程式庫](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/overview.md.txt)文件。

### Node.js

建立支援的資源時，請將 `encryptionSpec` 參數設定為指向您的金鑰資源。詳情請參閱 [Agent Platform Node.js 用戶端程式庫](https://docs.cloud.google.com/nodejs/docs/reference/aiplatform/latest.md.txt)文件。

### Python

建立支援的資源時，請將 `encryption_spec` 參數設定為指向您的金鑰資源。詳情請參閱 [Agent Platform Python 用戶端程式庫](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest.md.txt)文件。

## 將 CMEK 與無資源 API 搭配使用

部分 Gemini Enterprise Agent Platform API 是*無資源*（以請求為基礎）的：它們提供推論請求，無需建立長期存在的頂層資源。為了支援工作階段連續性與有狀態對話等功能，這些 API 可以將使用者資料以靜止狀態儲存一段有限時間——例如，Gemini Live API 會將工作階段恢復資料儲存最多 24 小時，Interactions API 會將有狀態互動資料儲存最多 7 天。由於資料建立時沒有可附加金鑰的持久性資源，您可以使用*服務設定檔*將 CMEK 套用到這類靜止資料。

服務設定檔是一種 Gemini Enterprise Agent Platform 資源，可將 Cloud KMS 金鑰連結到專案、位置與 API 範圍。當某個請求的專案、位置與範圍存在服務設定檔時，Agent Platform 會自動以您的金鑰加密該範圍的持久性資料。您的推論請求格式不會改變。

> [!CAUTION]
> **注意：** 服務設定檔適用於整個專案、位置與 API 範圍——而非個別使用者或請求。Agent Platform 使用者可以建立、更新或刪除服務設定檔，或停用或撤銷其 Cloud KMS 金鑰，任何這類變更都會影響在該專案中使用該 API 的所有使用者與工作負載。

> [!NOTE]
> **注意：** 服務設定檔 CMEK 支援適用於 Gemini Live API 與 Interactions API，且僅限 `us` 與 `eu` 多區域。

### 服務設定檔的好處

- **符合法規遵循要求**：滿足要求客戶控制加密金鑰與資料生命週期的稽核標準。
- **完全控制您的資料**：隨時停用或撤銷金鑰存取權，即可切斷對加密資料的存取。
- **透明且無需變更程式碼**：您現有的推論請求格式保持不變——只要服務設定檔存在，加密就會自動套用。
- **細緻控制**：為每個 API 範圍套用不同的金鑰，以限制金鑰遭入侵時的影響，並遵循最小權限原則。

### 透明加密的運作方式

1. 您將請求傳送到區域 Agent Platform 端點上受支援的無資源 API。
2. Agent Platform 會解析您專案、位置與範圍的服務設定檔。
3. 該範圍的持久性資料會自動以您的金鑰加密，請求不會有任何改變。
4. 如果該專案、位置與範圍不存在服務設定檔，Agent Platform 預設會使用 Google 管理的加密。

> [!NOTE]
> **注意：** 在服務設定檔建立之前儲存的資料，仍維持在 Google 管理的加密之下；它不會追溯以您的金鑰重新加密。

### 服務設定檔的限制

- 支援的 API：[Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session.md.txt#cmek)（範圍 `GEMINI_LIVE`）與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#cmek)（範圍 `INTERACTIONS_API`）。
- 支援的區域：`us` 與 `eu` 多區域。由於全域區域存在 Cloud KMS 與儲存 CMEK 限制，因此不支援全域區域。
- 加密金鑰與範圍在建立後不可變更。只有顯示名稱與說明可以更新。如要變更金鑰或範圍，請刪除服務設定檔，並以不同的 `servingProfileId` 建立新的服務設定檔（請參閱[停用 CMEK 並還原為預設加密](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profile-delete)）。

### 開始之前

1. 在您的專案上啟用 Cloud KMS API 與 Agent Platform API。
2. 在受支援的多區域（`us` 或 `eu`）中建立或識別 Cloud KMS 金鑰；不要使用全域區域。請參閱[建立金鑰環與金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#creating-key-ring-and-key)。
3. 將 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色授予 Gemini Enterprise Agent Platform 服務代理程式，使其能存取該金鑰。請參閱[授予 Agent Platform 權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#grant-permissions)。
4. 確認您擁有管理服務設定檔的 IAM 權限（`aiplatform.servingProfiles.create`、`get`、`list`、`update` 與 `delete`）。

下列各節的範例使用這些值：

- <var translate="no">LOCATION</var>：多區域，`us` 或 `eu`。
- <var translate="no">PROJECT</var>：您的專案 ID 或編號。
- <var translate="no">API_VERSION</var>：`v1` 或 `v1beta1`。
- <var translate="no">SERVING_PROFILE_ID</var>：1-63 個字元——小寫字母、數字與連字號；必須以字母開頭，並以字母或數字結尾。這個值會成為資源名稱的最後一個組成部分。
- `scope`：服務設定檔適用的無資源 API。支援的值為 `GEMINI_LIVE` 與 `INTERACTIONS_API`。
- Cloud KMS 金鑰設定於 `cmekConfig.encryptionSpec.kmsKeyName`，且必須符合 `projects/*/locations/*/keyRings/*/cryptoKeys/*`。

REST 請求會傳送到區域端點 `https://aiplatform.LOCATION.rep.googleapis.com`，並使用 OAuth 2.0 bearer token 進行驗證：

```bash
-H "Authorization: Bearer $(gcloud auth print-access-token)"
-H "Content-Type: application/json"
```

### 建立服務設定檔

建立服務設定檔可為該範圍的持久性資料啟用 CMEK 保護。`displayName`、`scope`（`GEMINI_LIVE` 或 `INTERACTIONS_API`）與 `cmekConfig.encryptionSpec.kmsKeyName` 欄位為必填。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/projects/PROJECT/locations/LOCATION/servingProfiles?servingProfileId=SERVING_PROFILE_ID" \
  -d '{
    "displayName": "My CMEK serving profile",
    "description": "CMEK for Gemini Live",
    "scope": "GEMINI_LIVE",
    "cmekConfig": {
      "encryptionSpec": {
        "kmsKeyName": "projects/PROJECT/locations/LOCATION/keyRings/RING/cryptoKeys/KEY"
      }
    }
  }'
```

建立會傳回長時間執行的操作。請在 `GET https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/OPERATION_NAME` 輪詢它，直到回應包含 `"done": true`。請等待操作完成後，再取得、更新或刪除服務設定檔。

### 確認服務設定檔

建立操作完成後，請使用 `get` 或 `list` 確認服務設定檔：

```bash
# Get one serving profile.
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/projects/PROJECT/locations/LOCATION/servingProfiles/SERVING_PROFILE_ID"

# List serving profiles in a location.
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/projects/PROJECT/locations/LOCATION/servingProfiles?pageSize=50"
```

### 更新服務設定檔中繼資料

您只能更新 `displayName` 與 `description` 欄位；金鑰與範圍不可變更。`updateMask` 參數為選用——如果省略，所有已填入的可變更欄位都會更新。這個呼叫會傳回更新後的服務設定檔。

```bash
curl -X PATCH \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/projects/PROJECT/locations/LOCATION/servingProfiles/SERVING_PROFILE_ID?updateMask=displayName,description" \
  -d '{"displayName": "Renamed profile", "description": "Updated description"}'
```

### 停用 CMEK 並還原為預設加密

刪除服務設定檔。此後該範圍的新資料會以 Google 管理的加密方式加密。已以您的金鑰加密的資料，仍會受到保護，直到其達到 TTL 或依該 API 的保留政策遭到清除為止。

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.LOCATION.rep.googleapis.com/API_VERSION/projects/PROJECT/locations/LOCATION/servingProfiles/SERVING_PROFILE_ID"
```

刪除服務設定檔後，其 `servingProfileId` 會保留 30 天，以便您可以[還原](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek.md.txt#serving-profile-restore)原始金鑰與範圍。在這段期間內，如要以不同的金鑰或範圍建立服務設定檔，請使用不同的 `servingProfileId`。

### 還原已刪除的服務設定檔

在刪除服務設定檔後的 30 天內，您可以還原它。請確認原始 Cloud KMS 金鑰仍處於啟用狀態，且 Gemini Enterprise Agent Platform 服務代理程式仍可存取它。然後以相同的 `servingProfileId`、`scope` 與金鑰建立服務設定檔。Agent Platform 會恢復以您的金鑰保護該範圍的持久性資料，包括在設定檔刪除前已加密的資料。

### 金鑰撤銷

如果您停用 Cloud KMS 金鑰，或移除 Gemini Enterprise Agent Platform 服務代理程式的存取權，將會發生下列情況：

- Agent Platform 無法再加密或解密該範圍的持久性資料。
- 需要存取受保護資料的請求會失敗，並傳回 `FAILED_PRECONDITION` 錯誤，指出金鑰無法使用。

重新啟用金鑰或還原 IAM 授予以恢復存取。

### 服務設定檔定價

服務設定檔不收取額外費用。您只需支付加密與解密的標準 Cloud KMS 金鑰操作費率。

### 疑難排解

- **服務設定檔建立失敗或卡住**：確認 Gemini Enterprise Agent Platform 服務代理程式對該金鑰擁有 `roles/cloudkms.cryptoKeyEncrypterDecrypter` 角色，且該金鑰已啟用並位於受支援的多區域（`us` 或 `eu`，而非全域）。
- **推論未使用 CMEK**：確認相符的專案、位置與範圍（`GEMINI_LIVE` 或 `INTERACTIONS_API`）存在服務設定檔。
- **`FAILED_PRECONDITION` 錯誤**：這些錯誤通常表示金鑰已停用或存取權已遭撤銷。請重新啟用金鑰或還原 IAM 授權。

## 後續步驟

- 進一步瞭解 [Google Cloud 上的 CMEK](https://docs.cloud.google.com/kms/docs/cmek.md.txt)。
- 瞭解[如何將 CMEK 與其他 Google Cloud 產品搭配使用](https://docs.cloud.google.com/kms/docs/use-keys-google-cloud)。
