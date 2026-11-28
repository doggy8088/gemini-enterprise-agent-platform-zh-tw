---
title: "使用 Spot VM 與預留"
original_title: "Use SpotVM Reservations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/spotvm-reservations/use-spotvm-reservations"
lastmod: "2026-11-20T00:25:38+00:00"
---

本教學課程將引導您在 Gemini Enterprise Agent Platform 上部署 Meta-Llama-3.1-8B 模型。您將瞭解如何部署端點，並依特定需求進行最佳化。如果您的工作負載可容忍故障，可以使用 [Spot VM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-spot-vms.md.txt) 來最佳化成本。如果您想確保可用性，請使用 [Compute Engine 預留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt)。您將瞭解如何部署使用下列資源的端點：

- **Spot VM：** 使用 Spot 佈建方式的執行個體，大幅節省成本。
- **預留：** 保證資源可用性，確保效能可預測，特別適合正式環境工作負載。本教學課程示範如何使用自動 (`ANY_RESERVATION`) 和特定 (`SPECIFIC_RESERVATION`) 預留。

詳情請參閱 [Spot VM](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt) 或 [Compute Engine 資源預留](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)。

## 前置條件

開始之前，請先完成下列前置條件：

- 已啟用計費功能的 Google Cloud 專案。
- 已啟用 Gemini Enterprise Agent Platform 和 Compute Engine API。
- 您打算使用的機器類型和加速器（例如 NVIDIA L4 GPU）有足夠的配額。如要查看配額，請參閱 [Google Cloud 控制台中的配額與系統限制](https://console.cloud.google.com/iam-admin/quotas)。
- Hugging Face 帳戶，以及具有讀取權限的 [User Access Token](https://huggingface.co/docs/hub/security-tokens)。
- 如果您使用共用預留，請在專案之間授予 [IAM 權限](https://docs.cloud.google.com/compute/docs/access/iam.md.txt)。這些權限在筆記本中都有涵蓋。

## 在 Spot VM 上部署

下列各節將引導您完成設定 Google Cloud 專案、設定 Hugging Face 驗證、使用 Spot VM 或預留部署 Llama-3.1 模型，以及測試部署的程序。

### 1. 設定 Google Cloud 專案和共用預留

開啟 [Colab 筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_reservations_spotvm.ipynb)。

在第一節中，於 Colab 筆記本中設定 `PROJECT_ID`、`SHARED_PROJECT_ID`（如適用）、`BUCKET_URI` 和 `REGION` 變數。

筆記本會將 compute.viewer 角色授予兩個專案的服務帳戶。

如果您打算使用在同一機構內*不同*專案中建立的預留，請務必將 `compute.viewer` 角色授予*兩個*專案的 P4SA (Principal Service Account)。筆記本程式碼會自動完成這項作業，但請確認 `SHARED_PROJECT_ID` 設定正確。這項跨專案權限能讓您主要專案中的 Gemini Enterprise Agent Platform 端點*查看*並使用共用專案中的預留容量。

### 2. 設定 Hugging Face 驗證

如要下載 Llama-3.1 模型，您需要在 Colab 筆記本的 `HF_TOKEN` 變數中提供您的 Hugging Face User Access Token。如果未提供，您會收到下列錯誤：`Cannot access gated repository for URL`。
![Hugging Face Access Token Settings](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/vllm/images/access_token_settings_link.png) **Figure 1: Hugging Face Access Token Settings**

### 3. 使用 Spot VM 部署

如要將 Llama 模型部署至 Spot VM，請前往 Colab 筆記本中的「Spot VM Gemini Enterprise Agent Platform Endpoint Deployment」一節，並設定 `is_spot=True`。

```python
base_model_name = "Meta-Llama-3.1-8B"
hf_model_id = "meta-llama/" + base_model_name

if "8b" in base_model_name.lower():
    accelerator_type = "NVIDIA_L4"
    machine_type = "g2-standard-12"
    accelerator_count = 1
    max_loras = 5
else:
    raise ValueError(
        f"Recommended GPU setting not found for: {accelerator_type} and {base_model_name}."
    )

common_util.check_quota(
    project_id=PROJECT_ID,
    region=REGION,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    is_for_training=False,
)

gpu_memory_utilization = 0.95
max_model_len = 8192

models["vllm_gpu_spotvm"], endpoints["vllm_gpu_spotvm"] = deploy_model_vllm(
    model_name=common_util.get_job_name_with_datetime(prefix="llama3_1-serve-spotvm"),
    model_id=hf_model_id,
    base_model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type=machine_type,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    gpu_memory_utilization=gpu_memory_utilization,
    max_model_len=max_model_len,
    max_loras=max_loras,
    enforce_eager=True,
    enable_lora=True,
    use_dedicated_endpoint=False,
    model_type="llama3.1",
    is_spot=True,
)
```

## 在共用預留執行個體上部署

下列各節將引導您完成建立共用預留、設定預留設定、使用 `ANY_RESERVATION` 或 `SPECIFIC_RESERVATION` 部署 Llama-3.1 模型，以及測試部署的程序。

### 1. 建立共用預留

如要設定預留，請前往筆記本中的「Set Up Reservations for Gemini Enterprise Agent Platform Predictions」一節。設定預留所需的變數，例如 `RES_ZONE`、`RESERVATION_NAME`、`RES_MACHINE_TYPE`、`RES_ACCELERATOR_TYPE` 和 `RES_ACCELERATOR_COUNT`。

您必須將 `RES_ZONE` 設為 `{REGION}-{availability_zone}`

```python
RES_ZONE = "a"
RES_ZONE = f"{REGION}-{RES_ZONE}"

RESERVATION_NAME = "shared-reservation-1"
RESERVATION_NAME = f"{PROJECT_ID}-{RESERVATION_NAME}"
RES_MACHINE_TYPE = "g2-standard-12"
RES_ACCELERATOR_TYPE = "nvidia-l4"
RES_ACCELERATOR_COUNT = 1
rev_names.append(RESERVATION_NAME)

create_reservation(
    res_project_id=PROJECT_ID,
    res_zone=RES_ZONE,
    res_name=RESERVATION_NAME,
    res_machine_type=RES_MACHINE_TYPE,
    res_accelerator_type=RES_ACCELERATOR_TYPE,
    res_accelerator_count=RES_ACCELERATOR_COUNT,
    shared_project_id=SHARED_PROJECT_ID,
)
```

### 2. 共用您的預留

預留有兩種類型：單一專案預留（預設）和共用預留。單一專案預留只能由與預留本身位於相同專案的 VM 使用。共用預留則可由預留所在專案中的 VM 使用，也可由預留已共用給的任何其他專案中的 VM 使用。運用共用預留可以提高預留資源的使用率，並減少整體需要建立和管理的預留數量。本教學課程聚焦於共用預留。詳情請參閱[共用預留的運作方式](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt#how-reservations-work)。

繼續之前，請務必如圖所示，從 Google Cloud 控制台**「與其他 Google 服務共用」**：
![Share reservation with other Google services](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/spotvm-reservations/images/share-reservations.png) **Figure 2: Share reservation with other Google services**

### 3. 使用 ANY_RESERVATION 部署

如要使用 `ANY_RESERVATION` 部署端點，請前往筆記本中的「Deploy Llama-3.1 Endpoint with `ANY_RESERVATION`」一節。指定您的部署設定，然後設定 `reservation_affinity_type="ANY_RESERVATION"`。接著，執行該儲存格以部署端點。

```python
hf_model_id = "meta-llama/Meta-Llama-3.1-8B"

models["vllm_gpu_any_reserve"], endpoints["vllm_gpu_any_reserve"] = deploy_model_vllm(
    model_name=common_util.get_job_name_with_datetime(
        prefix=f"llama3_1-serve-any-{RESERVATION_NAME}"
    ),
    model_id=hf_model_id,
    base_model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type=MACHINE_TYPE,
    accelerator_type=ACCELERATOR_TYPE,
    accelerator_count=ACCELERATOR_COUNT,
    model_type="llama3.1",
    reservation_affinity_type="ANY_RESERVATION",
)
```

### 4. 測試 ANY_RESERVATION 端點

端點部署完成後，請務必測試幾個提示詞，確保部署正確。

### 5. 使用 SPECIFIC_RESERVATION 部署

如要使用 `SPECIFIC_RESERVATION` 部署端點，請前往筆記本中的「Deploy Llama-3.1 Endpoint with `SPECIFIC_RESERVATION`」一節。指定下列參數：`reservation_name`、`reservation_affinity_type="SPECIFIC_RESERVATION"`、`reservation_project` 和 `reservation_zone`。接著，執行該儲存格以部署端點。

```python
hf_model_id = "meta-llama/Meta-Llama-3.1-8B"

MACHINE_TYPE = "g2-standard-12"
ACCELERATOR_TYPE = "NVIDIA_L4"
ACCELERATOR_COUNT = 1

(
    models["vllm_gpu_specific_reserve"],
    endpoints["vllm_gpu_specific_reserve"],
) = deploy_model_vllm(
    model_name=common_util.get_job_name_with_datetime(
        prefix=f"llama3_1-serve-specific-{RESERVATION_NAME}"
    ),
    model_id=hf_model_id,
    base_model_id=hf_model_id,
    service_account=SERVICE_ACCOUNT,
    machine_type=MACHINE_TYPE,
    accelerator_type=ACCELERATOR_TYPE,
    accelerator_count=ACCELERATOR_COUNT,
    model_type="llama3.1",
    reservation_name=RESERVATION_NAME,
    reservation_affinity_type="SPECIFIC_RESERVATION",
    reservation_project=PROJECT_ID,
    reservation_zone=RES_ZONE,
)
```

### 6. 測試 SPECIFIC_RESERVATION 端點

端點部署完成後，請確認 Gemini Enterprise Agent Platform 線上預測有使用該[預留](https://console.cloud.google.com/compute/reservations)，並務必測試幾個提示詞，確保部署正確。
![Check reservation is used by Vertex online prediction](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/open-models/spotvm-reservations/images/consumed-reservation.png) **Figure 3: Check reservation is used by Vertex online prediction**

### 7. 清理

為避免持續產生費用，請刪除本教學課程期間建立的模型、端點和預留。Colab 筆記本在「Clean Up」一節中提供了自動化此清理程序的程式碼。

## 疑難排解

- **Hugging Face Token 錯誤：** 仔細檢查您的 Hugging Face token 是否具有 `read` 權限，且已在筆記本中正確設定。
- **配額錯誤：** 確認您在部署的區域中有足夠的 GPU 配額。如有需要，請申請提高配額。
- **預留衝突：** 確保端點部署的機器類型和加速器設定與預留的設定相符。確保預留已啟用與 Google 服務共用

## 後續步驟

- 探索不同的 [Llama 3 模型變體](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3)。
- 透過這篇 [Compute Engine 預留總覽](https://docs.cloud.google.com/compute/docs/instances/reservations-overview.md.txt)進一步瞭解預留。
- 透過這篇 [Spot VM 總覽](https://docs.cloud.google.com/compute/docs/instances/spot.md.txt)進一步瞭解 Spot VM。
