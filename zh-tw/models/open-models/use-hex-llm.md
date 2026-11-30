---
title: "使用 Hex-LLM"
original_title: "Use Hex-LLM"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
> **Deprecated:** Hex-LLM 已淘汰。請改用 [vLLM TPU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm-tpu.md.txt)。

Hex-LLM 是搭配 XLA 的高效率大型語言模型（LLM）供應服務，也是
Gemini Enterprise Agent Platform 的 LLM 供應架構，專為
[Cloud TPU](https://docs.cloud.google.com/tpu) 硬體設計並最佳化。Hex-LLM 結合了連續批次處理與 [PagedAttention](https://arxiv.org/abs/2309.06180) 等 LLM 供應技術，以及
Gemini Enterprise Agent Platform 針對
[XLA](https://openxla.org/xla) 與 Cloud TPU 量身打造的最佳化。它是在 Cloud TPU 上針對開放原始碼模型的高效率、
低成本 LLM 供應服務。

Hex-LLM 可在
[Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中透過模型
playground、一鍵部署與筆記本取得。

## 功能

Hex-LLM 以開放原始碼專案為基礎，並加入 Google 針對 XLA
與 Cloud TPU 的自有最佳化。Hex-LLM 在提供
常用 LLM 時可達到高輸送量與低延遲。

Hex-LLM 包含下列最佳化：

- 以 token 為基礎的連續批次處理演算法，協助確保模型在大量並行請求下充分利用硬體。
- 針對 XLA 最佳化的注意力核心（attention kernel）完整重寫。
- 彈性且可組合的資料平行與張量平行策略，搭配高度最佳化的權重分片方法，可在多個 Cloud TPU 晶片上有效率地執行 LLM。

Hex-LLM 支援各式各樣的密集與稀疏 LLM：

- Gemma 2B and 7B
- Gemma-2 9B and 27B
- Llama-2 7B, 13B and 70B
- Llama-3 8B and 70B
- Llama-3.1 8B and 70B
- Llama-3.2 1B and 3B
- Llama-3.3 70B
- Llama-Guard-3 1B and 8B
- Llama-4 Scout-17B-16E
- Mistral 7B
- Mixtral 8x7B and 8x22B
- Phi-3 mini and medium
- Phi-4, Phi-4 reasoning and reasoning plus
- Qwen-2 0.5B, 1.5B and 7B
- Qwen-2.5 0.5B, 1.5B, 7B, 14B and 32B

> [!NOTE]
> **Note:** Hex-LLM 可以全精確度或量化（int8、int4）精確度提供 70B 模型。

Hex-LLM 也提供多種功能，例如下列各項：

- Hex-LLM 包含在單一容器中。Hex-LLM 將 API 伺服器、推論引擎與受支援的模型打包成單一 Docker 映像以供部署。
- 與 [Hugging Face models](https://huggingface.co/models) 格式相容。Hex-LLM 可以從本機磁碟、Hugging Face Hub 與 Cloud Storage 值區載入 Hugging Face 模型。
- 使用 [bitsandbytes](https://github.com/TimDettmers/bitsandbytes) 與 [AWQ](https://github.com/mit-han-lab/llm-awq) 進行量化。
- 動態 [LoRA](https://arxiv.org/abs/2106.09685) 載入。Hex-LLM 能在供應期間透過讀取請求引數來載入 LoRA 權重。

### 進階功能

Hex-LLM 支援下列進階功能：

- 多主機供應
- 分離式供應 \[實驗性\]
- 前置詞快取
- 4 位元量化支援

#### 多主機供應

Hex-LLM 現在支援以[多主機 TPU 切片](https://docs.cloud.google.com/tpu/docs/tpus-in-gke#multi-host)提供模型。
這項功能讓您可以提供無法載入
單一主機 TPU VM 的大型模型；單一主機 TPU VM 最多包含八個 v5e 核心。

如要啟用這項功能，請在 Hex-LLM 容器引數中設定 `--num_hosts`，並
在 Vertex AI SDK 模型上傳請求中設定 `--tpu_topology`。下列
範例示範如何以 TPU 4x4 v5e
拓撲部署 Hex-LLM 容器，提供 Llama 3.1 70B bfloat16 模型：

```python
hexllm_args = [
    "--host=0.0.0.0",
    "--port=7080",
    "--model=meta-llama/Meta-Llama-3.1-70B",
    "--data_parallel_size=1",
    "--tensor_parallel_size=16",
    "--num_hosts=4",
    "--hbm_utilization_factor=0.9",
]

model = aiplatform.Model.upload(
    display_name=model_name,
    serving_container_image_uri=HEXLLM_DOCKER_URI,
    serving_container_command=["python", "-m", "hex_llm.server.api_server"],
    serving_container_args=hexllm_args,
    serving_container_ports=[7080],
    serving_container_predict_route="/generate",
    serving_container_health_route="/ping",
    serving_container_environment_variables=env_vars,
    serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
    serving_container_deployment_timeout=7200,
    location=TPU_DEPLOYMENT_REGION,
)

model.deploy(
    endpoint=endpoint,
    machine_type=machine_type,
    tpu_topology="4x4",
    deploy_request_timeout=1800,
    service_account=service_account,
    min_replica_count=min_replica_count,
    max_replica_count=max_replica_count,
)
```

如需以多主機
TPU 拓撲部署 Hex-LLM 容器的端對端教學課程，請參閱 [Agent Platform Model Garden - Llama 3.1 (Deployment) notebook](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_llama3_1_deployment.ipynb)。

一般而言，啟用多主機供應所需的變更只有：

1. 將引數 `--tensor_parallel_size` 設為 TPU 拓撲內的核心總數。
2. 將引數 `--num_hosts` 設為 TPU 拓撲內的主機數量。
3. 以 Vertex AI SDK 模型上傳 API 設定 `--tpu_topology`。

#### 分離式供應 \[實驗性\]

Hex-LLM 現在支援分離式供應這項實驗性功能。它
只能在單一主機設定上啟用，且效能仍在調整中。

分離式供應是平衡每個請求的第一個 Token 時間
(TTFT) 與每個輸出 Token 時間 (TPOT)，以及整體
供應輸送量的有效方法。它將預填（prefill）階段與解碼（decode）階段分離為
不同的工作負載，讓兩者不會互相干擾。這種方法
特別適合設定了嚴格延遲需求的情境。

如要啟用這項功能，請在 Hex-LLM 容器引數中設定 `--disagg_topo`。
下列範例示範如何將 Hex-LLM 容器部署在
TPU v5e-8 上，提供 Llama 3.1 8B bfloat16 模型：

```python
hexllm_args = [
    "--host=0.0.0.0",
    "--port=7080",
    "--model=meta-llama/Llama-3.1-8B",
    "--data_parallel_size=1",
    "--tensor_parallel_size=2",
    "--disagg_topo=3,1",
    "--hbm_utilization_factor=0.9",
]

model = aiplatform.Model.upload(
    display_name=model_name,
    serving_container_image_uri=HEXLLM_DOCKER_URI,
    serving_container_command=["python", "-m", "hex_llm.server.api_server"],
    serving_container_args=hexllm_args,
    serving_container_ports=[7080],
    serving_container_predict_route="/generate",
    serving_container_health_route="/ping",
    serving_container_environment_variables=env_vars,
    serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
    serving_container_deployment_timeout=7200,
    location=TPU_DEPLOYMENT_REGION,
)

model.deploy(
    endpoint=endpoint,
    machine_type=machine_type,
    deploy_request_timeout=1800,
    service_account=service_account,
    min_replica_count=min_replica_count,
    max_replica_count=max_replica_count,
)
```

`--disagg_topo` 引數接受格式為 `"number_of_prefill_workers,number_of_decode_workers"` 的字串。
在前面的範例中，它設為 `"3,1"`，以設定三個預填工作器
與 1 個解碼工作器。每個工作器使用兩個 TPU v5e 核心。

#### 前置詞快取

前置詞快取可為提示詞開頭內容相同的提示詞降低第一個 Token 時間 (TTFT)，
例如全公司通用的前言、
常見的系統指令與多輪對話記錄。Hex-LLM 不必
重複處理相同的輸入 token，而是可以保留已處理輸入 token 運算的暫時
快取，以改善 TTFT。

如要啟用這項功能，請在 Hex-LLM 容器引數中設定 `--enable_prefix_cache_hbm`。
下列範例示範如何將 Hex-LLM
容器部署在 TPU v5e-8 上，提供 Llama 3.1 8B bfloat16 模型：

```python
hexllm_args = [
    "--host=0.0.0.0",
    "--port=7080",
    "--model=meta-llama/Llama-3.1-8B",
    "--data_parallel_size=1",
    "--tensor_parallel_size=4",
    "--hbm_utilization_factor=0.9",
    "--enable_prefix_cache_hbm",
]

model = aiplatform.Model.upload(
    display_name=model_name,
    serving_container_image_uri=HEXLLM_DOCKER_URI,
    serving_container_command=["python", "-m", "hex_llm.server.api_server"],
    serving_container_args=hexllm_args,
    serving_container_ports=[7080],
    serving_container_predict_route="/generate",
    serving_container_health_route="/ping",
    serving_container_environment_variables=env_vars,
    serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
    serving_container_deployment_timeout=7200,
    location=TPU_DEPLOYMENT_REGION,
)

model.deploy(
    endpoint=endpoint,
    machine_type=machine_type,
    deploy_request_timeout=1800,
    service_account=service_account,
    min_replica_count=min_replica_count,
    max_replica_count=max_replica_count,
)
```

Hex-LLM 採用前置詞快取，為超過
特定長度（預設為 512 個 token，可使用 `prefill_len_padding` 設定）的提示詞最佳化效能。
快取命中以此值的增量發生，確保快取的 token 數量
永遠是 `prefill_len_padding` 的倍數。聊天補全 API 回應中 `usage.prompt_tokens_details` 的 `cached_tokens` 欄位，表示
提示詞 token 中有多少是快取命中。

```json
"usage": {
  "prompt_tokens": 643,
  "total_tokens": 743,
  "completion_tokens": 100,
  "prompt_tokens_details": {
    "cached_tokens": 512
  }
}
```

#### 分塊預填

[Chunked prefill](https://arxiv.org/pdf/2308.16369) 將請求的預填
拆成較小的區塊，並將預填與解碼混合在一個批次步驟中。Hex-LLM
實作了分塊預填，以平衡第一個 Token 時間 (TTFT) 與
每個輸出 Token 時間 (TPOT)，並改善輸送量。

如要啟用這項功能，請在 Hex-LLM 容器引數中設定 `--enable_chunked_prefill`。下列範例示範如何將 Hex-LLM
容器部署在 TPU v5e-8 上，提供 Llama 3.1 8B 模型：

```python
hexllm_args = [
    "--host=0.0.0.0",
    "--port=7080",
    "--model=meta-llama/Llama-3.1-8B",
    "--data_parallel_size=1",
    "--tensor_parallel_size=4",
    "--hbm_utilization_factor=0.9",
    "--enable_chunked_prefill",
]

model = aiplatform.Model.upload(
    display_name=model_name,
    serving_container_image_uri=HEXLLM_DOCKER_URI,
    serving_container_command=["python", "-m", "hex_llm.server.api_server"],
    serving_container_args=hexllm_args,
    serving_container_ports=[7080],
    serving_container_predict_route="/generate",
    serving_container_health_route="/ping",
    serving_container_environment_variables=env_vars,
    serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
    serving_container_deployment_timeout=7200,
    location=TPU_DEPLOYMENT_REGION,
)

model.deploy(
    endpoint=endpoint,
    machine_type=machine_type,
    deploy_request_timeout=1800,
    service_account=service_account,
    min_replica_count=min_replica_count,
    max_replica_count=max_replica_count,
)
```

#### 4 位元量化支援

量化是一種降低執行推論的運算與記憶體成本的技術，方法是使用 INT8 或 INT4 等低精確度
資料類型來表示權重或啟用值，而非通常的 BF16 或 FP32。

Hex-LLM 支援 INT8 僅權重量化。擴充支援包括使用 AWQ 零點量化之 INT4 權重的模型。Hex-LLM 支援
Mistral、Mixtral 與 Llama 模型系列的 INT4 變體。

提供量化模型時不需要額外的旗標。

## 在 Model Garden 中開始使用

Hex-LLM Cloud TPU 供應容器已整合至
Model Garden。您可以透過
playground、一鍵部署與 Colab Enterprise 筆記本
範例，存取這項供應技術，適用於多種模型。

### 使用 playground

Model Garden playground 是預先部署的 Agent Platform
端點，可透過在模型資訊卡中傳送請求來連線。

1. 輸入提示詞，並可視需要包含您請求的引數。

2. 按一下 **SUBMIT**，快速取得模型回應。

[以 Gemma 試用](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/335)！

### 使用一鍵部署

您可以使用
模型資訊卡，以 Hex-LLM 部署自訂的 Agent Platform 端點。

1. 前往[模型資訊卡頁面](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/335)，
   然後按一下 **Deploy**。

2. 針對您要使用的模型變體，選取要部署的 [Cloud TPU
   v5e 機器類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-tpu#deploy_a_model)。

3. 按一下底部的 **Deploy** 以開始部署程序。您會收到
   兩封電子郵件通知；一封在模型上傳完成時寄出，另一封在
   端點就緒時寄出。

### 使用 Colab Enterprise 筆記本

為了彈性與自訂，您可以使用 Colab Enterprise
筆記本範例，透過 Agent Platform SDK for Python 以 Hex-LLM 部署 Agent Platform 端點。

1. 前往模型資訊卡頁面，然後按一下 **Open notebook**。

2. 選取 Vertex Serving 筆記本。該筆記本會在
   Colab Enterprise 中開啟。

3. 逐步執行筆記本，使用 Hex-LLM 部署模型，並將
   預測請求傳送至端點。部署的程式碼片段
   如下：

```python
hexllm_args = [
    f"--model=google/gemma-2-9b-it",
    f"--tensor_parallel_size=4",
    f"--hbm_utilization_factor=0.8",
    f"--max_running_seqs=512",
]
hexllm_envs = {
    "PJRT_DEVICE": "TPU",
    "MODEL_ID": "google/gemma-2-9b-it",
    "DEPLOY_SOURCE": "notebook",
}
model = aiplatform.Model.upload(
    display_name="gemma-2-9b-it",
    serving_container_image_uri=HEXLLM_DOCKER_URI,
    serving_container_command=[
        "python", "-m", "hex_llm.server.api_server"
    ],
    serving_container_args=hexllm_args,
    serving_container_ports=[7080],
    serving_container_predict_route="/generate",
    serving_container_health_route="/ping",
    serving_container_environment_variables=hexllm_envs,
    serving_container_shared_memory_size_mb=(16 * 1024),
    serving_container_deployment_timeout=7200,
)

endpoint = aiplatform.Endpoint.create(display_name="gemma-2-9b-it-endpoint")
model.deploy(
    endpoint=endpoint,
    machine_type="ct5lp-hightpu-4t",
    deploy_request_timeout=1800,
    service_account="<your-service-account>",
    min_replica_count=1,
    max_replica_count=1,
)
```

Colab 筆記本範例包括：

- [Gemma 2 deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)
- [CodeGemma deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_codegemma_deployment_on_vertex.ipynb)
- [Llama 3.2 deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_llama3_2_deployment.ipynb)
- [Llama 3.1 deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_llama3_1_deployment.ipynb)
- [Phi-3 deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_phi3_deployment.ipynb)
- [Qwen2 deployment](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_qwen2_deployment.ipynb)

### 設定伺服器引數與環境變數

您可以設定下列引數來啟動 Hex-LLM 伺服器。您可以調整
這些引數，以最符合您的預期使用情境與需求。請注意，
一鍵部署的引數是預先定義的，以提供最容易的
部署體驗。如要自訂引數，您可以以
筆記本範例為參考基礎，並據此設定引數。

*Model*

- `--model`：要載入的模型。您可以指定 Hugging Face 模型 ID、Cloud Storage 值區路徑（`gs://my-bucket/my-model`）或本機路徑。模型構件預期遵循 Hugging Face 格式，並使用 [safetensors](https://huggingface.co/docs/safetensors/en/index) 檔案作為模型權重。Llama、Gemma 2 與 Mistral/Mixtral 支援 [BitsAndBytes](https://huggingface.co/docs/bitsandbytes/main/en/index) int8 與 [AWQ](https://huggingface.co/docs/transformers/main/en/quantization/awq) 量化模型構件。
- `--tokenizer`：要載入的 [tokenizer](https://huggingface.co/docs/transformers/en/main_classes/tokenizer)。這可以是 Hugging Face 模型 ID、[Cloud Storage](https://cloud.google.com/storage) 值區路徑（`gs://my-bucket/my-model`）或本機路徑。如果未設定此引數，預設為 `--model` 的值。
- `--tokenizer_mode`：tokenizer 模式。可能的選項為 `["auto", "slow"]`。預設值為 `"auto"`。如果設為 `"auto"`，可用時會使用快速 tokenizer。慢速 tokenizer 以 Python 撰寫，由 Transformers 程式庫提供；提供效能改善的快速 tokenizer 以 Rust 撰寫，由 Tokenizers 程式庫提供。如要進一步瞭解，請參閱 [Hugging Face documentation](https://huggingface.co/learn/nlp-course/chapter6/3)。
- `--trust_remote_code`：是否允許 Hugging Face 模型存放庫中定義的遠端程式碼檔案。預設值為 `False`。
- `--load_format`：要載入的模型檢查點格式。可能的選項為 `["auto", "dummy"]`。預設值為 `"auto"`。如果設為 `"auto"`，模型權重會以 safetensors 格式載入。如果設為 `"dummy"`，模型權重會隨機初始化。將其設為 `"dummy"` 對實驗很有用。
- `--max_model_len`：要為模型提供的最大上下文長度（輸入長度加上輸出長度）。預設值讀取自 Hugging Face 格式的模型設定檔：`config.json`。較大的最大上下文長度需要更多 TPU 記憶體。
- `--sliding_window`：如果設定，此引數會覆寫模型用於[滑動視窗注意力](https://arxiv.org/abs/2004.05150)的視窗大小。將此引數設為較大的值，會讓注意力機制包含更多 token，並接近標準自我注意力的效果。此引數僅供實驗使用。一般使用情境下，建議使用模型原始的視窗大小。
- `--seed`：用於初始化所有隨機數產生器的種子。變更此引數可能會透過改變取樣為下一個 token 的 token，影響相同提示詞的生成輸出。預設值為 `0`。

*Inference engine*

- `--num_hosts`：要執行的主機數量。預設值為 `1`。如需詳細資訊，請參閱 [TPU v5e configuration](https://docs.cloud.google.com/tpu/docs/v5e.md.txt#tpu-v5e-config) 的文件。
- `--disagg_topo`：以實驗性功能分離式供應定義預填工作器與解碼工作器的數量。預設值為 `None`。此引數遵循格式：`"number_of_prefill_workers,number_of_decode_workers"`。
- `--data_parallel_size`：資料平行複本的數量。預設值為 `1`。將其從 `1` 設為 `N`，大約可將輸送量提升 `N` 倍，同時維持相同延遲。
- `--tensor_parallel_size`：張量平行複本的數量。預設值為 `1`。增加張量平行複本的數量通常可改善延遲，因為它透過縮小矩陣大小來加速矩陣乘法。
- `--worker_distributed_method`：啟動工作器的分散式方法。使用 `mp` 代表 [multiprocessing](https://docs.python.org/3/library/multiprocessing.html) 模組，或使用 `ray` 代表 [Ray](https://docs.ray.io/) 程式庫。預設值為 `mp`。
- `--enable_jit`：是否啟用 [JIT (Just-in-Time Compilation)](https://jax.readthedocs.io/en/latest/jit-compilation.html) 模式。預設值為 `True`。設定 `--no-enable_jit` 可停用它。啟用 JIT 模式可改善推論效能，代價是需要在初始編譯上花費額外時間。一般而言，推論效能的好處超過其額外負擔。
- `--warmup`：是否在初始化期間以範例請求暖機伺服器。預設值為 `True`。設定 `--no-warmup` 可停用它。建議進行暖機，因為初始請求會觸發較重的編譯，因此速度較慢。
- `--max_prefill_seqs`：每次疊代可排程進行預填的序列數量上限。預設值為 `1`。此值越大，伺服器能達到的輸送量越高，但可能對延遲造成不利影響。
- `--prefill_seqs_padding`：伺服器將預填批次大小填補為此值的倍數。預設值為 `8`。增加此值可減少模型重新編譯時間，但會增加浪費的運算與推論額外負擔。最佳設定取決於請求流量。
- `--prefill_len_padding`：伺服器將序列長度填補為此值的倍數。預設值為 `512`。增加此值可減少模型重新編譯時間，但會增加浪費的運算與推論額外負擔。最佳設定取決於請求的資料分布。
- `--max_decode_seqs`/`--max_running_seqs`：每次疊代可排程進行解碼的序列數量上限。預設值為 `256`。此值越大，伺服器能達到的輸送量越高，但可能對延遲造成不利影響。
- `--decode_seqs_padding`：伺服器將解碼批次大小填補為此值的倍數。預設值為 `8`。增加此值可減少模型重新編譯時間，但會增加浪費的運算與推論額外負擔。最佳設定取決於請求流量。
- `--decode_blocks_padding`：伺服器在解碼期間，將序列的 Key-Value 快取（KV cache）所使用的記憶體區塊數量填補為此值的倍數。預設值為 `128`。增加此值可減少模型重新編譯時間，但會增加浪費的運算與推論額外負擔。最佳設定取決於請求的資料分布。
- `--enable_prefix_cache_hbm`：是否在 HBM 中啟用[前置詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm.md.txt#prefix-caching)。預設值為 `False`。設定此引數可透過重複使用先前請求共用前置詞的運算來改善效能。
- `--enable_chunked_prefill`：是否啟用[分塊預填](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm.md.txt#chunked-prefill)。預設值為 `False`。設定此引數可支援更長的上下文長度並改善效能。

*Memory management*

- `--hbm_utilization_factor`：在模型權重載入後，可分配給 KV 快取的可用 [Cloud TPU High Bandwidth Memory (HBM)](https://docs.cloud.google.com/tpu/docs/intro-to-tpu.md.txt) 百分比。預設值為 `0.9`。將此引數設為較高的值可增加 KV 快取大小並改善輸送量，但會增加在初始化期間與執行期間耗盡 Cloud TPU HBM 的風險。
- `--num_blocks`：要為 KV 快取分配的裝置區塊數量。如果設定此引數，伺服器會忽略 `--hbm_utilization_factor`。如果未設定此引數，伺服器會分析 HBM 使用量，並根據 `--hbm_utilization_factor` 計算要分配的裝置區塊數量。將此引數設為較高的值可增加 KV 快取大小並改善輸送量，但會增加在初始化期間與執行期間耗盡 Cloud TPU HBM 的風險。
- `--block_size`：區塊中儲存的 token 數量。可能的選項為 `[8, 16, 32, 2048, 8192]`。預設值為 `32`。將此引數設為較大的值可減少區塊管理的額外負擔，代價是更多記憶體浪費。確切的效能影響需要以實測決定。

*Dynamic LoRA*

- `--enable_lora`：是否啟用從 Cloud Storage 動態載入 [LoRA adapters](https://arxiv.org/abs/2106.09685)。預設值為 `False`。Llama 模型系列支援此功能。
- `--max_lora_rank`：請求中定義的 LoRA 適配器所支援的最大 LoRA 秩。預設值為 `16`。將此引數設為較高的值，可讓伺服器能使用的 LoRA 適配器更具彈性，但會增加為 LoRA 權重分配的 Cloud TPU HBM 數量，並降低輸送量。
- `--enable_lora_cache`：是否啟用動態 LoRA 適配器的快取。預設值為 `True`。設定 `--no-enable_lora_cache` 可停用它。快取可改善效能，因為它免去了重新下載先前使用過的 LoRA 適配器檔案的需要。
- `--max_num_mem_cached_lora`：儲存在 TPU 記憶體快取中的 LoRA 適配器數量上限。預設值為 `16`。將此引數設為較大的值可提高快取命中的機會，但會增加 Cloud TPU HBM 的使用量。

您也可以使用下列環境變數設定伺服器：

- `HEX_LLM_LOG_LEVEL`：控制產生的記錄資訊量。預設值為 `INFO`。請將其設為 [logging module](https://docs.python.org/3/library/logging.html#logging-levels) 中定義的標準 Python 記錄層級之一。
- `HEX_LLM_VERBOSE_LOG`：是否啟用詳細記錄輸出。允許的值為 `true` 或 `false`。預設值為 `false`。

#### 調整伺服器引數

伺服器引數彼此相關，對
供應效能有整體性的影響。例如，`--max_model_len=4096` 的設定越大，
TPU 記憶體使用量越高，因此需要更大的記憶體
分配與較少的批次處理。此外，有些引數由
使用情境決定，其他引數則可以調整。以下是在 Hex-LLM 伺服器上設定引數的工作流程。

1. 決定感興趣的模型系列與模型變體。例如，Llama 3.1 8B Instruct。
2. 根據模型大小與精確度估計所需 TPU 記憶體的下限：`model_size * (num_bits / 8)`。對於 8B 模型與 bfloat16 精確度，所需 TPU 記憶體的下限為 `8 * (16 / 8) = 16 GB`。
3. 估計所需的 TPU v5e 晶片數量，其中每個 v5e 晶片提供 16GB：`tpu_memory / 16`。對於 8B 模型與 bfloat16 精確度，您需要超過 1 個晶片。在 [1 晶片、4 晶片與 8 晶片設定](https://docs.cloud.google.com/vertex-ai/docs/predictions/use-tpu#deploy_a_model)中，提供超過 1 個晶片的最小設定是 4 晶片設定：`ct5lp-hightpu-4t`。您接著可以設定 `--tensor_parallel_size=4`。
4. 決定預期使用情境的最大上下文長度（輸入長度 + 輸出長度）。例如，4096。您接著可以設定 `--max_model_len=4096`。
5. 將分配給 KV 快取的可用 TPU 記憶體量調整為在給定模型、硬體與伺服器設定下可達到的最大值（`--hbm_utilization_factor`）。從 `0.95` 開始。部署 Hex-LLM 伺服器，並以長提示詞與高並行度測試伺服器。如果伺服器發生記憶體不足，請相應降低利用率係數。

部署 Llama 3.1 8B Instruct 的範例引數組如下：

```bash
python -m hex_llm.server.api_server \
    --model=meta-llama/Llama-3.1-8B-Instruct \
    --tensor_parallel_size=4 \
    --max_model_len=4096
    --hbm_utilization_factor=0.95
```

在
`ct5lp-hightpu-4t` 上部署 Llama 3.1 70B Instruct AWQ 的範例引數組如下：

```bash
python -m hex_llm.server.api_server \
    --model=hugging-quants/Meta-Llama-3.1-70B-Instruct-AWQ-INT4 \
    --tensor_parallel_size=4 \
    --max_model_len=4096
    --hbm_utilization_factor=0.45
```

### 申請 Cloud TPU 配額

在 Model Garden 中，您的預設配額為 `us-west1` 區域的 32 個 Cloud TPU v5e
晶片。此配額適用於一鍵部署與
Colab Enterprise 筆記本部署。如要申請更高的配額值，
請參閱[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。
