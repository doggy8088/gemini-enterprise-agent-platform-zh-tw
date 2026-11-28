---
title: "使用 vLLM"
original_title: "Use vLLM"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm"
lastmod: "2026-11-20T00:25:16+00:00"
---

## 摘要

本教學課程將引導您在 Gemini Enterprise Agent Platform 中使用 [vLLM](https://docs.vllm.ai/en/latest/index.html) 部署並供應 Llama 3.1 與 3.2 模型。本教學課程設計為搭配兩本獨立的筆記本使用：[使用 vLLM 供應 Llama 3.1](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_vllm_text_only_tutorial.ipynb) 用於部署純文字的 Llama 3.1 模型，[使用 vLLM 供應多模態 Llama 3.2](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_vllm_multimodal_tutorial.ipynb) 則用於部署同時處理文字與圖片輸入的多模態 Llama 3.2 模型。本頁列出的步驟將向您展示如何有效率地在 GPU 上處理模型推論，並針對多樣化的應用自訂模型，讓您具備將先進語言模型整合至專案的工具。

閱讀本指南後，您將瞭解如何：

- 使用 vLLM 容器從 [Hugging Face](https://huggingface.co) 下載預先建置的 Llama 模型。
- 使用 vLLM 在 Google Cloud Gemini Enterprise Agent Platform Model Garden 的 GPU 執行個體上部署這些模型。
- 有效率地供應模型，大規模處理推論請求。
- 針對純文字請求與文字加圖片請求執行推論。
- 清理資源。
- 偵錯部署。

## vLLM 主要功能

| **功能** | **說明** |
|---|---|
| **PagedAttention** | 經最佳化的注意力機制，在推論期間有效率地管理記憶體。透過動態分配記憶體資源支援高輸送量的文字產生，能為多個並行請求擴充。 |
| **連續批次處理** | 將多個輸入請求整合為單一批次平行處理，最大化 GPU 利用率與輸送量。 |
| **Token 串流** | 在文字產生期間啟用即時的逐 token 輸出。非常適合需要低延遲的應用，例如聊天機器人或互動式 AI 系統。 |
| **模型相容性** | 支援 Hugging Face Transformers 等熱門架構的各式預先訓練模型，讓整合與試驗不同 LLM 更加容易。 |
| **多 GPU 與多主機** | 將工作負載分散到單一機器內的多個 GPU 以及叢集中的多台機器，有效率地供應模型，大幅提升輸送量與可擴充性。 |
| **有效率的部署** | 與 OpenAI chat completions 等 API 無縫整合，讓生產環境用途的部署簡單直接。 |
| **與 Hugging Face 模型無縫整合** | vLLM 與 Hugging Face 模型工件格式相容，並支援從 HF 載入，讓您能在最佳化設定中輕鬆地將 Llama 模型與 Gemma、Phi、Qwen 等其他熱門模型一併部署。 |
| **社群驅動的開放原始碼專案** | vLLM 為開放原始碼，鼓勵社群貢獻，促進 LLM 供應效率的持續改進。 |


**表 1：vLLM 功能摘要**

<br />

### Gemini Enterprise Agent Platform vLLM 自訂功能：提升效能與整合

Gemini Enterprise Agent Platform Model Garden 中的 vLLM 實作並非直接整合開放原始碼程式庫。Gemini Enterprise Agent Platform 維護經過自訂與最佳化的 vLLM 版本，專門用於提升 Google Cloud 內的效能、可靠度與無縫整合。

- **效能最佳化：**
  - **從 Cloud Storage 平行下載：** 啟用從 Cloud Storage 平行擷取資料，大幅加快模型載入與部署時間，減少延遲並提升啟動速度。
- **功能強化：**
  - **具備強化快取與 Cloud Storage 支援的動態 LoRA：** 擴充動態 LoRA 功能，加入本機磁碟快取機制與穩健的錯誤處理，並支援直接從 Cloud Storage 路徑與簽署 URL 載入 LoRA 權重。這簡化了自訂模型的管理與部署。
  - **Llama 3.1/3.2 函式呼叫剖析：** 實作 Llama 3.1/3.2 函式呼叫的專門剖析，提升剖析的穩健性。
  - **主機記憶體前綴快取：** 外部 vLLM 僅支援 GPU 記憶體前綴快取。
  - **推測解碼：** 這是 vLLM 既有的功能，但 Gemini Enterprise Agent Platform 進行了實驗，找出高效能的模型設定。

這些 Gemini Enterprise Agent Platform 專屬的自訂功能對終端使用者而言通常是透明的，能讓您在 Gemini Enterprise Agent Platform Model Garden 上的 Llama 3.1 部署發揮最大效能與效率。

- **Gemini Enterprise Agent Platform 生態系統整合：**
  - **支援 Gemini Enterprise Agent Platform 預測輸入/輸出格式：** 確保與 Gemini Enterprise Agent Platform 預測輸入與輸出格式無縫相容，簡化資料處理，並與其他 Gemini Enterprise Agent Platform 服務整合。
  - **Agent Platform 環境變數感知：** 遵循並運用 Gemini Enterprise Agent Platform 環境變數（`AIP_*`）進行設定與資源管理，簡化部署，並確保在 Gemini Enterprise Agent Platform 環境中行為一致。
  - **強化的錯誤處理與穩健性：** 實作完整的錯誤處理、輸入/輸出驗證與伺服器終止機制，確保在代管的 Gemini Enterprise Agent Platform 環境中穩定、可靠且無縫地運作。
  - **具備相關功能的 Nginx 伺服器：** 在 vLLM 伺服器之上整合 Nginx 伺服器，便於部署多個副本，提升供應基礎架構的可擴充性與高可用性。

### vLLM 的其他優點

- **基準效能**：與 Hugging Face text-generation-inference、NVIDIA 的 FasterTransformer 等其他供應系統相比，vLLM 在輸送量與延遲方面提供具競爭力的效能。
- **易於使用**：這個程式庫提供簡單直接的 API，可與既有工作流程整合，讓您以最少的設定部署 Llama 3.1 與 3.2 模型。
- **進階功能**：vLLM 支援串流輸出（逐 token 產生回應），並有效率地處理長度不一的提示詞，提升應用的互動性與回應速度。

如要瞭解 vLLM 系統的概觀，請參閱[論文](https://dl.acm.org/doi/pdf/10.1145/3600006.3613165)。

## 支援的模型

vLLM 支援多種最先進的模型，讓您選擇最符合需求的模型。下表列出其中一部分模型。不過，如要查看受支援模型的完整清單（包括純文字與多模態推論），可以查閱 vLLM 官方[網站](https://docs.vllm.ai/en/latest/models/supported_models.html)。

| **類別** | **模型** |
|---|---|
| **Meta AI** | Llama 3.3, Llama 3.2, Llama 3.1, Llama 3, Llama 2, Code Llama |
| **Mistral AI** | Mistral 7B, Mixtral 8x7B, Mixtral 8x22B 及其變體（Instruct、Chat）、Mistral-tiny、Mistral-small、Mistral-medium |
| **DeepSeek AI** | DeepSeek-V3, DeepSeek-R1, DeepSeek-R1-Distill-Qwen-1.5B, DeepSeek-R1-Distill-Qwen-7B, DeepSeek-R1-Distill-Llama-8B, DeepSeek-R1-Distill-Qwen-14B, DeepSeek-R1-Distill-Qwen-32B, DeepSeek-R1-Distill-Llama-70B, Deepseek-vl2-tiny, Deepseek-vl2-small, Deepseek-vl2 |
| **MosaicML** | MPT (7B, 30B) 及其變體（Instruct、Chat）、MPT-7B-StoryWriter-65k |
| **OpenAI** | GPT-2, GPT-3, GPT-4, GPT-NeoX |
| **Together AI** | RedPajama, Pythia |
| **Stability AI** | StableLM (3B, 7B), StableLM-Alpha-3B, StableLM-Base-Alpha-7B, StableLM-Instruct-Alpha-7B |
| **TII (Technology Innovation Institute)** | Falcon 7B, Falcon 40B 及其變體（Instruct、Chat）、Falcon-RW-1B, Falcon-RW-7B |
| **BigScience** | BLOOM, BLOOMZ |
| **Google** | FLAN-T5, UL2, Gemma (2B, 7B), PaLM 2, |
| **Salesforce** | CodeT5, CodeT5+ |
| **LightOn** | Persimmon-8B-base, Persimmon-8B-chat |
| **EleutherAI** | GPT-Neo, Pythia |
| **AI21 Labs** | Jamba |
| **Cerebras** | Cerebras-GPT |
| **Intel** | Intel-NeuralChat-7B |
| **其他知名模型** | StarCoder, OPT, Baichuan, Aquila, Qwen, InternLM, XGen, OpenLLaMA, Phi-2, Yi, OpenCodeInterpreter, Nous-Hermes, Gemma-it, Mistral-Instruct-v0.2-7B-Zeus, |


**表 2：vLLM 支援的部分模型**

<br />

## 在 Model Garden 中開始使用

vLLM Cloud GPU 供應容器已整合至 Model Garden 的 playground、一鍵部署與 Colab Enterprise 筆記本範例。本教學課程以 Meta AI 的 Llama 模型系列為範例。

### 使用 Colab Enterprise 筆記本

[Playground](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1) 與[一鍵](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1)部署也可使用，但本教學課程不加以說明。

1. 前往[模型資訊卡頁面](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1)，按一下「Open notebook」。
2. 在「Open Notebook」對話框中，針對 `model_garden_pytorch_llama3_1_deployment.ipynb`（**Deployment**）筆記本，按一下「Colab Enterprise」。筆記本會在 Colab Enterprise 中開啟。
3. 逐步執行筆記本，使用 vLLM 部署模型，並將預測請求傳送至端點。

## 設定與需求

本節說明設定 Google Cloud 專案所需的步驟，並確保您具備部署與供應 vLLM 模型所需的資源。

### 1. 計費

- **啟用計費**：請確認您的專案已啟用計費。您可以參閱[為專案啟用、停用或變更計費](https://docs.cloud.google.com/billing/docs/how-to/modify-project)。

### 2. GPU 可用性與配額

- 如要使用高效能 GPU（NVIDIA A100 80GB 或 H100 80GB）執行預測，請務必在所選區域檢查這些 GPU 的配額：
  - [NVIDIA A100 80GB 配額](https://docs.cloud.google.com/compute/docs/gpus.md.txt)
  - [NVIDIA H100 80GB 配額](https://docs.cloud.google.com/compute/docs/gpus.md.txt)

| 機器類型 | 加速器類型 | 建議區域 |
|---|---|---|
| a2-ultragpu-1g | 1 NVIDIA_A100_80GB | us-central1, us-east4, europe-west4, asia-southeast1 |
| a3-highgpu-8g | 8 NVIDIA_H100_80GB | us-central1, us-west1, europe-west4, asia-southeast1 |

### 3. 設定 Google Cloud 專案

執行下列程式碼範例，確認您的 Google Cloud 環境已正確設定。這個步驟會安裝必要的 Python 程式庫，並設定對 Google Cloud 資源的存取。動作包括：

- 安裝：升級 `google-cloud-aiplatform` 程式庫，並複製含有公用程式函式的存放區。
- 環境設定：定義 Google Cloud 專案 ID、區域，以及用於儲存模型工件的專屬 Cloud Storage 值區等變數。
- API 啟用：啟用 Gemini Enterprise Agent Platform 與 Compute Engine API，這是部署與管理 AI 模型的必要 API。
- 值區設定：建立新的 Cloud Storage 值區，或檢查現有值區，確保其位於正確的區域。
- Gemini Enterprise Agent Platform 初始化：以專案、位置與暫存值區設定初始化 Gemini Enterprise Agent Platform 用戶端程式庫。
- 服務帳戶設定：找出執行 Gemini Enterprise Agent Platform 工作的預設服務帳戶，並授予其必要權限。

```python
BUCKET_URI = "gs://"

REGION = ""

! pip3 install --upgrade --quiet 'google-cloud-aiplatform>=1.64.0'
! git clone https://github.com/GoogleCloudPlatform/vertex-ai-samples.git

import datetime
import importlib
import os
import uuid
from typing import Tuple

import requests
from google.cloud import aiplatform

common_util = importlib.import_module(
    "vertex-ai-samples.community-content.vertex_model_garden.model_oss.notebook_util.common_util"
)

models, endpoints = {}, {}

PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]

if not REGION:
    REGION = os.environ["GOOGLE_CLOUD_REGION"]

print("Enabling Agent Platform API and Compute Engine API.")
! gcloud services enable aiplatform.googleapis.com compute.googleapis.com

now = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
BUCKET_NAME = "/".join(BUCKET_URI.split("/")[:3])

if BUCKET_URI is None or BUCKET_URI.strip() == "" or BUCKET_URI == "gs://":
    BUCKET_URI = f"gs://{PROJECT_ID}-tmp-{now}-{str(uuid.uuid4())[:4]}"
    BUCKET_NAME = "/".join(BUCKET_URI.split("/")[:3])
    ! gsutil mb -l {REGION} {BUCKET_URI}
else:
    assert BUCKET_URI.startswith("gs://"), "BUCKET_URI must start with `gs://`."
    shell_output = ! gsutil ls -Lb {BUCKET_NAME} | grep "Location constraint:" | sed "s/Location constraint://"
    bucket_region = shell_output[0].strip().lower()
    if bucket_region != REGION:
        raise ValueError(
            "Bucket region %s is different from notebook region %s"
            % (bucket_region, REGION)
        )
print(f"Using this Bucket: {BUCKET_URI}")

STAGING_BUCKET = os.path.join(BUCKET_URI, "temporal")
MODEL_BUCKET = os.path.join(BUCKET_URI, "llama3_1")

print("Initializing Agent Platform API.")
aiplatform.init(project=PROJECT_ID, location=REGION, staging_bucket=STAGING_BUCKET)

shell_output = ! gcloud projects describe $PROJECT_ID
project_number = shell_output[-1].split(":")[1].strip().replace("'", "")
SERVICE_ACCOUNT = "your service account email"
print("Using this default Service Account:", SERVICE_ACCOUNT)

! gsutil iam ch serviceAccount:{SERVICE_ACCOUNT}:roles/storage.admin $BUCKET_NAME

! gcloud config set project $PROJECT_ID
! gcloud projects add-iam-policy-binding --no-user-output-enabled {PROJECT_ID} --member=serviceAccount:{SERVICE_ACCOUNT} --role="roles/storage.admin"
! gcloud projects add-iam-policy-binding --no-user-output-enabled {PROJECT_ID} --member=serviceAccount:{SERVICE_ACCOUNT} --role="roles/aiplatform.user"
```

## 搭配 Meta Llama 3.1、3.2 與 vLLM 使用 Hugging Face

> [!NOTE]
> **注意：** 存取這些模型需要分享您的聯絡資訊，並接受 Meta 隱私權政策中所述的使用條款。您的請求隨後會由存放區作者審核。

Meta 的 Llama 3.1 與 3.2 系列提供多種多語言大型語言模型（LLM），專為各種用途的高品質文字產生而設計。這些模型經過預先訓練與指令微調，擅長多語言對話、摘要與代理擷取等工作。在使用 Llama 3.1 與 3.2 模型之前，您必須同意其使用條款，如螢幕截圖所示。vLLM 程式庫提供開放原始碼的精簡供應環境，針對延遲、記憶體效率與可擴充性進行最佳化。
![Meta LLama 3 Community License Agreement](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/meta_llama_agreement.png) **圖 1：Meta LLama 3 Community License Agreement**

### Meta Llama 3.1 與 3.2 系列概觀

Llama 3.1 與 3.2 系列分別因應不同的部署規模與模型大小，為多語言對話工作及其他用途提供彈性選項。如要進一步瞭解，請參閱 [Llama 概觀頁面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama#meta-models)。

- **純文字**：Llama 3.2 系列的多語言大型語言模型（LLM）是預先訓練與指令微調的生成式模型集合，大小為 1B 與 3B（文字輸入、文字輸出）。
- **Vision 與 Vision Instruct**：Llama 3.2-Vision 系列的多模態大型語言模型（LLM）是預先訓練與指令微調的圖片推理生成式模型集合，大小為 11B 與 90B（文字加圖片輸入、文字輸出）。最佳化：與 Llama 3.1 一樣，3.2 模型專為多語言對話量身打造，在擷取與摘要工作上表現良好，在標準基準測試中取得頂尖成果。
- **模型架構**：Llama 3.2 也採用自迴歸 transformer 架構，並應用 SFT 與 RLHF，使模型在有用性與安全性方面對齊。

### Hugging Face 使用者存取 token

本教學課程需要 Hugging Face Hub 的讀取存取 token 才能存取必要的資源。請按照下列步驟設定您的驗證：
![Hugging Face Access Token Settings](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/access_token_settings_link.png) **圖 2：Hugging Face Access Token Settings**

1. 產生讀取存取 token：

   - 前往您的 [Hugging Face 帳戶設定](https://huggingface.co/settings/tokens)。
   - 建立新的 token，指派 Read 角色，並安全地儲存該 token。
2. 使用 token：

   - 視教學課程需要，使用產生的 token 進行驗證並存取公開或私人存放區。

![Manage Hugging Face Access Token](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/manage_access_token.png) **圖 3：Manage Hugging Face Access Token**

這項設定可確保您擁有適當層級的存取權限，而不會有不必要的權限。這些做法能提升安全性，避免 token 意外外洩。如要進一步瞭解如何設定存取 token，請造訪 Hugging Face Access Tokens [頁面](https://huggingface.co/docs/hub/en/security-tokens)。

避免公開或在線上分享或暴露您的 token。當您在部署期間將 token 設為環境變數時，它在您的專案中保持私密。Gemini Enterprise Agent Platform 會確保其安全，防止其他使用者存取您的模型與端點。

如要進一步瞭解如何保護您的存取 token，請參閱 [Hugging Face Access Tokens - Best Practices](https://huggingface.co/docs/hub/en/security-tokens#best-practices)。

## 使用 vLLM 部署純文字 Llama 3.1 模型

對於生產層級的大型語言模型部署，vLLM 提供有效率的供應解決方案，能最佳化記憶體用量、降低延遲並提升輸送量。這使它特別適合處理較大的 Llama 3.1 模型以及多模態 Llama 3.2 模型。

> [!NOTE]
> **注意：** 建議的供應設定：本範例建議使用 A100 80G 或 H100 GPU，以獲得最佳的供應效率與效能。這些 GPU 目前容易取得，是部署這些模型的首選選項。

### 步驟 1：選擇要部署的模型

選擇要部署的 Llama 3.1 模型變體。可用選項包括各種大小與指令微調版本：

```python
base_model_name = "Meta-Llama-3.1-8B"  # @param ["Meta-Llama-3.1-8B", "Meta-Llama-3.1-8B-Instruct", "Meta-Llama-3.1-70B", "Meta-Llama-3.1-70B-Instruct", "Meta-Llama-3.1-405B-FP8", "Meta-Llama-3.1-405B-Instruct-FP8"]
hf_model_id = "meta-Llama/" + base_model_name
```

### 步驟 2：檢查部署硬體與配額

部署函式會依據模型大小設定適當的 GPU 與機器類型，並檢查該區域中特定專案的配額：

```python
if "8b" in base_model_name.lower():
    accelerator_type = "NVIDIA_L4"
    machine_type = "g2-standard-12"
    accelerator_count = 1
elif "70b" in base_model_name.lower():
    accelerator_type = "NVIDIA_L4"
    machine_type = "g2-standard-96"
    accelerator_count = 8
elif "405b" in base_model_name.lower():
    accelerator_type = "NVIDIA_H100_80GB"
    machine_type = "a3-highgpu-8g"
    accelerator_count = 8
else:
    raise ValueError(f"Recommended GPU setting not found for: {accelerator_type} and {base_model_name}.")
```

在您指定的區域驗證 GPU 配額可用性：

```python
common_util.check_quota(
    project_id=PROJECT_ID,
    region=REGION,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    is_for_training=False,
)
```

### 步驟 3：使用 vLLM 檢查模型

下列函式會將模型上傳至 Gemini Enterprise Agent Platform、設定部署設定，並使用 vLLM 將其部署至端點。

1. **Docker 映像檔**：部署使用預先建置的 vLLM Docker 映像檔，以有效率地供應模型。
2. **設定**：設定記憶體利用率、模型長度及其他 vLLM 設定。如要進一步瞭解伺服器支援的引數，請造訪 vLLM 官方文件頁面。
3. **環境變數**：設定用於驗證與部署來源的環境變數。

```python
def deploy_model_vllm(
    model_name: str,
    model_id: str,
    service_account: str,
    base_model_id: str = None,
    machine_type: str = "g2-standard-8",
    accelerator_type: str = "NVIDIA_L4",
    accelerator_count: int = 1,
    gpu_memory_utilization: float = 0.9,
    max_model_len: int = 4096,
    dtype: str = "auto",
    enable_trust_remote_code: bool = False,
    enforce_eager: bool = False,
    enable_lora: bool = False,
    max_loras: int = 1,
    max_cpu_loras: int = 8,
    use_dedicated_endpoint: bool = False,
    max_num_seqs: int = 256,
) -> Tuple[aiplatform.Model, aiplatform.Endpoint]:
    """Deploys trained models with vLLM into Agent Platform."""
    endpoint = aiplatform.Endpoint.create(
        display_name=f"{model_name}-endpoint",
        dedicated_endpoint_enabled=use_dedicated_endpoint,
    )

    if "8b" in base_model_name.lower():
        accelerator_type = "NVIDIA_L4"
        machine_type = "g2-standard-12"
        accelerator_count = 1
    elif "70b" in base_model_name.lower():
        accelerator_type = "NVIDIA_L4"
        machine_type = "g2-standard-96"
        accelerator_count = 8
    elif "405b" in base_model_name.lower():
        accelerator_type = "NVIDIA_H100_80GB"
        machine_type = "a3-highgpu-8g"
        accelerator_count = 8
    else:
        raise ValueError(f"Recommended GPU setting not found for: {accelerator_type} and {base_model_name}.")

    common_util.check_quota(
        project_id=PROJECT_ID,
        region=REGION,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        is_for_training=False,
    )

    vllm_args = [
        "python", "-m", "vllm.entrypoints.api_server",
        "--host=0.0.0.0",
        "--port=8080",
        f"--model={model_id}",
        f"--tensor-parallel-size={accelerator_count}",
        "--swap-space=16",
        f"--gpu-memory-utilization={gpu_memory_utilization}",
        f"--max-model-len={max_model_len}", f"--dtype={dtype}",
        f"--max-loras={max_loras}", f"--max-cpu-loras={max_cpu_loras}",
        f"--max-num-seqs={max_num_seqs}", "--disable-log-stats"
    ]

    if enable_trust_remote_code:
        vllm_args.append("--trust-remote-code")
    if enforce_eager:
        vllm_args.append("--enforce-eager")
    if enable_lora:
        vllm_args.append("--enable-lora")
    if model_type:
        vllm_args.append(f"--model-type={model_type}")

    env_vars = {
        "MODEL_ID": model_id,
        "DEPLOY_SOURCE": "notebook",
        "HF_TOKEN": HF_TOKEN
    }

    model = aiplatform.Model.upload(
        display_name=model_name,
        serving_container_image_uri=VLLM_DOCKER_URI,
        serving_container_args=vllm_args,
        serving_container_ports=[8080],
        serving_container_predict_route="/generate",
        serving_container_health_route="/ping",
        serving_container_environment_variables=env_vars,
        serving_container_shared_memory_size_mb=(16 * 1024),
        serving_container_deployment_timeout=7200,
    )
    print(f"Deploying {model_name} on {machine_type} with {accelerator_count} {accelerator_type} GPU(s).")

    model.deploy(
        endpoint=endpoint,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        deploy_request_timeout=1800,
        service_account=service_account,
    )
    print("endpoint_name:", endpoint.name)

    return model, endpoint
```

### 步驟 4：執行部署

以選定的模型與設定執行部署函式。這個步驟會部署模型，並傳回模型與端點執行個體：

```python
HF_TOKEN = ""

VLLM_DOCKER_URI = "us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241001_0916_RC00"

model_name = common_util.get_job_name_with_datetime(prefix=f"{base_model_name}-serve-vllm")
gpu_memory_utilization = 0.9
max_model_len = 4096
max_loras = 1

models["vllm_gpu"], endpoints["vllm_gpu"] = deploy_model_vllm(
    model_name=common_util.get_job_name_with_datetime(prefix=f"{base_model_name}-serve"),
    model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type=machine_type,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    gpu_memory_utilization=gpu_memory_utilization,
    max_model_len=max_model_len,
    max_loras=max_loras,
    enforce_eager=True,
    enable_lora=True,
    use_dedicated_endpoint=use_dedicated_endpoint,
)
```

執行這段程式碼範例後，您的 Llama 3.1 模型就會部署在 Gemini Enterprise Agent Platform 上，並可透過指定的端點存取。您可以與它互動，執行文字產生、摘要與對話等推論工作。視模型大小而定，新模型部署最長可能需要一小時。您可以在線上預測中查看進度。
![Llama 3.1 Deployment Endpoint in Agent Platform Dashboard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/vertexai_llama3_1_endpoint.png) **圖 4：Agent Platform 儀表板中的 Llama 3.1 部署端點**

## 在 Gemini Enterprise Agent Platform 上使用 Llama 3.1 進行預測

成功將 Llama 3.1 模型部署至 Gemini Enterprise Agent Platform 後，您可以將文字提示詞傳送至端點，開始進行預測。本節提供一個範例，說明如何以各種可自訂的參數產生回應，以控制輸出。

### 步驟 1：定義您的提示詞與參數

先設定您的文字提示詞與取樣參數，引導模型的回應。主要參數如下：

- **`prompt`**：您希望模型產生回應的輸入文字。例如，prompt = "What is a car?"。
- **`max_tokens`**：產生輸出中的 token 數量上限。降低這個數值有助於避免逾時問題。
- **`temperature`**：控制預測的隨機性。數值越高（例如 1.0），多樣性越高；數值越低（例如 0.5），輸出越集中。
- **`top_p`**：將取樣池限制在累積機率最高的部分。例如，將 top_p 設為 0.9，只會考慮累積機率前 90% 內的 token。
- **`top_k`**：將取樣限制在最可能的 k 個 token。例如，將 top_k 設為 50，只會從前 50 個 token 中取樣。
- **`raw_response`**：若為 True，傳回原始模型輸出。若為 False，套用額外格式，結構為 "Prompt:\\n{prompt}\\nOutput:\\n{output}"。
- **`lora_id`**（選用）：要套用 Low-Rank Adaptation (LoRA) 權重的 LoRA 權重檔案路徑。可以是 Cloud Storage 值區或 Hugging Face 存放區 URL。請注意，這只有在部署引數中設定 `--enable-lora` 時才有效。動態 LoRA 不支援多模態模型。

```python
prompt = "What is a car?"
max_tokens = 50
temperature = 1.0
top_p = 1.0
top_k = 1
raw_response = False
lora_id = ""
```

### 步驟 2：傳送預測請求

執行個體設定完成後，您可以將預測請求傳送至已部署的 Gemini Enterprise Agent Platform 端點。這個範例示範如何進行預測並印出結果：

```python
response = endpoints["vllm_gpu"].predict(
    instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
)

for prediction in response.predictions:
    print(prediction)
```

### 輸出範例

以下是模型可能如何回應提示詞 "What is a car?" 的範例：

    Human: What is a car?
    Assistant: A car, or a motor car, is a road-connected human-transportation system
    used to move people or goods from one place to another.

### 其他注意事項

- **審核**：為確保內容安全，您可以使用 Agent Platform 的文字審核功能來審核產生的文字。
- **處理逾時**：如果您遇到 `ServiceUnavailable: 503` 等問題，請嘗試降低 `max_tokens` 參數。

這種方法提供彈性的方式，讓您使用不同的取樣技術與 LoRA 適配器與 Llama 3.1 模型互動，適用於從一般用途文字產生到特定工作回應的各種用途。

## 使用 vLLM 部署多模態 Llama 3.2 模型

本節將引導您將預先建置的 Llama 3.2 模型上傳至 Model Registry，並部署至 Gemini Enterprise Agent Platform 端點。視模型大小而定，部署時間最長可能需要一小時。Llama 3.2 模型有多模態版本，支援文字與圖片輸入。vLLM 支援：

- 純文字格式
- 單張圖片加文字格式

這些格式使 Llama 3.2 適用於同時需要視覺與文字處理的應用。

### 步驟 1：選擇要部署的模型

指定您要部署的 Llama 3.2 模型變體。下列範例使用 `Llama-3.2-11B-Vision` 作為選定模型，但您可以依需求從其他可用選項中選擇。

```python
base_model_name = "Llama-3.2-11B-Vision"  # @param ["Llama-3.2-1B", "Llama-3.2-1B-Instruct", "Llama-3.2-3B", "Llama-3.2-3B-Instruct", "Llama-3.2-11B-Vision", "Llama-3.2-11B-Vision-Instruct", "Llama-3.2-90B-Vision", "Llama-3.2-90B-Vision-Instruct"]
hf_model_id = "meta-Llama/" + base_model_name
```

### 步驟 2：設定硬體與資源

為模型大小選取適當的硬體。vLLM 可以依模型的運算需求使用不同的 GPU：

- 1B 與 3B 模型：使用 NVIDIA L4 GPU。
- 11B 模型：使用 NVIDIA A100 GPU。
- 90B 模型：使用 NVIDIA H100 GPU。

這個範例依據模型選取設定部署：

```python
if "3.2-1B" in base_model_name or "3.2-3B" in base_model_name:
    accelerator_type = "NVIDIA_L4"
    machine_type = "g2-standard-8"
    accelerator_count = 1
elif "3.2-11B" in base_model_name:
    accelerator_type = "NVIDIA_TESLA_A100"
    machine_type = "a2-highgpu-1g"
    accelerator_count = 1
elif "3.2-90B" in base_model_name:
    accelerator_type = "NVIDIA_H100_80GB"
    machine_type = "a3-highgpu-8g"
    accelerator_count = 8
else:
    raise ValueError(f"Recommended GPU setting not found for: {base_model_name}.")
```

請確認您擁有必要的 GPU 配額：

```python
common_util.check_quota(
    project_id=PROJECT_ID,
    region=REGION,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    is_for_training=False,
)
```

### 步驟 3：使用 vLLM 部署模型

下列函式處理 Llama 3.2 模型在 Gemini Enterprise Agent Platform 上的部署。它會設定模型的環境、記憶體利用率與 vLLM 設定，以有效率地供應模型。

```python
def deploy_model_vllm(
    model_name: str,
    model_id: str,
    service_account: str,
    base_model_id: str = None,
    machine_type: str = "g2-standard-8",
    accelerator_type: str = "NVIDIA_L4",
    accelerator_count: int = 1,
    gpu_memory_utilization: float = 0.9,
    max_model_len: int = 4096,
    dtype: str = "auto",
    enable_trust_remote_code: bool = False,
    enforce_eager: bool = False,
    enable_lora: bool = False,
    max_loras: int = 1,
    max_cpu_loras: int = 8,
    use_dedicated_endpoint: bool = False,
    max_num_seqs: int = 12,
    model_type: str = None,
) -> Tuple[aiplatform.Model, aiplatform.Endpoint]:
    """Deploys trained models with vLLM into Agent Platform."""
    endpoint = aiplatform.Endpoint.create(
        display_name=f"{model_name}-endpoint",
        dedicated_endpoint_enabled=use_dedicated_endpoint,
    )

    if not base_model_id:
        base_model_id = model_id

    vllm_args = [
        "python",
        "-m",
        "vllm.entrypoints.api_server",
        "--host=0.0.0.0",
        "--port=8080",
        f"--model={model_id}",
        f"--tensor-parallel-size={accelerator_count}",
        "--swap-space=16",
        f"--gpu-memory-utilization={gpu_memory_utilization}",
        f"--max-model-len={max_model_len}",
        f"--dtype={dtype}",
        f"--max-loras={max_loras}",
        f"--max-cpu-loras={max_cpu_loras}",
        f"--max-num-seqs={max_num_seqs}",
        "--disable-log-stats",
    ]

    if enable_trust_remote_code:
        vllm_args.append("--trust-remote-code")
    if enforce_eager:
        vllm_args.append("--enforce-eager")
    if enable_lora:
        vllm_args.append("--enable-lora")
    if model_type:
        vllm_args.append(f"--model-type={model_type}")

    env_vars = {
        "MODEL_ID": base_model_id,
        "DEPLOY_SOURCE": "notebook",
    }

    # HF_TOKEN is not a compulsory field and may not be defined.
    try:
        if HF_TOKEN:
            env_vars["HF_TOKEN"] = HF_TOKEN
    except NameError:
        pass

    model = aiplatform.Model.upload(
        display_name=model_name,
        serving_container_image_uri=VLLM_DOCKER_URI,
        serving_container_args=vllm_args,
        serving_container_ports=[8080],
        serving_container_predict_route="/generate",
        serving_container_health_route="/ping",
        serving_container_environment_variables=env_vars,
        serving_container_shared_memory_size_mb=(16 * 1024),
        serving_container_deployment_timeout=7200,
    )
    print(f"Deploying {model_name} on {machine_type} with {accelerator_count} {accelerator_type} GPU(s).")

    model.deploy(
        endpoint=endpoint,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        deploy_request_timeout=1800,
        service_account=service_account,
    )
    print("endpoint_name:", endpoint.name)

    return model, endpoint
```

### 步驟 4：執行部署

以設定好的模型與設定執行部署函式。這個函式會傳回模型與端點執行個體，供您用於推論。

```python
model_name = common_util.get_job_name_with_datetime(prefix=f"{base_model_name}-serve-vllm")
models["vllm_gpu"], endpoints["vllm_gpu"] = deploy_model_vllm(
    model_name=model_name
    model_id=hf_model_id,
    base_model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type=machine_type,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    gpu_memory_utilization=gpu_memory_utilization,
    max_model_len=max_model_len,
    enforce_eager=True,
    use_dedicated_endpoint=use_dedicated_endpoint,
    max_num_seqs=max_num_seqs,
)
```
![Llama 3.2 Deployment Endpoint in Agent Platform Dashboard](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/vertexai_llama3_2_endpoint.png) **圖 5：Agent Platform 儀表板中的 Llama 3.2 部署端點**

視模型大小而定，新模型部署最長可能需要一小時才能完成。您可以在線上預測中查看其進度。

## 在 Gemini Enterprise Agent Platform 上使用預設預測路徑以 vLLM 進行推論

本節將引導您在 Gemini Enterprise Agent Platform 上使用預設預測路徑，為 Llama 3.2 Vision 模型設定推論。您將使用 vLLM 程式庫有效率地供應模型，並透過傳送視覺提示詞搭配文字與模型互動。

開始之前，請確認您的模型端點已部署完成，並準備好進行預測。

### 步驟 1：定義您的提示詞與參數

這個範例提供圖片 URL 與文字提示詞，模型將處理這些輸入以產生回應。
![Sample Image Input for prompting Llama 3.2](https://images.pexels.com/photos/1254140/pexels-photo-1254140.jpeg) **圖 6：用於提示 Llama 3.2 的範例圖片輸入**

```python
image_url = "https://images.pexels.com/photos/1254140/pexels-photo-1254140.jpeg"

raw_prompt = "This is a picture of"

# Reference prompt formatting guidelines here: https://www.Llama.com/docs/model-cards-and-prompt-formats/Llama3_2/#-base-model-prompt
prompt = f"<|begin_of_text|><|image|>{raw_prompt}"
```

### 步驟 2：設定預測參數

調整下列參數以控制模型的回應：

```python
max_tokens = 64

temperature = 0.5

top_p = 0.95
```

### 步驟 3：準備預測請求

以圖片 URL、提示詞與其他參數設定預測請求。

```python
instances = [
    {
        "prompt": prompt,
        "multi_modal_data": {"image": image_url},
        "max_tokens": max_tokens,
        "temperature": temperature,
        "top_p": top_p,
    },
]
```

### 步驟 4：進行預測

將請求傳送至您的 Gemini Enterprise Agent Platform 端點，並處理回應：

```python
response = endpoints["vllm_gpu"].predict(instances=instances)

for raw_prediction in response.predictions:
    prediction = raw_prediction.split("Output:")
    print(prediction[1])
```

如果您遇到逾時問題（例如 `ServiceUnavailable: 503 Took too long to respond when processing`），請嘗試將 `max_tokens` 值降低至較小的數字，例如 20，以縮短回應時間。

## 在 Gemini Enterprise Agent Platform 上使用 OpenAI Chat Completion 以 vLLM 進行推論

本節說明如何使用 Gemini Enterprise Agent Platform 上的 OpenAI Chat Completions API，對 Llama 3.2 Vision 模型進行推論。這種方法讓您同時將圖片與文字提示詞傳送至模型，運用多模態功能，獲得更具互動性的回應。

### 步驟 1：執行 Llama 3.2 Vision Instruct 模型的部署

以設定好的模型與設定執行部署函式。這個函式會傳回模型與端點執行個體，供您用於推論。

```python
base_model_name = "Llama-3.2-11B-Vision-Instruct"
hf_model_id = f"meta-llama/{base_model_name}"
model_name = common_util.get_job_name_with_datetime(prefix=f"{base_model_name}-serve-vllm")
model, endpoint = deploy_model_vllm(
    model_name=model_name
    model_id=hf_model_id,
    base_model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type="a2-highgpu-1g",
    accelerator_type="NVIDIA_TESLA_A100",
    accelerator_count=1,
    gpu_memory_utilization=0.9,
    max_model_len=4096,
    enforce_eager=True,
    max_num_seqs=12,
)

```

### 步驟 2：設定端點資源

先為您的 Gemini Enterprise Agent Platform 部署設定端點資源名稱。

```python
ENDPOINT_RESOURCE_NAME = "projects/{}/locations/{}/endpoints/{}".format(
    PROJECT_ID, REGION, endpoint.name
)
```

### 步驟 3：安裝 OpenAI SDK 與驗證程式庫

如要使用 OpenAI 的 SDK 傳送請求，請確認已安裝必要的程式庫：

```python
!pip install -qU openai google-auth requests
```

### 步驟 4：定義聊天補全的輸入參數

設定要傳送至模型的圖片 URL 與文字提示詞。分別調整 `max_tokens` 與 `temperature`，以控制回應長度與隨機性。

```python
user_image = "https://images.freeimages.com/images/large-previews/ab3/puppy-2-1404644.jpg"
user_message = "Describe this image?"
max_tokens = 50
temperature = 1.0
```

### 步驟 5：設定驗證與基礎 URL

擷取您的憑證，並設定 API 請求的基礎 URL。

```python
import google.auth
import openai

creds, project = google.auth.default()
auth_req = google.auth.transport.requests.Request()
creds.refresh(auth_req)

BASE_URL = (
    f"https://{REGION}-aiplatform.googleapis.com/v1beta1/{ENDPOINT_RESOURCE_NAME}"
)
try:
    if use_dedicated_endpoint:
        BASE_URL = f"https://{DEDICATED_ENDPOINT_DNS}/v1beta1/{ENDPOINT_RESOURCE_NAME}"
except NameError:
    pass
```

### 步驟 6：傳送 Chat Completion 請求

使用 OpenAI 的 Chat Completions API，將圖片與文字提示詞傳送至您的 Gemini Enterprise Agent Platform 端點：

```python
client = openai.OpenAI(base_url=BASE_URL, api_key=creds.token)

model_response = client.chat.completions.create(
    model="",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": user_image}},
                {"type": "text", "text": user_message},
            ],
        }
    ],
    temperature=temperature,
    max_tokens=max_tokens,
)

print(model_response)
```

### （選用）步驟 7：重新連線至現有端點

如要重新連線至先前建立的端點，請使用端點 ID。如果您想重複使用端點而非建立新端點，這個步驟很有用。

```python
endpoint_name = ""
aip_endpoint_name = (
     f"projects/{PROJECT_ID}/locations/{REGION}/endpoints/{endpoint_name}"
)
endpoint = aiplatform.Endpoint(aip_endpoint_name)
```

這項設定提供彈性，讓您視需要切換新建立的端點與現有端點，使測試與部署更加流暢。

## 清理

為避免持續產生費用並釋放資源，請務必刪除已部署的模型、端點，以及選擇性地刪除本次實驗使用的儲存空間值區。

### 步驟 1：刪除端點與模型

下列程式碼會取消部署每個模型，並刪除相關聯的端點：

```python
# Undeploy model and delete endpoint
for endpoint in endpoints.values():
    endpoint.delete(force=True)

# Delete models
for model in models.values():
    model.delete()
```

### 步驟 2：（選用）刪除 Cloud Storage 值區

如果您專為本次實驗建立了 Cloud Storage 值區，可以將 delete_bucket 設為 True 來刪除它。這個步驟是選用的，但如果不再需要該值區，建議執行。

```python
delete_bucket = False
if delete_bucket:
    ! gsutil -m rm -r $BUCKET_NAME
```

按照這些步驟，您可以確保本教學課程使用的所有資源都已清理，減少實驗相關的不必要費用。

## 偵錯常見問題

本節提供指引，協助找出並解決在 Gemini Enterprise Agent Platform 上部署與推論 vLLM 模型期間常見的問題。

### 查看記錄

查看記錄，找出部署失敗或非預期行為的根本原因：

1. **前往 Gemini Enterprise Agent Platform Prediction Console：** 在 Google Cloud 控制台中前往 [Gemini Enterprise Agent Platform Prediction Console](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)。
2. **選取端點：** 按一下發生問題的端點。狀態會指出部署是否失敗。
3. **查看記錄：** 按一下端點，然後前往「Logs」分頁，或按一下「View logs」。這會將您導向 Cloud Logging，並篩選為只顯示該端點與模型部署專屬的記錄。您也可以直接透過 Cloud Logging 服務存取記錄。
4. **分析記錄：** 檢視記錄項目中的錯誤訊息、警告與其他相關資訊。查看時間戳記，將記錄項目與特定動作對應。留意資源限制（記憶體與 CPU）、驗證問題或設定錯誤等問題。

### 常見問題 1：部署期間 CUDA 記憶體不足（OOM）

當模型的記憶體用量超過可用的 GPU 容量時，就會發生 CUDA 記憶體不足（OOM）錯誤。

在純文字模型的情況下，我們使用下列引擎引數：

```python
base_model_name = "Meta-Llama-3.1-8B"
hf_model_id = f"meta-llama/{base_model_name}"
accelerator_type = "NVIDIA_L4"
accelerator_count = 1
machine_type = "g2-standard-12"
accelerator_count: int = 1
gpu_memory_utilization = 0.9
max_model_len = 4096
dtype = "auto"
max_num_seqs = 256
```

在多模態模型的情況下，我們使用下列引擎引數：

```python
base_model_name = "Llama-3.2-11B-Vision-Instruct"
hf_model_id = f"meta-llama/{base_model_name}"
accelerator_type = "NVIDIA_L4"
accelerator_count = 1
machine_type = "g2-standard-12"
accelerator_count: int = 1
gpu_memory_utilization = 0.9
max_model_len = 4096
dtype = "auto"
max_num_seqs = 12
```

如同純文字模型的情況，將多模態模型以 max_num_seqs = 256 部署，可能會造成下列錯誤：

    [rank0]: torch.OutOfMemoryError: CUDA out of memory. Tried to allocate 3.91 GiB. GPU 0 has a total capacity of 39.38 GiB of which 3.76 GiB is free. Including non-PyTorch memory, this process has 0 bytes memory in use. Of the allocated memory 34.94 GiB is allocated by PyTorch, and 175.15 MiB is reserved by PyTorch but unallocated. If reserved but unallocated memory is large try setting PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True to avoid fragmentation.  See documentation for Memory Management  (https://pytorch.org/docs/stable/notes/cuda.html#environment-variables)

![Out of Memory (OOM) GPU Error Log](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/cuda_oom.png) **圖 7：記憶體不足（OOM）GPU 錯誤記錄**

瞭解 `max_num_seqs` 與 GPU 記憶體：

- `max_num_seqs` 參數定義模型能處理的並行請求數量上限。
- 模型處理的每個序列都會耗用 GPU 記憶體。總記憶體用量與 `max_num_seqs` 乘以每個序列的記憶體成正比。
- 純文字模型（如 Meta-Llama-3.1-8B）每個序列耗用的記憶體通常比多模態模型（如 Llama-3.2-11B-Vision-Instruct）少，後者同時處理文字與圖片。

檢視錯誤記錄（圖 8）：

- 記錄顯示在 GPU 上嘗試分配記憶體時發生 `torch.OutOfMemoryError`。
- 錯誤是因為模型的記憶體用量超過可用的 GPU 容量。NVIDIA L4 GPU 有 24 GB，將多模態模型的 `max_num_seqs` 參數設得太高會造成溢位。
- 記錄建議設定 `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` 以改善記憶體管理，不過這裡的主要問題是記憶體用量過高。

![Error message indicating that the Llama 3.2 deployment failed](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/llama3_2_failed_deployment.png) **圖 8：Llama 3.2 部署失敗** ![Model Version Details Panel](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/version_detail_panel.png) **圖 9：模型版本詳細資料面板**

如要解決這個問題，請前往 [Gemini Enterprise Agent Platform Prediction Console](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)，按一下端點。狀態應會指出部署失敗。按一下以查看記錄。確認 max-num-seqs = 256。這個數值對 Llama-3.2-11B-Vision-Instruct 而言太高，較適當的數值應為 12。

### 常見問題 2：需要 Hugging Face token

當模型受存取管控，需要適當的驗證憑證才能存取時，就會發生 Hugging Face token 錯誤。

下列螢幕截圖顯示 Google Cloud Log Explorer 中的一筆記錄項目，呈現與存取 Hugging Face 上託管的 Meta LLaMA-3.2-11B-Vision 模型相關的錯誤訊息。錯誤指出模型存取受限，需要驗證才能繼續。訊息明確指出「Cannot access gated repository for URL」，強調該模型受存取管控，需要適當的驗證憑證才能存取。這筆記錄項目有助於在處理外部存放區中受限資源時，疑難排解驗證問題。
![Error message indicating that a HuggingFace token is needed to access the model](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/hf_token_needed.png) **圖 10：Hugging Face Token 錯誤**

如要解決這個問題，請驗證您 Hugging Face 存取 token 的權限。複製最新 token，並部署新的端點。

### 常見問題 3：需要聊天範本

當預設聊天範本不再允許使用，且 tokenizer 未定義聊天範本時必須提供自訂聊天範本，就會發生聊天範本錯誤。

這個螢幕截圖顯示 Google Cloud Log Explorer 中的一筆記錄項目，其中 transformers 程式庫 4.44 版因缺少聊天範本而發生 ValueError。錯誤訊息指出，預設聊天範本不再允許使用，如果 tokenizer 未定義聊天範本，就必須提供自訂聊天範本。這個錯誤凸顯了該程式庫近期的變更：要求明確定義聊天範本，對於部署聊天型應用時的偵錯很有幫助。
![Error message indicating that a chat template is needed to access the model](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/chat_template_needed.png) **圖 11：需要聊天範本**

如要避開這個問題，請務必在部署期間使用 `--chat-template` 輸入引數提供聊天範本。範例範本可在 [vLLM 範例存放區](https://github.com/vllm-project/vllm/tree/main/examples)中找到。

### 常見問題 4：模型最大序列長度

當模型的最大序列長度（4096）大於 KV 快取可儲存的 token 數量上限（2256）時，就會發生模型最大序列長度錯誤。
![Model Max Seq Len](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/model_max_seq_len.png) **圖 12：最大序列長度過大**

ValueError: The model's max seq len (4096) is larger than the maximum number of
tokens that can be stored in KV cache (2256). Try increasing
`gpu_memory_utilization` or decreasing `max_model_len` when initializing the
engine.

如要解決這個問題，請將 max_model_len 設為 2048，小於 2256。另一個解決方法是使用更多或更大的 GPU。如果選擇使用更多 GPU，tensor-parallel-size 需要適當設定。

## Model Garden vLLM 容器版本說明

### 主要版本

#### 標準 vLLM

| **發布日期** | **架構** | **[vLLM 版本](https://github.com/vllm-project/vllm/releases)** | **容器 URI** |
|---|---|---|---|
| 2025 年 7 月 17 日 | ARM | v0.9.2 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250717_0916_arm_RC01 |
| 2025 年 7 月 10 日 | x86 | v0.9.2 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250710_0916_RC01 |
| 2025 年 6 月 20 日 | x86 | v0.9.1 之後，[commit](https://github.com/vllm-project/vllm/commit/5e666f72cdb1aa7dade649d92a45e93983937fd2) | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250620_0916_RC01 |
| 2025 年 6 月 11 日 | x86 | v0.9.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250611_0916_RC01 |
| 2025 年 6 月 2 日 | x86 | v0.9.0 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250601_0916_RC01 |
| 2025 年 5 月 6 日 | x86 | v0.8.5.post1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250506_0916_RC01 |
| 2025 年 4 月 29 日 | x86 | v0.8.4 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250429_0916_RC01, 20250430_0916_RC00_maas |
| 2025 年 4 月 17 日 | x86 | v0.8.4 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250417_0916_RC01 |
| 2025 年 4 月 10 日 | x86 | v0.8.3 之後，[commit](https://github.com/vllm-project/vllm/commit/098900d7c2b53324687977eece400f634755cf51) | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250410_0917_RC01 |
| 2025 年 4 月 7 日 | x86 | v0.8.3 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250407_0917_RC01, 20250407_0917_RC0120250429_0916_RC00_maas |
| 2025 年 4 月 7 日 | x86 | v0.8.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250404_0916_RC01 |
| 2025 年 4 月 5 日 | x86 | v0.8.2 之後，[commit](https://github.com/vllm-project/vllm/commit/55acf86bf817cca4baf9ed7a3f6e23be510d0198) | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250405_1205_RC01 |
| 2025 年 3 月 31 日 | x86 | v0.8.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250401_0916_RC01 |
| 2025 年 3 月 26 日 | x86 | v0.8.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250327_0916_RC01 |
| 2025 年 3 月 23 日 | x86 | v0.8.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250324_0916_RC01 |
| 2025 年 3 月 21 日 | x86 | v0.8.1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250321_0916_RC01 |
| 2025 年 3 月 11 日 | x86 | v0.7.3 之後，[commit](https://github.com/vllm-project/vllm/commit/f6bb18fd9a19e5e4fb1991339638fc666d06b27a) | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250312_0916_RC01 |
| 2025 年 3 月 3 日 | x86 | v0.7.2 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250304_0916_RC01 |
| 2025 年 1 月 14 日 | x86 | v0.6.4.post1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250114_0916_RC00_maas |
| 2024 年 12 月 2 日 | x86 | v0.6.4.post1 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241202_0916_RC00_maas |
| 2024 年 11 月 12 日 | x86 | v0.6.2 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241112_0916_RC00_maas |
| 2024 年 10 月 16 日 | x86 | v0.6.2 | us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20241016_0916_RC00_maas |

#### 最佳化 vLLM

> [!WARNING]
> **已淘汰：** Optimized vLLM 容器的開發已停止。

| **發布日期** | **架構** | **容器 URI** |
|---|---|---|
| 2025 年 1 月 21 日 | x86 | us-docker.pkg.dev/vertex-ai-restricted/vertex-vision-model-garden-dockers/pytorch-vllm-optimized-serve:20250121_0835_RC00 |
| 2024 年 10 月 29 日 | x86 | us-docker.pkg.dev/vertex-ai-restricted/vertex-vision-model-garden-dockers/pytorch-vllm-optimized-serve:20241029_0835_RC00 |

### 其他版本

VMG 標準 vLLM 容器版本的完整清單可在 [Artifact Registry 頁面](https://us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve)中找到。

實驗狀態的 vLLM-TPU 版本以 `<yyyymmdd_hhmm_tpu_experimental_RC00>` 標記。