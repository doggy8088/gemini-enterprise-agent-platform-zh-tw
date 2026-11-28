---
title: "xDiT"
original_title: "xDiT"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/xdit"
lastmod: "2026-11-20T00:25:30+00:00"
---

xDiT 是一個開放原始碼程式庫，運用平行處理與最佳化技術加速 Diffusion Transformer (DiT) 模型的推論。這些技術為高要求的工作負載提供可擴充的多 GPU 設定。本頁示範如何使用 xDiT 與 Cloud GPU，在 Gemini Enterprise Agent Platform 上部署 DiT 模型。

如要進一步瞭解 xDiT，請參閱 [xDiT GitHub 專案](https://github.com/xdit-project/xDiT/tree/main?tab=readme-ov-file)。

## 優點

下列清單說明使用 xDiT 在 Agent Platform 上供應 DiT 模型的主要優點：

- **產生速度最高可達三倍快**：與其他供應解決方案相比，只需一小部分時間即可產生高解析度圖片與影片。
- **可擴充的多 GPU 支援**：有效率地將工作負載分散到多個 GPU，達到最佳效能。
  - **混合平行處理**：xDiT 支援多種平行處理方法，例如統一序列平行處理、PipeFusion、CFG 平行處理與資料平行處理。這些方法可以獨特的配方組合，藉此最佳化效能。
- **最佳化的單 GPU 效能**：即使在單一 GPU 上，xDiT 也能提供更快的推論速度。
  - **GPU 加速**：xDiT 整合了多種核心加速方法，並運用 DiTFastAttn 的技術來加速單一 GPU 上的推論。
- **輕鬆部署**：在 Gemini Enterprise Agent Platform Model Garden 中透過一鍵部署或 Colab Enterprise 筆記本快速上手。

## 支援的模型

xDiT 可用於 Gemini Enterprise Agent Platform Model Garden 中的特定 DiT 模型架構，例如 CogVideoX-2b。如要確認某個 DiT 模型是否在 Model Garden 中支援 xDiT，請在 [Model Garden](https://console.cloud.google.com/agent-platform/model-garden) 中查看其模型資訊卡。

## 用於多 GPU 效能的混合平行處理：

xDiT 結合多種平行處理技術，在多 GPU 設定上發揮最大效能。這些技術協同運作，分散工作負載並最佳化資源利用率：

- **[統一序列平行處理](https://arxiv.org/pdf/2405.07719)**：這項技術將輸入資料（例如將圖片分割成 patch）分散到多個 GPU，減少記憶體用量並提升可擴充性。
- **[PipeFusion](https://arxiv.org/pdf/2405.14430)**：PipeFusion 將 DiT 模型劃分為多個階段，並將每個階段指派給不同的 GPU，讓模型的各個部分能平行處理。
- **CFG 平行處理**：這項技術專門針對使用無分類器引導（classifier-free guidance）的模型進行最佳化；無分類器引導是控制產生圖片風格與內容的常用方法。它將條件分支與無條件分支的運算平行化，帶來更快的推論速度。
- **資料平行處理**：這種方法在每個 GPU 上複製整個模型，每個 GPU 處理不同批次的輸入資料，提升系統的整體輸送量。

如要進一步瞭解效能提升，請參閱 xDiT 關於 [Flux.1 Schnell](https://github.com/xdit-project/xDiT/blob/main/docs/performance/flux.md) 或 [CogVideoX-2b](https://github.com/xdit-project/xDiT/blob/main/docs/performance/cogvideo.md#cogvideox-2b5b) 的報告。Google 已能在 Gemini Enterprise Agent Platform Model Garden 上重現這些結果。

## 單 GPU 加速

xDiT 程式庫運用 [torch.compile](https://pytorch.org/tutorials/intermediate/torch_compile_tutorial.html) 與 [onediff](https://github.com/siliconflow/onediff) 提升 GPU 上的執行階段速度，為單 GPU 供應帶來效益。這些技術也可以與混合平行處理搭配使用。

xDiT 還有一項高效率的注意力運算技術，稱為 DiTFastAttn，用於解決 DiT 的運算瓶頸。目前，這項技術僅適用於單 GPU 設定，或與資料平行處理搭配使用。

## 在 Model Garden 中開始使用

xDiT 最佳化的 Cloud GPU 供應容器隨 Gemini Enterprise Agent Platform Model Garden 提供。對於受支援的模型，當您使用一鍵部署或 Colab Enterprise 筆記本範例時，部署會使用這個容器。

下列範例使用 CogVideoX-2b 模型，示範如何將 DiT 模型部署到 xDiT 容器。

### 使用一鍵部署

您可以使用模型資訊卡，部署採用 xDiT 容器的自訂 Agent Platform 端點。

1. 前往[模型資訊卡頁面](https://console.cloud.google.com/agent-platform/publishers/thudm/model-garden/cogvideox)，按一下「Deploy」。

2. 針對要使用的模型變體，選取部署要使用的機器類型。

3. 按一下「Deploy」開始部署程序。您會收到兩封電子郵件通知：一封在模型上傳完成時寄出，另一封在端點就緒時寄出。

### 使用 Colab Enterprise 筆記本

為了獲得彈性與自訂空間，請使用 Colab Enterprise 筆記本範例，透過 Agent Platform SDK for Python 部署採用 xDiT 容器的 Agent Platform 端點。

1. 前往[模型資訊卡頁面](https://console.cloud.google.com/agent-platform/publishers/thudm/model-garden/cogvideox)，按一下「Open notebook」。

2. 選取 Vertex Serving 筆記本。筆記本會在 Colab Enterprise 中開啟。

3. 逐步執行筆記本，使用 xDiT 容器部署模型，並將預測請求傳送至端點。部署的程式碼片段如下：

```python
import vertexai
from vertexai import model_garden

vertexai.init(project=<YOUR_PROJECT_ID>, location=<REGION>)

model = model_garden.OpenModel("thudm/cogvideox@cogvideox-2b")
endpoint = model.deploy()
```

#### xDiT 引數

xDiT 提供一系列伺服器引數，可設定以針對特定用途最佳化效能。這些引數在部署時以環境變數的形式設定。下列清單是您可能需要設定的主要引數：

##### 模型設定

- `MODEL_ID`（字串）：指定要載入的模型識別碼。應與您登錄檔或路徑中的模型名稱相符。

##### 執行階段最佳化引數

- `N_GPUS`（整數）：指定推論要使用的 GPU 數量。預設值為 1。
- `WARMUP_STEPS`（整數）：推論開始前所需的暖機步驟數。啟用 PipeFusion 時這一點特別重要，可確保效能穩定。預設值為 1。
- `USE_PARALLEL_VAE`（布林值）：將 VAE 元件平行分散到多個裝置，高效率地處理高解析度圖片（大於 2048 像素）。可避免大型圖片發生 OOM 問題。預設值為 false。
- `USE_TORCH_COMPILE`（布林值）：透過 torch.compile 啟用單 GPU 加速，提供核心層級的最佳化以提升效能。預設值為 false。
- `USE_ONEDIFF`（布林值）：啟用 OneDiff 編譯加速技術，最佳化 GPU 核心的執行速度。預設值為 false。

##### 資料平行引數

- `DATA_PARALLEL_DEGREE`（整數）：設定資料平行處理的程度。留空以停用，或設定為選定的平行程度。
- `USE_CFG_PARALLEL`（布林值）：啟用無分類器引導（CFG）的平行運算，也稱為 Split Batch。啟用時，常數平行程度為 2。使用 CFG 控制輸出風格與內容時，請設為 true。預設值為 false。

##### 序列平行引數（USP - Unified Sequence Parallelism）

- `ULYSSES_DEGREE`（整數）：設定統一序列平行方法的 Ulysses 程度，該方法結合 DeepSpeed-Ulysses 與 Ring-Attention。這會控制 all-to-all 通訊模式。留空以使用預設值。
- `RING_DEGREE`（整數）：設定序列平行處理中點對點通訊的 Ring 程度。與 ULYSSES_DEGREE 搭配運作，形成 2D 程序網格。留空以使用預設值。

##### 張量平行引數

- `TENSOR_PARALLEL_DEGREE`（整數）：設定張量平行處理的程度，沿著特徵維度將模型參數分散到多個裝置，以降低每個裝置的記憶體成本。留空以停用。
- `SPLIT_SCHEME`（字串）：定義如何將模型張量分散到各裝置（例如依注意力頭、隱藏維度）。留空以使用預設的分割方式。

##### Ray 分散式引數

- `USE_RAY`（布林值）：啟用 Ray 分散式執行架構，將運算擴充到多個節點。預設值為 false。
- `RAY_WORLD_SIZE`（整數）：Ray 叢集中的程序總數。預設值為 1。
- `VAE_PARALLEL_SIZE`（整數）：使用 Ray 時，專門用於 VAE 平行處理的程序數量。預設值為 0。
- `DIT_PARALLEL_SIZE`（整數）：使用 Ray 時，專門用於 DiT 主幹平行處理的程序數量。預設值為 0。

##### PipeFusion 平行引數

- `PIPEFUSION_PARALLEL_DEGREE`（整數）：設定 PipeFusion 的平行程度；PipeFusion 是一種序列層級的管線平行處理，利用擴散模型輸入的時間冗餘特性。數值越高，平行程度越高，但需要更多記憶體。預設值為 1。
- `NUM_PIPELINE_PATCH`（整數）：管線處理時要將序列分割成的 patch 數量。留空以自動決定。
- `ATTN_LAYER_NUM_FOR_PP`（字串）：指定管線平行處理要使用的注意力層。可以逗號分隔（例如 "10,9"）或空格分隔（例如 "10 9"）。留空以使用所有層。

##### 記憶體最佳化引數

- `ENABLE_MODEL_CPU_OFFLOAD`（布林值）：模型權重未使用時將其卸載到 CPU 記憶體，減少 GPU 記憶體用量，代價是延遲增加。預設值為 false。
- `ENABLE_SEQUENTIAL_CPU_OFFLOAD`（布林值）：在前向傳遞期間依序將模型層卸載到 CPU，讓大於 GPU 記憶體的模型也能進行推論。預設值為 false。
- `ENABLE_TILING`（布林值）：一次解碼一個 tile 的 VAE 元件，減少 GPU 記憶體用量。這個引數適用於較大的圖片或影片，並可避免記憶體不足錯誤。預設值為 false。
- `ENABLE_SLICING`（布林值）：將輸入張量分割成切片進行 VAE 解碼，減少 GPU 記憶體用量。預設值為 false。

##### DiTFastAttn 引數（注意力最佳化）

- `USE_FAST_ATTN`（布林值）：啟用 DiTFastAttn 加速單 GPU 推論，運用 Input Temporal Reduction 降低運算複雜度。預設值為 false。
- `N_CALIB`（整數）：DiTFastAttn 最佳化的校準樣本數量。預設值為 8。
- `THRESHOLD`（浮點數）：DiTFastAttn 中 Temporal Similarity Reduction 的相似度閾值。預設值為 0.5。
- `WINDOW_SIZE`（整數）：Window Attention with Residual Caching 的視窗大小，用於降低空間冗餘。預設值為 64。
- `COCO_PATH`（字串）：DiTFastAttn 校準用的 COCO 資料集路徑。USE_FAST_ATTN 為 true 時必填。不使用時留空。

##### 快取最佳化引數

- `USE_CACHE`（布林值）：啟用一般快取機制，減少重複運算。預設值為 false。
- `USE_TEACACHE`（布林值）：啟用 TeaCache 最佳化方法，快取中間結果。預設值為 false。
- `USE_FBCACHE`（布林值）：啟用 First-Block-Cache 最佳化方法。預設值為 false。

##### 精度最佳化引數

- `USE_FP8_T5_ENCODER`（布林值）：為 T5 文字編碼器啟用 FP8（8 位元浮點數）精度，減少記憶體用量，並可能在品質影響極小的情況下提升輸送量。預設值為 false。

> [!NOTE]
> **注意：** 設定平行程度（`PIPEFUSION_PARALLEL_DEGREE`、`ULYSSES_DEGREE`、`RING_DEGREE` 與 `USE_CFG_PARALLEL`）時，請確認這些數值的乘積等於 GPU 總數（`N_GPUS`）。例如，使用 2 個 GPU 時，有效的設定可以是將 `RING_DEGREE` 設為 `1`、`ULYSSES_DEGREE` 設為 `2`。因為 1 x 2 = 2，這個設定有效。完整引數清單請參閱 xDiT GitHub 專案中的 [`xFuserArgs` 類別](https://github.com/xdit-project/xDiT/blob/main/xfuser/config/args.py)。

### 供應自訂設定

Model Garden 為受支援的模型提供預設的 xDiT 平行化設定。您可以使用 Python 版 [Agent Platform SDK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_model) 查看這些預設設定。

如要查看某個模型（例如 "thudm/cogvideox@cogvideox-2b"）的預設部署設定，可以執行下列程式碼片段：

```python
import vertexai
from vertexai import model_garden

vertexai.init(project=<YOUR_PROJECT_ID>, location=<REGION>)

model = model_garden.OpenModel("thudm/cogvideox@cogvideox-2b")
deploy_options = model.list_deploy_options()


# Example Response
# ['thudm/cogvideox@cogvideox-2b']
# [model_display_name: "CogVideoX-2b"
# container_spec {
#   image_uri: "us-docker.pkg.dev/deeplearning-platform-release/vertex-model-garden/xdit-serve.cu125.0-2.ubuntu2204.py310:model-garden.xdit-0-2-release_20250803.00_p0"
#  env {
#    name: "DEPLOY_SOURCE"
#    value: "UI_NATIVE_MODEL"
#  }
#  env {
#    name: "MODEL_ID"
#    value: "THUDM/CogVideoX-2b"
#  }
#  env {
#    name: "TASK"
#    value: "text-to-video"
#  }
#  env {
#    name: "N_GPUS"
#    value: "2"
#  }
#  env {
#    name: "USE_TORCH_COMPILE"
#    value: "true"
#  }
#  env {
#    name: "USE_CFG_PARALLEL"
#    value: "true"
#  }
# ..........]
```

`list_deploy_options()` 方法會傳回容器規格，包括定義 xDiT 設定的環境變數（env）。

如要自訂平行處理策略，您可以在部署模型時覆寫這些環境變數。下列範例示範如何針對 2 GPU 設定修改 RING_DEGREE 與 ULYSSES_DEGREE，藉此改變平行處理方法：

```python
import vertexai
from vertexai import model_garden

# Replace with your project ID and region
vertexai.init(project="<YOUR_PROJECT_ID>", location="<REGION>")

model = model_garden.OpenModel("thudm/cogvideox@cogvideox-2b")

# Custom environment variables to override default settings
# This example sets N_GPUS as 2, so RING_DEGREE * ULYSSES_DEGREE must equal 2
container_env_vars = {
    "N_GPUS": "2",
    "RING_DEGREE": "1",
    "ULYSSES_DEGREE": "2",
    "USE_CFG_PARALLEL": "false",
    # Add other environment variables to customize here
}

machine_type = "a3-highgpu-2g"
accelerator_type = "NVIDIA_H100_80GB"
accelerator_count = 2

# Deploy the model with the custom environment variables
endpoint = model.deploy(
    machine_type=machine_type,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
  container_env_vars=container_env_vars
)
```

請務必參閱「瞭解 xDiT 專屬引數」一節，瞭解每個環境變數的詳細說明。請確認平行程度的乘積（例如 PIPEFUSION_PARALLEL_DEGREE、ULYSSES_DEGREE、RING_DEGREE 與 USE_CFG_PARALLEL）等於 GPU 總數（N_GPUS）。

如需更多不同模型的供應配方與設定範例，請參閱 [xDiT 官方文件](https://github.com/xdit-project/xDiT/tree/main?tab=readme-ov-file)。如需 Model Garden SDK 的其他資訊，請參閱[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_model)。