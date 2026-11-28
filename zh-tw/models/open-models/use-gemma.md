---
title: "使用 Gemma"
original_title: "Use Gemma"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma"
lastmod: "2026-11-27T14:58:42+00:00"
---

Gemma 是一組輕量的生成式人工智慧（AI）
開放模型。Gemma 模型可以在您的
應用程式、您的硬體、行動裝置或代管服務上執行。您
也可以使用微調技術自訂這些模型，讓它們在
對您與您的使用者重要的工作上表現出色。Gemma 模型
以 [Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt) 模型為基礎，旨在
供 AI 開發社群加以擴展與進一步發展。

微調有助於提升模型在特定工作上的效能。由於
Gemma 模型系列中的模型是開放權重，您可以使用
您選擇的 AI 架構與 Vertex AI SDK 微調其中任何一個。
您可以開啟筆記本範例，使用 Model Garden 中 Gemma 模型資訊卡上提供的連結來微調 Gemma 模型。

下列 Gemma 模型可搭配 Gemini Enterprise Agent Platform 使用。
如要進一步瞭解並測試 Gemma 模型，請參閱其
Model Garden 模型資訊卡。

| **Model name** | **Use cases** | **Model Garden model card** |
|---|---|---|
| Gemma 4 | 能處理多模態輸入，可處理文字、圖片與音訊輸入，並生成文字輸出。 | [前往 Gemma 4 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma4) |
| TranslateGemma | 一系列輕量開放翻譯模型，專為處理 55 種語言的翻譯工作而設計。 | [前往 TranslateGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/translategemma) |
| FunctionGemma | 一個輕量開放模型，是建立您自己的專用函式呼叫模型的基礎，設計目標是在進一步微調後具備高效能。 | [前往 FunctionGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/functiongemma) |
| Gemma 3n | 能處理多模態輸入，可處理文字、圖片與音訊輸入，並生成文字輸出。 | [前往 Gemma 3n 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3n) |
| Gemma 3 | 最適合文字生成與圖片理解工作，包括問答、摘要與推理。 | [前往 Gemma 3 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3) |
| Gemma 2 | 最適合文字生成、摘要與擷取。 | [前往 Gemma 2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma2) |
| Gemma | 最適合文字生成、摘要與擷取。 | [前往 Gemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/335) |
| CodeGemma | 最適合程式碼生成與補全。 | [前往 CodeGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/364) |
| PaliGemma 2 | 最適合圖片說明工作與視覺問答工作。 | [前往 PaliGemma 2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/363) |
| PaliGemma | 最適合圖片說明工作與視覺問答工作。 | [前往 PaliGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/363) |
| ShieldGemma 2 | 檢查合成與自然圖片的安全性，協助您建構穩健的資料集與模型。 | [前往 ShieldGemma 2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/shieldgemma2) |
| TxGemma | 最適合治療預測工作，包括分類、迴歸或生成，以及推理工作。 | [前往 TxGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/txgemma) |
| MedGemma | Gemma 3 的變體，經過訓練以在醫療文字與圖片理解上發揮效能。 | [前往 MedGemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma) |
| MedSigLIP | SigLIP 的變體，經過訓練可將醫療圖片與文字編碼至共同的嵌入空間。 | [前往 MedSigLIP 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medsiglip) |
| T5Gemma | 非常適合各種生成式工作，包括問答、摘要與推理。 | [前往 T5Gemma 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/t5gemma) |
| T5Gemma 2 | 非常適合各種生成式工作，包括問答、摘要與推理。 | [前往 T5Gemma 2 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/t5gemma) |

以下是一些可以使用 Gemma 的選項：

## 搭配 Gemini Enterprise Agent Platform 使用 Gemma

Gemini Enterprise Agent Platform 提供受管理的平台，可在無須內部 MLOps 專業知識的情況下，快速建構並擴展
機器學習專案。您可以將
Gemini Enterprise Agent Platform 用作提供
Gemma 模型的下游應用程式。例如，您可以移植 Keras
實作的 Gemma 權重。接著，您可以使用 Agent Platform
提供該版本的 Gemma 以取得預測結果。如果您想要端對端 MLOps 功能、加值 ML
功能，以及簡化開發流程的無伺服器體驗，建議使用
Gemini Enterprise Agent Platform。

如要開始使用 Gemma，請參閱下列筆記本：

- [在 Gemini Enterprise Agent Platform 中提供 Gemma 3n](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma3n_deployment_on_vertex.ipynb)

- [在 Gemini Enterprise Agent Platform 中提供 Gemma 3](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma3_deployment_on_vertex.ipynb)

- [在 Gemini Enterprise Agent Platform 中提供 Gemma 2](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_deployment_on_vertex.ipynb)

