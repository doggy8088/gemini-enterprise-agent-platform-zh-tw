---
title: "選擇開放模型的供應選項"
original_title: "Choose Serving Option"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option"
lastmod: "2026-11-20T00:25:30+00:00"
---

[Video](https://www.youtube.com/watch?v=yImulinB81w)

Gemini Enterprise Agent Platform 提供多種方式，可在 Google Cloud 中供應 Llama、DeepSeek、Mistral 和 Qwen 等開放大型語言模型。本文概述 Gemini Enterprise Agent Platform 的開放模型供應方案，協助您依用途選擇合適的選項。

## 供應選項

Gemini Enterprise Agent Platform 提供下列開放模型供應選項。每個選項都具備高可用性，並預設納入 Google Cloud 安全性最佳做法：

- **[Model as a Service (MaaS)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas.md.txt)**：使用無伺服器代管 API 供應開放模型。
- **[Model Garden 中的自行部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)**：透過一鍵部署或自訂權重，從 Model Garden 部署開放模型。
- **[Gemini Enterprise Agent Platform 預先建置的容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers)**：使用熱門供應架構（例如 vLLM、Hex-LLM 和 TGI）的預先建置容器供應開放模型。
- **[自訂 vLLM 容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)**：讓您建置並部署自己的自訂 vLLM 容器，獲得更大的彈性。

### 何時使用 MaaS

下列情境可考慮使用 MaaS：

- **快速開發與原型製作**：MaaS 協助您快速將 LLM 功能整合到應用程式中，特別適合初期探索、快速原型製作，以及上市速度為首要目標的情況。
- **將營運負擔降到最低**：當團隊想專注於應用程式邏輯而非基礎架構管理時，可選擇 MaaS。Google 會處理所有 GPU/TPU 佈建、擴縮與維護，對專注於應用程式開發而非 MLOps 或 DevOps 的團隊尤其有利。
- **流量變化不定**：隨用隨付模式適合實驗性工作負載，或流量模式難以預測、會突發暴增的應用程式。
- **開箱即用**：應用程式需要穩定的效能，但不需要深度自訂底層模型或供應堆疊時，可使用代管 API。
- **安全性與法規遵循**：MaaS 讓企業能使用 Google Cloud 內建的企業級安全性與法規遵循功能。
- **標準模型用途**：當標準、未經自訂的基礎模型已能滿足需求時，可使用 MaaS。

### 何時使用 Model Garden 中的自行部署模型

自行部署選項包括使用預先建置或自訂容器從 Model Garden 部署。下列關鍵情境可考慮自行部署：

- **自訂權重與微調模型**：當應用程式需要使用自訂權重或模型的微調版本時，自行部署是最佳選擇，能提供更大的彈性，部署依特定需求量身打造的模型。您也可以建置並部署自己的自訂供應容器。例如，當模型需要獨特的前處理或後處理邏輯時，可使用這個選項。
- **可預測的高流量工作負載**：對於流量可預測且龐大的正式環境應用程式，自行部署是兼具策略性與成本效益的選項。雖然前期需要投入較多工程資源，但由於大規模下的每 token 成本經過最佳化，應用程式生命週期內的總持有成本 (TCO) 可能更低。
- **對基礎架構的精細控制**：當您需要透過選擇特定硬體設定來微調效能與預算時，可使用自行部署。這包括選用確切的機器類型、GPU（例如 NVIDIA L4 或 H100）或 TPU，以及最佳化的供應架構。
- **嚴格的安全性與法規遵循**：這種做法適合必須遵守特定資料落地政策，或受嚴格法規限制、不得使用多租戶代管服務的應用程式。它讓您能在自己的 Google Cloud 專案和 Virtual Private Cloud 網路內安全地部署模型，完全掌控資料路徑。
- **對部署位置的精細控制**：專屬端點讓您能在所有區域的任何 Compute Engine 加速器上部署。

### 何時使用預先建置的容器

下列情境可考慮使用 Gemini Enterprise Agent Platform 預先建置的容器：

- **最佳化效能**：Gemini Enterprise Agent Platform 針對 vLLM 等架構最佳化並自訂預先建置的容器，以提升效能、可靠度，並與 Google Cloud 無縫整合。
- **易於使用**：使用 vLLM、Hex-LLM、SGLang、TGI 或 TensorRT-LLM 等熱門供應架構供應模型，無需自行建置與維護容器映像檔。

### 何時使用自訂 vLLM 容器

下列情境可考慮建置並使用自己的自訂容器：

- **最大彈性**：當現有供應選項與預先建置的容器不足以滿足需求，且您需要完全掌控容器映像檔（包括依附元件與設定）時。
- **自訂供應邏輯**：當模型需要預先建置容器不支援的獨特前處理或後處理步驟時。

## 後續步驟

- [使用 Model as a Service (MaaS) 的開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-maas.md.txt)
- [從 Model Garden 部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)
- [使用預先建置的容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-prebuilt-containers.md.txt)
- [使用自訂 vLLM 容器部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm.md.txt)
