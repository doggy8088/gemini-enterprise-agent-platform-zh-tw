---
title: "開放模型微調"
original_title: "Open Model Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!NOTE]
> 如要查看對開放模型進行監督式微調的範例，
> 請在下列任一環境中執行「Fine-tuning a Llama model on the MetaMathQA」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/open-models/fine-tuning/get_started_with_oss_tuning_on_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fopen-models%2Ffine-tuning%2Fget_started_with_oss_tuning_on_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/open-models/fine-tuning/get_started_with_oss_tuning_on_vertexai.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/fine-tuning/get_started_with_oss_tuning_on_vertexai.ipynb)

<br />

本頁說明如何對 Llama 3.1 等開放模型執行[監督式與蒸餾微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning)。除非另有說明，本頁的說明同時適用於監督式微調與蒸餾微調。蒸餾可讓你使用較大型教師模型的輸出，微調較小的學生模型。

## 支援的微調模式

- **監督式微調：**
  - [全量微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt#tuning-approaches)
  - 低秩適應（LoRA）：LoRA 是一種[參數高效微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt#tuning-approaches)模式，只調整一部分參數。它比全量微調更具成本效益，所需的訓練資料也更少。另一方面，全量微調調整所有參數，品質潛力更高。
- **蒸餾微調：** 蒸餾微調使用 GenAI SDK，你可以指定教師模型來生成回應，再用這些回應微調較小的學生模型。

### 蒸餾微調的建議使用案例

當教師模型在目標任務上的能力明顯優於學生模型時，蒸餾微調的效果最好。建議用於將複雜的多步驟**推理**能力從較大的教師轉移到較小的學生，包括：

- 數學與量化推理
- 需要逐步推理的科學、醫學及其他領域專業問答
- 其他由具備「思考」或思維鏈行為的強大教師模型，持續產出比學生更高品質回應的任務。

對於學生模型表現已接近教師的任務，或教師的推理軌跡無法增添價值的短篇檢索任務，蒸餾帶來的提升較小。

## 支援的模型

#### 監督式微調支援的模型

- Gemma 4 E2B IT (`google/gemma4@gemma-4-e2b-it`)
- Gemma 4 E4B IT (`google/gemma4@gemma-4-e4b-it`)
- Gemma 4 26B A4B IT (`google/gemma4@gemma-4-26b-a4b-it`)
- Gemma 4 31B IT (`google/gemma4@gemma-4-31b-it`)
- Gemma 3 1B IT (`google/gemma3@gemma-3-1b-it`)
- Gemma 3 4B IT (`google/gemma3@gemma-3-4b-it`)
- Gemma 3 12B IT (`google/gemma3@gemma-3-12b-it`)
- Gemma 3 27B IT (`google/gemma3@gemma-3-27b-it`)
- Medgemma 1.5 4B IT (`google/medgemma@medgemma-1.5-4b-it`)
- Qwen 3.8 27B (`qwen/qwen3.8@qwen3.8-27b`)
- Qwen 3.6 27B (`qwen/qwen3-6@qwen3.6-27b`)
- Qwen 3.6 35B A3B (`qwen/qwen3-6@qwen3.6-35b-a3b`)
- Qwen 3.5 9B (`qwen/qwen3-5@qwen3.5-9b`)
- Qwen 3 4B (`qwen/qwen3@qwen3-4b`)
- Qwen 3 8B (`qwen/qwen3@qwen3-8b`)
- Qwen 3 14B (`qwen/qwen3@qwen3-14b`)
- Qwen 3 32B (`qwen/qwen3@qwen3-32b`)
- Llama 3.1 8B (`meta/llama3_1@llama-3.1-8b`)
- Llama 3.1 8B Instruct (`meta/llama3_1@llama-3.1-8b-instruct`)
- Llama 3.2 1B Instruct (`meta/llama3-2@llama-3.2-1b-instruct`)
- Llama 3.2 3B Instruct (`meta/llama3-2@llama-3.2-3b-instruct`)
- Llama 3.3 70B Instruct (`meta/llama3-3@llama-3.3-70b-instruct`)
- Llama 4 Scout 17B 16E Instruct (`meta/llama4@llama-4-scout-17b-16e-instruct`)
- GLM 4.7 Flash (`zai-org/glm-4.7-flash@glm-4.7-flash`)

#### 蒸餾微調支援的模型

支援的教師模型：

- GLM 5.2 MaaS (`zai-org/glm-5.2-maas`)

支援的學生模型：

- Qwen 3 4B (`qwen/qwen3@qwen3-4b`)
- Qwen 3 8B (`qwen/qwen3@qwen3-8b`)
- Qwen 3 14B (`qwen/qwen3@qwen3-14b`)
- Qwen 3 32B (`qwen/qwen3@qwen3-32b`)
- Gemma 3 1B IT (`google/gemma3@gemma-3-1b-it`)
- Gemma 3 4B IT (`google/gemma3@gemma-3-4b-it`)
- Gemma 3 12B IT (`google/gemma3@gemma-3-12b-it`)
- Gemma 3 27B IT (`google/gemma3@gemma-3-27b-it`)

## 支援的區域

啟動微調工作時**強烈建議**使用全域端點（`global`）；它會選取有可用容量的支援區域並啟動微調工作。從全域端點啟動工作時，請注意下列事項：

- 當你建立全域微調工作時，系統會在所選區域建立對應的區域微調工作。**你只會被收取單一微調工作的配額與費用。**
- 子資源（例如 TensorBoard 實驗或模型）會在所選的目標區域中建立。其位置可從完整資源名稱中取得，並可使用 Vertex AI SDK 查詢。

區域專屬微調工作仍可供有進階需求的使用者使用（例如所有資源都限定在單一區域）：

- 愛荷華（`us-central1`）
- 荷蘭（`europe-west4`）
- 俄勒岡（`us-west1`）
- 哥倫布（`us-east5`）
- 新加坡（`asia-southeast1`）
- 雅加達（`asia-southeast2`）

## 限制

| 模型 | 規格 | 值 |
|---|---|---|
| Gemma 4 E2B IT | 微調模式 | 參數高效微調 |
| Gemma 4 E2B IT | 序列長度上限 | 8192 |
| Gemma 4 E2B IT | 模態 | 文字 |
| Gemma 4 E4B IT | 微調模式 | 參數高效微調 |
| Gemma 4 E4B IT | 序列長度上限 | 8192 |
| Gemma 4 E4B IT | 模態 | 文字 |
| Gemma 4 26B A4B IT | 微調模式 | 參數高效微調 |
| Gemma 4 26B A4B IT | 序列長度上限 | 8192 |
| Gemma 4 26B A4B IT | 模態 | 文字 |
| Gemma 4 31B IT | 微調模式 | 參數高效微調 |
| Gemma 4 31B IT | 序列長度上限 | 8192 |
| Gemma 4 31B IT | 模態 | 文字 |
| Gemma 3 1B IT | 微調模式 | 全量微調 |
| Gemma 3 1B IT | 序列長度上限 | 8192 |
| Gemma 3 1B IT | 模態 | 文字 |
| Gemma 3 4B IT | 微調模式 | 全量微調 |
| Gemma 3 4B IT | 序列長度上限 | 8192 |
| Gemma 3 4B IT | 模態 | 文字 |
| Gemma 3 12B IT | 微調模式 | 全量微調 |
| Gemma 3 12B IT | 序列長度上限 | 8192 |
| Gemma 3 12B IT | 模態 | 文字 |
| Gemma 3 27B IT | 微調模式 | 參數高效微調 全量微調 |
| Gemma 3 27B IT | 序列長度上限 | 8192 |
| Gemma 3 27B IT | 模態 | 文字 |
| Medgemma 1.5 4B IT | 微調模式 | 全量微調 |
| Medgemma 1.5 4B IT | 序列長度上限 | 8192 |
| Medgemma 1.5 4B IT | 模態 | 文字 |
| Qwen 3.8 27B | 微調模式 | 參數高效微調 |
| Qwen 3.8 27B | 序列長度上限 | 12288 |
| Qwen 3.8 27B | 模態 | 文字 |
| Qwen 3.6 27B | 微調模式 | 參數高效微調 |
| Qwen 3.6 27B | 序列長度上限 | 12288 |
| Qwen 3.6 27B | 模態 | 文字 |
| Qwen 3.6 35B A3B | 微調模式 | 參數高效微調 |
| Qwen 3.6 35B A3B | 序列長度上限 | 12288 |
| Qwen 3.6 35B A3B | 模態 | 文字 |
| Qwen 3.5 9B | 微調模式 | 全量微調 |
| Qwen 3.5 9B | 序列長度上限 | 8192 |
| Qwen 3.5 9B | 模態 | 文字 |
| Qwen 3 4B | 微調模式 | 全量微調 |
| Qwen 3 4B | 序列長度上限 | 8192 |
| Qwen 3 4B | 模態 | 文字 |
| Qwen 3 8B | 微調模式 | 全量微調 |
| Qwen 3 8B | 序列長度上限 | 8192 |
| Qwen 3 8B | 模態 | 文字 |
| Qwen 3 14B | 微調模式 | 全量微調 |
| Qwen 3 14B | 序列長度上限 | 8192 |
| Qwen 3 14B | 模態 | 文字 |
| Qwen 3 32B | 微調模式 | 參數高效微調 全量微調 |
| Qwen 3 32B | 序列長度上限 | 8192 |
| Qwen 3 32B | 模態 | 文字 |
| Llama 3.1 8B | 微調模式 | 參數高效微調 全量微調 |
| Llama 3.1 8B | 序列長度上限 | 8192 |
| Llama 3.1 8B | 模態 | 文字 |
| Llama 3.1 8B Instruct | 微調模式 | 參數高效微調 全量微調 |
| Llama 3.1 8B Instruct | 序列長度上限 | 8192 |
| Llama 3.1 8B Instruct | 模態 | 文字 |
| Llama 3.2 1B Instruct | 微調模式 | 全量微調 |
| Llama 3.2 1B Instruct | 序列長度上限 | 8192 |
| Llama 3.2 1B Instruct | 模態 | 文字 |
| Llama 3.2 3B Instruct | 微調模式 | 全量微調 |
| Llama 3.2 3B Instruct | 序列長度上限 | 8192 |
| Llama 3.2 3B Instruct | 模態 | 文字 |
| Llama 3.3 70B Instruct | 微調模式 | 參數高效微調 全量微調 |
| Llama 3.3 70B Instruct | 序列長度上限 | 8192 |
| Llama 3.3 70B Instruct | 模態 | 文字 |
| Llama 4 Scout 17B 16E Instruct | 微調模式 | 參數高效微調 |
| Llama 4 Scout 17B 16E Instruct | 序列長度上限 | 2048 |
| Llama 4 Scout 17B 16E Instruct | 模態 | 文字 圖片^\*^ ^\*^不支援同時包含純文字與圖片範例的混合資料集。如果資料集中至少有一個圖片範例，所有純文字範例都會被篩除。 |
| GLM 4.7 Flash | 微調模式 | 參數高效微調 |
| GLM 4.7 Flash | 序列長度上限 | 8192 |
| GLM 4.7 Flash | 模態 | 文字 |

## 事前準備

為你的微調方法安裝 SDK 並匯入程式庫。

### 監督式微調

[安裝並初始化 Vertex AI SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk)，然後匯入下列程式庫：

```python
import os
import time
import uuid
import vertexai

vertexai.init(project=PROJECT_ID, location=REGION)

from google.cloud import aiplatform
from vertexai.tuning import sft, SourceModel
```

### 蒸餾微調

安裝下列 SDK：

```bash
pip install google-genai
```

然後匯入下列程式庫：

```python
import os
import time
import uuid

from google import genai
from google.genai import types
client = genai.Client(vertexai=True, project=PROJECT_ID, location=REGION)
```

## 為微調準備資料集

> [!NOTE]
> 在開始知識蒸餾之前，你可以在 Colab Enterprise 中執行[知識蒸餾可行性筆記本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_oss_distillation_feasibility.ipynb)，查看你的資料集是否適合作為該教師－學生模型配對的候選資料集。

微調需要訓練資料集。如果你想評估微調模型的效能，建議另外準備選用的驗證資料集。

> [!NOTE]
> **注意：** 對於蒸餾微調，訓練資料集可以只包含提示詞——由教師模型生成完成內容。不過，驗證資料集必須同時包含提示詞與真實完成內容，因為它會在學生模型微調期間用來評估保留範例的品質。

你的資料集必須採用下列支援的 JSON Lines（JSONL）格式之一，其中每一行包含單一微調範例。

將你的 JSONL 檔案上傳至 Cloud Storage。

### 純文字資料集

### 提示詞完成

```json
{"prompt": "<prompt text>", "completion": "<ideal generated text>"}
```

### 輪次式聊天格式

```json
{"messages": [
  {"content": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles.",
    "role": "system"},
  {"content": "Summarize the paper in one paragraph.",
    "role": "user"},
  {"content": " Here is a one paragraph summary of the paper:\n\nThe paper describes PaLM, ...",
    "role": "assistant"}
]}
```

### GenerateContent

> [!NOTE]
> **注意：** GenerateContent 資料集格式僅適用於監督式微調。

```json
{
"systemInstruction": {
  "parts": [{ "text": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles." }]},
"contents": [
  {"role": "user",
    "parts": [{ "text": "Summarize the paper in one paragraph." }]},
  {"role": "assistant",
    "parts": [{ "text": "Here is a one paragraph summary of the paper:\n\nThe paper describes PaLM, ..." }]}
]}
```

### 多模態資料集

> [!NOTE]
> **注意：** 多模態資料集僅適用於監督式微調。

> [!NOTE]
> **注意：** OpenAI Prompt Completion 與 Gemini Enterprise Agent Platform Text Bison 是純文字資料集格式，因此使用某些模型進行多模態微調時可能不支援這兩種格式。如需更多資訊，請參閱[模型專屬文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning.md.txt#limitations)。

### 輪次式聊天格式

```json
{"messages": [
  {"role": "user", "content": [
    {"type": "text", "text": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles."},
    {"type": "image_url", "image_url": {
      "url": "gs://your-gcs-bucket/your-image.jpeg",
      "detail": "low"}}]
  },
  {"role": "assistant", "content": [
    {"type": "text", "text": "Here is a one paragraph summary of the paper:\n\nThe paper describes PaLM, ..."}]
  },
  {"role": "user", "content": [
    {"type": "text", "text": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles."},
    {"type": "image_url", "image_url": {
      "url": "data:image/jpeg;base64,<base64 image>",
      "detail": "low"}}]
  },
  {"role": "assistant", "content": [
    {"type": "text", "text": "Here is a one paragraph summary of the paper:\n\nThe paper describes PaLM, ..."}]
  },
]}
```

### GenerateContent

```json
{
"systemInstruction": {
  "parts": [{ "text": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles." }]},
"contents": [
  {"role": "user",
    "parts": [
      {"text": "You are a chatbot that helps with scientific literature and generates state-of-the-art abstracts from articles." },
      {"file_data": {
        "mime_type": "image/jpeg", "file_uri": "gs://your-gcs-bucket/your-image.jpeg"}}]
  },
  {"role": "assistant",
    "parts": [{ "text": "Here is a one paragraph summary of the paper:\n\nThe paper describes PaLM, ..." }]}
]}
```

支援的格式包括 JPEG、PNG、WEBP 與 Base64 編碼的圖片。

請注意，如果你的圖片存放在與 JSONL 檔案不同的 Cloud Storage 值區中，請務必為下列兩個服務帳戶，在兩個值區上都授予 Storage Object User（`roles/storage.objectUser`）IAM 角色：

- `service-PROJECT_NUMBER@gcp-sa-vertex-moss-ft.iam.gserviceaccount.com`
- `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`

## 建立微調工作

你可以從下列來源進行微調：

- [支援的基礎模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning.md.txt#supported-models)，例如 Llama 3.1
- 與某個支援基礎模型具有相同架構的模型。這可以是來自 Hugging Face 等存放庫的自訂模型檢查點，也可以是先前從 Gemini Enterprise Agent Platform 微調工作產生的微調模型。這能讓你繼續微調已經微調過的模型。

### Cloud Console（監督式）

1. 你可以用下列方式啟動微調：

   - 前往模型卡片，按一下 **Fine tune** 並選擇 **Managed tuning**。

   [前往 Llama 3.1 模型卡片](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1)

   或
   - 前往 **Tuning** 頁面，按一下 **Create tuned model**。

   [前往 Tuning](https://console.cloud.google.com/agent-platform/studio/tuning)
2. 填寫參數並按一下 **Start tuning**。

這會啟動一個微調工作，你可以在 Tuning 頁面的 **Managed tuning** 分頁下看到它。

微調工作完成後，你可以在 **Details** 分頁中查看微調模型的相關資訊。

### Agent Platform SDK（監督式）

將參數值替換為你自己的值，然後執行下列程式碼來建立微調工作：

```python
sft_tuning_job = sft.train(
    source_model=SourceModel(
      base_model="meta/llama3_1@llama-3.1-8b",
      # Optional, folder that is either a custom model checkpoint or previously tuned model
      custom_base_model="gs://{STORAGE-URI}",
    ),
    tuning_mode="FULL", # FULL or PEFT_ADAPTER
    epochs=3,
    train_dataset="gs://{STORAGE-URI}", # JSONL file
    validation_dataset="gs://{STORAGE-URI}", # JSONL file
    output_uri="gs://{STORAGE-URI}",
)
```

### GenAI SDK（蒸餾）

將參數值替換為你自己的值，然後執行下列程式碼來建立蒸餾微調工作：

```python
tuning_job = client.tunings.tune(
    base_model="qwen/qwen3@qwen3-4b",
    training_dataset=types.TuningDataset(
        gcs_uri="gs://{STORAGE-URI}"
    ),
    config=types.CreateTuningJobConfig(
        method="DISTILLATION",
        base_teacher_model="zai-org/glm-5.2-maas",
        epoch_count=3,
        validation_dataset=types.TuningValidationDataset(
            gcs_uri="gs://{STORAGE-URI}"
        ),
        output_uri="gs://{STORAGE-URI}",
    ),
)
```

## 微調模型產物

微調工作完成後，微調模型的模型產物會儲存在你的 Cloud Storage 輸出目錄中。

```bash
gs://<output_dir>/
    # (Distillation tuning only) The labeled dataset from teacher model's inference
    -> distillation_labelled_dataset.jsonl

gs://<output_dir>/postprocess/node-0/checkpoints/
    # Final checkpoint
    -> final/
        -> model-00001-of-000xx.safetensors
        -> model-000yy-of-000xx.safetensors

    # Intermediate checkpoints
    -> checkpoint-M/
        -> model-00001-of-000xx.safetensors
        -> model-000yy-of-000xx.safetensors
    ...
    -> checkpoint-N/
        -> model-00001-of-000xx.safetensors
        -> model-000yy-of-000xx.safetensors
```

- 最多儲存 10 個檢查點。
- 如果 epoch 數（E）小於 10，則恰好儲存 E 個檢查點（每個 epoch 一個）。
- 中繼檢查點從 M 到 N 依序排列。請注意，中繼檢查點的編號不一定連續。舉例來說，檢查點編號可能是 1、3、5、10，而不是 1、2、3、4。

## 部署微調模型

你可以將微調模型部署到 [Gemini Enterprise Agent Platform 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。你也可以從 Cloud Storage 匯出微調模型並部署到其他地方。

如要將微調模型部署到 Gemini Enterprise Agent Platform 端點：

### Cloud Console

1. 前往 **Model Garden** 頁面，按一下 **Deploy model with custom weights**。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 填寫參數並按一下 **Deploy**。

### Agent Platform SDK for Python

使用[預先建構的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/pre-built-containers.md.txt)部署 [`G2 機器`](https://docs.cloud.google.com/compute/docs/gpus.md.txt#l4-gpus)：

```python
from vertexai.preview import model_garden

MODEL_ARTIFACTS_STORAGE_URI = "gs://{STORAGE-URI}/postprocess/node-0/checkpoints/final"

model = model_garden.CustomModel(
    gcs_uri=MODEL_ARTIFACTS_STORAGE_URI,
)

# deploy the model to an endpoint using GPUs. Cost will incur for the deployment
endpoint = model.deploy(
  machine_type="g2-standard-12",
  accelerator_type="NVIDIA_L4",
  accelerator_count=1,
)
```

## 取得推論

部署成功後，你可以將帶有文字提示詞的請求傳送至端點。請注意，前幾個提示詞的執行時間會較長。

```python
# Loads the deployed endpoint
endpoint = aiplatform.Endpoint("projects/{PROJECT_ID}/locations/{REGION}/endpoints/{endpoint_name}")

prompt = "Summarize the following article. Article: Preparing a perfect risotto requires patience and attention to detail. Begin by heating butter in a large, heavy-bottomed pot over medium heat. Add finely chopped onions and minced garlic to the pot, and cook until they're soft and translucent, about 5 minutes. Next, add Arborio rice to the pot and cook, stirring constantly, until the grains are coated with the butter and begin to toast slightly. Pour in a splash of white wine and cook until it's absorbed. From there, gradually add hot chicken or vegetable broth to the rice, stirring frequently, until the risotto is creamy and the rice is tender with a slight bite.. Summary:"

# Define input to the prediction call
instances = [
    {
        "prompt": "What is a car?",
        "max_tokens": 200,
        "temperature": 1.0,
        "top_p": 1.0,
        "top_k": 1,
        "raw_response": True,
    },
]

# Request the prediction
response = endpoint.predict(
    instances=instances
)

for prediction in response.predictions:
    print(prediction)
```

如需從已部署模型取得推論的更多詳情，請參閱[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#response-examples)。

請注意，受管理的開放模型使用 [`chat.completions`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.chat/completions.md.txt) 方法，而不是已部署模型使用的 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt) 方法。如需從受管理模型取得推論的更多資訊，請參閱[對 Llama 模型進行呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/use-llama#unary)。

## 限制與配額

配額會套用在並行微調工作的數量上。每個專案都有預設配額，至少可執行一個微調工作。這是全域配額，由所有可用區域與支援的模型共用。如果你想並行執行更多工作，必須為 `Global concurrent managed OSS model fine-tuning jobs per project` [申請額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

除了微調工作配額之外，蒸餾微調會使用教師模型，你的專案必須具備所指定教師模型的足夠配額。以服務形式提供的開放模型（MaaS）使用[動態共用配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。當微調工作呼叫教師模型時，會消耗專案中該模型的共用配額。如需受管理開放模型的配額資訊，請參閱 [Gemini Enterprise Agent Platform 針對 MaaS 的受管理模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)。

## 定價

微調費用會依[模型微調定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#model-tuning)計費。訓練 token 數量的計算方式為：訓練資料集中的 token 數量乘以 epoch 數。對於蒸餾微調，你還會被收取向教師模型發出 API 呼叫以生成回應的費用，費率依[受管理模型定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing)。

你也會被收取相關服務的費用，例如 Cloud Storage 與 Gemini Enterprise Agent Platform Prediction。

請瞭解 [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)、[Cloud Storage 定價](http://cloud.google.com/storage/pricing)，並使用[定價計算工具](https://cloud.google.com/products/calculator/)，依你的預估用量產生費用估算。

## 後續步驟

- [評估微調後的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)
