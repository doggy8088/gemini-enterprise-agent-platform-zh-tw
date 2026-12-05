---
title: "使用開放模型"
original_title: "Use Open Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models"
lastmod: "2026-12-04T00:47:26+00:00"
---

Gemini Enterprise Agent Platform 支援一份精選的開放模型清單，做為受管理的模型。這些
開放模型可以搭配
[Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform.md.txt) 做為模型即服務
(MaaS) 使用，並以受管理 API 的形式提供。當您使用受管理的開放模型時，您
會繼續將請求傳送至 Gemini Enterprise Agent Platform 端點。受管理的開放
模型是無伺服器的，因此不需要佈建或管理基礎架構。

受管理的開放模型可透過 Model Garden 探索。您也可以
使用 Model Garden 部署模型。如需更多資訊，請參閱[在
Model Garden 中探索 AI
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)。

在使用開放模型之前，您需要[授予使用者開放
模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models)。

## 開放模型

以下開放模型在 Gemini Enterprise Agent Platform
Model Garden (MaaS) 上以受管理 API 的形式提供：

| 模型名稱 | 模態 | 說明 | 快速入門 |
|---|---|---|---|
| DeepSeek-V4.1-Flash | 語言、視覺、程式碼 | DeepSeek 的多模態 Mixture-of-Experts 模型，適用於代理式與程式設計工作，具備 1M-token 的上下文視窗。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-maas) |
| DeepSeek-V4.1-Flash-1017 | 語言、視覺、程式碼 | DeepSeek 對 DeepSeek-V4.1-Flash 的更新，推理、程式設計與代理式效能均有提升，具備 1M-token 的上下文視窗。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v4.1-flash-1017-maas) |
| Gemma 4 26B A4B IT | 語言、視覺 | 由 Google DeepMind 打造的 Google 開放模型系列。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemma-4-26b-a4b-it-maas) |
| GLM 5.2 | 語言、程式碼 | GLM 的模型，適用於長時程代理式與程式設計工作，具備 1M-token 的上下文視窗。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5.2-maas) |
| gpt-oss 120B | 語言 | 一個 120B 模型，在推理工作上提供高效能。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss-120b-maas) |
| Llama 4 Maverick 17B-128E | 語言、視覺 | 最大的 Llama 4 模型，具備程式設計、推理與影像功能。Llama 4 Maverick 17B-128E 是多模態模型，採用 Mixture-of-Experts (MoE) 架構與早期融合。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas) |
| Llama 4 Scout 17B-16E | 語言、視覺 | Llama 4 Scout 17B-16E 在其規模級別中提供高效能成果，在多項基準上超越其他開放與專有模型。Llama 4 Scout 17B-16E 是多模態模型，採用 Mixture-of-Experts (MoE) 架構與早期融合。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas) |

## 開放模型的法規遵循

[Generative AI on Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt) 的
[認證](https://cloud.google.com/security/compliance/services-in-scope/)，在使用 Gemini Enterprise Agent Platform
將開放模型做為受管理 API 時仍然適用。
如果您需要模型本身的詳細資訊，可以在
各別的模型卡中找到更多資訊，或聯絡各別的模型
發布者。

您的資料在 Gemini Enterprise Agent Platform 上使用開放模型時，會以靜態形式儲存在所選區域或多區域中，
但資料處理的區域化方式可能有所不同。如需開放模型資料處理
承諾的詳細清單，請參閱[開放模型的資料
落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#genai-open-models)。

使用 Gemini Enterprise API（包括開放模型）時，客戶提示詞與模型回應不會與第三方分享。Google 僅依客戶指示處理
客戶資料，詳情請見我們的
[Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum)。

## 上下文快取

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

上下文快取有助於降低對含有重複內容的開放模型請求的成本與延遲。此功能僅在使用隨用隨付流量時啟用，不支援其他流量類型，例如 Provisioned Throughput 與批次推論。

<br />

支援的快取類型是隱含快取，這是一種自動快取，
預設在所有 Google Cloud 專案中啟用；發生快取命中時，快取的 token 相較於標準輸入 token 可享有 90% 的折扣。採用這種類型的快取時，您不需要明確定義與呼叫快取。相反地，一旦偵測到重複的上下文，我們的後端就會從這些快取中取用內容。

### 支援的模型

- deepseek-v4.1-flash-maas
- deepseek-v4.1-flash-1017-maas
- gemma-4-26b-a4b-it-maas
- glm-5.2-maas

回應中繼資料中的 [`cachedContentTokenCount`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt)
欄位，表示輸入中已快取部分的 token 數量。快取請求必須至少包含 4096 個 token（此
最低值在 Preview 期間可能變更）。

啟用後，隱含快取命中所節省的成本會自動回饋給您。快取命中並不保證發生，取決於所傳送的請求與其他因素。如要提高隱含快取命中的機率，可以嘗試以下做法：

- 將大型且共通的內容放在提示詞的開頭。
- 在短時間內傳送具有相似前綴的請求。

## 後續步驟

- 在使用開放模型之前，請先[授予使用者開放模型的存取權](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models.md.txt)。
- 瞭解如何[呼叫開放模型 API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis.md.txt)。