- [在 Gemini Enterprise Agent Platform 中提供 Gemma](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)

- [使用 PEFT 微調 Gemma 2，然後從 Vertex 部署至 Gemini Enterprise Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma2_finetuning_on_vertex.ipynb)

- [使用 PEFT 微調 Gemma，然後從 Vertex 部署至 Gemini Enterprise Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_finetuning_on_vertex.ipynb)

- [使用 PEFT 微調 Gemma，然後從 Huggingface 部署至 Gemini Enterprise Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_gemma_peft_finetuning_hf.ipynb)

- [使用 KerasNLP 微調 Gemma，然後部署至 Gemini Enterprise Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_kerasnlp_to_vertexai.ipynb)

- [在 Agent Platform 上使用 Ray 微調 Gemma，然後部署至 Gemini Enterprise Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_fine_tuning_batch_deployment_on_rov.ipynb)

- [使用 Hugging Face transformers 以 ShieldGemma 2 執行本地推論](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_shieldgemma2_local_inference.ipynb)

- [在 Gemini Enterprise Agent Platform 中提供 MedGemma](https://github.com/Google-Health/medgemma/blob/main/notebooks/quick_start_with_model_garden.ipynb)

- [在 Gemini Enterprise Agent Platform 中提供 MedSigLIP](https://github.com/Google-Health/medsiglip/blob/main/notebooks/quick_start_with_model_garden.ipynb)

- [使用 Hugging Face transformers 以 T5Gemma 執行本地推論](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_t5gemma_local_inference.ipynb)

## 在其他 Google Cloud 產品中使用 Gemma

您可以搭配其他 Google Cloud 產品使用 Gemma，例如
Google Kubernetes Engine 與 Dataflow。

### 搭配 GKE 使用 Gemma

Google Kubernetes Engine (GKE) 是 Google Cloud 的
受管理 Kubernetes 解決方案，提供擴展性、安全性、韌性與成本
效益。如果您已有 Kubernetes
投資、您的機構具備內部 MLOps 專業知識，或您需要
對具有獨特安全性、資料
管線與資源管理需求的複雜 AI/ML 工作負載進行細部控制，建議使用這個選項。
如要進一步瞭解，請參閱 GKE 文件中的下列
教學課程：

- [使用 vLLM 提供 Gemma](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-gemma-gpu-vllm.md.txt)
- [使用 JetStream 提供 Gemma](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/serve-gemma-tpu-jetstream)

### 搭配 Dataflow 使用 Gemma

您可以搭配 Dataflow 使用 Gemma 模型進行
[情感分析](https://en.wikipedia.org/wiki/Sentiment_analysis)。
使用 Dataflow 執行使用
Gemma 模型的推論管線。如要進一步瞭解，請參閱
[使用 Gemma 開放模型執行推論管線](https://docs.cloud.google.com/dataflow/docs/machine-learning/gemma.md.txt)。

## 搭配 Colab 使用 Gemma

您可以搭配 Colaboratory 使用 Gemma 來建立您的 Gemma
解決方案。在 Colab 中，您可以搭配 Keras 與 Hugging Face Transformers 等架構
選項使用 Gemma。如要進一步瞭解，請參閱：

- [使用 Keras 開始使用 Gemma](https://gemma.ai/deployment/keras/)。
- [使用 Hugging Face Transformers 開始使用 Gemma](https://gemma.ai/deployment/huggingface/)。
- [使用 Keras 對 Gemma 進行基本微調](https://gemma.ai/tuning/qlora/)。
- [使用 Keras 對 Gemma 進行分散式微調](https://gemma.ai/tuning/)。

## Gemma 模型大小與功能

Gemma 模型提供多種大小，讓您可以根據可用的運算資源、
您需要的功能，以及您想要執行它們的位置，建構
生成式 AI 解決方案。每個模型都提供已微調與未微調的版本：

- **Pretrained** - 此版本的模型除了 Gemma 核心資料訓練集之外，未針對任何特定工作
  或指令進行訓練。我們不
  建議在未進行任何微調的情況下使用此模型。

- **Instruction-tuned** - 此版本的模型以人類語言
  互動進行訓練，因此可以參與對話，類似基本的
  聊天機器人。

- **Mix fine-tuned** - 此版本的模型以學術資料集的混合內容進行微調，
  並接受自然語言提示詞。

參數大小較小，代表資源需求較低，部署
彈性較大。

| **Model name** | **Parameters size** | **Input** | **Output** | **Tuned versions** | **Intended platforms** |
|---|---|---|---|---|---|
| **Gemma 4** ||||||
| Gemma 4 31B | 31 billion parameters | Text and image | Text | - Pretrained - Instruction-tuned | 大型伺服器或伺服器叢集 |
| Gemma 4 26B A4B | 26 billion parameters, 4 billion active parameters | Text and image | Text | - Pretrained - Instruction-tuned | 較高階的桌上型電腦與伺服器 |
| Gemma 4 E4B | 4 billion effective parameters | Text, image and audio | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| Gemma 4 E2B | 2 billion effective parameters | Text, image and audio | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| **Gemma 3n** ||||||
| Gemma 3n E4B | 4 billion effective parameters | Text, image and audio | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| Gemma 3n E2B | 2 billion effective parameters | Text, image and audio | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| **Gemma 3** ||||||
| Gemma 3 27B | 27 billion | Text and image | Text | - Pretrained - Instruction-tuned | 大型伺服器或伺服器叢集 |
| Gemma 3 12B | 12 billion | Text and image | Text | - Pretrained - Instruction-tuned | 較高階的桌上型電腦與伺服器 |
| Gemma 3 4B | 4 billion | Text and image | Text | - Pretrained - Instruction-tuned | 桌上型電腦與小型伺服器 |
| Gemma 3 1B | 1 billion | Text | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| **Gemma 2** ||||||
| Gemma 2 27B | 27 billion | Text | Text | - Pretrained - Instruction-tuned | 大型伺服器或伺服器叢集 |
| Gemma 2 9B | 9 billion | Text | Text | - Pretrained - Instruction-tuned | 較高階的桌上型電腦與伺服器 |
| Gemma 2 2B | 2 billion | Text | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| **Gemma** ||||||
| Gemma 7B | 7 billion | Text | Text | - Pretrained - Instruction-tuned | 桌上型電腦與小型伺服器 |
| Gemma 2B | 2.2 billion | Text | Text | - Pretrained - Instruction-tuned | 行動裝置與筆記型電腦 |
| **CodeGemma** ||||||
| CodeGemma 7B | 7 billion | Text | Text | - Pretrained - Instruction-tuned | 桌上型電腦與小型伺服器 |
| CodeGemma 2B | 2 billion | Text | Text | - Pretrained | 桌上型電腦與小型伺服器 |
| **PaliGemma 2** ||||||
| PaliGemma 28B | 28 billion | Text and image | Text | - Pretrained - Mix fine-tuned | 大型伺服器或伺服器叢集 |
| PaliGemma 10B | 10 billion | Text and image | Text | - Pretrained - Mix fine-tuned | 較高階的桌上型電腦與伺服器 |
| PaliGemma 3B | 3 billion | Text and image | Text | - Pretrained - Mix fine-tuned | 桌上型電腦與小型伺服器 |
| **PaliGemma** ||||||
| PaliGemma 3B | 3 billion | Text and image | Text | - Pretrained - Mix fine-tuned | 桌上型電腦與小型伺服器 |
| **ShieldGemma 2** ||||||
| ShieldGemma 2 | 4 billion | Text and image | Text | - Fine-tuned | 桌上型電腦與小型伺服器 |
| **TxGemma** ||||||
| TxGemma 27B | 27 billion | Text | Text | - Pretrained - Instruction-tuned | 大型伺服器或伺服器叢集 |
| TxGemma 9B | 9 billion | Text | Text | - Pretrained - Instruction-tuned | 較高階的桌上型電腦與伺服器 |
| TxGemma 2B | 2 billion | Text | Text | - Pretrained | 行動裝置與筆記型電腦 |
| **MedGemma** ||||||
| MedGemma 27B | 27 billion | Text and image | Text | - Text-only instruction-tuned - Instruction-tuned | 大型伺服器或伺服器叢集 |
| MedGemma 4B | 4 billion | Text and image | Text | - Pretrained - Instruction-tuned | 桌上型電腦與小型伺服器 |
| **MedSigLIP** ||||||
| MedSigLIP | 800 million | Text and image | Embedding | - Fine-tuned | 行動裝置與筆記型電腦 |
| **T5Gemma** ||||||
| T5Gemma 9B-9B | 18 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma 9B-2B | 11 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma 2B-2B | 4 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma XL-XL | 4 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma M-L | 2 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma L-L | 1 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma B-B | 0.6 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |
| T5Gemma S-S | 0.3 billion | Text | Text | - PrefixLM, pretrained - PrefixLM, instruction-tuned - UL2, pretrained - UL2, instruction-tuned | 行動裝置與筆記型電腦 |

Gemma 已使用 Google 專為此打造的 v5e TPU
硬體，以及 NVIDIA 的 L4(G2 Standard)、A100(A2 Standard)、
H100(A3 High) GPU 硬體進行測試。

## 後續步驟

- 請參閱 [Gemma 文件](https://gemma.ai/)。
