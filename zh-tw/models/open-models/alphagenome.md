---
title: "AlphaGenome"
original_title: "AlphaGenome"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome"
lastmod: "2026-12-04T00:47:31+00:00"
---

> [!IMPORTANT]
> **Important:** AlphaGenome 1 is a research tool and is **not** intended or cleared for clinical diagnostic use.

[Video](https://www.youtube.com/watch?v=Xbvloe13nak) *影片長度：30 分鐘*

[AlphaGenome 1](https://doi.org/10.1038/s41586-025-10014-0) 是
Google DeepMind 開發的深度學習基礎模型，可預測
人類基因組中 DNA 序列的功能性調控效應。透過
以單一鹼基解析度分析最長 100 萬個鹼基對（1 MB）的 DNA 序列，本模型可預測基因變異如何影響 11 種基因組模態的分子與
生物機制：基因表現
（`RNA_SEQ`、`CAGE`、`PROCAP`）、染色質可及性（`ATAC`、`DNASE`）、
組蛋白修飾與轉錄因子結合（`CHIP_HISTONE`、
`CHIP_TF`）、RNA 剪接（`SPLICE_SITES`、`SPLICE_SITE_USAGE`、
`SPLICE_JUNCTIONS`），以及 3D 染色質接觸圖譜（`CONTACT_MAPS`）。

本文件概述 Gemini Enterprise Agent Platform 上的 AlphaGenome 模型系列，
並示範如何部署及查詢 AlphaGenome 1（`alphagenome-004` 與 `alphagenome-003`）。

## 模型版本與服務選項

Gemini Enterprise Agent Platform 同時提供 AlphaGenome 2（Private Preview）與
AlphaGenome 1（GA）：

| Model and serving option | Launch stage | Model ID | Billing model | Documentation |
|---|---|---|---|---|
| **AlphaGenome 2 (MaaS)** | Private Preview | `publishers/google/models/alphagenome2-maas` | 無伺服器，依 Science Token 計費（`us-central1`） | [AlphaGenome 2 (MaaS)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt) |
| **AlphaGenome 2 (Self-deployed)** | Private Preview | `publishers/google/models/alphagenome2` (`alphagenome2-001`) | 按 GPU 小時計收模型授權費，另加運算基礎架構費用 | [AlphaGenome 2 (Self-deployed)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt) |
| **AlphaGenome 1 (Self-deployed)** | General Availability (GA) | `alphagenome-004`（預設，統一 gRPC 與 HTTP）與 `alphagenome-003`（舊版 HTTP） | 付費訂閱，另加運算基礎架構費用 | 請參閱本頁說明 |

AlphaGenome 2 具備更佳的細胞類型特異性、可在 2,799 個人類與 838 個小鼠生物條件下進行模態填補、彈性的上下文視窗（16 KB、100 KB、500 KB 與 1 MB）、DNA 甲基化與單細胞輸出模態，以及動態單細胞 RNA-seq 條件設定。本頁其餘章節說明如何部署及查詢 AlphaGenome 1。

## 硬體與部署需求

由於 AlphaGenome 1 的深層架構與 1 MB 上下文視窗，本
模型有嚴格的硬體與記憶體需求。本節涵蓋
下列主題：

- [支援的 VM 與 GPU 設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt#supported-configurations)
- [支援的加速器與機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt#supported-accelerator-and-machine-types)
- [配額需求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt#quota-requirements)

### 支援的 VM 與 GPU 設定

AlphaGenome 1 至少需要一個節點。你可以使用配備 NVIDIA
A100 或 H100 加速器的機器類型，將模型部署至
Agent Platform 端點。

如果你需要額外容量來處理增加的請求量，你可以
在 Agent Platform 端點上設定自動調度資源，自動新增節點。詳情請參閱[使用
自動調度資源擴展推論節點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling)。

### 支援的加速器與機器類型

從下列提供所需
80 GB GPU 記憶體的支援機器類型中選擇：

- **NVIDIA H100 (80 GB)**：`a3-highgpu-1g`、`a3-highgpu-2g`、`a3-highgpu-4g`、`a3-highgpu-8g`
- **NVIDIA A100 (80 GB)**：`a2-ultragpu-1g`、`a2-ultragpu-2g`、`a2-ultragpu-4g`、`a2-ultragpu-8g`
- **NVIDIA H100 Mega (80 GB)**：`a3-megagpu-8g`

> [!NOTE]
> **注意：** 不支援 40 GB A100 `a2-highgpu` 系列。

詳細規格請參閱[設定推論的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt#machine-types)。

### 配額需求

部署模型之前，請確認你的 Google Cloud 專案在目標區域有
足夠的 GPU 服務配額，涵蓋下列指標：

- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_a100_80gb_gpus`
- `aiplatform.googleapis.com/custom_model_serving_nvidia_h100_mega_gpus`
- `compute.googleapis.com/gpus_per_gpu_family`

## 部署 AlphaGenome 1

AlphaGenome 1 可從
Model Garden 以自行部署模型的形式取得。如需在 Google Cloud 專案中佈建端點
基礎架構並部署模型的詳細操作說明，請參閱[從
Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden)。

Model Garden 為
AlphaGenome 1 提供下列服務版本：

- **`alphagenome-004`（預設，統一 gRPC 與 HTTP）**：從單一容器提供全部七個 `DnaModelService` 方法（`predict_sequence`、`predict_interval`、`predict_variant`、`score_variant`、`score_interval`、`score_ism_variants` 與 `output_metadata`），同時支援通訊埠 `8081` 上的 HTTP/2 gRPC 串流，以及通訊埠 `8080` 上的 HTTP 串流（`streamRawPredict`）：
  - **公開（共用端點）（gRPC）**：在 Model Garden 部署時，於 **Endpoint access** 下選取 **Public (shared endpoint)**，即可透過 gRPC 串流（使用 `dna_client_grpc.create_vertex_client` 的 `PredictionService.StreamDirectRawPredict`）查詢模型。透過 gRPC 呼叫模型會直接傳輸壓縮的二進位 tensor 區塊，沒有 JSON 或 base64 序列化額外負擔，可降低 1 MB 軌跡預測的延遲，並避免在高並行多變異工作負載（例如 in silico 飽和突變，`score_ism_variants`）上發生 HTTP 閘道逾時。
  - **公開（專用端點）（HTTP）**：在 Model Garden 部署時保留預設的 **Public
    (dedicated endpoint)** 選項，即可透過 HTTP 串流（使用 `dna_client_http.create_http_client` 的 `streamRawPredict`）查詢模型，以分塊的二進位 protobuf 負載（`proto_b64`）串流傳輸，不受共用端點 10 MB HTTP 回應大小限制。
  - **Fold 選取**：`alphagenome-004` 上的 gRPC 與 HTTP 用戶端都支援使用 `model_version` 參數選取模型 fold（預設為 `ALL_FOLDS`，或個別 fold `FOLD_0` 至 `FOLD_3`）。
- **`alphagenome-003`（舊版 HTTP）**：透過通訊埠 `8080` 上的 HTTP/1.1 串流（`streamRawPredict`）提供預測，並保留供現有 HTTP 用戶端部署向後相容使用。

## 使用 AlphaGenome 1

你可以使用 Python SDK（在共用端點上透過 gRPC，或在專用
端點上透過 HTTP），以程式化方式與已部署的 AlphaGenome 1 端點互動。

完整的 API 參考、參數定義與詳細結構定義，請參閱
[AlphaGenome 官方文件](https://www.alphagenomedocs.com)。

### 必要條件與驗證

Agent Platform 使用 Identity and Access Management（IAM）管理對
已部署端點的存取。請確認你的執行環境（例如本機
終端機、VM 或 Colaboratory）已使用具備 Agent Platform User
（`roles/aiplatform.user`）IAM 角色的服務帳戶或
使用者憑證完成驗證。

### 使用方式（`alphagenome-004`）

下列範例示範如何使用 Python SDK 查詢已部署的 `alphagenome-004` 端點：

### Python

#### 安裝 SDK

AlphaGenome 1 Cloud SDK（`alphagenome-004`）的 wheel 檔案
可在
[GoogleCloudPlatform GitHub 存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl)取得。
執行下列指令下載並安裝 wheel 檔案：

```bash
# Download the wheel file
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl

# Install the wheel file
pip install alphagenome_cloud_sdk-0.4.2.12-py3-none-any.whl
```

#### 初始化用戶端

查詢模型之前，請先為你已部署的
`alphagenome-004` 端點初始化用戶端。gRPC 用戶端（`GrpcDnaClient`）與
HTTP 用戶端（`HttpDnaClient`）都實作了標準的
`alphagenome.models.dna_model.DnaModel` 介面。

如要透過 gRPC
串流連線至 `alphagenome-004` **共用（標準）端點**，請將你的 Agent Platform 端點資源名稱傳入
`dna_client_grpc.create_vertex_client`：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_grpc

# Specify the standard (shared) endpoint resource name:
endpoint = "projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID"

# Optional: Specify `service_account` for service account impersonation, or
# `model_version` to select a specific fold ("ALL_FOLDS", "FOLD_0", "FOLD_1",
# "FOLD_2", or "FOLD_3").
dna_model = dna_client_grpc.create_vertex_client(
    endpoint=endpoint,
    # service_account="SERVICE_ACCOUNT_EMAIL",
    # model_version=dna_client.ModelVersion.ALL_FOLDS,
)
```

如果你將 `alphagenome-004` 部署至**專用端點**，請使用
`dna_client_http.create_http_client`：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_http

# Create the HTTP client pointing to the dedicated endpoint streamRawPredict URL.
dna_model = dna_client_http.create_http_client(
    vertex_ai_url="https://ENDPOINT_DNS/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:streamRawPredict",
    # service_account="SERVICE_ACCOUNT_EMAIL",
    # model_version=dna_client.ModelVersion.ALL_FOLDS,
)
```

#### 預測 DNA 序列的軌跡

使用 `predict_sequence` 預測原始 DNA 字串的基因組模態：

> [!NOTE]
> **注意：** 序列必須填補至受支援的上下文長度（上限為 1 MB）。

```python
# Pad a synthetic sequence to 1 MB using 'N' for unknown/padding bases
padded_sequence = 'GATTACA'.center(dna_client.SEQUENCE_LENGTH_1MB, 'N')

output = dna_model.predict_sequence(
    sequence=padded_sequence,
    requested_outputs=[
        dna_client.OutputType.CAGE,   # Transcription Start Sites
        dna_client.OutputType.DNASE,  # Chromatin Accessibility
    ],
    ontology_terms=[
        'UBERON:0002048',             # Lung tissue ontology term
    ],
)

# Access prediction values (shape: sequence_length, num_tracks)
dnase_signals = output.dnase.values
dnase_metadata = output.dnase.metadata
```

#### 預測參考基因組區間的軌跡

使用 `predict_interval` 直接從參考基因組的特定
染色體區域預測模態：

```python
from alphagenome.data.genome import Interval

# Define a genomic interval and resize it to the 1 MB context window
interval = Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
    name='CYP2B6',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

output = dna_model.predict_interval(
    interval=interval,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114'],  # Right liver lobe
)
```

#### 預測變異對基因組軌跡的影響

使用 `predict_variant` 在一個區間內生成成對的參考（`reference`）與
突變（`alternate`）軌跡預測：

```python
from alphagenome.data import genome

interval = genome.Interval(
    chromosome='chr19',
    start=41003816,
    end=41005864,
    strand='.',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

variant = genome.Variant(
    chromosome='chr19',
    position=41004840,
    reference_bases='C',
    alternate_bases='T',
)

variant_output = dna_model.predict_variant(
    interval=interval,
    variant=variant,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114'],
)

ref_rna_values = variant_output.reference.rna_seq.values
alt_rna_values = variant_output.alternate.rna_seq.values
```

#### 為變異效應評分

使用 `score_variant` 彙總遺傳變異的預測效應，
比較參考（`REF`）序列與替代（`ALT`）
突變序列：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the genetic variant
variant = genome.Variant(
    chromosome='chr22',
    position=36201698,
    reference_bases='A',
    alternate_bases='C',
)

# Select the recommended variant scoring method for RNA-Seq
variant_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['RNA_SEQ']

# Execute the scoring
variant_scores = dna_model.score_variant(
    interval=variant.reference_interval.resize(dna_client.SEQUENCE_LENGTH_1MB),
    variant=variant,
    variant_scorers=[variant_scorer],
)

# Output is returned as a list of AnnData objects containing raw and quantile scores
print("Scores shape:", variant_scores[0].X.shape)
```

#### 為基因組區間評分

使用 `score_interval` 計算基因組
區域內的基因遮罩區間分數：

```python
from alphagenome.data import genome
from alphagenome.models import interval_scorers

interval = genome.Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
).resize(dna_client.SEQUENCE_LENGTH_1MB)

interval_scorer = interval_scorers.RECOMMENDED_INTERVAL_SCORERS['RNA_SEQ']

interval_scores = dna_model.score_interval(
    interval=interval,
    interval_scorers=[interval_scorer],
)

print("Interval scores shape:", interval_scores[0].X.shape)
```

#### 執行 in silico 飽和突變

使用 `score_ism_variants` 評估目標 `ism_interval` 內所有可能的單核苷酸變異：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the 1 MB sequence context interval and a target 50 bp ISM window
sequence_interval = genome.Interval(
    chromosome='chr19',
    start=41003816,
    end=41005864,
).resize(dna_client.SEQUENCE_LENGTH_1MB)

ism_interval = genome.Interval(
    chromosome='chr19',
    start=41004815,
    end=41004865,
)

dnase_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['DNASE']

ism_scores = dna_model.score_ism_variants(
    interval=sequence_interval,
    ism_interval=ism_interval,
    variant_scorers=[dnase_scorer],
)

print("Number of variants scored:", len(ism_scores))
```

### 使用方式（`alphagenome-003`）

### Python

#### 安裝 SDK

AlphaGenome 1 Cloud SDK 的 Wheel 檔案可在
[GoogleCloudPlatform GitHub 存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl)取得。
你可以執行下列指令下載 Wheel 檔案：

```bash
# Download the whl file using - 
wget -q https://github.com/GoogleCloudPlatform/vertex-ai-samples/raw/main/notebooks/community/alphagenome/whl/alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl

# Install the whl file
pip install alphagenome_cloud_sdk-0.4.2.11-py3-none-any.whl
```

#### 初始化用戶端

使用模型之前，你必須先初始化用戶端：

```python
from alphagenome.models import dna_client
from alphagenome_cloud_sdk.models import dna_client_http

# Create the HTTP client pointing to the Agent Platform endpoint.
# The `service_account` parameter is optional and only required if you are 
# choosing to authenticate via service account impersonation.
dna_model = dna_client_http.create_http_client(
    vertex_ai_url=vertex_ai_url,
    # service_account=service_account  # Uncomment to use service account impersonation
)
```

#### 預測 DNA 序列的軌跡

使用 `predict_sequence` 預測原始 DNA 字串的基因組模態：

> [!NOTE]
> **注意：** 序列必須精確填補至 1 MB。

```python
# Pad a synthetic sequence to 1 MB using 'N' for unknown/padding bases
padded_sequence = 'GATTACA'.center(dna_client.SEQUENCE_LENGTH_1MB, 'N')

output = dna_model.predict_sequence(
    sequence=padded_sequence,
    requested_outputs=[
        dna_client.OutputType.CAGE,   # Transcription Start Sites
        dna_client.OutputType.DNASE,  # Chromatin Accessibility
    ],
    ontology_terms=[
        'UBERON:0002048',             # Lung tissue ontology term
    ]
)

# Access prediction values (shape: sequence_length, num_tracks)
dnase_signals = output.dnase.values
dnase_metadata = output.dnase.metadata
```

#### 預測參考基因組區間的軌跡

使用 `predict_interval` 直接從參考基因組的特定
染色體區域預測模態：

```python
from alphagenome.data.genome import Interval

# Define a genomic interval and resize it to the 1Mb context window
interval = Interval(
    chromosome='chr19',
    start=40991281,
    end=41018398,
    strand='.',
    name='CYP2B6'
).resize(dna_client.SEQUENCE_LENGTH_1MB)

output = dna_model.predict_interval(
    interval=interval,
    requested_outputs=[dna_client.OutputType.RNA_SEQ],
    ontology_terms=['UBERON:0001114']  # Right liver lobe
)
```

#### 為變異效應評分（in silico 突變）

使用 `score_variant` 比較參考（REF）
序列與替代（ALT）突變序列的預測表現：

```python
from alphagenome.data import genome
from alphagenome.models import variant_scorers

# Define the genetic variant
variant = genome.Variant(
    chromosome='chr22',
    position=36201698,
    reference_bases='A',
    alternate_bases='C',
)

# Select the variant scoring method for RNA-Seq
variant_scorer = variant_scorers.RECOMMENDED_VARIANT_SCORERS['RNA_SEQ']

# Execute the scoring
variant_scores = dna_model.score_variant(
    interval=variant.reference_interval.resize(dna_client.SEQUENCE_LENGTH_1MB),
    variant=variant,
    variant_scorers=[variant_scorer],
    fix_negative_strand=True
)

# Output is returned as an AnnData object containing raw and quantile scores
print("Scores shape:", variant_scores[0].X.shape)
```

## 定價

AlphaGenome 1 需要付費訂閱。如需
AlphaGenome 1 定價資訊，請[聯絡 Google Cloud 銷售
專員](https://cloud.google.com/contact)或與你的 Google Cloud
客戶團隊合作。

你需負擔用來託管模型的基礎架構費用，
包括 Agent Platform 端點與部署模型所用的 GPU 執行個體。詳情請參閱 [Agent Platform
定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

## 限制

AlphaGenome 1 有下列限制：

- **僅限研究使用**：AlphaGenome 1 是研究工具，不適用於也不得用於臨床診斷用途。
- **1 MB 脈絡範圍**：單一預測查詢無法捕捉距離超過 1 MB 的基因組交互作用。
- **不支援微調**：AlphaGenome 1 不支援在私人訓練資料集上進行微調。本模型僅供推論使用。

## 科學參考目錄

為支援科學與開發人員社群，下表列出 AlphaGenome 1 的主要參考資料、文獻與資源：

| Resource type | Title and link | Description |
|---|---|---|
| Peer-reviewed paper | [Advancing regulatory variant effect prediction with AlphaGenome, *Nature* (January 2026)](https://doi.org/10.1038/s41586-025-10014-0) | 詳細說明本模型架構、評估與效能基準的主要科學出版品。 |
| Pre-print article | [AlphaGenome: advancing regulatory variant effect prediction with a unified DNA sequence model, bioRxiv (July 2025)](https://www.biorxiv.org/content/10.1101/2025.06.25.661532v2) | 最初的同行審查前手稿。 |
| Announcement | [AlphaGenome: AI for better understanding the genome, Google DeepMind blog (June 2025)](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/) | 概述本模型對基因組學影響的高層次發布部落格文章。 |
| API documentation | [AlphaGenome documentation](https://www.alphagenomedocs.com) | Python SDK 與 HTTP API 結構定義的技術文件。 |
| Video walkthrough | [AlphaGenome: AI for better understanding the genome](https://www.youtube.com/watch?v=Xbvloe13nak) | 概述模型功能與基本互動流程的影片導覽。*（影片長度：30 分鐘）* |
| Quickstart notebook | [AlphaGenome 1 quickstart Colab notebook](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/alphagenome/cloudai_alphagenome_vai_quickstart.ipynb) | 提供 SDK 初始化與變異效應評分可執行範例的筆記本。 |

## 支援與意見回饋

你可以透過下列方式取得 AlphaGenome 1 的支援：

- **基因組科學與模型輸出支援**：如需討論生物學、模型預測或可解釋性，或與 Google DeepMind 交流，請加入位於 [alphagenomecommunity.com](https://alphagenomecommunity.com) 的公開 AlphaGenome 社群論壇。
- **基礎架構與平台支援**：如有 Google Cloud 配額、加速器、用戶端程式庫問題或帳單方面的疑問，請聯絡你的 Google Cloud 客戶團隊，或向 Cloud Customer Care 提出案件。

## 後續步驟

- 使用 [AlphaGenome 2 (MaaS)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-maas.md.txt) 執行無伺服器預測。
- 使用 [AlphaGenome 2 (Self-deployed)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome-2-self-deployed.md.txt) 部署專用 GPU 端點。
