---
title: "使用預先建置的容器"
original_title: "Use prebuilt containers"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers"
lastmod: "2026-11-20T00:25:24+00:00"
---

本文件說明如何使用預先建置的容器映像檔，在 Gemini Enterprise Agent Platform 上部署並供應開放模型。Gemini Enterprise Agent Platform 為 [vLLM](https://github.com/vllm-project/vllm)、[Hex-LLM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm.md.txt) 與 [SGLang](https://github.com/sgl-project/sglang) 等熱門供應架構提供預先建置的容器，也支援 Hugging Face 的 [Text Generation Inference (TGI)](https://github.com/huggingface/text-generation-inference)、[Text Embeddings Inference (TEI)](https://github.com/huggingface/text-embeddings-inference)、[Inference Toolkit](https://github.com/huggingface/huggingface-inference-toolkit)（透過 Google Cloud [Hugging Face PyTorch Inference Containers](https://github.com/huggingface/Google-Cloud-Containers/tree/main/containers/pytorch/inference)）與 [Tensor-RT-LLM](https://github.com/NVIDIA/TensorRT-LLM) 容器，讓您在 Gemini Enterprise Agent Platform 上供應受支援的模型。

vLLM 是用於快速推論與供應大型語言模型（LLM）的開放原始碼程式庫。Gemini Enterprise Agent Platform 使用經過最佳化與自訂的 vLLM 版本，專為提升效能、可靠度，以及與 Google Cloud 的無縫整合而設計。您可以使用 Gemini Enterprise Agent Platform 自訂的 vLLM 容器映像檔，在 Gemini Enterprise Agent Platform 上供應模型。預先建置的 vLLM 容器可以從 Hugging Face 或 Cloud Storage 下載模型。如要進一步瞭解如何使用 Gemini Enterprise Agent Platform 預先建置的 vLLM 容器映像檔供應模型，請參閱[使用 Gemini Enterprise Agent Platform 預先建置的 vLLM 容器映像檔供應模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm)。

## 範例筆記本

下列筆記本示範如何使用 Gemini Enterprise Agent Platform 預先建置的容器供應模型。您可以在 [Gemini Enterprise Agent Platform 範例的 GitHub 存放區](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/notebooks/community/model_garden)找到更多範例筆記本。

| 筆記本名稱 | 說明 | 直接連結（GitHub/Colab） |
|---|---|---|
| Gemini Enterprise Agent Platform Model Garden - Gemma 3（部署） | 示範如何使用 vLLM 在 GPU 上部署 Gemma 3 模型。 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma3_deployment_on_vertex.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - 使用 vLLM 供應多模態 Llama 3.2 | 使用 vLLM 預先建置容器部署多模態 Llama 3.2 模型。 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_vllm_multimodal_tutorial.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - Hugging Face Text Generation Inference 部署 | 示範如何使用 Hugging Face 的 Text Generation Inference (TGI) 部署 Gemma-2-2b-it 模型 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tgi_deployment.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - Hugging Face Text Embeddings Inference 部署 | 示範如何使用 Hugging Face 的 Text Embeddings Inference (TEI) 部署 nomic-ai/nomic-embed-text-v1 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tei_deployment.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - Hugging Face PyTorch Inference 部署 | 示範如何使用 Hugging Face PyTorch Inference 部署 distilbert/distilbert-base-uncased-finetuned-sst-2-english | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_pytorch_inference_deployment.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - DeepSeek 部署 | 示範如何使用 vLLM、SGLang 或 TensorRT-LLM 供應 DeepSeek 模型 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_deepseek_deployment.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - Qwen3 部署 | 示範如何使用 SGLang 供應 Qwen3 模型 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_pytorch_qwen3_deployment.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - Gemma 3n 部署 | 示範如何使用 SGLang 供應 Gemma3n 模型 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma3n_deployment_on_vertex.ipynb) |
| Gemini Enterprise Agent Platform Model Garden - 深入解析：使用 Hex-LLM 部署 Llama 3.1 與 3.2 | 示範如何使用 Gemini Enterprise Agent Platform Model Garden，透過 Hex-LLM 在 TPU 上部署 Llama 3.1 與 3.2 模型 | [在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_hexllm_deep_dive_tutorial.ipynb) |

## 後續步驟

- [選擇開放模型供應選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)
- [透過模型即服務（MaaS）使用開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas.md.txt)
- [從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)
- [使用自訂 vLLM 容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)