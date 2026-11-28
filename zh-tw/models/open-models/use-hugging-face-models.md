---
title: "使用 Hugging Face 模型"
original_title: "Use Hugging Face Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models"
lastmod: "2026-11-20T00:25:16+00:00"
---

[Hugging Face](https://huggingface.co/) 提供預先訓練模型、微調
指令碼與開發 API，讓建立與探索
LLM 的過程更加容易。
[Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
可以提供 HuggingFace 中的 [Text
Embeddings](https://huggingface.co/models?other=text-embeddings-inference&sort=trending)、
[Text To
Image](https://huggingface.co/models?pipeline_tag=text-to-image&sort=trending)、
[Text
Generation](https://huggingface.co/models?pipeline_tag=text-generation&sort=trending)
與 [Image Text To
Text](https://huggingface.co/models?pipeline_tag=image-text-to-text&sort=trending)
模型。

## Hugging Face 模型的部署選項

您可以在 Gemini Enterprise Agent Platform 或
Google Kubernetes Engine (GKE) 中部署受支援的 Hugging Face 模型。您選擇的
部署選項可能取決於您使用的模型，以及您希望對工作負載
有多大的控制程度。

### 在 Gemini Enterprise Agent Platform 中部署

Gemini Enterprise Agent Platform 提供受管理的平台，可在無須內部 MLOps 專業知識的情況下建構並擴展
機器學習專案。您可以將
Gemini Enterprise Agent Platform 用作提供
Hugging Face 模型的下游應用程式。如果您想要端對端 MLOps 功能、加值 ML
功能，以及簡化開發流程的無伺服器體驗，建議使用
Gemini Enterprise Agent Platform。

1. 如要在 Gemini Enterprise Agent Platform 中部署受支援的 Hugging Face 模型，請前往
   Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 前往 **Open models on Hugging Face** 區段，然後按一下 **Show
   more**。

3. 找出並選取要部署的模型。

4. 選用：針對 **Deployment environment**，選取 **Gemini Enterprise Agent Platform**。

5. 選用：指定部署詳細資訊。

6. 按一下 **Deploy**。

如要開始使用，請參閱下列範例：

- 有些模型具有詳細的模型資訊卡，且部署設定已經 Google 驗證，例如 [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-3-27b-it;action=deploy;hfSource=true)、[meta-llama/Llama-4-Scout-17B-16E-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta-llama/model-garden/llama-4-scout-17b-16e-instruct;action=deploy;hfSource=true)、[Qwen/QwQ-32B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwq-32b;action=deploy;hfSource=true)、[BAAI/bge-m3](https://console.cloud.google.com/agent-platform/publishers/BAAI/model-garden/bge-m3;action=deploy;hfSource=true)、[intfloat/multilingual-e5-large-instruct](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/multilingual-e5-large-instruct;action=deploy;hfSource=true)、[black-forest-labs/FLUX.1-dev](https://console.cloud.google.com/agent-platform/publishers/black-forest-labs/model-garden/flux.1-dev;action=deploy;hfSource=true) 與 [HuggingFaceFW/fineweb-edu-classifier](https://console.cloud.google.com/agent-platform/publishers/HuggingFaceFW/model-garden/fineweb-edu-classifier;action=deploy;hfSource=true)。
- 有些模型的部署設定已經 Google 驗證，但沒有詳細的模型資訊卡，例如 [NousResearch/Genstruct-7B](https://console.cloud.google.com/agent-platform/publishers/NousResearch/model-garden/Genstruct-7B;action=deploy;hfSource=true)。
- 有些模型的部署設定是自動產生的。
- 有些模型的部署設定是根據模型中繼資料自動產生的，例如 [text generation](https://huggingface.co/models?other=text-generation-inference&sort=trending)、[text embeddings](https://huggingface.co/models?other=text-embeddings-inference&sort=trending)、[text to image generation](https://huggingface.co/models?pipeline_tag=text-to-image&sort=trending) 與 [image text to text](https://huggingface.co/models?pipeline_tag=image-text-to-text&sort=trending) 中一些最新的熱門模型。

### 在 GKE 中部署

Google Kubernetes Engine (GKE) 是 Google Cloud 的
受管理 Kubernetes 解決方案，提供擴展性、安全性、韌性與成本
效益。如果您已有 Kubernetes
投資、您的機構具備內部 MLOps 專業知識，或您需要
對具有獨特安全性、資料
管線與資源管理需求的複雜 AI/ML 工作負載進行細部控制，建議使用這個選項。

1. 如要在 GKE 中部署受支援的 Hugging Face 模型，請前往
   Model Garden。

   [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
2. 前往 **Open models on Hugging Face** 區段，然後按一下 **Show
   more**。

3. 找出並選取要部署的模型。

4. 針對 **Deployment environment**，選取 **GKE**。

5. 依照部署操作說明進行。

如要開始使用，請參閱下列範例：

- 有些模型具有詳細的模型資訊卡與經驗證的部署設定，例如 [google/gemma-3-27b-it](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-3-27b-it;action=deploy;hfSource=true)、[meta-llama/Llama-4-Scout-17B-16E-Instruct](https://console.cloud.google.com/agent-platform/publishers/meta-llama/model-garden/llama-4-scout-17b-16e-instruct;action=deploy;hfSource=true) 與 [Qwen/QwQ-32B](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwq-32b;action=deploy;hfSource=true)。
- 有些模型具有經驗證的部署設定，但沒有詳細的模型資訊卡，例如 [NousResearch/Genstruct-7B](https://console.cloud.google.com/agent-platform/publishers/NousResearch/model-garden/Genstruct-7B;action=deploy;hfSource=true)。

### 「Supported by Gemini Enterprise Agent Platform」是什麼意思？

我們會自動將最新、最受歡迎的 Hugging Face 模型加入 Model Garden。
這個過程包括為每個模型自動產生部署設定。

為了解決對弱點與惡意程式碼的疑慮，我們
使用 [Hugging Face Malware Scanner](https://huggingface.co/docs/hub/en/security-malware#malware-scanning)
每天評估每個 Hugging Face 模型存放庫中檔案的
安全性。如果某個
模型存放庫被標記為含有惡意軟體，我們會立即將該
模型從 Hugging Face 資源庫頁面中移除。

模型被標示為 **supported by Gemini Enterprise Agent Platform**，表示它
已經過測試且可在 Gemini Enterprise Agent Platform 上部署，但我們不保證
不存在弱點或惡意程式碼。建議您在將任何模型部署到正式
環境之前，先自行進行安全性驗證。

### 針對特定使用情境調整部署設定

一鍵部署選項所提供的預設部署設定，無法滿足所有需求，
因為使用情境多樣，且對延遲、輸送量、成本與準確度的優先順序各不相同。

因此，您可以先試用一鍵
部署來建立基準，然後使用 Colab 筆記本（[vLLM](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_vllm_deployment.ipynb)、
[TGI](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tgi_deployment.ipynb)、
[TEI](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tei_deployment.ipynb)、
[HF pytorch inference](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_pytorch_inference_deployment.ipynb)）
或 Python SDK 微調部署
設定。這種反覆調整的方法讓您可以
依照精確需求量身打造部署方式，為您的特定應用程式
取得最佳效能。

### 如果您想要的模型未列在 Model Garden 中，該怎麼辦

如果您要找的特定模型未列在
Model Garden 中，表示 Gemini Enterprise Agent Platform 不支援該模型。
下列各節說明原因與您可以採取的做法。

#### 為什麼模型未列出？

下列原因說明模型可能不在 Model Garden 中的理由：

- 它不是熱門的熱門模型：我們通常會優先處理廣受歡迎且社群興趣濃厚的模型。
- 它尚不相容：該模型可能無法與受支援的供應容器搭配運作。例如，用於 `text-generation` 與 `image-text-to-text` 模型的 [vLLM container](https://docs.vllm.ai/en/latest/models/supported_models.html#supported-models)。
- 不支援的管線工作：該模型具有我們目前尚未完全支援的[工作](https://huggingface.co/docs/hub/en/models-tasks#tasks)。我們支援下列工作：`text-generation`、`text2text-generation`、`text-to-image`、`feature-extraction`、`sentence-similarity` 與 `image-text-to-text`。

#### 您有哪些選項？

您仍然可以使用 Model Garden 中未提供的模型：

- 使用 Colab 筆記本自行部署：我們提供下列 Colab 筆記本：（[vLLM](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_vllm_deployment.ipynb)、[TGI](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tgi_deployment.ipynb)、[TEI](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_tei_deployment.ipynb)、[HF pytorch inference](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_huggingface_pytorch_inference_deployment.ipynb)），讓您能以自訂設定靈活部署模型。這讓您能完全掌控整個過程。
- 提交功能要求：與您的支援工程師合作，透過 Model Garden 提交功能要求，或參閱 [Agent Platform Generative AI support](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources.md.txt) 取得其他協助。
- 留意更新：我們會定期將新模型加入 Model Garden。您要找的模型未來可能會提供，請定期回來查看！
