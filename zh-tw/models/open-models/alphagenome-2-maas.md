---
title: "AlphaGenome 2（MaaS）"
original_title: "AlphaGenome 2 MaaS"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas"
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

使用 **AlphaGenome 2 代管模型即服務（MaaS）**
（`google/alphagenome2-maas`），您可以直接透過 Gemini Enterprise Agent Platform 上由 Google 代管的無伺服器端點，執行線上序列、區間、變異、
矽內突變誘發（ISM）與單細胞條件預測。您無須
佈建 GPU 或管理端點，用量會依需求按 **Science Token** 計費。

> [!NOTE]
> **注意：**如需在自己的 Google Cloud 專案中使用專屬的自行管理 GPU 容量，或在 `us-central1` 以外部署，請參閱 [AlphaGenome 2（自行部署）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt)。

## 主要功能

AlphaGenome 2 MaaS 提供下列功能：

- **零基礎架構無伺服器推論**：直接從您的 Google Cloud 專案，透過 HTTPS（`us-central1`）呼叫 Google 代管的 H100 基礎架構，內建身分識別與存取權管理（IAM）驗證，並相容於 VPC Service Controls（`restricted.googleapis.com`）。
- **零資料保留（ZDR）**：序列、變異與單細胞酬載會在記憶體中短暫處理，以完成您的預測請求，不會記錄、不會以靜態形式保存，也不會用於模型訓練。
- **多模態與多物種預測**：預測 14 種基因組模態的調控活性：基因表現（`RNA_SEQ`、`CAGE`）、染色質可及性（`ATAC`、`DNASE`）、組蛋白修飾與轉錄因子結合（`CHIP_HISTONE`、`CHIP_TF`）、DNA 甲基化（`METHYLATION`）、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、`SPLICE_JUNCTIONS`）、3D 染色質接觸圖譜（`CONTACT_MAPS`），以及單細胞模態（`SC_ATAC`、`SC_GENE_EXPRESSION` 與 `SC_GENE_EXPRESSION_DENOISED`，後者需要 `cell_conditioning`），涵蓋人類（`GRCh38`／`Organism.HOMO_SAPIENS`）與小鼠（`GRCm38`／`Organism.MUS_MUSCULUS`）。
- **彈性上下文視窗，最長可達 1 MB**：支援下列 DNA 序列長度：16 KB（`16,384 bp`）、100 KB（`131,072 bp`）、500 KB（`524,288 bp`）與 1 MB（`1,048,576 bp`）。
- **單細胞條件設定與細胞狀態編碼器**：
  - 傳入 `cell_conditioning`，即可根據自訂的單細胞 RNA-seq 計數矩陣（`anndata.AnnData`，含原始整數 UMI 計數與 Ensembl `ENSG...` 基因 ID），對 DNA 序列與變異預測進行條件設定。
  - 使用 `dna_model.encode_cells(adata)` 擷取潛在單細胞嵌入向量（`CELL_EMBEDDINGS`）。
- **模型摺疊選擇**：查詢完整的後訓練集成（`ModelVersion.ALL_FOLDS`，預設值）或交叉驗證摺疊 1（`ModelVersion.FOLD_1`）。將 `ModelVersion.FOLD_1` 與 `encode_cells` 或 `cell_conditioning` 搭配使用時，細胞編碼器會遮蔽摺疊 1 訓練區間以外的基因。
- **內建 Science Token 用量追蹤**：`MaasDnaClient` 會透過 `dna_model.last_usage_metadata` 與 `dna_model.total_usage_metadata`，自動記錄每個請求與累計工作階段的 token 用量。

### 與 AlphaGenome 1 的差異

與 [AlphaGenome 1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt) 相比，AlphaGenome 2 帶來下列變更：

