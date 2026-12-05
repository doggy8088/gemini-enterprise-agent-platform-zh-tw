---
title: "AlphaGenome 2（自行部署）"
original_title: "AlphaGenome 2 self-deployed"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed"
lastmod: "2026-12-04T00:47:13+00:00"
---

> [!NOTE]
>
> **Private Preview**
>
>
> This product is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1), and the
> [Additional Terms for Generative AI
> Preview Products](https://cloud.google.com/trustedtester/aitos).
>
> You can process personal data for
>
> this product
>
> as outlined in the
> [Cloud Data
> Processing Addendum](https://docs.cloud.google.com/terms/data-processing-addendum), subject to the obligations and restrictions described in the
> agreement under which you access Google Cloud.
>
> Pre-GA products are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!IMPORTANT]
> **重要：**AlphaGenome 2 是研究工具，**並非**供臨床診斷使用，也未取得臨床診斷用途的核准。

[AlphaGenome 2](https://doi.org/10.64898/2026.11.11.765857) 是 Google
DeepMind 的新一代深度學習基礎模型，可在單一鹼基解析度下預測 DNA 序列的
功能調控效應。在
[AlphaGenome 1](https://doi.org/10.1038/s41586-025-10014-0)
的基礎上，AlphaGenome 2 提升了細胞類型特異性、涵蓋 2,799 種人類與 838 種小鼠生物條件的模態填補，
以及對自訂單細胞 RNA-seq 資料集的泛化能力。

本指南說明在 Gemini Enterprise Agent Platform 上，於您自己的 Google Cloud
專案中自行部署並查詢 **AlphaGenome 2**
（`google/alphagenome2`，版本 `alphagenome2-001`）的硬體需求、部署選項與 Python
SDK 工作流程。

> [!NOTE]
> **注意：**如需依 Science Token 計費的無伺服器、零基礎架構推論，請參閱 [AlphaGenome 2（MaaS）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt)。

## 主要功能

在 Gemini Enterprise Agent Platform 上自行部署 AlphaGenome 2，可提供下列功能：

- **多模態與多物種預測**：預測 14 種基因組模態的調控活性：基因表現（`RNA_SEQ`、`CAGE`）、染色質可及性（`ATAC`、`DNASE`）、組蛋白修飾與轉錄因子結合（`CHIP_HISTONE`、`CHIP_TF`）、DNA 甲基化（`METHYLATION`）、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、`SPLICE_JUNCTIONS`）、3D 染色質接觸圖譜（`CONTACT_MAPS`），以及單細胞模態（`SC_ATAC`、`SC_GENE_EXPRESSION` 與 `SC_GENE_EXPRESSION_DENOISED`，後者需要 `cell_conditioning`），涵蓋人類（`GRCh38`／`Organism.HOMO_SAPIENS`）與小鼠（`GRCm38`／`Organism.MUS_MUSCULUS`）。
- **彈性上下文視窗，最長可達 1 MB**：支援下列 DNA 序列長度：16 KB（`16,384 bp`）、100 KB（`131,072 bp`）、500 KB（`524,288 bp`）與 1 MB（`1,048,576 bp`）。
- **多物種參考本體條件與模態填補**：查詢涵蓋 2,799 種人類（`Organism.HOMO_SAPIENS`）與 838 種小鼠（`Organism.MUS_MUSCULUS`）組織與細胞類型本體條件（`UBERON`、`CL`、`EFO`、`CLO` 與 `NTR`）的已觀測與填補軌跡。
- **單細胞條件設定與細胞狀態編碼器**：
  - 傳入 `cell_conditioning`，即可根據自訂的單細胞 RNA-seq 計數矩陣（`anndata.AnnData`，含原始整數 UMI 計數與 Ensembl `ENSG...` 基因 ID），對 DNA 序列與變異預測進行條件設定。
  - 使用 `dna_model.encode_cells(adata)` 擷取潛在單細胞嵌入向量（`CELL_EMBEDDINGS`）（會自動以平行方式分批處理）。
- **模型摺疊選擇**：查詢完整的後訓練集成（`ModelVersion.ALL_FOLDS`，預設值）或交叉驗證摺疊 1（`ModelVersion.FOLD_1`）。將 `ModelVersion.FOLD_1` 與 `encode_cells` 或 `cell_conditioning` 搭配使用時，細胞編碼器會遮蔽摺疊 1 訓練區間以外的基因。
- **統一的 gRPC 與 HTTP 串流容器**：大型多模態 1 MB 軌跡預測會自動以壓縮的二進位 protobuf 區塊（每個小於 6 MB）串流傳輸，並由用戶端 SDK 在 gRPC 與 HTTP 上透明地重新組裝。

### 與 AlphaGenome 1 的差異

與 [AlphaGenome 1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt) 相比，AlphaGenome 2 帶來下列變更：

- **每次呼叫都需要條件**：每次預測與評分呼叫都需要參考條件（`condition=`）或人類單細胞表現條件設定（`cell_conditioning=`），每次呼叫評估一個條件。
- **細胞類型特異性條件設定與填補**：使用 `supported_conditions()`，查詢涵蓋 2,799 種人類（`Organism.HOMO_SAPIENS`）與 838 種小鼠（`Organism.MUS_MUSCULUS`）參考本體條件的已觀測與填補軌跡。每個輸出軌跡都帶有 `imputation_mode` 標籤（`observed`、`imputed_supported` 或 `imputed_exploratory`）。
- **無須微調的表現條件設定**：透過 `cell_conditioning` 傳入您自己的人類單細胞 RNA-seq 計數矩陣（`anndata.AnnData`），即可預測未見細胞狀態下的調控活性與變異效應，或使用 `encode_cells` 擷取潛在嵌入向量。
- **更新的模態與變異分數**：新增 `METHYLATION`、`SC_ATAC`、`SC_GENE_EXPRESSION` 與 `SC_GENE_EXPRESSION_DENOISED`，並移除 `PROCAP`（轉錄起始位點活性請改用 `CAGE`）。`SPLICE_SITES` 依條件而異，每個條件有五個通道；`CONTACT_MAPS` 的數值無法直接與 AlphaGenome 1 比較；變異評分器僅傳回 `raw_score`（沒有 `quantile_score` 欄）。如需完整的移植詳細資訊，請參閱[從 AlphaGenome 1 遷移](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。

## 硬體與部署需求

由於 AlphaGenome 2 的架構與最長 1 MB 的序列上下文視窗，每個模型副本都需要一顆 80 GB 的 NVIDIA A100 或 H100 加速器。

### 支援的 VM 與 GPU 設定

AlphaGenome 2 至少需要一個節點。請從下列支援的機器類型中選擇，這些類型每顆加速器提供 80 GB 的 GPU 記憶體：

| 加速器系列 | 支援的機器類型 | 每個副本的 GPU 數量 |
|---|---|---|
| **NVIDIA H100 (80 GB)** | `a3-highgpu-1g`、`a3-highgpu-2g`、`a3-highgpu-4g`、`a3-highgpu-8g` | 1、2、4 或 8 |
| **NVIDIA H100 Mega (80 GB)** | `a3-megagpu-8g` | 8 |
| **NVIDIA A100 (80 GB)** | `a2-ultragpu-1g`、`a2-ultragpu-2g`、`a2-ultragpu-4g`、`a2-ultragpu-8g` | 1、2、4 或 8 |

> [!NOTE]
> **注意：**不支援 40 GB NVIDIA A100 `a2-highgpu` 機器系列。如要動態擴充容量以因應更高的請求並行量，請設定[Agent Platform 端點的自動擴充](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling.md.txt)。如需詳細的機器規格，請參閱[設定推論的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#machine-types)。

### 配額需求

部署 AlphaGenome 2 之前，請確認您的 Google Cloud 專案在目標區域（例如 `us-central1`）中，針對您選擇的加速器系列具備足夠的服務配額：

- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_mega_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_a100_80gb_gpus`
- `compute.googleapis.com/gpus_per_gpu_family`

## 部署 AlphaGenome 2

請從 [AlphaGenome 2 Model Garden 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/alphagenome2)將 AlphaGenome 2（`publishers/google/models/alphagenome2`，版本 `alphagenome2-001`）部署至您的 Google Cloud 專案。如需從 Model Garden 部署自行託管模型的一般逐步操作說明，請參閱[從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)。初次部署端點時，容器權重載入並通過健康狀態檢查最多可能需要 60 分鐘。

`alphagenome2-001` 容器同時在通訊埠 `8081` 上執行 HTTP/2 gRPC 伺服器，以及在通訊埠 `8080` 上執行 HTTP 串流伺服器（`:streamRawPredict`）。您使用的用戶端傳輸方式，取決於在 Model Garden 中部署時選擇的**端點存取**設定：

| Model Garden 端點存取選項 | 通訊協定與 API | Python SDK 工廠 | 主要使用情境 |
|---|---|---|---|
| **公開（共用端點）** | **gRPC**（`PredictionService.StreamDirectRawPredict`，通訊埠 `8081`） | `create_grpc_client()` | **延遲最低且輸送量最高。**透過原生 HTTP/2 gRPC 串流傳輸二進位 protobuf 區塊，沒有 JSON 或 base64 框架額外負擔；適合 1 MB 多模態預測與高並行工作負載，例如*矽內*飽和誘變（`score_ism_variants`）。 |
| **公開（專用端點）**（*UI 預設值*） | **HTTP**（`:streamRawPredict`，通訊埠 `8080`） | `create_http_client()` | **僅限 HTTPS 的環境。**透過 HTTPS 將分塊的 `proto_b64` 承載串流傳輸至專用端點 DNS（`ENDPOINT_ID.LOCATION-PROJECT_NUMBER.prediction.vertexai.goog`），適合企業防火牆或 Proxy 限制對外 gRPC 連線的網路。 |

> [!CAUTION]
> **注意：**除非您的網路會將直接 gRPC 路由至專用端點，否則請**不要**將專用端點 DNS（`*.prediction.vertexai.goog`）傳入 `create_grpc_client()`。請將 `create_grpc_client()` 用於標準共用端點，並將 `create_http_client()` 用於專用端點。

## 使用 AlphaGenome 2

您可以使用 Python SDK，以程式設計方式與已部署的 AlphaGenome 2 端點互動：在共用端點上透過 gRPC，在專用端點上透過 HTTP。

### 必要條件與驗證

查詢已部署的 AlphaGenome 2 端點之前，請先完成下列步驟：

1. **身分識別與存取權管理（IAM）權限**：請確認您的執行環境（本機工作站、Compute Engine VM、Gemini Enterprise Agent Platform Workbench 或 Colab Enterprise）已使用使用者或服務帳戶憑證完成驗證，且該憑證在代管端點的專案上具備 Agent Platform User（`roles/aiplatform.user`）角色。如果您使用服務帳戶模擬（`service_account=...`），您的呼叫者憑證還需要在目標服務帳戶上具備 Service Account Token Creator（`roles/iam.serviceAccountTokenCreator`）角色。

2. **驗證應用程式預設憑證（ADC）**：

   ```bash
   gcloud auth application-default login
   ```

### 安裝 Python SDK

AlphaGenome 2 Cloud SDK 的 wheel 檔案（`v0.1.4`）位於
[GoogleCloudPlatform GitHub 存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl)。
請在 Python 3.11 以上版本的虛擬環境中，下載並安裝這個 wheel 檔案（同時會安裝 `alphagenome>=2.0.0` 與所需的相依性）：

```bash
# Download the AlphaGenome 2 Cloud SDK wheel file
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl

# Install the wheel file and runtime dependencies
pip install alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl
```

### 初始化用戶端

`GrpcDnaClient`（`create_grpc_client`）與 `HttpDnaClient`
（`create_http_client`）都實作標準的 AlphaGenome 2 `DnaModel`
介面。無論您初始化哪種傳輸方式，所有下游的預測、評分與視覺化程式碼都完全相同。

#### 透過 gRPC 連線至共用（標準）端點

使用 `create_grpc_client`，透過 gRPC 連線至共用（標準）端點：

```python
import alphagenomev2_cloud_sdk

# Replace PROJECT_ID, LOCATION (for example, "us-central1"), and ENDPOINT_ID
# with your deployed shared endpoint details.
dna_model = alphagenomev2_cloud_sdk.create_grpc_client(
    endpoint="projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

#### 透過 HTTP 連線至專用端點

使用 `create_http_client`，透過 HTTP 連線至專用端點：

```python
import alphagenomev2_cloud_sdk

# Replace ENDPOINT_DNS (for example,
# "1234567890.us-central1-123456789012.prediction.vertexai.goog"),
# PROJECT_ID, and LOCATION with your deployed dedicated endpoint details.
dna_model = alphagenomev2_cloud_sdk.create_http_client(
    endpoint="ENDPOINT_DNS",
    project="PROJECT_ID",
    location="LOCATION",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

請替換下列項目：

- `<var>PROJECT_ID</var>`：您的 Google Cloud 專案 ID。
- `<var>LOCATION</var>`：端點部署所在的區域（例如 `us-central1`）。
- `<var>ENDPOINT_ID</var>`：已部署之 Agent Platform 端點的數字 ID。
- `<var>ENDPOINT_DNS</var>`：專用端點的網域名稱（`<var>ENDPOINT_ID</var>.<var>LOCATION</var>-<var>PROJECT_NUMBER</var>.prediction.vertexai.goog`），可在 Google Cloud 控制台的端點詳細資訊頁面，或 `gcloud ai endpoints describe` 的 `dedicatedEndpointDns` 欄位中找到。
- `<var>SERVICE_ACCOUNT_EMAIL</var>`：要模擬的服務帳戶電子郵件地址（選用）。

## 範例與教學課程

由於 `dna_model` 實作標準的 AlphaGenome 2 `DnaModel` 介面（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants`、`encode_cells`、`supported_conditions` 與 `observed_metadata`），您可以直接針對已部署的 Google Cloud 端點，執行
[Google DeepMind AlphaGenome 官方文件](https://www.alphagenomedocs.com)中的範例、教學課程與生物學工作流程：

1. 如[安裝 Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt#install-the-python-sdk)所示，安裝 `alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl`。
2. 如[初始化用戶端](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt#initialize-the-client)所示，將範例中的 `dna_client.create(...)` 用戶端初始化步驟，替換為 `dna_model = alphagenomev2_cloud_sdk.create_grpc_client(...)` 或 `dna_model = alphagenomev2_cloud_sdk.create_http_client(...)`。
3. 所有下游的預測、變異評分、*矽內*誘變、單細胞條件設定（`cell_conditioning`）與視覺化程式碼都不需要修改，直接執行即可。

## 定價

AlphaGenome 2 自行部署的端點採用用量計費，並在標準 GPU 基礎架構成本之上，按端點擁有作用中服務副本的時數，加收每小時每顆 GPU 的模型授權費（加價）：

- **每 GPU 每小時模型授權費（加價）**：依每個作用中服務時數的每顆已連結 GPU 收費（`gpu_count_per_replica * active_replicas * active_hours`），會在自動擴充期間隨副本數量自動調整，並在模型取消部署或端點刪除時立即停止計費。
- **基礎架構運算成本**：適用標準的 Gemini Enterprise Agent Platform 端點 GPU 與主機 VM 費用。如果您部署在預留容量上，運算費用由現有的 Compute Engine GPU 預留涵蓋，而每 GPU 每小時的 AlphaGenome 2 授權費仍會繼續收取。

如需瞭解 AlphaGenome 2 每 GPU 每小時的加價費率，請查看
[AlphaGenome 2 Model Garden 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/alphagenome2)上的**定價**詳細資訊，或[聯絡 Google Cloud 銷售專員](https://cloud.google.com/contact)。
如需瞭解底層運算基礎架構的定價，請參閱
[Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

## 限制

AlphaGenome 2 自行部署的端點有下列限制：

- **僅供研究使用**：AlphaGenome 2 是研究工具，並非供臨床診斷使用，也未取得臨床診斷用途的核准。
- **1 MB 上下文範圍與序列字母表**：單次預測查詢無法捕捉跨越超過 1 MB（`1,048,576 bp`）的長程基因組交互作用。輸入序列僅接受 `A`、`C`、`G`、`T` 與 `N` 字元。
- **單細胞條件設定範圍與批次上限**：動態單細胞條件設定（`cell_conditioning`）與細胞編碼（`encode_cells`）僅支援人類（`Organism.HOMO_SAPIENS`）資料，且不會跨資料集執行批次效應校正。將 `cell_conditioning=adata` 傳入預測或變異評分方法時，會強制執行最多 256 個細胞的硬性上限（`MAX_CONDITIONING_CELLS = 256`），且不會自動分批。傳入超過 256 個細胞會引發 `ValueError`；請使用 `alphagenome.models.v2` 的 `gene_counts_condition.subsample(adata, n_cells=256, label_key=...)` 對較大的細胞群進行子取樣。相對地，`dna_model.encode_cells(adata)` 會自動將較大的 `AnnData` 輸入分批為多個平行請求，每個請求最多 256 個細胞。
- **變異評分器上限**：每次 `score_variant` 呼叫最多接受 23 個評分器（`MAX_VARIANT_SCORERS_PER_REQUEST = 23`）。`PolyadenylationScorer`（`RECOMMENDED_VARIANT_SCORERS["POLYADENYLATION"]`）僅支援人類（`Organism.HOMO_SAPIENS`），用於小鼠（`Organism.MUS_MUSCULUS`）時會引發 `ValueError`。
- **不支援微調**：本版本不支援在私人訓練資料集上進行微調；請使用 `cell_conditioning`，在不重新訓練的情況下適應未見的人類細胞狀態。
- **輸入梯度（`predict_interval_gradients`）**：在自行部署的端點上預設為停用，以縮短啟動時間並減少記憶體用量。請在部署時設定容器環境變數 `ENABLE_INPUT_GRADIENTS=true` 以啟用輸入梯度。

## 科學參考資料目錄

下表列出 AlphaGenome 2 的主要參考資料、文獻與資源：

| 資源類型 | 標題與連結 | 說明 |
|---|---|---|
| 預印本文章 | [AlphaGenome 2 predicts regulatory activity and variant effects across cell states, bioRxiv (November 2026)](https://doi.org/10.64898/2026.11.11.765857) | 科學手稿，詳述 AlphaGenome 2 的條件式架構、表現條件設定、填補與基準測試。 |
| 公告 | [AlphaGenome 2: Deciphering how cells read DNA to better understand disease, Google DeepMind blog (November 2026)](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/) | 發布部落格文章，概述細胞類型特異性變異預測與單細胞條件設定功能。 |
| 總覽中心 | [AlphaGenome, Google DeepMind](https://deepmind.google/science/alphagenome/) | AlphaGenome 2、AlphaGenome Atlas、案例研究與研究工具總覽。 |
| API 文件 | [AlphaGenome documentation](https://www.alphagenomedocs.com) | 技術文件、Python SDK 參考資料、教學課程，以及 [AlphaGenome 1 遷移指南](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。 |
| AlphaGenome 1 論文 | [Advancing regulatory variant effect prediction with AlphaGenome, *Nature* (January 2026)](https://doi.org/10.1038/s41586-025-10014-0) | AlphaGenome 1 模型的同行評審出版物。 |
| AlphaGenome Atlas 預印本 | [AlphaGenome Atlas: in silico mutagenesis of the entire human genome improves prioritization and interpretation of non-coding variants, medRxiv (September 2026)](https://doi.org/10.64898/2026.09.16.26363192) | 手稿，描述涵蓋 90 億個人類變異的全基因組矽內誘變，以及 AlphaGenome Variant Impact（AVI）分數。 |

## 支援與意見回饋

您可以透過下列方式取得 AlphaGenome 2 的文件與支援：

- **API 參考資料與教學課程**：如需完整的 API 結構定義、資料結構與生物學教學課程，請參閱 [AlphaGenome 官方文件](https://www.alphagenomedocs.com)。如要針對您的 Google Cloud 端點執行任何官方教學課程，請如[初始化用戶端](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt#initialize-the-client)所示，將 `dna_client` 初始化步驟替換為 `create_grpc_client(...)` 或 `create_http_client(...)`。
- **基因組學與模型輸出支援**：如有生物學、模型預測與解讀方面的問題，請加入 [AlphaGenome 社群論壇](https://www.alphagenomecommunity.com/)。
- **基礎架構與部署支援**：如有 GPU 配額、端點部署或計費方面的問題，請聯絡您的 Google Cloud 客戶團隊，或向 Cloud Customer Care 開立案件。

## 後續步驟

- 使用 [AlphaGenome 2（MaaS）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt)，在不管理 GPU 的情況下執行無伺服器預測。
- 在 [AlphaGenome 1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt) 中瞭解正式發布的自行部署版本。
