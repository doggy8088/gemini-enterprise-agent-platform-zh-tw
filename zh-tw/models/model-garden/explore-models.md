---
title: "探索模型"
original_title: "Explore Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models"
lastmod: "2026-11-20T00:24:58+00:00"
---

[Video](https://www.youtube.com/watch?v=I7UiSU96CLc)

Model Garden 是一個 AI/ML 模型庫，可協助您探索、測試、自訂及部署來自 Google 與 Google 合作夥伴的模型與資產。

## Model Garden 的優勢

使用 AI 模型時，Model Garden 提供下列優勢：

- 所有可用模型都集中在單一位置
- Model Garden 為不同類型的模型提供一致的部署模式
- Model Garden 內建與 Gemini Enterprise Agent Platform 其他部分的整合，例如模型調校、評估與服務
- 提供生成式 AI 模型服務可能相當困難——Gemini Enterprise Agent Platform 會為您處理模型部署與服務

## 探索模型

如要查看可用的 Gemini Enterprise Agent Platform 與開放原始碼基礎模型、可調校模型及特定工作模型清單，請前往 Google Cloud 控制台的 Model Garden 頁面。

[前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)

Model Garden 中提供的模型類別如下：

| Category | Description |
|---|---|
| Foundation models | 預先訓練的多工大型模型，可使用 Agent Studio、Agent Platform API 與 Agent Platform SDK 調校或自訂，以用於特定工作。 |
| Fine-tunable models | 可使用自訂筆記本或管道進行微調的模型。 |
| Task-specific solutions | 這類預先建置的模型大多可直接使用。許多模型可使用您自己的資料自訂。 |

如要在篩選窗格中篩選模型，請指定下列項目：

- **Tasks**：按一下您希望模型執行的工作。
- **Model collections**：按一下以選擇由 Google、合作夥伴或您管理的模型。
- **Providers**：按一下模型的提供者。
- **Features**：按一下您希望模型具備的功能。

如要進一步瞭解每個模型，請按一下其模型卡。

## 模型安全性掃描

Google 會對我們提供的服務與調校容器進行徹底的測試與基準評測。容器構件也會套用主動式弱點掃描。

來自精選合作夥伴的第三方模型會經過模型檢查點掃描，以確保其真實性。來自 HuggingFace Hub 的第三方模型會由 HuggingFace 及其[第三方掃描工具](https://huggingface.co/docs/hub/en/security-protectai)直接掃描，檢查惡意軟體、pickle 檔案、Keras Lambda 層與機密。經這些掃描判定為不安全的模型會被 HuggingFace 標記，並禁止在 Model Garden 中部署。判定為可疑或可能具備遠端執行程式碼能力的模型，會在 Model Garden 中標示，但仍可部署。我們建議您在 Model Garden 中部署任何可疑模型之前，先進行徹底審查。

## 定價

對於 Model Garden 中的開放原始碼模型，您在 Gemini Enterprise Agent Platform 上使用下列項目時會產生費用：

- **Model tuning**：您需依與自訂訓練相同的費率，為所使用的運算資源付費。請參閱[自訂訓練定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#custom-trained_models)。
- **Model deployment**：您需為將模型部署到端點所使用的運算資源付費。請參閱[預測定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#prediction-prices)。
- **Colab Enterprise**：請參閱 [Colab Enterprise 定價](https://cloud.google.com/colab/pricing)。

## 控制特定模型的存取權

您可以設定 [Model Garden 組織政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)，在組織、資料夾或專案層級控制 Model Garden 中特定模型的存取權。例如，您可以允許存取您已審核過的特定模型，並拒絕存取所有其他模型。

## 進一步瞭解 Model Garden

如要進一步瞭解 Model Garden 中模型的部署選項與可進行的自訂，請查看下列各節中的資源。

### 部署與提供服務

進一步瞭解自訂部署與進階服務功能。

- [使用 Python SDK、CLI、REST API 或控制台部署及提供開放原始碼模型服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt#deploy_a_model)
  - [開發人員部落格：Introducing the new Gemini Enterprise Agent Platform Model Garden CLI and SDK](https://www.googlecloudcommunity.com/gc/Community-Blogs/Introducing-the-new-Vertex-AI-Model-Garden-CLI-and-SDK/ba-p/888386)
  - [使用 SDK 教學課程筆記本部署開放模型](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_deployment_tutorial.ipynb)
  - [Gemini Enterprise Agent Platform Model Garden SDK 筆記本快速入門](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/get_started_with_model_garden_sdk.ipynb)
- [在 Model Garden 中部署及微調 Gemma 3 的 YouTube 影片](https://youtu.be/pC2DhFJQocY?si=xxFsBH7A0XgKMOSh)
- [部署 Gemma 並進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-and-inference-tutorial.md.txt)
- [在 Cloud TPU 上使用 Hex-LLM 容器提供開放模型服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hex-llm)
- [使用 Hex-LLM 部署 Llama 模型的教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_hexllm_deep_dive_tutorial.ipynb)
- [搭配 Hex-LLM 或 vLLM 使用前綴快取與推測解碼的教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_advanced_features.ipynb)
- [在 Medium 上使用 HuggingFace DLC for PyTorch 推論，以多個 LoRA 轉接器提供 Gemma 2 服務的教學課程](https://medium.com/google-cloud/open-models-on-vertex-ai-with-hugging-face-serving-multiple-lora-adapters-on-vertex-ai-e3ceae7b717c)
- [在 LinkedIn 上使用自訂 handle 搭配 HuggingFace DLC for PyTorch 推論，為 PaliGemma 提供圖片說明服務的教學課程](https://www.linkedin.com/posts/ivan-nardini_vertexai-huggingface-deeplearning-activity-7269824291238526976-oxuM?utm_source=li_share&utm_content=feedcontent&utm_medium=g_dt_web&utm_campaign=copy)
- [部署 HuggingFace 模型並提供服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models.md.txt)
- [使用 xDiT GPU 服務容器進行圖片與影片生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/xdit.md.txt)
- [使用 vLLM 在 Cloud GPU 上提供純文字與多模態語言模型服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/vllm/use-vllm.md.txt)
  - [純文字模型教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_vllm_text_only_tutorial.ipynb)
  - [多模態模型教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_vllm_multimodal_tutorial.ipynb)
- [部署及提供使用 Spot VM 或 Compute Engine 預留的模型服務的教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_reservations_spotvm.ipynb)

### 調校

進一步瞭解如何調校模型，為特定用途量身打造回應。

- [Workbench 微調教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_llama3_1_finetuning_with_workbench.ipynb)
- [微調與評估教學課程筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_finetuning_tutorial.ipynb)
- [在 Model Garden 中部署及微調 Gemma 3 的 YouTube 影片](https://youtu.be/pC2DhFJQocY?si=xxFsBH7A0XgKMOSh)

### 評估

進一步瞭解如何使用 Agent Platform 評估模型回應

- [使用生成式 AI 評估服務評估 Gemma 2 的 YouTube 影片](https://youtu.be/AUSunZXC2rg?si=SEag-u-a9KtA7gK1)

### 其他資源

- [依模型與使用者歷程分類的 Model Garden 筆記本](https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/main/notebooks/community/model_garden)
- [Gemini Enterprise Agent Platform 開放模型服務、微調與評估筆記本](https://github.com/GoogleCloudPlatform/generative-ai/tree/main/open-models)
