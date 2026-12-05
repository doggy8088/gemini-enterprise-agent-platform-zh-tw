---
title: "CellGemma"
original_title: "CellGemma"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/cellgemma"
lastmod: "2026-12-04T22:28:42+00:00"
---

> [!IMPORTANT]
> **Important:** CellGemma is a research tool and is **not** intended or cleared for clinical diagnosis, patient care, or medical decision-making. Validate all biological predictions in laboratory settings.

[Video](https://www.youtube.com/watch?v=OMJP67YRNXc)

[CellGemma](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)
(`google/cellgemma-e4b`) 是 Google DeepMind 以 Gemma 4 E4B 架構開發的開放式生物基礎模型。給定一個人類細胞的基準基因表現量，以及一項生物或化學介入，CellGemma 會將轉錄變化預測為排序後的殘差差異表現基因（上調為 `+GENE`，下調為 `-GENE`）。輕量且針對特定資料集的 `ExpressionDecoder` 接著會將這些排序後的基因 token 對應為連續的介入後基因表現量與對數倍數變化（LFC）向量。如需完整的架構、基準測試與濕實驗驗證細節，請參閱 [CellGemma 技術報告（PDF）](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)。

本文件說明如何使用 Gemini Enterprise Agent Platform 上的 Model Garden 部署與查詢 CellGemma，包括用於前處理、路由、批次回應解析與第二階段重建的用戶端防護措施。

CellGemma 權重依 [Apache 2.0 授權](https://gemma.ai/resources/apache-2/)在
[Hugging Face](https://huggingface.co/google/cellgemma-e4b) 上發佈，可透過 Model Garden
(`publishers/hf-google/models/cellgemma-e4b`) 用於開放研究與商業用途。如要在不部署端點的情況下直接在瀏覽器中執行 CellGemma，請試用 [Google AI Studio 中的 CellGemma Studio 小程式](https://aistudio.google.com/apps/bundled/cellgemma-studio?showAssistant=true&showPreview=true&fullscreenApplet=true)。

## 功能

CellGemma 以來自 CZ CELLxGENE Discover、Human Cell Atlas (HCA)、scBaseCount 與 WikiCrow 的單細胞圖譜進行預訓練，接著在 10 個公開擾動資料集上進行微調，涵蓋 32 個保留的泛化切分。在全部 32 個切分中，CellGemma 恢復了 48.9% 可達成的生物訊號（Pearson delta），優於族群平均位移基準（32.7%）。

在 Agent Platform 上部署 CellGemma 後，單一檢查點即可支援四種擾動模式：

- **小分子藥物**：根據藥物名稱、標準 SMILES 結構與濃度，預測細胞反應。

- **單一與組合 CRISPR 擾動**：根據知識圖譜基因摘要，建模單一與成對 CRISPRi/CRISPRa 敲低與活化。

- **免疫細胞激素**：預測單一與組合細胞激素刺激下的轉錄變化，例如 `IFNG`、`IFNB1` 與 `TNF`。

- **臨床療法**：建模患者腫瘤微環境對臨床治療的反應。

### 兩階段殘差架構

CellGemma 不從頭預測完整的介入後表現量，而是預測相對於資料集整體平均位移基準的殘差：

- **第一階段（`CellGemma`，Agent Platform 上的 GPU）**：42 層 Gemma 4 E4B 解碼器（總參數 8B，採用 Per-Layer Embeddings，有效參數 4.5B，`bfloat16` 下約 14.4 GiB，16,384 個 token 的上下文），其 282,240 個 token 的詞彙新增了 19,881 個人類蛋白質編碼基因符號。輸出排序後的 `+GENE` 與 `-GENE` 殘差 token。

- **第二階段（`ExpressionDecoder`，用戶端 CPU）**：預訓練的三層 MLP 解碼器（位於 `google/cellgemma-e4b` 中的 `decoders/<dataset>/`），可將第一階段的排序結果與基準表現量轉換為非負連續表現量與 LFC 向量。

| 屬性 | 值 |
|---|---|
| Model Garden ID | `publishers/hf-google/models/cellgemma-e4b` (version `001`) |
| 基礎架構 | Gemma 4 E4B（Dense、42 層、Per-Layer Embeddings、512 個 token 的滑動視窗與全域 p-RoPE 注意力） |
| 參數 | 總計 8B／有效 4.5B（`bfloat16` 下約 14.4 GiB） |
| 上下文長度 | 16,384 個 token（建議輸出 token 上限為 8,192 個） |
| 詞彙大小 | 282,240（包含 19,881 個人類蛋白質編碼基因符號） |
| 授權 | Apache 2.0 |
| 預訓練解碼器（13 個） | 小分子：`tahoe`、`l1000`、`emeraldbay`、`sciplex` CRISPR：`hepg2`、`jurkat`、`k562`、`rpe1`、`vcc`、`norman` 細胞激素與臨床：`parse`、`dong`、`tisch` |

## 注意事項與必要的用戶端防護措施

預設的 Model Garden 部署會在 `vllm.entrypoints.api_server` 上提供 CellGemma，該服務接受未經領域驗證的原始文字提示詞。請留意下列限制，並在你的用戶端或包裝服務中套用所列的緩解措施：

- **非對話式服務路由**：CellGemma 出廠時未附 `chat_template`，僅輸出 `+GENE`／`-GENE` 基因符號。OpenAI `/chat/completions` 會傳回 `HTTP 400`，`/completions` 與 `/models` 會傳回 `HTTP 404`。請將所有請求傳送至 `:predict`、`:rawPredict` 或 `:streamRawPredict`。

- **專用端點 DNS 路由**：一鍵部署會啟用專用端點。請使用具名端點 ID（`mg-endpoint-...`）將請求傳送至端點的 `dedicatedEndpointDns`。呼叫共用的 `aiplatform.googleapis.com` 網域會傳回 `HTTP 400`。

  > [!CAUTION]
  > **警告：** 共用網域的 `HTTP 400` 錯誤訊息可能會顯示無法在 DNS 中解析的數字主機名稱（`{numeric_id}.{region}-{project_number}.prediction.vertexai.goog`）。請使用 `gcloud ai endpoints describe` 取得確切的 `dedicatedEndpointDns` 主機名稱。

- **必須明確提供 `<bos>` token**：vLLM 容器不會自動加上 `<bos>`。省略 `<bos>` 會改變基因排序（在 K562 `GATA1` 敲低實驗中，前 64 個上調基因最多偏移 42%）。請一律將提示詞包裝為 `<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n`，並傳遞 `raw_response: true` 與 `stop: ["<turn|>", "<eos>"]`。

- **非標準 SMILES 或小寫基因造成的無聲生物學劣化**：即使格式破壞了模型假設，端點仍會傳回 `HTTP 200` 與語法有效的基因 token：

  - **使用 RDKit 將 SMILES 標準化**：傳遞非標準的 Kekule SMILES 可能會使預測劣化為通用的核糖體反應。請一律使用 `Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)` 將 SMILES 正規化，並在呼叫端點前拒絕無法解析的結構。
  - **使用大寫 HGNC 基因符號**：小寫符號會被切分為子詞 token，而非基因原生 token，導致與大寫提示詞的輸出重疊幾近於零。請將 `Source:` 與 `Mean Global prediction:` 中的所有符號轉換為大寫 HGNC 格式。
- **上下文限制與每個基因 2 個 token 的預算**：以空格分隔的基因符號每個消耗兩個 token（空格加上基因 token）。標準的 1,000 個基因 `Source:` 與 1,000 個基因 `Mean Global prediction:` 提示詞約使用 4,127 個 token，在 16,384 個 token 的視窗內，生成部分約剩 12,257 個 token。`prompt_tokens + max_tokens > 16384` 的請求會失敗並傳回 `HTTP 400`。

- **單一請求延遲與逾時**：在預設的 1x `NVIDIA_RTX_PRO_6000`（`--enforce-eager`）上，單一請求的解碼速度約為每秒 65 個 token。生成 8,192 個 token 約需 127 秒，超過預設的 60 秒用戶端逾時。請將用戶端 HTTP 逾時設為至少 180 秒、使用 `:streamRawPredict` 進行串流（首個 token 約 0.20 秒），或在一次 `:predict` 呼叫中批次處理 16–32 個細胞（總計約每秒 1,646 個 token）。

- **多型 `:predict` 回應結構描述**：包含 1 個執行個體的 `:predict` 請求會傳回 `predictions` 為 `list[str]`，並在頂層附上 `output_token_counts` 與 `cumulative_logprobs`。包含 2 個以上執行個體的請求則會傳回 `predictions` 為 `list[dict]`，將這些欄位巢狀置於每個項目內。請一律在回應剖析器中將兩種形狀正規化。

- **第二階段重建前的重複 token**：較長的生成（4,096–8,192 個 token）會發出重複的基因 token（重複率 10%–19%），偶爾還會出現符號衝突（同一基因同時以 `+GENE` 與 `-GENE` 發出）。將原始輸出直接餵入不會去重的 `ExpressionDecoder`，會以較低排序的重複項目覆寫高排序的預測結果。請在執行 `ExpressionDecoder` 之前，一律只保留每個基因的首次出現，並捨棄後續的重複項目或符號衝突。

- **傳回 `HTTP 500` 的驗證錯誤**：無效的取樣參數（`temperature < 0`、`max_tokens <= 0`）、未知欄位（例如 `echo`）、清單型別的 `prompt`，或混合有效與無效執行個體的批次，都會傳回 `HTTP 500` 而非 `HTTP 400`。請在用戶端驗證所有欄位，並避免重試驗證錯誤。

- **正式環境架構建議**：對於多團隊或代理式工作負載，請在原始 vLLM 端點前方放置輕量的具型別生物包裝服務或內部 SDK。在該單一層級中強制執行 RDKit SMILES 標準化、大寫 HGNC 驗證、`<bos>` 提示詞包裝、參數檢查、批次結構描述正規化，以及去重後的第二階段重建，讓下游呼叫者無法觸發無聲失敗。

## 部署操作說明

本節說明如何在 Google Cloud 專案中，將 CellGemma 部署至 Agent Platform 上的端點。

### 開始之前

在部署 CellGemma 之前，請確認下列先決條件：

- 請確認目標區域（例如 `europe-west4` 或 `us-central1`）的 GPU 服務配額。
- 設定必要的 Identity and Access Management (IAM) 角色：
  - **模型部署者**：`roles/aiplatform.admin`（**Agent Platform Administrator**），用於建立端點與部署模型。
  - **模型呼叫者**：`roles/aiplatform.user`（**Agent Platform User**），用於向已部署的端點傳送預測請求。
- 安裝並初始化 Google Cloud CLI（`gcloud`），並設定 Application Default Credentials（`gcloud auth application-default login`）以進行用戶端驗證。
- 如果以程式化方式部署，請安裝 `google-cloud-aiplatform` Python SDK（`pip install google-cloud-aiplatform`）。

### 資源需求

CellGemma 權重在 `bfloat16` 下約佔 14.4 GiB（執行階段約需 18 GB VRAM），可在單一 24 GB 以上的 GPU 上執行。預設的 Model Garden 16K 上下文部署（`vllm-16k-context`）使用：

- **機器類型**：`g4-standard-48`
- **加速器**：1x `NVIDIA_RTX_PRO_6000`
- **必要的 vLLM 上下文旗標**：`--max-model-len=16384`（可避免標準約 4,127 個 token 的提示詞加上 8,192 個 token 的生成內容遭到截斷）

### 部署 CellGemma

你可以在 Google Cloud 控制台中，透過 Model Garden 一鍵部署 CellGemma（`publishers/hf-google/models/cellgemma-e4b`，工作 `vllm-16k-context`），或使用 `google-cloud-aiplatform` Python SDK 以程式化方式部署：

```python
import vertexai
from vertexai import model_garden

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "europe-west4"

vertexai.init(project=PROJECT_ID, location=LOCATION)

model = model_garden.OpenModel("publishers/hf-google/models/cellgemma-e4b@001")
# Uses the verified Model Garden vllm-16k-context container spec (--max-model-len=16384).
# Call model.list_deploy_options() to inspect or override the container spec.
endpoint = model.deploy(
    machine_type="g4-standard-48",
    accelerator_type="NVIDIA_RTX_PRO_6000",
    accelerator_count=1,
    use_dedicated_endpoint=True,
)
print(f"Endpoint resource name: {endpoint.resource_name}")
```

部署完成後，請取得 `dedicatedEndpointDns` 主機名稱與具名端點 ID（`mg-endpoint-...`）：

```bash
gcloud ai endpoints list \
  --region=europe-west4 \
  --project=YOUR_PROJECT_ID \
  --format="table(name,displayName,dedicatedEndpointDns)"
```

## API 參考資料

本節說明 CellGemma 的端點 URL 格式、請求欄位、提示詞範本與回應結構描述。

### HTTP 請求

請將請求傳送至專用端點主機名稱（`dedicatedEndpointDns`）：

```console
POST https://DEDICATED_HOST/v1/projects/PROJECT_NUMBER/locations/LOCATION/endpoints/ENDPOINT_ID:predict
```

端點在相同的基底 URL 上也支援 `:rawPredict`（單一執行個體）與 `:streamRawPredict`（以 NUL 分隔的串流 JSON 區塊）。

請替換下列項目：

- `DEDICATED_HOST`：來自 `gcloud ai endpoints list` 或 `gcloud ai endpoints describe` 的 `dedicatedEndpointDns` 值。
- `PROJECT_NUMBER`：代管端點的 Google Cloud 專案數字編號。
- `LOCATION`：部署端點的 Google Cloud 區域（例如 `europe-west4`）。
- `ENDPOINT_ID`：具名端點 ID（`mg-endpoint-...`）。在專用主機上使用數字端點 ID 會傳回 `HTTP 404`。

### 請求主體

```json
{
  "instances": [
    {
      "prompt": "<bos><|turn>user\n...<turn|>\n<|turn>model\n",
      "max_tokens": 8192,
      "temperature": 0.7,
      "stop": ["<turn|>", "<eos>"],
      "raw_response": true
    }
  ]
}
```

### 執行個體欄位

| 欄位 | 型別 | 預設值 | 說明 |
|---|---|---|---|
| `prompt` | `string` | 必要 | 不可為空的提示詞，包裝為 `<bos><|turn>user\n...<turn|>\n<|turn>model\n`。傳遞非字串清單會觸發 `HTTP 500`。 |
| `max_tokens` | `integer` | `16` | 要生成的 token 數量上限。必須 `>= 1`，且須滿足 `prompt_tokens + max_tokens <= 16384`。完整殘差預測請使用 `8192`，排名最高的 DEG 請使用 `1024`–`2048`。小於或等於 `0` 的值會傳回 `HTTP 500`。 |
| `temperature` | `float` | `1.0` | 取樣溫度（`>= 0.0`）。標準評估請使用 `0.7`，確定性貪心解碼請使用 `0.0`。負值會傳回 `HTTP 500`。 |
| `raw_response` | `boolean` | `false` | 設為 `true` 時，僅傳回生成的 token，以及 `output_token_counts` 與 `cumulative_logprobs`。維持 `false` 時會回傳整個提示詞。 |
| `stop` | `array[string]` | `null` | 停止序列。請傳遞 `["<turn|>", "<eos>"]`。 |
| `stop_token_ids` | `array[integer]` | `null` | 選用的停止 token ID（例如 `[1, 106]`）。 |
| `seed` | `integer` | `null` | 當 `temperature > 0` 時，用於可重現取樣的隨機種子。 |
| `top_p` | `float` | `1.0` | 核心取樣閾值，範圍為 `(0, 1]`。 |
| `top_k` | `integer` | `-1` | Top-k 取樣上限（`-1` 表示停用）。 |
| `n` | `integer` | `1` | 每個執行個體要生成的完成序列數量。 |

> [!NOTE]
> **注意：** 端點接受 `logprobs` 並傳回 `HTTP 200`，但會在回應中省略每個 token 的 logprobs。端點會針對未知欄位（包括 `echo`）傳回 `HTTP 500`。

### 提示詞範本與擾動格式

請保留訓練時使用的確切前言、區段順序與欄位標籤：

```text
<bos><|turn>user
Examine how the single-cell sample, captured in 'Source:', responds transcriptionally to the perturbation under the stated experimental conditions. You are given the dataset-wide average prediction in 'Mean Global prediction:' and you need to predict the residual from that mean to the true final expression.

PERTURBATION_BLOCK

Source: TOP_1000_UPPERCASE_CONTROL_GENES

Mean Global prediction: TOP_1000_UPPERCASE_MEAN_SHIFT_GENES
Target: <turn|>
<|turn>model
```

請依模式設定 `PERTURBATION_BLOCK` 的格式：

| 模式 | 格式 | 範例 |
|---|---|---|
| 小分子 | `Drug name:`、`Drug SMILES:`（RDKit 標準異構物）、`Concentration:`（須附明確單位） | `Drug name: Panobinostat` `Drug SMILES: Cc1[nH]c2ccccc2c1CCNCc1ccc(/C=C/C(=O)NO)cc1` `Concentration: 0.5 uM` |
| 單一 CRISPR 敲低 | `Gene knockdown:`，後接該基因在 `kg_sentences.json` 中的條目 | `Gene knockdown: MYC\nMYC functional EP300\n...` |
| 組合 CRISPR | 逐一完整寫出每個 `Gene knockdown:` 條目 | `Gene knockdown: <MYC KG>\nGene knockdown: <TP53 KG>` |
| 細胞激素 | 該基因在 `kg_sentences.json` 中的條目（以大寫基因符號開頭） | `IFNG\nIFNG functional IFNGR1\n...` |
| 臨床治療 | 純文字療法名稱 | `anti-PD-1` |

### 回應主體（`:predict`，`raw_response: true`）

用戶端剖析器必須同時處理單一執行個體與批次回應形狀：

**單一執行個體（`len(instances) == 1`）**：

```json
{
  "deployedModelId": "DEPLOYED_MODEL_ID",
  "model": "projects/PROJECT_NUMBER/locations/europe-west4/models/MODEL_ID",
  "modelDisplayName": "cellgemma-e4b",
  "modelVersionId": "1",
  "predictions": ["+HSP90AA1 -MDM2 +H1-0 -CA12"],
  "output_token_counts": [8],
  "cumulative_logprobs": [-4.874793708300331]
}
```

**批次執行個體（`len(instances) >= 2`）**：

```json
{
  "deployedModelId": "DEPLOYED_MODEL_ID",
  "model": "projects/PROJECT_NUMBER/locations/europe-west4/models/MODEL_ID",
  "modelDisplayName": "cellgemma-e4b",
  "modelVersionId": "1",
  "predictions": [
    {
      "predictions": ["+HSP90AA1 -MDM2 +H1-0 -CA12"],
      "output_token_counts": [8],
      "cumulative_logprobs": [-4.874793708300331]
    },
    {
      "predictions": ["+HSPA5 -EFNA5 +HSP90B1 -SMAD3"],
      "output_token_counts": [8],
      "cumulative_logprobs": [-5.120411284192011]
    }
  ]
}
```

## 進行預測

請安裝用戶端相依性：

```bash
pip install requests numpy torch safetensors huggingface_hub rdkit google-auth
```

### 共用用戶端輔助程式

下列輔助程式會強制執行 RDKit SMILES 標準化、大寫 HGNC 符號、明確的 `<bos>` 包裝、用戶端參數驗證、多型批次回應解析，以及去重後的第二階段重建：

```python
import json
import google.auth
import google.auth.transport.requests
from huggingface_hub import hf_hub_download
import numpy as np
from rdkit import Chem
import requests
import safetensors.torch
import torch
from torch import nn

MODEL_REPO = "google/cellgemma-e4b"
DEDICATED_HOST = "https://YOUR_DEDICATED_ENDPOINT_DNS"
PROJECT_NUMBER = "YOUR_PROJECT_NUMBER"
LOCATION = "europe-west4"
ENDPOINT_ID = "YOUR_ENDPOINT_ID"

PREDICT_URL = (
    f"{DEDICATED_HOST}/v1/projects/{PROJECT_NUMBER}/locations/{LOCATION}"
    f"/endpoints/{ENDPOINT_ID}:predict"
)
STREAM_URL = (
    f"{DEDICATED_HOST}/v1/projects/{PROJECT_NUMBER}/locations/{LOCATION}"
    f"/endpoints/{ENDPOINT_ID}:streamRawPredict"
)

PREAMBLE = (
    "Examine how the single-cell sample, captured in 'Source:', responds "
    "transcriptionally to the perturbation under the stated experimental "
    "conditions. You are given the dataset-wide average prediction in 'Mean "
    "Global prediction:' and you need to predict the residual from that mean "
    "to the true final expression."
)


def get_access_token() -> str:
  creds, _ = google.auth.default(
      scopes=["https://www.googleapis.com/auth/cloud-platform"]
  )
  creds.refresh(google.auth.transport.requests.Request())
  return creds.token


def canonicalize_smiles(smiles: str) -> str:
  mol = Chem.MolFromSmiles(smiles)
  if mol is None:
    raise ValueError(f"Invalid SMILES string: {smiles!r}")
  return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)


def top_genes_sentence(expr: np.ndarray, genes: list[str], k: int = 1000) -> str:
  # Extended gene vocabulary requires uppercase HGNC symbols.
  upper_genes = [g.upper() for g in genes]
  ranked = [upper_genes[i] for i in np.argsort(expr)[::-1] if expr[i] > 0]
  return " ".join(ranked[:k])


def build_wrapped_prompt(
    perturbation_text: str,
    genes: list[str],
    ctrl_expr: np.ndarray,
    baseline: np.ndarray,
) -> str:
  body = (
      f"{PREAMBLE}\n\n{perturbation_text}\n\n"
      f"Source: {top_genes_sentence(ctrl_expr, genes)}\n\n"
      f"Mean Global prediction: {top_genes_sentence(baseline, genes)}\n"
      "Target: "
  )
  # Prepend <bos> explicitly because the vLLM container does not add it.
  return f"<bos><|turn>user\n{body}<turn|>\n<|turn>model\n"


def predict_batch(
    prompts: list[str],
    max_tokens: int = 8192,
    temperature: float = 0.7,
    seed: int | None = None,
    timeout_s: int = 240,
) -> list[str]:
  if not prompts:
    return []
  if max_tokens < 1:
    raise ValueError(f"max_tokens must be >= 1, got {max_tokens}")
  if temperature < 0.0:
    raise ValueError(f"temperature must be >= 0.0, got {temperature}")

  instances = []
  for p in prompts:
    if not isinstance(p, str) or not p.strip():
      raise ValueError("Each prompt must be a non-empty string.")
    inst = {
        "prompt": p,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stop": ["<turn|>", "<eos>"],
        "raw_response": True,
    }
    if seed is not None:
      inst["seed"] = seed
    instances.append(inst)

  resp = requests.post(
      PREDICT_URL,
      headers={
          "Authorization": f"Bearer {get_access_token()}",
          "Content-Type": "application/json",
      },
      json={"instances": instances},
      timeout=timeout_s,
  )
  resp.raise_for_status()
  preds = resp.json()["predictions"]

  # Normalize polymorphic schema: list[str] for batch=1, list[dict] for batch>=2.
  if isinstance(preds[0], str):
    return preds
  return [item["predictions"][0] for item in preds]


class ExpressionDecoder(nn.Module):

  def __init__(
      self, input_dim: int, hidden_dims: list[int], max_exp_arg: float = 88.0
  ):
    super().__init__()
    self.max_exp_arg = max_exp_arg
    self.bn0 = nn.BatchNorm1d(input_dim + 1)
    layers, d = [self.bn0], input_dim + 1
    for h in hidden_dims:
      layers += [nn.Linear(d, h), nn.ReLU()]
      d = h
    self.mlp = nn.Sequential(*layers, nn.Linear(d, 1))

  def forward(
      self, features: torch.Tensor, control_expression: torch.Tensor
  ) -> torch.Tensor:
    eps, ctrl = 1e-6, control_expression.view(-1, 1)
    x = self.mlp(torch.cat([features, ctrl], dim=1))
    ctrl_safe = ctrl - torch.where(x >= 0, eps, -eps)
    exp_term = (x / ctrl_safe).clamp(max=self.max_exp_arg)
    neg_delta = ctrl_safe * (torch.exp(exp_term) - 1.0)
    return torch.where(x > 0, x, neg_delta) + eps


def load_decoder(dataset: str):
  with open(hf_hub_download(MODEL_REPO, f"decoders/{dataset}/config.json")) as f:
    cfg = json.load(f)
  decoder = ExpressionDecoder(cfg["input_dim"], cfg["hidden_dims"])
  weights = hf_hub_download(
      MODEL_REPO, f"decoders/{dataset}/model.safetensors"
  )
  decoder.load_state_dict(safetensors.torch.load_file(weights))
  with open(
      hf_hub_download(MODEL_REPO, f"decoders/{dataset}/mean_delta_global.json")
  ) as f:
    mean_deltas = {k.upper(): float(v) for k, v in json.load(f).items()}
  return decoder.eval(), mean_deltas


def parse_and_deduplicate_genes(
    text: str, gene_to_idx: dict[str, int]
) -> tuple[list[str], list[str]]:
  """Keeps the first occurrence of each gene and drops repeats or sign conflicts."""
  up, down = [], []
  seen = set()
  for tok in text.split():
    if len(tok) < 2 or tok[0] not in ("+", "-"):
      continue
    gene = tok[1:].upper()
    if gene in gene_to_idx and gene not in seen:
      seen.add(gene)
      (up if tok[0] == "+" else down).append(gene)
  return up, down


def reconstruct_expression(
    stage1_text: str,
    genes: list[str],
    ctrl_expr: np.ndarray,
    baseline: np.ndarray,
    decoder: ExpressionDecoder,
) -> tuple[np.ndarray, np.ndarray]:
  gene_to_idx = {g.upper(): i for i, g in enumerate(genes)}
  up, down = parse_and_deduplicate_genes(stage1_text, gene_to_idx)
  residual_vec = np.zeros_like(baseline, dtype=np.float32)
  if up or down:
    task_oh = [0.0] * 7 + [1.0]
    feats, ctrl_vals, idxs = [], [], []
    for is_up, gene_list in ((1.0, up), (0.0, down)):
      for rank, g in enumerate(gene_list):
        idx = gene_to_idx[g]
        feats.append(
            [is_up, float(rank), float(len(up)), float(len(down))] + task_oh
        )
        ctrl_vals.append(float(baseline[idx]))
        idxs.append(idx)
    with torch.no_grad():
      deltas = decoder(torch.tensor(feats), torch.tensor(ctrl_vals))
    residual_vec[idxs] = deltas.cpu().numpy().flatten()
  predicted_expr = baseline + residual_vec
  return predicted_expr, predicted_expr - ctrl_expr
```

### 連線檢查

在執行完整的 8,192 個 token 生成之前，請先驗證驗證、專用端點路由與提示詞包裝：

```python
out = predict_batch(
    ["<bos><|turn>user\nSource: GAPDH ACTB TP53\nTarget: <turn|>\n<|turn>model\n"],
    max_tokens=16,
    temperature=0.0,
    timeout_s=30,
)
print("Connectivity check output:", out[0])
```

### 使用第二階段重建進行藥物擾動預測

```python
with open(hf_hub_download(MODEL_REPO, "controls_sample.json")) as f:
  controls_all = json.load(f)

decoder, mean_deltas = load_decoder("tahoe")
genes = [g.upper() for g in controls_all["tahoe"]["genes"]]
ctrl_expr = np.array(
    controls_all["tahoe"]["cells"][0]["expression"], dtype=np.float32
)
mean_vec = np.array([mean_deltas.get(g, 0.0) for g in genes], dtype=np.float32)
baseline = np.maximum(0.0, ctrl_expr + mean_vec)

smiles = canonicalize_smiles("Cc1[nH]c2ccccc2c1CCNCc1ccc(/C=C/C(=O)NO)cc1")
pert = f"Drug name: Panobinostat\nDrug SMILES: {smiles}\nConcentration: 0.5 uM"
prompt = build_wrapped_prompt(pert, genes, ctrl_expr, baseline)

stage1_text = predict_batch([prompt], max_tokens=8192, temperature=0.7, seed=42)[0]
pred_expr, pred_lfc = reconstruct_expression(
    stage1_text, genes, ctrl_expr, baseline, decoder
)

top_up = np.argsort(pred_lfc)[::-1][:10]
print(
    "Top 10 upregulated genes:",
    [(genes[i], round(float(pred_lfc[i]), 3)) for i in top_up],
)
```

### 基因敲低（單一與組合 CRISPR）

```python
with open(hf_hub_download(MODEL_REPO, "kg_sentences.json")) as f:
  kg = json.load(f)

decoder_k562, mean_deltas_k562 = load_decoder("k562")
genes_k562 = [g.upper() for g in controls_all["k562"]["genes"]]
ctrl_k562 = np.array(
    controls_all["k562"]["cells"][0]["expression"], dtype=np.float32
)
baseline_k562 = np.maximum(
    0.0,
    ctrl_k562
    + np.array(
        [mean_deltas_k562.get(g, 0.0) for g in genes_k562], dtype=np.float32
    ),
)

# Always pass the knowledge-graph sentence rather than a bare gene symbol.
single_prompt = build_wrapped_prompt(
    f"Gene knockdown: {kg['MYC'].strip()}", genes_k562, ctrl_k562, baseline_k562
)

# Combinatorial dual knockdown.
dual_prompt = build_wrapped_prompt(
    f"Gene knockdown: {kg['MYC'].strip()}\nGene knockdown: {kg['TP53'].strip()}",
    genes_k562,
    ctrl_k562,
    baseline_k562,
)

# Submit both perturbations in one batched :predict request.
single_out, dual_out = predict_batch(
    [single_prompt, dual_prompt], max_tokens=2048, temperature=0.7
)
```

### 串流預測（`:streamRawPredict`）

使用 `:streamRawPredict` 可在約 0.20 秒內讀取排名最高的基因，並避免長時間閒置的 HTTP 連線：

```python
resp = requests.post(
    STREAM_URL,
    headers={
        "Authorization": f"Bearer {get_access_token()}",
        "Content-Type": "application/json",
    },
    json={
        "prompt": prompt,
        "max_tokens": 1024,
        "temperature": 0.7,
        "stop": ["<turn|>", "<eos>"],
        "stream": True,
    },
    stream=True,
    timeout=180,
)
resp.raise_for_status()

buf = b""
for chunk in resp.iter_content(chunk_size=128):
  buf += chunk
  while b"\x00" in buf:
    part, buf = buf.split(b"\x00", 1)
    token_text = json.loads(part.decode("utf-8"))["predictions"][0]
    print(token_text, end="", flush=True)
```

## 最佳做法

- **每個 `:predict` 呼叫批次處理 16–32 個細胞以進行虛擬篩選**：單一請求的解碼速度約為每秒 65 個 token。在單一 `:predict` 呼叫中批次處理 32 個細胞，可達到總計約每秒 1,646 個 token（32 x 128 個 token 需 2.49 秒），承載約 406 KB。

- **依下游分析調整 `max_tokens`**：由於 CellGemma 會依殘差大小對預測結果排序，`max_tokens=1024` 或 `2048`（排名最高的 256–512 個上調與下調基因，單一請求需 15.8 秒至 31.5 秒）相較於 8,192 個 token（約 127 秒），可將延遲降低 4 倍至 8 倍，並減少重複的 token。

- **將 `ExpressionDecoder` 與你的檢測方法配對**：請選擇與檢測技術、細胞背景及正規化方式相符的解碼器（例如，癌症細胞株藥物篩選使用 `tahoe`、K562 CRISPRi 使用 `k562`、PBMC 細胞激素使用 `parse`）。請勿將大量解碼器（`l1000`）套用於單細胞圖譜；針對新的檢測方法，請重新訓練解碼器。

- **預先處理自訂 `.h5ad` 輸入以符合訓練設定**：使用偽大量原始計數、取蛋白質編碼基因子集、依文庫大小正規化、套用 `log1p`、將所有 HGNC 符號轉為大寫，並在取表現量最高的 1,000 個基因（`> 0`）之前，先計算 `baseline = max(0, control + mean_delta_global)`。

- **一律為基因與細胞激素附上知識圖譜語句**：傳遞裸符號（`Gene knockdown: MYC`）而非其 `kg_sentences.json` 摘要，會降低與完整提示詞的一致性（Jaccard：上調 0.356／下調 0.238）。

## 疑難排解

| 症狀 | 原因 | 解決方法 |
|---|---|---|
| 在 `aiplatform.googleapis.com` 上發生 `HTTP 400`，並提及無法解析的主機名稱 | 使用共用網域呼叫專用端點 | 執行 `gcloud ai endpoints describe`，並使用具名端點 ID（`mg-endpoint-...`）將請求傳送至 `dedicatedEndpointDns`。 |
| `HTTP 400`：`default chat template is no longer allowed` | 呼叫 OpenAI `/chat/completions` | CellGemma 是非對話式模型。請使用 `:predict`、`:rawPredict` 或 `:streamRawPredict`。 |
| `HTTP 400`：`maximum context length is 16384 tokens` | `prompt_tokens + max_tokens > 16384` | 標準的 1,000 + 1,000 個基因提示詞約使用 4,127 個 token。請將 `max_tokens` 維持在 `<= 8192`，並確認較長的組合 KG 提示詞可容納於 `16384 - max_tokens` 內。 |
| 健康端點上發生 `HTTP 500` | 無效的 `temperature < 0`、`max_tokens <= 0`、不支援的關鍵字引數（`echo`），或清單型別的 `prompt` | 請在傳送前於用戶端驗證參數，並避免對驗證錯誤進行盲目重試。 |
| 在批次呼叫中剖析 `predictions` 時發生 `TypeError` | `:predict` 會針對 1 個執行個體傳回 `list[str]`，針對 2 個以上執行個體傳回 `list[dict]` | 如 `predict_batch()` 所示，請檢查 `isinstance(preds[0], str)`。 |
| 藥物預測塌陷為通用核糖體基因 | 缺少 `Drug SMILES:`，或 SMILES 非標準（Kekule） | 使用 RDKit 將 SMILES 標準化（`canonical=True, isomericSmiles=True`），並附上 `Drug SMILES:`。 |
| 儘管傳回 `HTTP 200`，仍傳回不相關的基因 | 小寫基因符號，或缺少 `<bos>`／對話包裝 | 請將所有 HGNC 符號轉為大寫，並將提示詞包裝為 `<bos><|turn>user\n...<turn|>\n<|turn>model\n`。 |
| 第二階段後，排名最高的基因失去 LFC 幅度 | 重複的第一階段基因 token 在 `ExpressionDecoder` 中覆寫了較早的排序 | 請將第一階段 token 去重（以首次出現為準），並在重建前捨棄符號衝突。 |

## 限制

除了[注意事項與必要的用戶端防護措施](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/cellgemma.md.txt#considerations)中的服務限制之外，CellGemma 還有下列建模與使用限制：

- **僅限研究使用**：CellGemma 嚴格限於研究用途，不適用於臨床診斷、患者照護或醫療決策。所有預測的基因變化與候選介入措施，都需要在實驗室環境中進行實驗驗證。
- **特定資料集的第二階段校準**：第一階段輸出的是排序後的殘差基因符號（`+GENE` 與 `-GENE`），而非絕對表現量水準。重建連續表現量與 LFC 需要基準對照圖譜、相符的 `mean_delta_global.json`，以及適合該資料集的 `ExpressionDecoder`。預訓練解碼器無法跨越正規化或定序技術不同的檢測方法轉移（例如大量 L1000 與單細胞 RNA-seq）；新的檢測方法需要在相符的資料上重新訓練解碼器。
- **第一階段沒有校準的不確定性或效應量**：第一階段輸出的是有序的基因符號，沒有信賴區間、p 值或校準後的幅度分數。較長的生成（4,096–8,192 個 token）可能會發出重複的基因符號或衝突的符號，除非在第二階段重建前先去重。
- **對輸入條件敏感**：小分子條件取決於 RDKit 標準異構 SMILES（僅使用藥物名稱或非標準 SMILES 會使預測劣化），基因與細胞激素擾動需要知識圖譜描述而非裸符號，且基準圖譜必須使用大寫 HGNC 蛋白質編碼基因符號（表現量最高的 1,000 個基因）。劑量反應較為粗略，超出範圍的濃度仍會傳回語法有效的基因清單。
- **跨領域泛化能力不一**：在 32 個保留的基準切分中，差異表現相關性（Pearson delta）從 Tahoe 未見擾動與細胞切分的 0.76，到較困難的分布外切分（例如 L1000 未見細胞株、Parse 未見擾動與 VCC 未見擾動）的 0.15–0.16 不等。
- **非對話式介面**：CellGemma 僅輸出基因符號。不支援自然語言對話、系統指示、思考模式或機制說明。

## 科學參考目錄

下表列出 CellGemma 的主要參考資料與資源：

| 資源類型 | 標題與連結 | 說明 |
|---|---|---|
| 技術報告 | [使用 CellGemma 預測對多種擾動的轉錄反應（PDF）](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf) | 詳細說明架構、基因原生 token 化、32 切分基準測試與臨床前 CAR T 驗證的技術報告。 |
| 公告 | [CellGemma：預測細胞反應以協助加速癌症研究](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) | 介紹 CellGemma 與實驗室概念驗證結果的 Google DeepMind 發佈部落格。 |
| 影片總覽 | [CellGemma：模擬細胞如何對藥物產生反應](https://www.youtube.com/watch?v=OMJP67YRNXc) | 介紹 CellGemma 如何模擬細胞反應的 Google DeepMind 官方 YouTube 影片。 |
| 模型卡與推論指南 | [CellGemma 模型卡](https://gemma.ai/models/cellgemma/model-card/)與[推論指南](https://gemma.ai/models/cellgemma/inference/) | 涵蓋模型規格、資料前處理、基準測試與安全指引的官方 Gemma 文件。 |
| 模型權重與解碼器 | [Hugging Face 上的 google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b) | 開放式 Apache 2.0 檢查點、13 個預訓練 `ExpressionDecoder` MLP、`controls_sample.json` 與 `kg_sentences.json`。 |
| 互動式展示與筆記本 | [AI Studio 小程式（在瀏覽器中執行）](https://aistudio.google.com/apps/bundled/cellgemma-studio?showAssistant=true&showPreview=true&fullscreenApplet=true)、[Hugging Face Space](https://huggingface.co/spaces/google/cellgemma)與 [Colab 快速入門](https://colab.research.google.com/github/google-gemma/docs/blob/main/docs/notebooks/cellgemma-inference.ipynb) | 用於藥物與 CRISPR 擾動預測的互動式瀏覽器展示與可執行筆記本。 |

## 後續步驟

- 探索[從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)。
- 瞭解 Agent Platform 上的 [AlphaFold 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphafold-3.md.txt) 與 [AlphaGenome](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/alphagenome.md.txt)。
- 查看 [Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)，瞭解 GPU 基礎架構計費方式。
