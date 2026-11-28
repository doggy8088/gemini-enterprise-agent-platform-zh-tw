---
title: "代理程式支援的位置"
original_title: "Agent Locations"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations"
lastmod: "2026-11-20T00:25:24+00:00"
---

本頁列出 Gemini Enterprise Agent Platform 中 Google 代理程式與代理程式基礎架構功能所支援的位置。

代理程式基礎架構功能的支援位置，會為您的資料（包括代理程式原始碼、部署套件、工作階段記錄、Memory Bank 項目與中繼資料）在所選位置提供[靜態資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt#data-at-rest)。當代理程式呼叫基礎模型或生成式 AI 服務時，ML 處理的支援範圍由該模型所設定的[位置與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)決定。

如需區域與可用區的詳細資訊，請參閱[地理位置與區域](https://docs.cloud.google.com/docs/geography-and-regions.md.txt)。

下列代理程式基礎架構功能支援於下表所列的可用區、區域與多區域：

- [Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)
- [Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)
- [Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)
- [Sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox.md.txt)（[Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt)、[shell 執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart.md.txt)、[Agent Platform Computer Use](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt) 與[自訂容器映像檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)）
- [Agent Gateway](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-gateway-runtime-deploy.md.txt)

| 區域 | 位置 | 支援的版本 |
|---|---|---|
| `us-east1` | 南卡羅來納州 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `us-east4` | 北維吉尼亞州 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `us-west1` | 奧勒岡州 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `us-central1` | 愛荷華州 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west1` | 比利時 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west2` | 倫敦 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west3` | 法蘭克福 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west4` | 荷蘭 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west6` | 蘇黎世 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-west8` | 米蘭 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `europe-southwest1` | 馬德里 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-east1` | 台灣 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-east2†` | 香港 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-northeast1` | 東京 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-northeast3†` | 首爾 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-south1` | 孟買 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-southeast1` | 新加坡 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `asia-southeast2\*†` | 雅加達 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `australia-southeast2\*` | 墨爾本 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `me-west1` | 特拉維夫 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `northamerica-northeast1` | 蒙特婁 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `northamerica-northeast2\*` | 多倫多 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |
| `southamerica-east1` | 聖保羅 | GA 功能支援 `v1`。Preview 功能支援 `v1beta1`。 |

^\*^ 此區域不支援 Memory Bank。

^†^ 此區域不支援 Agent Gateway。

## 多區域與全域端點

[Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)、
[Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)、
[Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt) 與
[Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt) 支援多區域
端點。Memory Bank 與 Sessions 也支援
全域端點。對於全域請求，請將您的位置設為 `global`。對於
多區域請求，請將您的位置設為 `us` 或 `eu`。

> [!NOTE]
> **注意：** 如果您的 Memory Bank 或 Sessions 設定為使用全域端點，就無法使用 CMEK。Cloud Key Management Service 要求加密金鑰必須位於固定的地理資料落地邊界內。由於全域區域缺乏實體地理邊界，因此不得用來加密本地化的區域或多區域資源。

> [!NOTE]
> **注意：** 如果您的 Runtime 設定為使用多區域端點，就無法使用 CMEK。

### 支援的代理程式

下列 Google 代理程式支援使用全域端點。

- [CodeMender](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender.md.txt)（Preview）
- [Gemini Deep Research Agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/google/deep-research.md.txt)（Preview）