- **每次呼叫都需要條件**：每次預測與評分呼叫都需要參考條件（`condition=`）或人類單細胞表現條件設定（`cell_conditioning=`），每次呼叫評估一個條件。
- **細胞類型特異性條件設定與填補**：使用 `supported_conditions()`，查詢涵蓋 2,799 種人類（`Organism.HOMO_SAPIENS`）與 838 種小鼠（`Organism.MUS_MUSCULUS`）參考本體條件的已觀測與填補軌跡。每個輸出軌跡都帶有 `imputation_mode` 標籤（`observed`、`imputed_supported` 或 `imputed_exploratory`）。
- **無須微調的表現條件設定**：透過 `cell_conditioning` 傳入您自己的人類單細胞 RNA-seq 計數矩陣（`anndata.AnnData`），即可預測未見細胞狀態下的調控活性與變異效應，或使用 `encode_cells` 擷取潛在嵌入向量。
- **更新的模態與變異分數**：新增 `METHYLATION`、`SC_ATAC`、`SC_GENE_EXPRESSION` 與 `SC_GENE_EXPRESSION_DENOISED`，並移除 `PROCAP`（轉錄起始位點活性請改用 `CAGE`）。`SPLICE_SITES` 依條件而異，每個條件有五個通道；`CONTACT_MAPS` 的數值無法直接與 AlphaGenome 1 比較；變異評分器僅傳回 `raw_score`（沒有 `quantile_score` 欄）。如需完整的移植詳細資訊，請參閱[從 AlphaGenome 1 遷移](https://www.alphagenomedocs.com/user_guides/ag1_vs_ag2.html)。

## 服務設定、區域與配額

下表列出 AlphaGenome 2 MaaS 的服務設定、區域可用性、IAM 需求與配額指標：

| 屬性 | 值 |
|---|---|
| **發佈商模型 ID** | `publishers/google/models/alphagenome2-maas` |
| **支援的區域** | `us-central1` |
| **API 端點** | `https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/endpoints/google/science/inference` |
| **必要的 IAM 角色** | 消費者專案上的 Agent Platform User（`roles/aiplatform.user`，授予 `aiplatform.endpoints.predict`） |
| **速率配額指標** | `aiplatform.googleapis.com/online_prediction_requests_per_base_model`（`base_model=alphagenome2-maas`，每個消費者專案預設 100 QPM） |
| **上下文長度上限** | 序列長度最長可達 1 MB（`1,048,576 bp`） |

每個 10 bp ISM 區塊、批次項目與 `encode_cells` 批次（最多 256 個細胞）都會計為一次請求，計入每個專案的 QPM 配額。Cloud SDK 會以指數退避自動重試 HTTP `429` 回應。

## 開始使用

若要查詢 AlphaGenome 2 MaaS，請設定驗證、安裝 Python SDK，並初始化 `MaasDnaClient`。

### 必要條件與驗證

查詢 AlphaGenome 2 MaaS 之前，請完成下列步驟：

1. **啟用 Agent Platform API**（`aiplatform.googleapis.com`），在您的消費者專案上啟用：

   ```bash
   gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID
   ```
2. **IAM 權限與應用程式預設憑證**：

   - 將 Agent Platform User（`roles/aiplatform.user`）角色授予您的使用者帳戶或服務帳戶，套用至 `<var>PROJECT_ID</var>`。如果您使用服務帳戶模擬（`service_account=...`），您的呼叫者憑證還需要在目標服務帳戶上具備 Service Account Token Creator（`roles/iam.serviceAccountTokenCreator`）角色。
   - 在您的本機終端機、VM、Gemini Enterprise Agent Platform Workbench 或 Colab Enterprise 環境中，為應用程式預設憑證（ADC）完成驗證：

     ```bash
     gcloud auth application-default login
     ```

### 安裝 Python SDK

AlphaGenome 2 Cloud SDK（`v0.1.4`）的 wheel 檔案位於
[GoogleCloudPlatform GitHub 存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl)。
請在 Python 3.11 以上版本的虛擬環境中下載並安裝 wheel 檔案（同時也會安裝 `alphagenome>=2.0.0` 與必要的相依性）：

```bash
# Download the AlphaGenome 2 Cloud SDK wheel file
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl

# Install the wheel file and runtime dependencies
pip install alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl
```

### 初始化 MaaS 用戶端

請傳入您的 Google Cloud `<var>PROJECT_ID</var>` 與 `location="us-central1"`，初始化 `MaasDnaClient`。`MaasDnaClient` 實作了標準的 AlphaGenome 2 `DnaModel` 介面：

```python
import alphagenomev2_cloud_sdk

# Replace PROJECT_ID with your Google Cloud project ID.
dna_model = alphagenomev2_cloud_sdk.create_maas_client(
    project="PROJECT_ID",
    location="us-central1",
    # service_account="SERVICE_ACCOUNT_EMAIL",  # Optional: SA impersonation
    model_version=alphagenomev2_cloud_sdk.ModelVersion.ALL_FOLDS,  # Or ModelVersion.FOLD_1
)
```

請替換下列項目：

- `<var>PROJECT_ID</var>`：您的 Google Cloud 專案 ID。
- `<var>SERVICE_ACCOUNT_EMAIL</var>`：選用：要模擬的服務帳戶電子郵件地址。

## 範例與教學課程

由於 `dna_model` 實作了標準的 AlphaGenome 2 `DnaModel` 介面（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants`、`encode_cells`、`supported_conditions` 與 `observed_metadata`），您可以直接透過 AlphaGenome 2 MaaS，執行
[Google DeepMind 官方 AlphaGenome 說明文件](https://www.alphagenomedocs.com)
中的範例、教學課程與生物學工作流程（`predict_interval_gradients` 不適用於代管 MaaS）：

1. 依照[安裝 Python SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt#install-the-python-sdk)所述，安裝 `alphagenomev2_cloud_sdk-0.1.4-py3-none-any.whl`。
2. 將範例中的 `dna_client.create(...)` 用戶端初始化步驟，替換為 `dna_model = alphagenomev2_cloud_sdk.create_maas_client(project="PROJECT_ID", location="us-central1")`，如[初始化 MaaS 用戶端](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt#initialize-the-maas-client)所述。
3. 執行所有下游預測、變異評分、矽內突變誘發、單細胞條件設定（`cell_conditioning`）與視覺化程式碼，無須變更。

## Science Token 計量與用量追蹤

AlphaGenome 2 MaaS 會依據 **AlphaGenome2 - Science Tokens** SKU（`CF73-DCB1-B1E7`，指標
`com.googleapis/services/aiplatform/Publisher/prediction/input_tokens`）計量用量，並向您的消費者 Google Cloud 專案收費。

### Science Token 計算

對於 DNA 預測與評分呼叫（`predict_sequence`、`predict_interval`、`predict_variant`、`score_interval` 與 `score_variant`），Science Token 是依據輸入 DNA 上下文長度，按每個請求執行個體計算（**1 Science Token = 1,000 個輸入鹼基對**，使用 `ceil(base_pairs / 1,000)` 無條件進位），與請求的輸出模態數量無關。由於每次呼叫只評估一個條件，查詢多個條件時，每個條件會分別計費（例如，以 1 MB 評分 50 個條件會消耗 52,450 個 Science Token）：

| 輸入序列上下文視窗 | 鹼基對 | Science Token（`inputTokenCount`） |
|---|---|---|
| `SEQUENCE_LENGTH_16KB` | `16,384 bp` | **17** |
| `SEQUENCE_LENGTH_100KB` | `131,072 bp` | **132** |
| `SEQUENCE_LENGTH_500KB` | `524,288 bp` | **525** |
| `SEQUENCE_LENGTH_1MB` | `1,048,576 bp` | **1,049** |

> [!NOTE]
> **注意：**由於 `score_ism_variants` 會在用戶端將 `ism_interval` 拆分為 10 bp 區塊（`MAX_ISM_INTERVAL_WIDTH = 10`），並針對每個區塊傳送個別請求，因此每個 10 bp 區塊都會按完整的 `interval` 上下文視窗計費（`ceil(base_pairs / 1,000)` 個 Science Token），並計為 1 次 QPM 請求。例如，在 1 MB 上下文視窗內為 50 bp 的 `ism_interval` 評分，會傳送 5 個請求，並消耗 5 x 1,049 = 5,245 個 Science Token。

中繼資料與輔助操作（`supported_conditions()`、`observed_metadata()` 與 `encode_cells()`）不會消耗 DNA Science Token。

### 在 Python 中查看 token 用量

`MaasDnaClient` 會自動擷取 MaaS 端點在每個請求中傳回的 `usageMetadata` 信封。`last_usage_metadata` 僅反映最近一次 HTTP 請求；對於會發出多個請求的呼叫（例如 `score_ism_variants` 或批次方法），請先呼叫 `reset_usage_metadata()`，再讀取 `total_usage_metadata`：

```python
# Inspect token consumption from the most recent HTTP request
print("Last HTTP request token usage:", dna_model.last_usage_metadata)
# Example for 1 MB: {'inputTokenCount': 1049, 'outputTokenCount': 0}

# Inspect cumulative token consumption across the client session
print("Cumulative session token usage:", dna_model.total_usage_metadata)

# Reset cumulative session counters at any time
dna_model.reset_usage_metadata()
```

如需商業定價詳細資訊，請[聯絡 Google Cloud 銷售專員](https://cloud.google.com/contact)，或與您的 Google Cloud 客戶團隊合作。

## 限制

AlphaGenome 2 MaaS 有下列限制：

- **僅限研究用途**：AlphaGenome 2 是研究工具，並非供臨床診斷使用，也未取得臨床診斷用途的核准。
- **1 MB 上下文範圍與序列字母**：單一預測查詢無法擷取跨越超過 1 MB（`1,048,576 bp`）的長距離基因組交互作用。輸入序列僅接受 `A`、`C`、`G`、`T` 與 `N` 字元。
- **單細胞條件設定範圍與批次上限**：動態單細胞條件設定（`cell_conditioning`）與細胞編碼（`encode_cells`）僅支援人類（`Organism.HOMO_SAPIENS`）資料，且不會跨資料集執行批次效應校正。將 `cell_conditioning=adata` 傳入預測或變異評分方法時，會強制執行 256 個細胞的硬性上限（`MAX_CONDITIONING_CELLS = 256`），且不會自動分批處理。傳入超過 256 個細胞會引發 `ValueError`；請使用 `alphagenome.models.v2` 中的 `gene_counts_condition.subsample(adata, n_cells=256, label_key=...)`，對較大的族群進行子取樣。相較之下，`dna_model.encode_cells(adata)` 會自動將較大的 `AnnData` 輸入分批為多個平行請求，每個請求最多 256 個細胞。
- **變異評分器上限**：每次 `score_variant` 呼叫最多接受 23 個評分器（`MAX_VARIANT_SCORERS_PER_REQUEST = 23`）。`PolyadenylationScorer`（`RECOMMENDED_VARIANT_SCORERS["POLYADENYLATION"]`）僅支援人類（`Organism.HOMO_SAPIENS`），用於小鼠（`Organism.MUS_MUSCULUS`）時會引發 `ValueError`。
- **不支援微調或輸入梯度**：不支援在私人訓練資料集上進行微調；請使用 `cell_conditioning`，在不重新訓練的情況下適應未見的人類細胞狀態。代管 MaaS 不支援 `predict_interval_gradients`。
- **線上無狀態推論**：AlphaGenome 2 MaaS 僅限於無狀態線上推論（每個 HTTP 請求處理 1 個 DNA 序列、區間或變異執行個體，批次呼叫會由用戶端 SDK 自動平行處理；不使用客戶的 Cloud Storage 值區 I/O）。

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

您可以透過下列方式，取得 AlphaGenome 2 MaaS 的說明文件與支援：

- **API 參考資料與教學課程**：請參閱[官方 AlphaGenome 說明文件](https://www.alphagenomedocs.com)，取得完整的 API 結構描述、資料結構與生物學教學課程。若要透過 AlphaGenome 2 MaaS 執行任何官方教學課程，請將 `dna_client` 初始化步驟替換為 `create_maas_client(project="PROJECT_ID", location="us-central1")`，如[初始化 MaaS 用戶端](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt#initialize-the-maas-client)所述。
- **基因組科學與模型輸出支援**：加入 [AlphaGenome Community Forum](https://www.alphagenomecommunity.com/)，詢問有關生物學、模型預測與解讀的問題。
- **平台與配額支援**：如有 QPM 速率配額（`alphagenome2-maas`）或 Science Token 計費方面的問題，請聯絡您的 Google Cloud 客戶團隊，或向 Cloud Customer Care 提出案件。

## 後續步驟

- 使用 [AlphaGenome 2（自行部署）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt) 部署專屬 GPU 端點。
- 在 [AlphaGenome 1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt) 中瞭解 GA 自行部署版本。
