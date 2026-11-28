---
title: "Model Garden 進階功能"
original_title: "Model Garden Advanced Features"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/model-garden-published-notebooks/model_garden_advanced_features"
lastmod: "2026-09-26T10:24:32+00:00"
---

    # Copyright 2025 Google LLC
    #
    # Licensed under the Apache License, Version 2.0 (the "License");
    # you may not use this file except in compliance with the License.
    # You may obtain a copy of the License at
    #
    #     https://www.apache.org/licenses/LICENSE-2.0
    #
    # Unless required by applicable law or agreed to in writing, software
    # distributed under the License is distributed on an "AS IS" BASIS,
    # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
    # See the License for the specific language governing permissions and
    # limitations under the License.

|---|---|
| [![Google Cloud Colab Enterprise logo](https://lh3.googleusercontent.com/JmcxdQi-qOpctIvWKgPtrzZdJJK-J3sWE1RsfjZNwshCFgE_9fULcNpuXYTilIR2hjwN) Run in Colab Enterprise](https://console.cloud.google.com/vertex-ai/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_advanced_features.ipynb) | [![GitHub logo](https://cloud.google.com/ml-engine/images/github-logo-32px.png) View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_advanced_features.ipynb) |

## 總覽

模型最佳化已成為關鍵步驟，讓客戶能在成本效益、輸送量與延遲效能之間取得平衡。我們認為，要為每位客戶提供最佳效能，並沒有放諸四海皆準的做法。即使是同一個模型，不同客戶的使用者流量模式與需求不同，結果也可能有所差異。例如，對聊天應用程式而言，將延遲降到最低是提供互動體驗的關鍵；其他應用程式（例如推薦）則可能需要將輸送量最大化。

本筆記本提供一系列進階最佳化技巧，協助使用者依其獨特的用途與工作負載，自訂並最佳化 AI 模型效能。

### 內容

本教學課程將以 Meta-Llama 模型為例，涵蓋下列主題。您可以將其換成 Vertex Model Garden 中任何支援的模型。

1. [**Prefix Caching**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/model-garden-published-notebooks/model_garden_advanced_features#prefix-caching)
2. [**Speculative Decoding**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/model-garden-published-notebooks/model_garden_advanced_features#spec-decoding)

#### 前置字首快取

前置字首快取會重複使用先前產生文字的運算結果，消除重複處理。對於具有相同提示詞前置字首的請求，這是降低 Time-To-First-Token 的熱門技巧。典型用途：以同一份長文件作為上下文，提出不同的問題；多輪聊天對話。

#### 推測解碼

供應大型 LLM 可能速度緩慢，而推測解碼是降低產生過程 Time-Per-Output-Token 延遲的非常有效的最佳化技巧。標準 LLM 會以自迴歸解碼逐一循序產生 token；相較之下，推測解碼會使用快速的草稿模型有效率地猜測多個 token，再利用較大的 LLM 平行驗證這些 token。

### 費用

本教學課程使用 Google Cloud 的計費元件：

- Agent Platform
- Cloud Storage

請參閱 [Agent Platform 定價](https://cloud.google.com/vertex-ai/pricing)、[Cloud Storage 定價](https://cloud.google.com/storage/pricing)，並使用[定價計算工具](https://cloud.google.com/products/calculator/)，依預估用量產生費用估算。

## 開始之前

### 申請配額

您可能需要下列配額，才能試用本筆記本中的範例：

- Custom model serving TPU v5e cores per region
- Custom model serving Nvidia A100 80GB GPUs per region

TPU 部署的配額 `Custom model serving TPU v5e cores per region` 預設為 4，足以供應 Llama 3.1 8B 模型。Llama 3.1 70B 模型需要 16 個 TPU v5e 核心。TPU 配額僅在 `us-west1` 提供。您可以按照[「申請提高配額」](https://cloud.google.com/docs/quota/view-manage#requesting_higher_quota)的說明，申請更高的 TPU 配額。

A100_80GB 部署的配額 `Custom model serving Nvidia A100 80GB GPUs per region` 為 0。您需要按照[「申請提高配額」](https://cloud.google.com/docs/quota/view-manage#requesting_higher_quota)的說明，為 70B 模型至少申請 4 個、為 8B 模型至少申請 1 個。

    # @title 設定 Google Cloud 專案

    # @markdown 1. [確認您的專案已啟用計費功能](https://cloud.google.com/billing/docs/how-to/modify-project)。

    # @markdown 2. **[Optional]** [建立 Cloud Storage 值區](https://cloud.google.com/storage/docs/creating-buckets)以存放實驗輸出。為實驗環境設定 BUCKET_URI。指定的 Cloud Storage 值區 (`BUCKET_URI`) 應位於與筆記本啟動位置相同的區域。請注意，多區域值區（例如 "us"）不視為與多區域範圍涵蓋的單一區域（例如 "us-central1"）相符。如果未設定，系統會改為建立一個不重複的 GCS 值區。

    BUCKET_URI = "gs://"  # @param {type:"string"}

    # @markdown 3. **[Optional]** 設定區域。如果未設定，區域會依 Colab Enterprise 環境自動設定。

    REGION = ""  # @param {type:"string"}

    # @markdown 4. 如果您想使用 A100 80GB 或 H100 GPU 執行預測，我們建議使用下列區域。**NOTE:** 請確認您在所選區域中有相關配額。按一下連結，查看您目前每種 GPU 類型的配額： [Nvidia A100 80GB]({ {console_url} }iam-admin/quotas?metric=aiplatform.googleapis.com%2Fcustom_model_serving_nvidia_a100_80gb_gpus), [Nvidia H100 80GB]({ {console_url} }iam-admin/quotas?metric=aiplatform.googleapis.com%2Fcustom_model_serving_nvidia_h100_gpus). 您可以按照[「申請提高配額」](https://cloud.google.com/docs/quota/view-manage#requesting_higher_quota)的說明申請配額。

    # @markdown > | Machine Type | Accelerator Type | Recommended Regions |
    # @markdown | --- | --- | --- |
    # @markdown | a2-ultragpu-1g | 1 NVIDIA_A100_80GB | us-central1, us-east4, europe-west4, asia-southeast1, us-east4 |
    # @markdown | a3-highgpu-2g | 2 NVIDIA_H100_80GB | us-west1, asia-southeast1, europe-west4 |
    # @markdown | a3-highgpu-4g | 4 NVIDIA_H100_80GB | us-west1, asia-southeast1, europe-west4 |
    # @markdown | a3-highgpu-8g | 8 NVIDIA_H100_80GB | us-central1, europe-west4, us-west1, asia-southeast1 |

    # Install and import the necessary packages
    ! pip install -q openai google-auth requests

    ! git clone https://github.com/GoogleCloudPlatform/vertex-ai-samples.git

    import datetime
    import importlib
    import os
    import uuid
    from typing import Tuple

    from google.cloud import aiplatform

    common_util = importlib.import_module(
        "vertex-ai-samples.community-content.vertex_model_garden.model_oss.notebook_util.common_util"
    )

    models, endpoints = {}, {}

    # Get the default cloud project id.
    PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]

    # Get the default region for launching jobs.
    if not REGION:
        REGION = os.environ["GOOGLE_CLOUD_REGION"]

    # Enable the Agent Platform API and Compute Engine API, if not already.
    print("Enabling Agent Platform API and Compute Engine API.")
    ! gcloud services enable aiplatform.googleapis.com compute.googleapis.com

    # Cloud Storage bucket for storing the experiment artifacts.
    # A unique GCS bucket will be created for the purpose of this notebook. If you
    # prefer using your own GCS bucket, change the value yourself below.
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
    print(f"Using this GCS Bucket: {BUCKET_URI}")

    STAGING_BUCKET = os.path.join(BUCKET_URI, "temporal")
    MODEL_BUCKET = os.path.join(BUCKET_URI, "llama3_1")


    # Initialize Agent Platform API.
    print("Initializing Agent Platform API.")
    aiplatform.init(project=PROJECT_ID, location=REGION, staging_bucket=STAGING_BUCKET)

    # Gets the default SERVICE_ACCOUNT.
    shell_output = ! gcloud projects describe $PROJECT_ID
    project_number = shell_output[-1].split(":")[1].strip().replace("'", "")
    SERVICE_ACCOUNT = f"{project_number}-compute@developer.gserviceaccount.com"
    print("Using this default Service Account:", SERVICE_ACCOUNT)


    # Provision permissions to the SERVICE_ACCOUNT with the GCS bucket
    ! gsutil iam ch serviceAccount:{SERVICE_ACCOUNT}:roles/storage.admin $BUCKET_NAME

    ! gcloud config set project $PROJECT_ID
    ! gcloud projects add-iam-policy-binding --no-user-output-enabled {PROJECT_ID} --member=serviceAccount:{SERVICE_ACCOUNT} --role="roles/storage.admin"
    ! gcloud projects add-iam-policy-binding --no-user-output-enabled {PROJECT_ID} --member=serviceAccount:{SERVICE_ACCOUNT} --role="roles/aiplatform.user"

### 在 Agent Platform 上存取 Llama 3.1、3.2 和 3.3 模型以進行供應

    # @title Llama 模型工件
    # @markdown Meta 的原始模型已轉換為 Hugging Face 格式，以便在 Agent Platform 中供應。
    # @markdown 接受模型協議以存取模型：
    # @markdown 1. 從 [Agent Platform Model Garden](https://cloud.google.com/model-garden) 開啟 Llama 模型資訊卡。
    # @markdown    - [Llama 3.1 model card]({ {console_url} }agent-platform/publishers/meta/model-garden/llama3_1).
    # @markdown    - [Llama 3.2 model card]({ {console_url} }agent-platform/publishers/meta/model-garden/llama3-2).
    # @markdown    - [Llama 3.3 model card]({ {console_url} }agent-platform/publishers/meta/model-garden/llama3-3).
    # @markdown 2. 在模型資訊卡頁面的彈出式視窗中查看並接受協議。如果您先前已接受模型協議，模型資訊卡頁面就不會出現彈出式視窗，也不需要執行這個步驟。
    # @markdown 3. 接受模型協議後，系統會共用一個含有 Llama 預先訓練與指令微調模型的 `gs://` URI。
    # @markdown 4. 將 URI 貼到下方的 `VERTEX_AI_MODEL_GARDEN_LLAMA_3_1`、`VERTEX_AI_MODEL_GARDEN_LLAMA_3_2` 或 `VERTEX_AI_MODEL_GARDEN_LLAMA_3_3` 欄位中。


    VERTEX_AI_MODEL_GARDEN_LLAMA_3_1 = ""  # @param {type:"string", isTemplate:true}
    assert VERTEX_AI_MODEL_GARDEN_LLAMA_3_1, (
        "Click the agreement of Llama 3.1 in Agent Platform Model Garden, and get the"
        " GCS path of Llama 3.1 model artifacts."
    )

    VERTEX_AI_MODEL_GARDEN_LLAMA_3_2 = ""  # @param {type:"string", isTemplate:true}
    assert VERTEX_AI_MODEL_GARDEN_LLAMA_3_2, (
        "Click the agreement of Llama 3.2 in Agent Platform Model Garden, and get the"
        " GCS path of Llama 3.2 model artifacts."
    )

    VERTEX_AI_MODEL_GARDEN_LLAMA_3_3 = ""  # @param {type:"string", isTemplate:true}
    assert VERTEX_AI_MODEL_GARDEN_LLAMA_3_3, (
        "Click the agreement of Llama 3.3 in Agent Platform Model Garden, and get the"
        " GCS path of Llama 3.1 model artifacts."
    )

## 前置字首快取

對於提示詞開頭內容相同的提示詞（例如全公司通用的前言、常見的系統指令，以及多輪對話記錄），前置字首快取可降低 Time-to-First-Token (TTFT)。vLLM 和 Hex-LLM 不必重複處理相同的輸入 token，而是保留已處理輸入 token 運算結果的暫時快取，以改善 TTFT。對於長提示詞，這可將延遲降低多達 90%。例如，我們在 [SharedGPT 資料集](https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered/blob/main/ShareGPT_V3_unfiltered_cleaned_split.json)上使用 `Meta-Llama-3.1-8B-Instruct` 進行的基準測試顯示，TTFT 有顯著的降低：

| 用途 | 未使用快取的延遲 (TTFT) | 使用快取的延遲 (TTFT) |
|---|---|---|
| 多輪對話 (252 輪) | 80.34s | 5.28s (-93.43%) |
| 以文件進行聊天 (32k tokens) | 4.83s | 0.17s (-96.48%) |

### 支援的模型

前置字首快取支援下列模型：

| 供應解決方案 | 模型 |
|---|---|
| vLLM | Text-only LLMs with decoder-only architecture, e.g. Llama 3.1 (8b, 70b), Llama 3.3 (70b) etc. |
| Hex-LLM | Llama 2 (7b, 13b), Llama 3 (8b), Llama 3.1 (8b, 70b), Llama 3.2 (1b, 3b), Llama Guard (1b, 8b), CodeLlama (7b, 13b), Gemma (2b, 7b), CodeGemma (2b, 7b), Mistral-7B (v0.2, v0.3), Mixtral-8x7B (v0.1) |

在下一節中，您將試用 vLLM/Hex-LLM 的前置字首快取。

### 試用 Hex-LLM 的前置字首快取

**Hex-LLM** 是以 **XLA** 建構的**高**效率**大**型**語**言**模**型 (LLM) TPU 供應解決方案 (**H**igh-**E**fficiency **L**arge **L**anguage **M**odel)，由 Google Cloud 開發。

TPU 配額請參閱「申請配額」一節。

    # @title 使用 `enable_prefix_cache_hbm=True` 部署模型

    # @markdown 本節會將預先建置的 Llama 3.1 模型上傳至 Model Registry，並部署至 Agent Platform Endpoint。視模型大小而定，需要 15 分鐘到 1 小時才能完成。

    # @markdown 選取四種模型變化版本中的一種。Hex-LLM 未來將支援更多模型變體。
    MODEL_ID = "Meta-Llama-3.1-8B-Instruct"  # @param ["Meta-Llama-3.1-8B-Instruct", "Meta-Llama-3.1-70B-Instruct"] {allow-input: true, isTemplate: true}
    TPU_DEPLOYMENT_REGION = "us-west1"  # @param ["us-west1"] {isTemplate:true}
    model_id = os.path.join(VERTEX_AI_MODEL_GARDEN_LLAMA_3_1, MODEL_ID)
    hf_model_id = "meta-llama/" + MODEL_ID

    # The pre-built serving docker images.
    HEXLLM_DOCKER_URI = "us-docker.pkg.dev/vertex-ai-restricted/vertex-vision-model-garden-dockers/hex-llm-serve:20241210_2323_RC00"

    # @markdown 在下列頁面查找 Agent Platform 預測 TPUv5e 機器類型
    # @markdown https://cloud.google.com/vertex-ai/docs/predictions/use-tpu#deploy_a_model.
    # @markdown 8B 模型變體需要單一主機的 4 個 TPU v5e 核心，70B 模型變體需要 4x4 多主機的 16 個 TPU v5e 核心。
    # @markdown 8B 和 70B 模型變體都選取 `ct5lp-hightpu-4t`。多主機拓撲會依模型大小自動設定。

    # Sets ct5lp-hightpu-4t (4 TPU chips) to deploy models.
    machine_type = "ct5lp-hightpu-4t"  # @param ["ct5lp-hightpu-4t", "ct5lp-hightpu-8t"]
    # Note: 1 TPU V5 chip has only one core.
    tpu_type = "TPU_V5e"


    if "8B" in MODEL_ID:
        tpu_count = 4
        tpu_topo = "1x4"
    elif "70B" in MODEL_ID:
        tpu_count = 16
        tpu_topo = "4x4"
    else:
        raise ValueError(f"Unsupported MODEL_ID: {MODEL_ID}")


    common_util.check_quota(
        project_id=PROJECT_ID,
        region=TPU_DEPLOYMENT_REGION,
        accelerator_type=tpu_type,
        accelerator_count=tpu_count,
        is_for_training=False,
    )

    # Server parameters.
    tensor_parallel_size = tpu_count

    # @markdown 設定伺服器參數：

    # Fraction of HBM memory allocated for KV cache after model loading. A larger value improves throughput but gives higher risk of TPU out-of-memory errors with long prompts.
    hbm_utilization_factor = 0.8  # @param
    # Maximum number of running sequences in a continuous batch.
    max_running_seqs = 256  # @param
    # Maximum context length for a request.
    max_model_len = 4096  # @param
    # Whether to turn on prefix caching.
    enable_prefix_cache_hbm = True  # @param {type:"boolean"}

    # Endpoint configurations.
    min_replica_count = 1
    max_replica_count = 1
    use_dedicated_endpoint = True


    def deploy_model_hexllm(
        model_name: str,
        model_id: str,
        service_account: str,
        base_model_id: str = None,
        data_parallel_size: int = 1,
        tensor_parallel_size: int = 1,
        machine_type: str = "ct5lp-hightpu-1t",
        tpu_topology: str = "1x1",
        disagg_topology: str = None,
        hbm_utilization_factor: float = 0.6,
        max_running_seqs: int = 256,
        max_model_len: int = 4096,
        enable_prefix_cache_hbm: bool = False,
        endpoint_id: str = "",
        min_replica_count: int = 1,
        max_replica_count: int = 1,
        use_dedicated_endpoint: bool = False,
    ) -> Tuple[aiplatform.Model, aiplatform.Endpoint]:
        """Deploys models with Hex-LLM on TPU in Agent Platform."""
        if endpoint_id:
            aip_endpoint_name = (
                f"projects/{PROJECT_ID}/locations/{REGION}/endpoints/{endpoint_id}"
            )
            endpoint = aiplatform.Endpoint(aip_endpoint_name)
        else:
            endpoint = aiplatform.Endpoint.create(
                display_name=f"{model_name}-endpoint",
                location=TPU_DEPLOYMENT_REGION,
                dedicated_endpoint_enabled=use_dedicated_endpoint,
            )

        if not base_model_id:
            base_model_id = model_id

        if not tensor_parallel_size:
            tensor_parallel_size = int(machine_type[-2])

        num_hosts = int(tpu_topology.split("x")[0])

        # Learn more about the supported arguments and environment variables at https://cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm#config-server.
        hexllm_args = [
            "--host=0.0.0.0",
            "--port=7080",
            f"--model={model_id}",
            f"--data_parallel_size={data_parallel_size}",
            f"--tensor_parallel_size={tensor_parallel_size}",
            f"--num_hosts={num_hosts}",
            f"--hbm_utilization_factor={hbm_utilization_factor}",
            f"--max_running_seqs={max_running_seqs}",
            f"--max_model_len={max_model_len}",
        ]
        if disagg_topology:
            hexllm_args.append(f"--disagg_topo={disagg_topology}")
        if enable_prefix_cache_hbm and not disagg_topology:
            hexllm_args.append("--enable_prefix_cache_hbm")

        env_vars = {
            "MODEL_ID": base_model_id,
            "HEX_LLM_LOG_LEVEL": "info",
            "DEPLOY_SOURCE": "notebook",
        }

        # HF_TOKEN is not a compulsory field and may not be defined.
        try:
            if HF_TOKEN:
                env_vars.update({"HF_TOKEN": HF_TOKEN})
        except:
            pass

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
            tpu_topology=tpu_topology if num_hosts > 1 else None,
            deploy_request_timeout=1800,
            service_account=service_account,
            min_replica_count=min_replica_count,
            max_replica_count=max_replica_count,
            system_labels={
                "NOTEBOOK_NAME": "model_garden_advanced_features",
            },
        )
        return model, endpoint


    models["hexllm_tpu"], endpoints["hexllm_tpu"] = deploy_model_hexllm(
        model_name=common_util.get_job_name_with_datetime(prefix=MODEL_ID),
        model_id=model_id,
        service_account=SERVICE_ACCOUNT,
        base_model_id=hf_model_id,
        tensor_parallel_size=tensor_parallel_size,
        machine_type=machine_type,
        tpu_topology=tpu_topo,
        hbm_utilization_factor=hbm_utilization_factor,
        max_running_seqs=max_running_seqs,
        max_model_len=max_model_len,
        enable_prefix_cache_hbm=enable_prefix_cache_hbm,
        min_replica_count=min_replica_count,
        max_replica_count=max_replica_count,
        use_dedicated_endpoint=use_dedicated_endpoint,
    )

    # @title 查詢模型並檢查快取命中

    _region = REGION
    REGION = TPU_DEPLOYMENT_REGION

    if use_dedicated_endpoint:
        DEDICATED_ENDPOINT_DNS = endpoints["hexllm_tpu"].gca_resource.dedicated_endpoint_dns
    ENDPOINT_RESOURCE_NAME = endpoints["hexllm_tpu"].resource_name

    # @markdown 部署成功後，您可以使用 OpenAI SDK 將請求傳送至端點。

    # @markdown 接著填寫一些請求參數：

    # @markdown **Note**：對於 Hex-LLM，前置字首快取僅對超過特定長度的提示詞生效（預設為 512 tokens，可使用 [prefill_len_padding](http://cloud/gemini-enterprise-agent-platform/models/open-models/use-hex-llm#config-server) 設定）。因此，請嘗試收集一些長文（例如莎士比亞的《哈姆雷特》），並替換下方的預留位置。

    user_message = "Summarize: [LONG TEXT PLACEHOLDER]"  # @param {type: "string"}
    # @markdown 如果您遇到類似 `ServiceUnavailable: 503 Took too long to respond when processing` 的問題，可以減少輸出 token 的數量上限，例如將 `max_tokens` 設為 20。
    max_tokens = 50  # @param {type: "integer"}
    temperature = 1.0  # @param {type: "number"}

    # @markdown 現在我們可以傳送請求。之後，您可以查看回應中 `usage.prompt_tokens_details` 的 `cached_tokens` 欄位，瞭解有多少提示詞 token 命中快取。

    # @markdown **Note**：第一次執行時不會命中快取。請使用相同的 `user_message` 再次執行，應該就會命中快取。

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

    client = openai.OpenAI(base_url=BASE_URL, api_key=creds.token)

    model_response = client.chat.completions.create(
        model="",
        messages=[{"role": "user", "content": user_message}],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    if model_response.usage:
        print(f"usage:\n\n{model_response.usage}")

    REGION = _region

    # @markdown 按一下「Show Code」查看更多詳情。

    # @title [Optional] 簡易 TTFT 基準測試 (Cache Hit vs Cache Miss)

    # @markdown 這是一個簡易的基準測試，用來比較 Cache Hit 與 Cache Miss 的 TTFT。您可以嘗試不同長度的提示詞，觀察快取命中的影響。

    import random
    import string
    import time

    import matplotlib.pyplot as plt
    import numpy as np

    # @markdown **Note**：對於 Hex-LLM，前置字首快取僅對超過特定長度的提示詞生效（預設為 512 tokens，可使用 [prefill_len_padding](http://cloud/gemini-enterprise-agent-platform/models/open-models/use-hex-llm#config-server) 設定）。因此，請嘗試收集一些長文（例如莎士比亞的《哈姆雷特》），並替換下方的預留位置。
    prompt = "Summarize: [LONG TEXT PLACEHOLDER]"  # @param {type: "string"}

    # Warm up the prefix cache
    instances = [
        {
            "prompt": prompt,
            "max_tokens": 1,
        },
    ]
    response = endpoints["hexllm_tpu"].predict(
        instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
    )

    # TTFT benchmarks for both cache hit and miss
    num_of_trials = 10

    # Benchmark for cache hit
    cache_hit_ttft_ms = []
    for _ in range(num_of_trials):
        start_time = time.perf_counter()
        response = endpoints["hexllm_tpu"].predict(
            instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
        )
        cache_hit_ttft_ms.append((time.perf_counter() - start_time) * 1000)


    # Benchmark for cache miss
    cache_miss_ttft_ms = []
    for _ in range(num_of_trials):
        # Avoid using Prefix Caching
        instances[0]["prompt"] = (
            random.choice(string.printable) + instances[0]["prompt"][1:]
        )
        start_time = time.perf_counter()
        response = endpoints["hexllm_tpu"].predict(
            instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
        )
        cache_miss_ttft_ms.append((time.perf_counter() - start_time) * 1000)

    # Plot to reveal TTFT reduction in case of cache hit
    fig, ax = plt.subplots()

    ax.bar(
        ["Cache Miss", "Cache Hit"],
        [np.median(cache_miss_ttft_ms), np.median(cache_hit_ttft_ms)],
        color=["skyblue", "lightcoral"],
    )
    ax.set_ylabel("TTFT (ms)")
    ax.set_title("Time-to-First-Token (TTFT) by Cache Hit/Miss")

    plt.show()

#### 刪除模型和端點

    # @markdown  刪除模型和端點以回收資源
    # @markdown  供下一個實驗使用。

    # Undeploy model and delete endpoint.
    for endpoint in endpoints.values():
        try:
            endpoint.delete(force=True)
        except google.api_core.exceptions.NotFound:
            pass

    # Delete models.
    for model in models.values():
        try:
            model.delete()
        except google.api_core.exceptions.NotFound:
            pass

### 試用 vLLM 的前置字首快取

### 在 GPU 記憶體中快取

開放原始碼 vLLM 提供啟用 GPU 記憶體前置字首 kv 快取的選項。GPU 記憶體快取速度快，但容量相對較小。例如，使用 a3-high-gpu-4g VM（配備 4xH100_80G）供應 Llama3.1-70B 模型時，GPU 快取容量的上限會低於 180GB（320GB - 140GB（模型權重））。

### 在 VM 主機記憶體中快取

Vertex Model Garden 的預先建置 vLLM 還支援將前置字首 kv 快取在 VM 主機記憶體中。在 VM 主機記憶體中快取不如在 GPU 記憶體中快取快。快取命中時，快取的 kv 狀態需要先從主機記憶體傳輸到 GPU 記憶體，才能被 LLM 運算重複使用。不過，主機記憶體快取的容量較大，可以快取更多資料，進而改善 Time to First Token (TTFT)。同一個範例：使用 a3-high-gpu-4g VM 供應 Llama3.1-70B 模型時，主機記憶體快取的容量可達 936 GB。

啟用主機記憶體 kv 快取後，已處理請求的 kv 狀態會同時寫入 GPU 快取和主機快取。寫入主機記憶體快取的作業會在背景以非同步方式執行，不會影響 vLLM 推論請求的效能。

我們對沒有共同前置字首的工作負載進行了基準測試（每個請求的提示詞約 3k tokens、輸出約 250 tokens）：額外的寫入主機記憶體快取作業對推論請求延遲的影響**小於 2%**。

我們也對在 GPU 快取中未命中、但在主機快取中命中的工作負載進行了基準測試，涵蓋各種提示詞長度 (1k-3k)、並行請求數量 (1-30) 和快取命中率 (50%-100%)，觀察到 TTFT 改善了 **20-75%**。例如：對於 Llama3-1-8B，在 1 個並行請求下，若 3k tokens 的提示詞完全快取在主機記憶體快取中，TTFT 可改善 43%。對於 Llama3-1-70B，改善幅度為 57%。觀察到的 TTFT 改善幅度會隨著快取的提示詞前置字首越長、系統負載越高而增加。

    # @title 將模型部署至啟用 GPU 記憶體快取和主機記憶體快取的 vLLM

    # @markdown 本節會將預先建置的 Llama 3.1 模型上傳至 Model Registry，並部署至 Agent Platform Endpoint。視模型大小而定，需要 15 分鐘到 1 小時才能完成。

    # @markdown 示範使用 NVIDIA_A100_80GB，請確認您有足夠的配額。

    # @markdown 設定要部署的模型。

    base_model_name = "Meta-Llama-3.1-8B-Instruct"  # @param ["Meta-Llama-3.1-8B-Instruct", "Meta-Llama-3.1-70B-Instruct"] {isTemplate:true}
    model_id = os.path.join(VERTEX_AI_MODEL_GARDEN_LLAMA_3_1, base_model_name)
    hf_model_id = "meta-llama/" + base_model_name

    # The pre-built serving docker images.
    VLLM_DOCKER_URI = "us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250116_0916_RC00"

    # @markdown 將 **enable-prefix-caching** 設為 True，以啟用 [GPU 記憶體快取](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html)。

    # @markdown 將 **host-prefix-kv-cache_utilization-target** 設為 (0, 1) 之間的值，以額外啟用主機記憶體快取。它設定的是保留給主機記憶體快取的閒置主機記憶體比例。將 **host-prefix-kv-cache_utilization-target** 設為 0 會停用主機記憶體快取。您可以視需要調整 **host-prefix-kv-cache-min-len**。這是控制會快取在主機記憶體快取中的最小序列長度的設定。預設值為 1024。由於提示詞的自我注意力運算與序列長度呈二次方關係，短序列的提示詞 prefill 時間太短，不足以抵銷主機記憶體至 GPU 記憶體資料傳輸的額外負擔，因此可能看不到使用主機快取的效益。
    if "8b" in base_model_name.lower():
        accelerator_type = "NVIDIA_A100_80GB"
        machine_type = "a2-ultragpu-1g"
        accelerator_count = 1
    elif "70b" in base_model_name.lower():
        accelerator_type = "NVIDIA_A100_80GB"
        machine_type = "a2-ultragpu-4g"
        accelerator_count = 4
    else:
        raise ValueError(f"Recommended GPU setting not found for: {base_model_name}.")

    use_dedicated_endpoint = True

    common_util.check_quota(
        project_id=PROJECT_ID,
        region=REGION,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        is_for_training=False,
    )

    gpu_memory_utilization = 0.85
    max_model_len = 131072  # Maximum context length.


    # Enable automatic prefix caching using GPU HBM
    enable_prefix_cache = True  # @param {type:"boolean"}
    # Setting this value >0 will use the idle host memory for a second-tier prefix kv
    # cache beneath the HBM cache. It only has effect if enable_prefix_cache=True.
    # The range of this value: [0, 1)
    # Setting host_prefix_kv_cache_utilization_target to 0 will disable the host memory prefix kv cache.
    host_prefix_kv_cache_utilization_target = 0.75  # @param {type:"number"}
    host_prefix_kv_cache_min_len = 1024  # @param {type:"integer"}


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
        enable_chunked_prefill: bool = False,
        enable_prefix_cache: bool = False,
        host_prefix_kv_cache_utilization_target: float = 0.0,
        host_prefix_kv_cache_min_len: int = 1024,
        max_loras: int = 1,
        max_cpu_loras: int = 8,
        use_dedicated_endpoint: bool = False,
        max_num_seqs: int = 256,
        model_type: str = None,
    ) -> Tuple[aiplatform.Model, aiplatform.Endpoint]:
        """Deploys trained models with vLLM into Agent Platform."""
        endpoint = aiplatform.Endpoint.create(
            display_name=f"{model_name}-endpoint",
            dedicated_endpoint_enabled=use_dedicated_endpoint,
        )

        if not base_model_id:
            base_model_id = model_id

        # See https://docs.vllm.ai/en/latest/models/engine_args.html for a list of possible arguments with descriptions.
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

        if enable_chunked_prefill:
            vllm_args.append("--enable-chunked-prefill")

        if enable_prefix_cache:
            vllm_args.append("--enable-prefix-caching")

        if 0 < host_prefix_kv_cache_utilization_target < 1:
            vllm_args.append(
                f"--host-prefix-kv-cache-utilization-target={host_prefix_kv_cache_utilization_target}"
            )
            vllm_args.append(
                f"--host-prefix-kv-cache-min-len={host_prefix_kv_cache_min_len}"
            )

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
            serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
            serving_container_deployment_timeout=7200,
        )
        print(
            f"Deploying {model_name} on {machine_type} with"
            f" {accelerator_count} {accelerator_type} GPU(s)."
        )
        model.deploy(
            endpoint=endpoint,
            machine_type=machine_type,
            accelerator_type=accelerator_type,
            accelerator_count=accelerator_count,
            deploy_request_timeout=1800,
            service_account=service_account,
            system_labels={
                "NOTEBOOK_NAME": "model_garden_advanced_features",
            },
        )
        print("endpoint_name:", endpoint.name)

        return model, endpoint


    models["vllm_gpu"], endpoints["vllm_gpu"] = deploy_model_vllm(
        model_name=common_util.get_job_name_with_datetime(prefix="llama3_1-serve"),
        model_id=model_id,
        base_model_id=hf_model_id,
        service_account=SERVICE_ACCOUNT,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        gpu_memory_utilization=gpu_memory_utilization,
        max_model_len=max_model_len,
        enforce_eager=True,
        enable_chunked_prefill=True,
        enable_prefix_cache=enable_prefix_cache,
        host_prefix_kv_cache_utilization_target=host_prefix_kv_cache_utilization_target,
        host_prefix_kv_cache_min_len=host_prefix_kv_cache_min_len,
        use_dedicated_endpoint=use_dedicated_endpoint,
    )
    # @markdown 按一下「Show Code」查看更多詳情。

    # @title 查詢模型並檢查快取命中

    if use_dedicated_endpoint:
        DEDICATED_ENDPOINT_DNS = endpoints["vllm_gpu"].gca_resource.dedicated_endpoint_dns
    ENDPOINT_RESOURCE_NAME = endpoints["vllm_gpu"].resource_name

    # @markdown 部署成功後，您可以使用 OpenAI SDK 將請求傳送至端點。

    # @markdown 接著填寫一些請求參數：

    # @markdown **Note**：對於 vLLM，快取命中的最小單位是 token 區塊，預設為 32 tokens。因此，請嘗試收集一些長文（例如莎士比亞的《哈姆雷特》），並替換下方的預留位置。

    user_message = "Summarize: [LONG TEXT PLACEHOLDER]"  # @param {type: "string"}
    # @markdown 如果您遇到類似 `ServiceUnavailable: 503 Took too long to respond when processing` 的問題，可以減少輸出 token 的數量上限，例如將 `max_tokens` 設為 20。
    max_tokens = 50  # @param {type: "integer"}
    temperature = 1.0  # @param {type: "number"}

    # @markdown 現在您可以傳送請求。之後，您可以查看回應中 `usage.prompt_tokens_details` 的 `cached_tokens` 欄位，瞭解有多少提示詞 token 命中快取。

    # @markdown **Note**：第一次執行時不會命中快取。請使用相同的 `user_message` 再次執行，應該就會命中快取。請注意，在 GPU 記憶體或主機記憶體中命中都會計為快取命中。

    import google.auth
    import openai

    creds, _ = google.auth.default()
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

    client = openai.OpenAI(base_url=BASE_URL, api_key=creds.token)

    model_response = client.chat.completions.create(
        model="",
        messages=[{"role": "user", "content": user_message}],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    print(model_response)
    if model_response.usage:
        print(f"usage:\n\n{model_response.usage}")


    # @markdown 按一下「Show Code」查看更多詳情。

    # @title [Optional] 簡易 TTFT 基準測試 (Cache Hit vs Cache Miss)

    # @markdown 這是一個簡易的基準測試，用來比較 Cache Hit 與 Cache Miss 的 TTFT。您可以嘗試不同長度的提示詞，觀察快取命中的影響。

    import random
    import string
    import time

    import matplotlib.pyplot as plt
    import numpy as np

    # @markdown **Note**：前置字首快取的效益對長提示詞更為明顯。因此，請嘗試收集一些長文（例如莎士比亞的《哈姆雷特》），並替換下方的預留位置。
    prompt = "Summarize: [LONG TEXT PLACEHOLDER]"  # @param {type: "string"}

    # Warm up the prefix cache
    instances = [
        {
            "prompt": prompt,
            "max_tokens": 1,
        },
    ]
    response = endpoints["vllm_gpu"].predict(
        instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
    )

    # TTFT benchmarks for both cache hit and miss
    num_of_trials = 30

    # Benchmark for cache hit
    cache_hit_ttft_ms = []
    for _ in range(num_of_trials):
        start_time = time.perf_counter()
        response = endpoints["vllm_gpu"].predict(
            instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
        )
        cache_hit_ttft_ms.append((time.perf_counter() - start_time) * 1000)


    # Benchmark for cache miss
    cache_miss_ttft_ms = []
    for _ in range(num_of_trials):
        # Avoid using Prefix Caching
        instances[0]["prompt"] = (
            random.choice(string.printable) + instances[0]["prompt"][1:]
        )
        start_time = time.perf_counter()
        response = endpoints["vllm_gpu"].predict(
            instances=instances, use_dedicated_endpoint=use_dedicated_endpoint
        )
        cache_miss_ttft_ms.append((time.perf_counter() - start_time) * 1000)

    # Plot to reveal TTFT reduction in case of cache hit
    fig, ax = plt.subplots()

    ax.bar(
        ["Cache Miss", "Cache Hit"],
        [np.median(cache_miss_ttft_ms), np.median(cache_hit_ttft_ms)],
        color=["skyblue", "lightcoral"],
    )
    ax.set_ylabel("TTFT (ms)")
    ax.set_title("Time-to-First-Token (TTFT) by Cache Hit/Miss")

    plt.show()

#### 刪除模型和端點

    # @markdown  刪除模型和端點以回收資源
    # @markdown  供下一個實驗使用。

    # Undeploy model and delete endpoint.
    for endpoint in endpoints.values():
        try:
            endpoint.delete(force=True)
        except google.api_core.exceptions.NotFound:
            pass

    # Delete models.
    for model in models.values():
        try:
            model.delete()
        except google.api_core.exceptions.NotFound:
            pass

### 最佳做法

從上面的試用過程可以看出，您需要妥善安排提示詞的結構，以提高快取命中率：

- 將靜態內容放在提示詞的開頭，動態內容放在結尾。
- 在執行批次查詢之前，先嘗試暖機快取，以善用快取功能。
- 監控指標（例如快取命中率、延遲，以及快取的 token 百分比），以最佳化您的提示詞與快取策略。

## 推測解碼

推測解碼是一種演算法，透過使用草稿模型平行運算多個 token，讓自迴歸模型的取樣速度更快，且不改變輸出結果。這個演算法基於兩個核心概念：

- 較小且較快的草稿模型能充分近似目標模型。
- 目標模型可以平行驗證多個草稿模型的輸出，同時產生多個 token，且不改變輸出分布或模型架構。

演算法的運作方式：

- 小型但速度快得多的草稿模型有效率地提出多個 token
- 目標模型在單一次模型前向傳遞中驗證所有這些 token。如果目標模型的輸出與草稿 token 不同，第一個不同的 token 及其後的所有 token 都會被拒絕
- 這種做法可以顯著降低延遲，且不影響回應品質。對於貪婪取樣，目標模型的輸出分布顯然維持不變。對於非貪婪取樣，我們使用[經過修改的拒絕取樣演算法](https://arxiv.org/pdf/2302.01318)來還原目標模型的分布，理論上保證輸出分布維持相同

Vertex 預先建置的 vLLM 容器支援下列推測方法：

- 草稿模型：最熱門的草稿模型做法是使用較小的 LLM 模型，以自迴歸方式產生多個 token。使用草稿模型進行推測能提供良好的品質／準確率，但需要訓練或找出與目標 LLM 高度對齊的草稿模型
- N-gram：N-gram 比對是極為簡單的方法，優點是不需要任何模型，而且對於輸入接地的產生（提示詞與答案之間有大量重疊）仍能運作良好。這些重疊可能是實體名稱、片語，或 LLM 在產生輸出時直接從輸入複製的程式碼區塊。因此 N-gram 適合基於上下文的問答、程式碼編輯等工作。

在我們的實驗中，推測解碼可將 Time-per-Output-Token (TPOT) 降低多達 55%。以下列出經過預先驗證、展現良好效能改善的模型配對清單。

| 目標模型 | 草稿模型 | 推測 Token 數量 | 機器類型 | 未使用推測解碼的 TPOT (ms) | 使用推測解碼的 TPOT (ms) |
|---|---|---|---|---|---|
| Llama 3.3 70B | Llama 3.2 1B | 3 | a3-highgpu-8g | 14.96 | 6.7 (-55.21%) |
| Llama 3.1 70B | Llama 3.2 1B | 3 | a3-highgpu-8g | 18.8 | 8.05 (-57.18%) |
| Llama 3.1 8B | Llama 3.2 1B | 3 | a3-highgpu-1g | 8.03 | 4.53 (-43.59%) |

對於 70B 模型，我們建議至少使用 4 個加速器。確切的加速比率會依機器類型、流量和請求特性而有所不同。

只要草稿模型與目標模型使用相同的 tokenizer，且已匯入 Vertex Model Registry，您就可以自行選擇這兩種模型。

雖然推測解碼非常適合改善 TPOT，但仍有一些注意事項：

- 草稿模型會占用部分 HBM 存放其權重、KV 快取等，進而增加 HBM 使用量
- 由於草稿模型需要額外的 prefill，Time-to-First-Token (TTFT) 會略微增加。

在下一節中，您將試用 vLLM 的推測解碼。

### 試用 vLLM 的推測解碼

    # @title 將模型部署至啟用推測解碼的 vLLM

    # @markdown 本節會將預先建置的 Llama 目標模型和草稿模型上傳至 Model Registry，並部署至 Agent Platform Endpoint。視模型大小而定，需要 15 分鐘到 1 小時才能完成。

    # @markdown 示範使用 NVIDIA_A100_80GB，請確認您有足夠的配額。

    # @markdown 設定要部署的模型。

    import time
    from typing import Tuple

    import google.auth
    import requests

    # @markdown 經過預先驗證的 `target_model_name` 為 `Meta-Llama-3.1-8B-Instruct`、`Meta-Llama-3.1-70B-Instruct`、`Llama-3.3-70B-Instruct`。
    # @markdown 支援的推測方法為 `draft_model` 和 `ngram`。
    # @markdown 如果使用草稿模型推測，對應的 `draft_model_name` 為 `Llama-3.2-1B-Instruct`。

    # The pre-built serving docker images.
    VLLM_DOCKER_URI = "us-docker.pkg.dev/vertex-ai/vertex-vision-model-garden-dockers/pytorch-vllm-serve:20250116_0916_RC00"

    target_model_name = "Meta-Llama-3.1-8B-Instruct"  # @param {"type":"string","placeholder":"Meta-Llama-3.1-8B-Instruct"}
    draft_model_name = "Llama-3.2-1B-Instruct"  # @param {"type":"string","placeholder":"Llama-3.2-1B-Instruct"}
    speculative_token_count = 3  # @param {"type":"integer"}
    spec_method = "draft_model"  # @param ["draft_model", "ngram"] {isTemplate:true}


    def format_model_id(base_model_name: str) -> Tuple[str, str]:
        if "3.3" in base_model_name:
            model_id = os.path.join(VERTEX_AI_MODEL_GARDEN_LLAMA_3_3, base_model_name)
            hf_model_id = "meta-llama/" + base_model_name
        elif "3.2" in base_model_name:
            model_id = os.path.join(VERTEX_AI_MODEL_GARDEN_LLAMA_3_2, base_model_name)
            hf_model_id = "meta-llama/" + base_model_name
        elif "3.1" in base_model_name:
            model_id = os.path.join(VERTEX_AI_MODEL_GARDEN_LLAMA_3_1, base_model_name)
            hf_model_id = "meta-llama/" + base_model_name
        else:
            raise ValueError(f"Unsupported base model name: {base_model_name}.")
        return model_id, hf_model_id


    target_model_id, hf_model_id = format_model_id(target_model_name)
    draft_model_id, _ = format_model_id(draft_model_name)

    if "8b" in target_model_name.lower():
        accelerator_type = "NVIDIA_A100_80GB"
        machine_type = "a2-ultragpu-1g"
        accelerator_count = 1
    elif "70b" in target_model_name.lower():
        accelerator_type = "NVIDIA_A100_80GB"
        machine_type = "a2-ultragpu-4g"
        accelerator_count = 4
    else:
        raise ValueError(f"Recommended GPU setting not found for: {target_model_name}.")

    common_util.check_quota(
        project_id=PROJECT_ID,
        region=REGION,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        is_for_training=False,
    )

    gpu_memory_utilization = 0.85
    max_model_len = 131072  # Maximum context length.
    use_dedicated_endpoint = False


    def poll_operation(op_name: str) -> bool:
        creds, _ = google.auth.default()
        auth_req = google.auth.transport.requests.Request()
        creds.refresh(auth_req)
        headers = {
            "Authorization": f"Bearer {creds.token}",
        }
        get_resp = requests.get(
            f"https://{REGION}-aiplatform.googleapis.com/v1beta1/{op_name}",
            headers=headers,
        )
        opjs = get_resp.json()
        if "error" in opjs:
            raise ValueError(f"Operation failed: {opjs['error']}")
        return opjs.get("done", False)


    def poll_and_wait(op_name: str, total_wait: int, interval: int = 60):
        waited = 0
        while not poll_operation(op_name):
            if waited > total_wait:
                raise TimeoutError("Operation timed out")
            print(
                f"\rStill waiting for operation... Waited time in second: {waited:<6}",
                end="",
                flush=True,
            )
            waited += interval
            time.sleep(interval)


    def deploy_model_vllm_speculative_decoding(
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
        enable_chunked_prefill: bool = False,
        use_dedicated_endpoint: bool = False,
        max_num_seqs: int = 256,
        model_type: str = None,
        enable_speculative_decoding: bool = False,
        speculation_method: str = "draft_model",
        draft_model_name: str = None,
        draft_model_id: str = None,
        speculative_token_count: int = 3,
        ngram_size: int = 3,
    ) -> Tuple[aiplatform.Model, aiplatform.Endpoint]:
        """Deploys trained models with vLLM into Agent Platform."""
        endpoint = aiplatform.Endpoint.create(
            display_name=f"{model_name}-endpoint",
            dedicated_endpoint_enabled=use_dedicated_endpoint,
        )

        if not base_model_id:
            base_model_id = model_id

        # See https://docs.vllm.ai/en/latest/models/engine_args.html for a list of possible arguments with descriptions.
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
            f"--max-num-seqs={max_num_seqs}",
            "--disable-log-stats",
        ]

        if enable_trust_remote_code:
            vllm_args.append("--trust-remote-code")

        if enforce_eager:
            vllm_args.append("--enforce-eager")

        if enable_chunked_prefill:
            vllm_args.append("--enable-chunked-prefill")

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

        draft_model = None
        draft_resource_name = draft_model_id
        if speculation_method == "draft_model":
            print("Uploading draft model...")
            drafter_vllm_args = [
                "python",
                "-m",
                "vllm.entrypoints.api_server",
                "--host=0.0.0.0",
                "--port=8080",
                f"--model={draft_model_id}",
                f"--tensor-parallel-size={accelerator_count}",
                "--swap-space=16",
                f"--gpu-memory-utilization={gpu_memory_utilization}",
                f"--max-model-len={max_model_len}",
                f"--dtype={dtype}",
                f"--max-num-seqs={max_num_seqs}",
                "--disable-log-stats",
            ]
            draft_model = aiplatform.Model.upload(
                display_name=draft_model_name,
                serving_container_image_uri=VLLM_DOCKER_URI,
                serving_container_args=drafter_vllm_args,
                serving_container_ports=[8080],
                serving_container_predict_route="/generate",
                serving_container_health_route="/ping",
                serving_container_shared_memory_size_mb=(16 * 1024),
                serving_container_deployment_timeout=7200,
            )
            draft_resource_name = draft_model.resource_name

        print("Uploading target model...")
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

        print(
            f"Deploying {model_name} on {machine_type} with"
            f" {accelerator_count} {accelerator_type} GPU(s)."
        )

        creds, _ = google.auth.default()
        auth_req = google.auth.transport.requests.Request()
        creds.refresh(auth_req)

        url = f"https://{REGION}-aiplatform.googleapis.com/v1beta1/projects/{PROJECT_ID}/locations/{REGION}/endpoints/{endpoint.name}:deployModel"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {creds.token}",
        }
        data = {
            "deployedModel": {
                "model": model.resource_name,
                "displayName": model_name,
                "dedicatedResources": {
                    "machineSpec": {
                        "machineType": machine_type,
                        "acceleratorType": accelerator_type,
                        "acceleratorCount": accelerator_count,
                    },
                    "minReplicaCount": 1,
                    "maxReplicaCount": 1,
                },
                "serviceAccount": service_account,
                "systemLabels": {
                    "NOTEBOOK_NAME": "model_garden_advanced_features",
                },
            },
        }
        if enable_speculative_decoding:
            if speculation_method == "ngram":
                data["deployedModel"]["speculativeDecodingSpec"] = {
                    "speculativeTokenCount": speculative_token_count,
                    "ngramSpeculation": {"ngramSize": ngram_size},
                }
            elif speculation_method == "draft_model":
                data["deployedModel"]["speculativeDecodingSpec"] = {
                    "speculativeTokenCount": speculative_token_count,
                    "draftModelSpeculation": {
                        "draftModel": draft_resource_name,
                    },
                }
            else:
                raise ValueError(f"Unsupported speculation method: {speculation_method}.")
        response = requests.post(url, headers=headers, json=data)
        print(f"Deploy Model response: {response.json()}")
        if response.status_code != 200 or "name" not in response.json():
            raise ValueError(f"Failed to deploy model: {response.text}")
        poll_and_wait(response.json()["name"], 3600)
        return model, draft_model, endpoint


    (
        models["vllm_gpu_target"],
        draft_model,
        endpoints["vllm_gpu_spec"],
    ) = deploy_model_vllm_speculative_decoding(
        model_name=common_util.get_job_name_with_datetime(
            prefix="llama-spec-decoding-target"
        ),
        model_id=target_model_id,
        base_model_id=hf_model_id,
        service_account=SERVICE_ACCOUNT,
        machine_type=machine_type,
        accelerator_type=accelerator_type,
        accelerator_count=accelerator_count,
        gpu_memory_utilization=gpu_memory_utilization,
        max_model_len=max_model_len,
        enforce_eager=False,
        enable_chunked_prefill=True,
        use_dedicated_endpoint=use_dedicated_endpoint,
        enable_speculative_decoding=True,
        speculation_method=spec_method,
        speculative_token_count=speculative_token_count,
        draft_model_id=draft_model_id,
        draft_model_name=common_util.get_job_name_with_datetime(
            prefix="llama-spec-decoding-draft"
        ),
        ngram_size=3,
    )
    if draft_model:
        models["vllm_gpu_draft"] = draft_model
    # @markdown 按一下「Show Code」查看更多詳情。

    # @title 查詢模型並檢查 TPOT

    import time

    import google.auth
    import openai

    user_message = "Tell me a long story about cat"  # @param {type: "string"}
    max_tokens = 50  # @param {type: "integer"}
    temperature = 1.0  # @param {type: "number"}

    # @markdown 現在我們可以傳送請求。我們將使用 OpenAI SDK 將請求傳送至端點，並計算 TTFT 和 TPOT，讓您可以與未使用推測解碼的模型進行比較。


    creds, _ = google.auth.default()
    auth_req = google.auth.transport.requests.Request()
    creds.refresh(auth_req)

    if use_dedicated_endpoint:
        DEDICATED_ENDPOINT_DNS = endpoints[
            "vllm_gpu_spec"
        ].gca_resource.dedicated_endpoint_dns
    ENDPOINT_RESOURCE_NAME = endpoints["vllm_gpu_spec"].resource_name

    BASE_URL = (
        f"https://{REGION}-aiplatform.googleapis.com/v1beta1/{ENDPOINT_RESOURCE_NAME}"
    )
    try:
        if use_dedicated_endpoint:
            BASE_URL = f"https://{DEDICATED_ENDPOINT_DNS}/v1beta1/{ENDPOINT_RESOURCE_NAME}"
    except NameError:
        pass

    client = openai.OpenAI(base_url=BASE_URL, api_key=creds.token)

    ttft = None
    start_time = time.time()
    end_time = None
    usage = None
    contents = []

    response = client.chat.completions.create(
        model="",
        messages=[{"role": "user", "content": user_message}],
        temperature=temperature,
        max_tokens=max_tokens,
        stream=True,
        stream_options={"include_usage": True},
    )

    for chunk in response:
        if ttft is None:
            ttft = time.time() - start_time
        if chunk.usage is not None:
            usage = chunk.usage
            end_time = time.time()
            continue
        contents.append(chunk.choices[0].delta.content)

    print(
        f"Model response: {''.join(contents)}\nTTFT: {ttft}, TPOT:"
        f" {(end_time - start_time - ttft)/(usage.completion_tokens - 1)}"
    )

    # @markdown 按一下「Show Code」查看更多詳情。

## 清理資源

### 刪除模型和端點

    # @markdown  刪除實驗模型和端點以回收資源
    # @markdown  並避免可能產生的不必要持續費用。

    # Undeploy model and delete endpoint.
    for endpoint in endpoints.values():
        try:
            endpoint.delete(force=True)
        except google.api_core.exceptions.NotFound:
            pass

    # Delete models.
    for model in models.values():
        try:
            model.delete()
        except google.api_core.exceptions.NotFound:
            pass

    delete_bucket = False  # @param {type:"boolean"}
    if delete_bucket:
        ! gsutil -m rm -r $BUCKET_NAME