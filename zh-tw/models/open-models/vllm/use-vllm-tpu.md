---
title: "使用 vLLM TPU"
original_title: "Use vLLM TPU"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm-tpu"
lastmod: "2026-11-20T00:24:58+00:00"
---

vLLM TPU 是專為 [Cloud TPU](https://docs.cloud.google.com/tpu) 硬體最佳化的高效大型語言模型（LLM）供應架構，由 [tpu-inference](https://tpu.vllm.ai) 驅動；tpu-inference 是一個表現力強大且功能豐富的新硬體外掛程式，能在單一 lowering 路徑下統一 [JAX](https://docs.jax.dev/en/latest/index.html) 與 [Pytorch](https://pytorch.org/get-started/locally/)。

如要進一步瞭解這個架構，請參閱 [vLLM TPU 部落格文章](https://blog.vllm.ai/2025/10/16/vllm-tpu.html)。

vLLM TPU 可透過 [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 以一鍵部署與筆記本的方式使用。

## 在 Model Garden 中開始使用

vLLM TPU 供應容器已整合至 Model Garden。您可以透過一鍵部署與 Colab Enterprise 筆記本範例，針對多種模型使用這項供應解決方案。

### 使用一鍵部署

您可以透過下列模型的模型資訊卡，部署使用 vLLM TPU 的自訂 Agent Platform 端點：

- [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3;publisherModelVersion=gemma-3-27b-it)
- [meta-llama/Llama-3.3-70B-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3;publisherModelVersion=llama-3.3-70b-instruct)
- [meta-llama/Llama-3.1-8B-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1;publisherModelVersion=llama-3.1-8b-instruct)
- [Qwen/Qwen3-32B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-32b)
- [Qwen/Qwen3-8B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-8b)
- [Qwen/Qwen3-4B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-4b)
- [Qwen/Qwen3-4B-Instruct-2507](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3;publisherModelVersion=qwen3-4b-instruct-2507)

步驟：

1. 前往模型資訊卡頁面（例如 [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma3;publisherModelVersion=gemma-3-27b-it)），按一下「Deploy model」開啟部署面板。

2. 在「Resource ID」下方選取您要部署的模型變體。

3. 針對您要部署的模型變體，按一下「Edit settings」，並在「Machine spec」下方選取 vLLM TPU 選項進行部署。

4. 按一下面板底部的「Deploy」開始部署程序。端點就緒後，您會收到電子郵件通知。

### 使用 Colab Enterprise 筆記本

為了獲得彈性與自訂空間，您可以使用 Colab Enterprise 筆記本範例，透過 Agent Platform SDK for Python 部署使用 vLLM TPU 的 Agent Platform 端點。

1. 在 Colab Enterprise 中開啟 [vLLM TPU 筆記本](https://console.cloud.google.com/agent-platform/colab/import/https:%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_vllm_tpu_qwen3_deployment.ipynb)。

2. 逐步執行筆記本，使用 vLLM TPU 部署模型，並將預測請求傳送至端點。

### 申請 Cloud TPU 配額

在 Model Garden 中，europe-west4 區域的預設配額為 16 個 Cloud TPU v6e 晶片。此配額適用於一鍵部署與 Colab Enterprise 筆記本部署。如果您的預設配額為 0，或想申請更多配額，請參閱[申請調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)。