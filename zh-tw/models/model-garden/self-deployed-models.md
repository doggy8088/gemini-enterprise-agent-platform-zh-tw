---
title: "自行部署的模型"
original_title: "Self-deployed models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models"
lastmod: "2026-11-20T00:25:38+00:00"
---

Model Garden 可讓您在 Gemini Enterprise Agent Platform 上自行部署並提供開放模型、合作夥伴模型與自訂模型。與 [model-as-a-service (MaaS)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt) 方案不同，MaaS 為無伺服器服務，不需要手動部署；自行部署的模型則是在您的 Google Cloud 專案與 VPC 網路內安全地執行，讓您完全掌控部署環境。

## 自行部署開放模型

開放模型為各種 AI 任務提供預先訓練的功能，包括在多模態處理方面表現出色的 Gemma 模型。這些模型可免費使用，只要遵守其授權條款，您即可自由發布其輸出內容。Gemini Enterprise Agent Platform 同時提供開放權重模型與開放原始碼模型。

使用 Gemini Enterprise Agent Platform 的開放模型時，您使用的是 Gemini Enterprise Agent Platform 的基礎架構。您也可以搭配其他基礎架構產品使用開放模型，例如 PyTorch 或 Jax。

### 開放權重模型

許多開放模型被視為開放權重大型語言模型 (LLM)。開放權重模型比非開放權重模型更具透明度。模型的權重是儲存在模型神經網路架構中的數值，代表模型從訓練資料中學到的模式與關係。開放權重模型的預先訓練參數（即權重）會公開釋出。您可以將開放權重模型用於推論與調校。不過，原始資料集、模型架構與訓練程式碼等細節並不一定會提供。

### 開放原始碼模型

開放模型與開放原始碼 AI 模型並不相同。開放模型通常會公開權重與所學模式的核心數值表示，但不一定提供完整的原始碼或訓練細節。相較之下，開放原始碼模型通常會公開整個程式碼庫，包括訓練指令碼與資料。公開權重能帶來一定程度的 AI 模型透明度，讓您無需自行建構模型，就能了解模型的功能。

## 自行部署的合作夥伴模型

Model Garden 可協助您向提供專有模型自行部署選項的合作夥伴購買並管理模型授權。您可以透過 Cloud Marketplace 取得這些模型的存取權。取得授權後，您可以選擇部署在隨選硬體上，或使用既有的 Compute Engine 預留資源與承諾使用折扣來管理成本。使用自行部署的合作夥伴模型時，系統會同時向您收取模型使用費，以及所消耗的底層 Gemini Enterprise Agent Platform 基礎架構費用。

如要申請使用自行部署的合作夥伴模型：

1. 前往 [Model Garden 主控台](https://console.cloud.google.com/agent-platform/model-garden)。
2. 找到相關的合作夥伴模型。
3. 按一下 **Enable**，並填寫提供的表單，以取得必要的商業使用授權。

如需部署與使用合作夥伴模型的詳細資訊，請參閱[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests)。

### 注意事項

使用自行部署的合作夥伴模型時，請留意下列事項：

- **權重匯出：** 與部分開放模型不同，您無法匯出自行部署之合作夥伴模型的權重。
- **端點類型：** 這類部署僅支援[共用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)類型。

> [!NOTE]
> **Note:** 模型專屬問題的支援由合作夥伴直接提供。如要就模型效能或其他相關問題聯絡合作夥伴，請使用其 Model Garden 模型資訊卡「Support」部分所列的聯絡資訊。

## 進一步了解 Gemini Enterprise Agent Platform 中的自行部署模型

- 如要進一步了解自訂權重，請參閱[使用自訂權重部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/deploy-models-with-custom-weights)。
- 如需 Model Garden 的詳細資訊，請參閱 [Model Garden 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)。
- 如需部署模型的詳細資訊，請參閱[在 Model Garden 中使用模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models)。
- [使用 Gemma 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt)
- [使用 Llama 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-llama.md.txt)
- [使用 Hugging Face 開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models.md.txt)
