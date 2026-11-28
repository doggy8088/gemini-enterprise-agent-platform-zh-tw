---
title: "AlphaFold 3"
original_title: "AlphaFold 3"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!IMPORTANT]
> **Important:** AlphaFold 3 is a research tool and is **not** intended or cleared for clinical diagnostic use.

[AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) 是由 Google DeepMind 與 Isomorphic Labs 開發的深度
學習模型。它旨在
預測蛋白質、DNA、RNA、配體與
離子的 3D 結構與交互作用。本文件說明如何使用 Gemini Enterprise Agent Platform 上的 Model Garden 部署及使用 AlphaFold 3 模型。

> [!IMPORTANT]
> **Important:** AlphaFold 3 is generally available (GA), but access is restricted to an allowlist. To get commercial access for AlphaFold 3, complete the [request
> form](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/alphafold3-request) and work with your Google Cloud account team to get a commercial subscription and be added to the allowlist. For [non-commercial academic
> research](https://github.com/google-deepmind/alphafold3/blob/main/WEIGHTS_TERMS_OF_USE.md), you can access the weights directly on [GitHub](https://github.com/google-deepmind/alphafold3).

## 主要功能

在 Agent Platform 上部署 AlphaFold 3 可提供
進階研究與開發（R\&D）及商業
藥物探索工作流程所需的下列功能：

- **商業使用**：Model Garden 上的 AlphaFold 3 可供
  商業使用。

- **任意自訂配體**：AlphaFold 3 支援蛋白質、DNA 與 RNA 的統一
  共同折疊，並可搭配使用
  SMILES 字串或 CIF Chemical Component Dictionary（CCD）代碼定義的自訂配體。

- **工作流程彈性**：Model Garden 上的 AlphaFold 3
  支援完整的端對端折疊管線（結合資料庫搜尋與
  模型預測），或僅推論模式，你可以提供
  預先計算的 MSA 比對，以最佳化執行時間與 GPU 使用率。

## 注意事項

評估 AlphaFold 3 用於工作負載時，請留意下列限制：

- **並行**：AlphaFold 3 端點的並行限制為
  每個節點一個。如需更高的並行，端點可擴展至多個
  節點。如果在另一個預測正在執行時傳送預測請求，
  且請求數量超過節點數量，端點會以 `HTTP 429 Too Many
  Requests` 錯誤拒絕新請求。

- **Token 限制**：Agent Platform
  端點上的最長預測時間為 60 分鐘。由於 MSA 搜尋的額外負擔不一，
  A3 GPU 上支援的最大
  序列大小約為 4,500 個生物 token
  （例如胺基酸、核苷酸或配體原子）的額外負擔。提供
  預先計算的比對可略過 MSA 搜尋執行，進而
  實現複雜折疊，最高可達約 5,400 個 token 的硬體上限。

- **負載限制**：標準預測 REST 請求有 8 MB 的大小
  限制。如果你使用僅推論模式，大型預先計算比對
  （`.a3m` 檔案）必須使用 Cloud Storage URI 參照，而不是
  嵌入為內嵌字串，以避免負載遭到拒絕。

- **網路設定**：由於預測是長時間執行的作業，
  可能需要最多 60 分鐘才能完成，你應該只使用 Private Service Connect（PSC）部署
  端點，以略過 10 分鐘的標準
  端點逾時限制。

## 部署操作說明

本節詳述如何將 AlphaFold 3 部署至 Agent Platform 在 Google Cloud 專案中提供的端點。

### 事前準備

部署 AlphaFold 3 之前，你必須：

- 申請模型存取權。
- 取得 GPU 資源。
- 設定所需的 Identity and Access Management（IAM）權限：
  - 建立具備 **Agent Platform Administrator** IAM 角色的服務帳戶。
  - 確認你的 IAM 主體具備 `roles/iam.serviceAccountCreator` 角色，可在部署模型時代行服務帳戶。
- 驗證你的資源配額。

### 資源需求

AlphaFold 3 需要一台 `a3-highgpu-1g` 虛擬機器（VM）。

部署之前，請確認你的 Google Cloud 專案在
目標部署區域有足夠的配額，涵蓋下列資源：

- **加速器**：至少一個 `a3-highgpu-1g` 機器類型。

- **本機 SSD**：A3 VM 佈建有 750 GB 的本機 SSD 空間。這
  是持久快取參考序列資料庫（UniProt、
  MGnify、Rfam）所需，讓基因資料庫搜尋
  （Jackhmmer/Nhmmer）在所有預測請求中都能低延遲讀取。

### Cloud Storage 值區

AlphaFold 3 需要一個 Cloud Storage 值區來儲存任何
提供的 MSA 檔案，並匯出完整的預測輸出。為避免跨區域
傳輸，建議你使用與端點位於相同區域的 Cloud Storage 值區，
或使用多區域值區。

### Identity and Access Management 角色

在參與的身分之間設定下列角色：

- **模型部署者（也稱為 IT 管理員）**：部署
  模型的身分需要 `roles/aiplatform.admin` 權限，才能建立端點
  並管理部署。

- **服務身分**：執行推論時，AlphaFold 3
  端點會使用
  租戶專案服務帳戶，將輸出結構直接寫入 Cloud Storage。
  對應的服務帳戶
  需要目標 Cloud Storage
  值區的 `roles/storage.objectUser`。

- **模型使用者**：啟動預測的帳戶需要下列權限：

  - **`roles/aiplatform.user`**：向端點傳送預測請求。
  - **`roles/storage.objectUser`**：存取 Cloud Storage 值區中的預測輸出。

### 部署 AlphaFold 3

使用 Agent Platform SDK 以程式化方式部署 AlphaFold 3，可部署為
Google Cloud 專用端點，或
僅部署為 Private Service Connect 端點。端點可能需要 10 到 15 分鐘
才能準備好進行推論，視你的 GPU 可用性而定。

> [!IMPORTANT]
> **Important:** We recommend that you deploy the model programmatically and explicitly update the inference timeout to 3,600 seconds. If you use the Google Cloud console to deploy the model, then the Google Cloud console enforces a strict 600-second inference timeout. You can resolve this by programmatically extending the inference timeout to 3,600 seconds.

以下是一個範例 Python 程式碼片段，示範如何在 Google Cloud 專案中部署模型，
包括延長推論逾時：

```python
import google.auth
from google.auth.transport.requests import AuthorizedSession
import vertexai
from vertexai import model_garden

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "us-west1"
MODEL_ID = "google/alphafold3@v3_0_4"
MACHINE_TYPE = "a3-highgpu-1g"

vertexai.init(project=PROJECT_ID, location=LOCATION)

# 1. Deploy Model Garden OpenModel to Dedicated Endpoint
af3_model = model_garden.OpenModel(MODEL_ID)
endpoint = af3_model.deploy(
    endpoint_display_name="af3-dedicated-ep",
    model_display_name="af3-on-mg",
    machine_type=MACHINE_TYPE,
    accelerator_type="NVIDIA_H100_80GB",
    accelerator_count=1,
    reservation_affinity_type="ANY_RESERVATION",
    use_dedicated_endpoint=True,
    accept_eula=True,
    min_replica_count=1,
    max_replica_count=1,
    serving_container_deployment_timeout=3600,
)

# 2. Update inference timeout to 3,600 seconds
credentials, _ = google.auth.default(
    scopes=["https://www.googleapis.com/auth/cloud-platform"]
)
session = AuthorizedSession(credentials)
url = f"https://{LOCATION}-aiplatform.googleapis.com/v1/{endpoint.resource_name}:update"
payload = {
    "endpoint": {
        "name": endpoint.resource_name,
        "clientConnectionConfig": {
            "inferenceTimeout": {
                "seconds": 3600
            }
        }
    }
}
response = session.post(url, json=payload)
response.raise_for_status()
print(f"Endpoint Resource Name: {endpoint.resource_name}")

```

## API 參考

本節說明端點位置、URL 格式、路徑參數與
請求負載結構定義。

### HTTP 請求

```console
POST https://HOST/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID:predict
```

請替換下列內容：

- `HOST`：服務端點主機。這取決於
  部署類型是專用公開端點，還是使用
  Private Service Connect。

- `PROJECT_ID`：託管已部署
  端點的 Google Cloud 專案 ID。

- `LOCATION`：部署端點的 Google Cloud
  區域（例如 `us-central1`）。

- `ENDPOINT_ID`：已部署的
  Agent Platform 端點的唯一識別碼。

### 請求主體

請求主體包含具有下列 JSON 結構的資料：

```json
{
  "instances": [
    {
      # The AlphaFold 3 input JSON - see the input documentation at
      # https://github.com/google-deepmind/alphafold3/blob/main/docs/input.md
    }
  ],
  "parameters": {
    "output_dir": "string",
    "dry_run": boolean,
    "run_data_pipeline": boolean,
    "force_output_dir": boolean,
    "resolve_msa_overlaps": boolean,
    "max_template_date": "string",
    "conformer_max_iterations": integer,
    "fix_standalone_glycans": boolean,
    "flash_attention_implementation": "string",
    "num_recycles": integer,
    "num_diffusion_samples": integer,
    "save_embeddings": boolean,
    "save_distogram": boolean,
    "compress_large_output_files": boolean,
    "num_seeds": integer
  }
}
```

### 頂層請求欄位

| Field | Type | Description |
|---|---|---|
| `instances` | `array` | **必填。** 要預測的生物序列設定清單。此清單必須包含**恰好一個**元素。傳入零個或多個元素會導致 `HTTP 422 Unprocessable Entity` 錯誤。`instances` 主體應依 [AlphaFold 3 文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/input.md)中發布的規格指定輸入。 |
| `parameters` | `object` | **選用。** 包含[執行參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#execution-parameters)的物件，用來設定預測執行（例如 `dry_run`、`output_dir`）。 |

### 參數

設定 AlphaFold 3 執行的執行旗標。

| Field | Type | Default value | Description |
|---|---|---|---|
| `dry_run` | `boolean` | `false` | **選用。** 若為 `true`，API 會執行請求驗證，但略過模型執行並立即傳回空回應。適用於連線與語法檢查。 |
| `run_data_pipeline` | `boolean` | `true` | **選用。** 若為 `true`，執行完整管線（MSA 搜尋與推論）。若為 `false`，僅執行推論（略過資料庫搜尋；需要預先計算的 MSA）。詳情請參閱 [GitHub 上的文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/performance.md)。 |
| `output_dir` | `string` | `null` | **選用。** 成功執行後，上傳完整原始輸出檔案（包括 CIF 結構、PAE 與排名 CSV）的 Cloud Storage URI（例如 `gs://bucket/path`）。 |
| `force_output_dir` | `boolean` | `false` | **選用。** 若為 `true`，允許覆寫指定 `output_dir` 中的現有檔案。若為 `false`，若 Cloud Storage 路徑不是空的，API 會立即傳回 `HTTP 400 Bad Request` 錯誤，以防止資料意外遺失。 |
| `resolve_msa_overlaps` | `boolean` | `true` | **選用。** 是否針對配對 MSA 對未配對 MSA 進行去重。最佳做法請參閱 [GitHub AlphaFold 3 文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/input.md#msa-pairing)中的指南。 |
| `max_template_date` | `string` | `null` | **選用。** 要考量的最晚範本發布日期，格式為 `YYYY-MM-DD`（例如 `"2024-05-15"`）。格式不正確時，驗證會以 `HTTP 422` 錯誤失敗。 |
| `conformer_max_iterations` | `integer` | `null` | **選用。** 覆寫 RDKit 構象異構物搜尋要執行的最大迭代次數。必須是非負整數（大於或等於零）。負值時，驗證會以 `HTTP 422` 錯誤失敗。 |
| `fix_standalone_glycans` | `boolean` | `false` | **選用。** 啟用獨立聚醣位置修正。 |
| `flash_attention_implementation` | `string` | `null` | **選用。** 要使用的 Flash attention 後端實作。允許值為 `"triton"`、`"cudnn"`、`"xla"`。 |
| `num_recycles` | `integer` | `10` | **選用。** 推論期間要使用的回收迭代次數。必須是正整數（大於零）。取捨請參閱[最佳做法一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#best-practices)。 |
| `num_diffusion_samples` | `integer` | `5` | **選用。** 要生成的擴散樣本數量。必須是正整數（大於零）。取捨請參閱[最佳做法一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#best-practices)。 |
| `save_embeddings` | `boolean` | `false` | **選用。** 是否將最終 trunk 的 single 與 pair embeddings 儲存在 `output_dir` 位置。若為 `true`，embeddings 會以 `.npz` 檔案寫入名為 `seed-{SEED}_embeddings/` 的子資料夾（例如 `outputs_config_job_seed-50_embeddings.npz`）。 |
| `save_distogram` | `boolean` | `false` | **選用。** 是否將最終預測的 distogram 儲存在 `output_dir` 位置。若為 `true`，embeddings 會以 `.npz` 檔案寫入名為 `seed-{SEED}_embeddings/` 的子資料夾（例如 `outputs_config_job_seed-50_embeddings.npz`）。 |
| `compress_large_output_files` | `boolean` | `false` | **選用。** 若為 `true`，使用 zstandard 壓縮大型輸出檔案（mmCIF 結構與 confidences JSON）。這會輸出副檔名為 `.cif.zst` 與 `.json.zst` 的檔案，而不是 `.cif` 與 `.json`。小型檔案（例如 `ranking_scores.csv`）維持未壓縮。 |
| `num_seeds` | `integer` | `null` | **選用。** 推論要使用的隨機種子數量。一般而言，你應該在 `instances.modelSeeds` 欄位內設定種子，以確保可重現性。取捨請參閱[最佳做法一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#best-practices)。 |

> [!NOTE]
> **Note:** When specifying `output_dir`, ensure that the Agent Platform Service Agent (`service-PROJECT_ID@gcp-sa-aiplatform.iam.gserviceaccount.com)` has the `roles/storage.objectUser` role to access the Cloud Storage bucket. Without this role binding, prediction uploads to Cloud Storage fail with an `HTTP
> 403` error.

### 回應（輸出）

本節說明 API 回應在成功
執行後傳回的欄位。

### 回應主體

成功執行後，端點會以標準 Agent Platform 線上預測結構定義格式傳回回應：

```json
{
  "deployedModelId": "string",
  "model": "string",
  "modelDisplayName": "string",
  "modelVersionId": "string",
  "predictions": [
    {
      "structure_cif": "string",
      "plddt": [
        number
      ],
      "pae": [
        [
          number
        ]
      ],
      "summary": {
        "ptm": number,
        "iptm": number,
        "fraction_disordered": number,
        "has_clash": boolean,
        "ranking_score": number,
        "chain_pair_pae_min": [
          [
            number
          ]
        ],
        "chain_pair_iptm": [
          [
            number
          ]
        ],
        "chain_ptm": [
          number
        ],
        "chain_iptm": [
          number
        ],
        "chain_ids": [
          string
        ]
      },
      "output_dir": "string"
    }
  ]
}
```

### 頂層回應欄位

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | `string` | Agent Platform 端點上已部署模型的 ID。 |
| `model` | `string` | 模型的完整資源名稱。 |
| `modelDisplayName` | `string` | 已部署模型的顯示名稱（永遠是 `"alphafold3"`）。 |
| `modelVersionId` | `string` | 已部署模型的版本 ID。 |
| `predictions` | `array` | 預測結果清單。對於 AlphaFold 3，此陣列包含**恰好一個**預測結果物件。 |

### 預測結果詳情（`predictions[]`）

AlphaFold 3 預測端點會傳回 `HTTP 200` JSON 回應，
其中包含 `predictions` 陣列，內含排名第一候選的結構座標與信心
指標。完整的欄位定義與
輸出檔案規格，請參閱官方 [AlphaFold 3
GitHub 文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)。

視請求中是否提供 `parameters.output_dir` 而定，
API 回應中的輸出結構可能有所不同：

- **HTTP 回應中的預測**：內嵌回應會直接在 HTTP JSON 回應負載主體內傳回全域摘要
  指標（`summary`）、3D 結構座標（`structure_cif`）、逐原子
  信心分數（`plddt`）與 2D Predicted Aligned Error 矩陣
  （`pae`）。指定輸出
  目錄時，大型負載欄位（`structure_cif`、`plddt` 與
  `pae`）會從 HTTP 回應負載中省略（null），以防止
  序列化瓶頸。取而代之的是，所有原始模型輸出都會以非同步方式匯出
  至指定的 Cloud Storage 值區。

  > [!NOTE]
  > **Note:** The `pae` matrix scales quadratically with sequence length N. For large sequences or complex assemblies, returning the full N x N PAE matrix inline generates large JSON payloads that cause HTTP serialization delays or trigger gateway payload size errors. For large sequences, `parameters.output_dir` must be specified.

- **儲存在 Cloud Storage 值區的成品**：指定輸出目錄
  （`parameters.output_dir`）時，完整的預測結果
  會上傳至 Cloud Storage。輸出資料夾包含的資料依 [GitHub 上的 AlphaFold 3 文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)中發布的規格。

## 進行預測

Model Garden 部署簡化了端對端預測
管線的執行，包括在單一 API 呼叫中進行資料管線與模型推論。
下圖顯示 AlphaFold 3
預測的高層次架構：

![A flowchart of the AlphaFold 3 pipeline. Stage 1 (Genetic Database
Search Pipeline) uses search engines like Jackhmmer and databases like UniProt
to output MSAs and structural templates. Stage 2 (Structural Model Inference
Pipeline) processes these inputs using the AlphaFold 3 Diffusion
Transformer Neural Network. The resulting 3D mmCIF structures and confidence
scores (pLDDT, PAE, ipTM) are saved to
Cloud Storage.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/alphafold3-1.png)

圖 1. 完整的預測管線

執行預測時，強烈建議直接在參數中提供
Cloud Storage 值區，以匯出完整的原始資料集，
包括逐樣本子目錄、排名資訊清單與原始輸出。如需
所有可設定請求欄位的完整明細，包括多種子取樣、神經回收、擴散軌跡與自訂
共價鍵的參數調整，請參閱 [API 參考一節](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#api-reference)。

啟動長時間執行的折疊工作或批次管線之前，你可以執行
試執行，快速驗證你的驗證、IAM 權限與
端點網路連線。

## 預測選項

視工作流程而定，AlphaFold 3 處理可組織為四種不同的執行模式：

- [試執行模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#dry-run-mode)
- [端對端預測模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#end-to-end-prediction-mode)
- [使用預先計算 MSA 與範本的僅推論模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#inference-only-mode)
- [不使用 MSA 與範本執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#msa-and-template-free-mode)

### 試執行模式

如要在不
啟動預測管線的情況下驗證 API 連線、驗證、網路與 JSON 結構定義，你可以提交在 `parameters` 物件中帶有 `"dry_run":
true` 的請求。端點會執行所有驗證
常式（包括檢查 Cloud Storage 值區寫入權限與
驗證序列字元），但略過執行，立即
傳回空的預測回應。

以下是一個試執行模式的範例 Python 指令碼：

```python
from google.cloud import aiplatform

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "us-west1"
ENDPOINT_ID = "YOUR_ENDPOINT_ID"

# Initialize AI Platform SDK
aiplatform.init(project=PROJECT_ID, location=LOCATION)

# Connect to Dedicated Endpoint
endpoint = aiplatform.Endpoint(ENDPOINT_ID)

# Define prediction payload
instances = [
    {
        "name": "preflight_check",
        "dialect": "alphafold3",
        "version": 4,
        "modelSeeds": [1],
        "sequences": [
            {
                "protein": {
                    "id": "A",
                    "sequence": "PVLSCGEWQL",
                }
            }
        ],
    }
]

parameters = {
    "dry_run": True,
}

# Execute prediction request
response = endpoint.predict(
    instances=instances,
    parameters=parameters
)
print(response.predictions)
```

### 端對端預測模式

如要執行端對端預測，請在單一請求中提交原始生物序列（蛋白質、DNA、
RNA、配體與 PTM）。端點會自動執行
基因資料庫搜尋，緊接著執行模型推論。這
適用於沒有既有比對的折疊工作。

以下是一個端對端預測模式的範例 Python 指令碼：

```python
from google.cloud import aiplatform

# Configuration
PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "us-west1"
ENDPOINT_ID = "YOUR_ENDPOINT_ID"
STORAGE_OUTPUT_DIR = "gs://YOUR_BUCKET_NAME/alphafold_output/"

# Initialize AI Platform SDK
aiplatform.init(project=PROJECT_ID, location=LOCATION)

# Instantiate Endpoint reference
endpoint = aiplatform.Endpoint(ENDPOINT_ID)

# Define Prediction Payload
instances = [
    {
        "name": "e2e_protein_ligand_complex",
        "dialect": "alphafold3",
        "version": 4,
        "modelSeeds": [1],
        "sequences": [
            {
                "protein": {
                    "id": "A",
                    "sequence": "PVLSCGEWQL",
                    "modifications": [
                        {"ptmType": "HY3", "ptmPosition": 1}
                    ],
                }
            },
            {
                "ligand": {
                    "id": "B",
                    "ccdCodes": ["MG"],
                }
            },
        ],
    }
]

parameters = {
    "output_dir": STORAGE_OUTPUT_DIR,
}

# Execute Prediction
response = endpoint.predict(
    instances=instances,
    parameters=parameters
)

print(response.predictions)
```

### 使用預先計算的 MSA 與範本進行僅推論

你可能已經有預先計算的 MSA 與 mmCIF 範本，來自
[先前的執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt#bypass-msa-search)，或在模型
端點之外生成。在這些情況下，只要提供比對與範本，即可完全略過基因資料庫搜尋，
將請求直接導向
結構預測。這也可以大幅縮短推論回應
時間。在下列情況下，建議採用這個路徑：

- 將多個不同的小分子配體對接至單一靜態蛋白質目標時，可重複使用 MSA。
- 以多個隨機種子反覆執行相同的分子序列，以描繪結構彈性。
- 離線針對私人、非公開的基因組資料庫比對序列。
- 最佳化 AlphaFold 3 的 GPU 資源，只專注於結構生成。

以下是一個僅推論模式的範例 Python 指令碼：

```python
from google.cloud import aiplatform

# Configuration
PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "us-west1"
ENDPOINT_ID = "YOUR_ENDPOINT_ID"
STORAGE_OUTPUT_DIR = "gs://YOUR_BUCKET_NAME/af3_results/inference_only"

# Initialize AI Platform SDK
aiplatform.init(project=PROJECT_ID, location=LOCATION)

# Instantiate Endpoint reference
endpoint = aiplatform.Endpoint(ENDPOINT_ID)

# Define Prediction Payload
instances = [
    {
        "name": "inference_protein_ligand_complex",
        "dialect": "alphafold3",
        "version": 4,
        "modelSeeds": [1],
        "sequences": [
            {
                "protein": {
                    "id": "A",
                    "sequence": "PVLSCGEWQL",
                    "modifications": [
                        {"ptmType": "HY3", "ptmPosition": 1}
                    ],
                    "unpairedMsaPath": "gs://YOUR_BUCKET_NAME/path/to/unpaired.a3m",
                    "pairedMsa": "",
                    "templates": [],
                }
            },
            {
                "ligand": {
                    "id": "B",
                    "ccdCodes": ["MG"],
                }
            },
        ],
    }
]

parameters = {
    "run_data_pipeline": False,
    "output_dir": STORAGE_OUTPUT_DIR,
    "force_output_dir": True,
}

# Execute Prediction
response = endpoint.predict(
    instances=instances,
    parameters=parameters
)

print(response.predictions)
```

> [!NOTE]
> **Note:** When specifying `STORAGE_OUTPUT_DIR`, ensure that the Agent Platform Service Agent (`service-PROJECT_ID@gcp-sa-aiplatform.iam.gserviceaccount.com)` has the `roles/storage.objectUser` role to access the Cloud Storage bucket. Without this role binding, prediction uploads to Cloud Storage fail with an `HTTP
> 403` error.

### 不使用 MSA 與範本執行

還有一種選項，可以完全略過基因資料庫搜尋與範本比對。
模型只使用查詢
序列預測 3D 結構，不使用同源序列或共同演化資訊。如要
觸發此模式，請在執行個體中為 MSA 參數 `unpairedMsa` 與
`pairedMsa` 提供空字串，並為 `templates` 提供空清單，同時在參數中將
`run_data_pipeline` 設為 `false`。這適用於
合成或工程化分子設計，或在
缺乏演化脈絡的情況下測試結構預測。

以下是一個不使用 MSA
與範本執行 AlphaFold 3 的範例 Python 指令碼：

```bash
from google.cloud import aiplatform

# Configuration
PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "us-west1"
ENDPOINT_ID = "YOUR_ENDPOINT_ID"
STORAGE_OUTPUT_DIR = "gs://YOUR_BUCKET_NAME/af3_results/inference_only_gcs_job"

# Initialize AI Platform SDK
aiplatform.init(project=PROJECT_ID, location=LOCATION)

# Instantiate Endpoint reference
endpoint = aiplatform.Endpoint(ENDPOINT_ID)

# Define Prediction Payload
instances = [
    {
        "name": "inference_only_gcs_job",
        "dialect": "alphafold3",
        "version": 4,
        "modelSeeds": [1, 2, 3],
        "sequences": [
            {
                "protein": {
                    "id": "A",
                    "sequence": "PVLSCGEWQL",
                    "unpairedMsa": "",
                    "pairedMsa": "",
                    "templates": [],
                }
            }
        ],
    }
]

parameters = {
    "output_dir": STORAGE_OUTPUT_DIR,
    "run_data_pipeline": False,
}

# Execute Prediction
response = endpoint.predict(
    instances=instances,
    parameters=parameters,
    timeout=3600.0,
)

print(response.predictions)
```

詳細規格、實體參數與輸出信心指標，
請參閱 [GitHub 上的 AlphaFold 3
文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)。

## 預測輸出

AlphaFold 3 預測服務提供兩種互補的傳遞
機制來擷取預測輸出。預設情況下，API 回應
會以同步方式內嵌傳回排名第一候選的預測結果。
你也可以選擇指定 Cloud Storage 目錄。

以下一節提供預測輸出的總覽。如需
更多詳情，請參閱 [GitHub 上的 AlphaFold 3
文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)
取得更多詳情。

### 內嵌回應與儲存成品的比較

AlphaFold 3 預測服務支援兩種主要的輸出模式：

- **內嵌回應**：直接在 HTTP REST 回應負載內傳回僅排名第一候選的 3D 結構座標與信心指標。這非常適合快速的互動原型製作或單一序列查詢。
- **儲存成品（Cloud Storage）**：指定輸出目錄會將完整的多樣本資料集匯出至 Cloud Storage。這包括每個生成的隨機種子與擴散樣本的個別座標檔案、信心 JSON、distogram、embeddings 與摘要指標。建議在生產工作負載、描繪構象集合，以及略過請求負載大小限制時使用 Cloud Storage。

以下是一個 Python 範例，示範如何從
Cloud Storage 擷取儲存成品，供下游分析：

```python
from google.cloud import storage

BUCKET_NAME = "your-bucket-name"
JOB_NAME = "my_alphafold_job"
STORAGE_PREFIX = f"af3_results/my_folder/{JOB_NAME}"

# Initialize Cloud Storage client
client = storage.Client(project="your-project-id")
bucket = client.bucket(BUCKET_NAME)

# Download the top-ranked 3D structure and global ranking ledger
bucket.blob(f"{STORAGE_PREFIX}/{JOB_NAME}_model.cif").download_to_filename("model.cif")
bucket.blob(f"{STORAGE_PREFIX}/{JOB_NAME}_ranking_scores.csv").download_to_filename("ranking_scores.csv")
bucket.blob(f"{STORAGE_PREFIX}/{JOB_NAME}_summary_confidences.json").download_to_filename("summary.json")
```

由於 AlphaFold 3 使用生成式擴散模型，每次
預測執行都會在種子與
取樣軌跡之間生成一組候選 3D 結構。評估與比較這些候選執行有助於
在進行詳細結構分析之前解讀預測輸出。

你可以使用三個核心
檔案調查完整的多樣本成品資料集：

- **`ranking_scores.csv`**：主要總帳，列出每個生成的軌跡
  配對及其複合 `ranking_score`。資料列依軌跡
  執行順序儲存（先依種子遞增排序，再依樣本索引遞增排序），而不是
  依分數預先排序。使用者應依 `ranking_score` 遞減排序，以
  識別候選排名。

- **`summary_confidences.json`**：包含排名第一候選的全域品質指標（`pTM`、
  `ipTM`、`has_clash`、`fraction_disordered`）。

- **逐樣本 `summary_confidences.json`**：位於個別的
  `seed-{SEED}_sample-{INDEX}/` 資料夾內，讓你在需要時檢查特定非排名第一候選執行的鏈層級
  pTM 與 ipTM 矩陣。

以下 Python 範例會剖析 `ranking_scores.csv` 與
`summary_confidences.json`，為候選樣本排名並驗證排名第一候選的
品質：

```python
import csv
import json

print("=== Candidate Samples Ledger (ranking_scores.csv) ===")
with open("ranking_scores.csv", "r", newline="", encoding="utf-8") as f:
    rows = sorted(
        csv.DictReader(f), key=lambda x: float(x["ranking_score"]), reverse=True
    )

# Calculate column widths cleanly and readably
headers = list(rows[0].keys())
widths = {}
for col in headers:
    lengths = [len(col)] + [len(r[col]) for r in rows]
    widths[col] = max(lengths)

print("  ".join(col.rjust(widths[col]) for col in headers))
for r in rows:
    print("  ".join(r[col].rjust(widths[col]) for col in headers))

top = rows[0]
print(
    f"\nPromoted Top Candidate: Seed {int(top['seed'])}, Sample"
    f" {int(top['sample'])} (Score: {float(top['ranking_score']):.4f})"
)

print("\n=== Top Candidate Quality Validation (summary.json) ===")
with open("summary.json", "r", encoding="utf-8") as f:
    summary = json.load(f)

clash_str = (
    "DETECTED (FAIL)" if summary.get("has_clash") else "None Detected (PASS)"
)
print("Top Candidate Metrics:")
print(f"  • Ranking Score : {summary.get('ranking_score', 'N/A')}")
print(f"  • Global pTM    : {summary.get('ptm', 'N/A')}")
print(f"  • Interface ipTM: {summary.get('iptm', 'N/A')}")
print(f"  • Steric Clash  : {clash_str}")

```

儲存檔案與 mmCIF 屬性的完整結構定義規格，
請參閱 [GitHub 上的 AlphaFold 3
文件](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)。
另外，請參閱 EMBL-EBI 上的 [How to assess the quality of AlphaFold 3
predictions](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/how-to-assess-the-quality-of-alphafold-3-predictions/)
指南，瞭解如何評估預測的品質。

## 最佳做法

下列各節說明在 Agent Platform 上使用 AlphaFold 3 的最佳做法：

### 降低請求逾時

Agent Platform 上的端點對每個請求強制執行預設最大執行逾時
**60 分鐘**。為確保你的預測成功完成
且不逾時，請遵循下列指南：

- **避免在單一請求中過度取樣**：在單一 API 呼叫中初始化大範圍的種子掃描或過高的反向擴散參數，可能導致執行時間超過 60 分鐘上限。
- **拆解大型掃描**：對於大規模研究，請將種子與參數掃描拆成多個較小的預測負載，並以個別工作提交。這也能利用端點的自動調度資源容量。

### 略過 MSA 搜尋

基因資料庫搜尋管線是
AlphaFold 管線中最耗時的階段。在相同序列上執行反覆預測時
（例如在固定蛋白質目標上執行配體篩選掃描），你
可以完全略過資料庫搜尋，大幅最佳化執行時間：

- **擷取 MSA**：以指定 Cloud Storage 輸出目錄（`output_dir`）執行初始的端對端預測。從輸出 Cloud Storage 值區下載生成的 `{JOB_NAME}_data.json` 檔案。
- **提交僅推論預測**：找到 JSON 檔案內的 `unpairedMsa` 與 `pairedMsa` 欄位。擷取這些 MSA 字串，並使用指向 Cloud Storage URI 的 `unpairedMsaPath` 與 `pairedMsaPath`，傳入後續的預測請求。

或者，你可以在自己的基礎架構上執行 MSA 搜尋，並
在預測請求中輸入預先計算的 MSA 範本。

## 處理低信心執行

當預測輸出產生低信心指標時，與其將其視為
無法復原的預測失敗，你可以嘗試針對性的補救。
最佳化特定參數可讓你探測替代的潛在軌跡。
本節列出在低信心
預測情況下復原的一些方法。

### 使用多種子取樣

AlphaFold 3 從潛在空間中的隨機雜訊初始化 3D 座標生成。當以單一特定種子提交預測時，
擴散軌跡可能與另一個種子走不同的路徑。
傳入種子陣列會強制模型從
不同狀態開始取樣軌跡。

多種子取樣提供兩個關鍵優勢：它可驗證獨立執行之間的結構
一致性，並探測功能性構象
動態。舉例來說，如果全部五個種子都收斂到相同的 3D 座標，
你就可以對全域折疊有高度信心。反之，如果不同的
種子產生不同但高信心的結合姿態，這組集合可能
揭示具有生物意義的構象狀態，例如開啟與
關閉的活性位點環，或替代的域交換二聚體。

### 擴展擴散軌跡

`modelSeeds` 改變潛在空間中的起始雜訊狀態，而
`num_diffusion_samples` 參數（預設 `5`）控制反向擴散過程中每個種子生成的候選 3D
結構數量。對於彈性環區域或淺結合口袋，增加取樣可擴大
每個種子的候選池。當特定環的本機
信心分數下降（pLDDT \< 70），而整體域
折疊仍有信心（pTM \> 0.80）時，這特別有效。這可能有助於發現
在初始執行中會被遺漏的高信心
候選結構。

### 增加回收迭代次數

在擴散模組生成 3D 座標之前，AlphaFold 3
會處理序列與成對特徵。`num_recycles` 參數決定
中間結構表示與成對空間
embeddings 透過網路反覆回饋的次數。

對於大型複雜分子，或共同演化訊號微弱的目標，
增加 `num_recycles` 可讓 trunk 網路有額外的迭代次數，在將輸入傳給
擴散模組之前，先解析遠距離鏈之間的空間關係。當非對角 PAE
矩陣顯示高鏈間不確定性（\> 15 Å），而個別鏈
顯示高本機折疊信心（pLDDT \> 70）時，可嘗試這種方法。請注意，增加回收次數
會線性增加預測執行時間，因此應保留給困難的
介面目標。

### 使用自訂比對管線

AlphaFold 3 會自動執行基因資料庫搜尋管線
以生成 MSA 範本。使用者也可以使用 `unpairedMsaPath` 與
`pairedMsaPath`，透過 Cloud Storage URI 提供私人的、預先計算的自訂
`.a3m` 格式比對。提供深層 MSA 可提供強大的共同演化
限制，經常能將低信心預測轉換為
高信心模型。
