---
title: "使用合作夥伴模型"
original_title: "Use Partner Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models"
lastmod: "2026-12-04T02:02:06+00:00"
---

Gemini Enterprise Agent Platform 支援一份由 Google 合作夥伴開發的精選模型清單。
合作夥伴模型可以搭配
[Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform.md.txt) 以模型即
服務（MaaS）的形式使用，並以受管理的 API 形式提供。當您使用合作夥伴模型時，
您仍會將請求傳送至 Gemini Enterprise Agent Platform 端點。合作夥伴模型
是無伺服器的，因此不需要佈建或管理基礎架構。

合作夥伴模型可以透過 Model Garden 探索。您也可以
使用 Model Garden 部署模型。如要進一步瞭解，請參閱[在
Model Garden 中探索 AI
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)。
雖然每個可用合作夥伴模型的資訊都可以在 Model Garden 的模型
卡上找到，但本指南僅記錄那些在
Gemini Enterprise Agent Platform 上以 MaaS 形式運作的第三方模型。

Anthropic 的 Claude 與 Mistral 模型就是可在 Gemini Enterprise Agent Platform 上使用的第三方受管理模型範例。

> [!NOTE]
> Anthropic 訂有政策，禁止特定經銷商轉售其產品。如果您的 Google Cloud 帳單帳戶是由被禁止的經銷商管理，您將無法接受服務條款或啟用 Claude 模型。如果發生這種情況，請直接聯絡您的經銷商。

## 合作夥伴模型

下列合作夥伴模型在 Gemini Enterprise Agent Platform
Model Garden（MaaS）上以受管理 API 的形式提供：

| 模型名稱 | 模態 | 說明 | 快速入門 |
|---|---|---|---|
| GPT 6.2 Astra（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 的高能力合作夥伴模型，專為要求嚴苛的專業工作打造，例如複雜的程式設計與遵循範本的交付成果。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-astra.md.txt) |
| GPT 6.2 Sol（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 的快速、多功能合作夥伴模型，專為日常專業工作打造，例如功能實作、偵錯、程式碼審查與重複性工作流程。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-2-sol.md.txt) |
| GPT 6.0 Astra（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 能力最高的合作夥伴模型，專為複雜的多步驟推理、困難的工程任務與長時程代理工作流程打造。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-astra.md.txt) |
| GPT 6.1 Sol（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 的旗艦合作夥伴模型，專為自主程式設計、代理式工具編排與複雜的分析工作負載打造。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-sol.md.txt) |
| GPT 6.1 Terra（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 的高吞吐量、成本均衡推理模型，專為一般企業工作負載與大量自動化打造。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-1-terra.md.txt) |
| GPT 6.0 Luna（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | OpenAI 的低延遲合作夥伴模型，專為快速的互動式程式設計助理與對延遲敏感的企業工作負載最佳化。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/openai/gpt-6-luna.md.txt) |
| 來自 Meta 的 Muse Wonder（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | 來自 Meta 的 Muse Wonder 是一款高能力推理模型，專為複雜的軟體工程與長時程代理工作打造，包括多步驟程式設計、自主代理與電腦使用。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0.md.txt) |
| 來自 Meta 的 Muse Ember（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | 來自 Meta 的 Muse Ember 是一款高效率的推理模型，適用於大量的代理任務，例如工具呼叫、程式設計子任務、路由、擷取與長文件，並具備 100 萬 token 的上下文視窗。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-ember-1-0.md.txt) |
| 來自 Meta 的 Muse Spark 1.3（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言、視覺 | 來自 Meta 的 Muse Spark 1.3 是一款為代理工作流程與競賽程式設計訓練的推理模型。它支援內建的工具呼叫與 Model Context Protocol（MCP）支援，並具備 100 萬 token 的上下文視窗，適用於多步驟任務。 | [模型詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-spark-1-3.md.txt) |
| Grok 4.7 | 語言 | xAI 的高能力模型，專為程式設計與知識工作打造。它會在困難任務上投入更長時間，並檢查自己的工作成果。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.7) |
| Grok 4.6 | 語言 | xAI 的高能力模型，專為程式設計、代理任務與知識工作打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.6) |
| Grok 4.3（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言 | xAI 的高效能模型。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.3) |
| Grok 4.20（Reasoning）（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言 | Grok 4.20（Reasoning）是 xAI 的高效能模型，幻覺率低。它擅長文件理解任務與長時程代理工具呼叫。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.20-reasoning) |
| Grok 4.20（Non-reasoning）（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言 | Grok 4.20（Non-Reasoning）是 xAI 的高效能非思考模型，幻覺率低。它擅長對延遲敏感的用途，例如客戶支援與分類。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/xai/model-garden/grok-4.20-non-reasoning) |
| Anthropic 的 Claude Haiku 5.5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Haiku 5.5 on Google Cloud 是一款高效能、具成本效益的模型，專為程式設計、子代理與大規模對延遲敏感的體驗打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-5-5) |
| Anthropic 的 Claude Sonnet 5.5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Sonnet 5.5 on Google Cloud 專為大規模的程式設計、代理與專業工作打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5) |
| Anthropic 的 Claude Sonnet 5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Sonnet 5 on Google Cloud 專為大規模的程式設計、代理與專業工作打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5) |
| Anthropic 的 Claude Opus 5.5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Opus 5.5 on Google Cloud 是 Anthropic 最先進的 Opus 模型，能驅動長時間執行的代理，同時在程式設計與專業工作上帶來提升。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5-5) |
| Anthropic 的 Claude Opus 5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Opus 5 on Google Cloud 是 Anthropic 的高智慧模型，專為程式設計、代理與專業工作打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-5) |
| Anthropic 的 Claude Fable 5.2 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Fable 5.2 on Google Cloud 專為技術與科學工作設計，包括程式設計與財務。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-2) |
| Anthropic 的 Claude Fable 5.1 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Fable 5.1 on Google Cloud 專為自主知識工作與程式設計最佳化，可處理長時間執行、複雜且非同步的任務。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5-1) |
| Anthropic 的 Claude Fable 5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Fable 5 on Google Cloud 是 Anthropic 的一款模型，專為自主知識工作與程式設計設計，適用於複雜的多日專案。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-fable-5) |
| Anthropic 的 Claude Opus 4.8 on Google Cloud | 語言、視覺 | Claude Opus 4.8 是一款高智慧的 Opus 模型，專為程式設計與代理打造，為企業工作流程提供更深入的推理。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-8) |
| Anthropic 的 Claude Opus 4.7 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Opus 4.7 on Google Cloud 是 Anthropic 的高智慧模型，在程式設計、代理、電腦使用與企業工作流程方面皆為業界領先。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-7) |
| Anthropic 的 Claude Sonnet 4.6 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Sonnet 4.6 on Google Cloud 以大規模提供前沿智慧——專為程式設計、代理與企業工作流程打造。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-6) |
| Anthropic 的 Claude Opus 4.6 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Opus 4.6 on Google Cloud 是 Anthropic 的高智慧模型，在程式設計、代理、電腦使用與企業工作流程方面皆為業界領先。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-6) |
| Anthropic 的 Claude Opus 4.5 on Google Cloud（已淘汰） | 語言、視覺 | Anthropic 的 Claude Opus 4.5 on Google Cloud 是 Anthropic 的高智慧模型，在程式設計、代理、電腦使用與企業工作流程方面皆為業界領先。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5) |
| Anthropic 的 Claude Sonnet 4.5 on Google Cloud（已淘汰） | 語言、視覺 | Anthropic 的中型模型，用於驅動真實世界的代理，具備程式設計、電腦使用、網路安全，以及處理試算表等辦公檔案的能力。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5) |
| Anthropic 的 Claude Haiku 4.5 on Google Cloud | 語言、視覺 | Anthropic 的 Claude Haiku 4.5 on Google Cloud 是一款高效能模型，適用於各種用途與程式設計任務，兼具驅動免費產品與大量使用者體驗所需的速度與成本效益。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-haiku-4-5) |
| Anthropic 的 Claude 3.5 Sonnet v2 on Google Cloud | 語言、視覺 | Claude 3.5 Sonnet on Google Cloud 是一款高效能模型，適用於真實世界的軟體工程任務與代理能力。Claude 3.5 Sonnet on Google Cloud 以與前一代相同的價格與速度提供這些進展。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-sonnet-v2) |
| Anthropic 的 Claude 3.5 Sonnet on Google Cloud | 語言 | Claude 3.5 Sonnet on Google Cloud 在 Anthropic 的多項廣泛評估中，表現優於 Anthropic 的 Claude 3 Opus on Google Cloud，同時具備 Anthropic 中階模型 Claude 3 Sonnet on Google Cloud 的速度與成本。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-sonnet) |
| Jamba 1.5 Large（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言 | AI21 Labs 的 Jamba 1.5 Large 專為提供卓越品質的回應、高吞吐量，以及相較於同級其他模型更具競爭力的定價而設計。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/ai21/model-garden/jamba-1.5-large) |
| Jamba 1.5 Mini（[Preview](https://cloud.google.com/products#product-launch-stages)） | 語言 | AI21 Labs 的 Jamba 1.5 Mini 在品質、吞吐量與低成本之間取得了良好的平衡。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/ai21/model-garden/jamba-1.5-mini) |
| Mistral Medium 3 | 語言 | Mistral Medium 3 是一款多功能模型，適用於各種任務，包括程式設計、數學推理、理解長文件、摘要與對話。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-medium-3) |
| Mistral OCR (25.05) | 語言、視覺 | Mistral OCR (25.05) 是一款用於文件理解的光學字元辨識 API。這個模型能理解文件的每個元素，例如媒體、文字、表格與方程式。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-ocr-2505) |
| Mistral Small 3.1 (25.03) | 語言 | Mistral Small 3.1 (25.03) 是 Mistral 的 Small 模型的一個版本，具備多模態能力與更長的上下文長度。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/mistral-small-2503) |
| Codestral 2 | 語言、程式碼 | Codestral 2 是 Mistral 的程式碼產生專用模型，專為高精度的中間填空（FIM）補全打造，協助開發人員透過共用的指令與補全 API 端點撰寫程式碼並與之互動。 | [模型卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2) |

## 使用 Gen AI 評估服務評估合作夥伴模型

Gen AI 評估服務支援評估合作夥伴模型，例如 Anthropic
與 Llama 模型。合作夥伴模型評估透過
Model Garden 支援，因此您必須先啟用
[模型](https://console.cloud.google.com/agent-platform/model-garden)，才能對合作夥伴模型執行評估。

如要進一步瞭解，請參閱[使用主控台
執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console)。

## 具容量保證的 Gemini Enterprise Agent Platform 合作夥伴模型定價

Google 為部分合作夥伴模型提供 Provisioned Throughput，以固定費用為您的模型保留
吞吐量容量。您可以決定吞吐量容量，以及要在哪些區域保留該容量。由於
Provisioned Throughput 請求的優先順序高於標準隨用隨付
請求，Provisioned Throughput 能提高可用性。當
系統過載時，只要吞吐量維持在您保留的吞吐量容量以下，您的請求仍可完成。如要進一步瞭解
或訂閱這項服務，請[聯絡業務團隊](https://cloud.google.com/contact/)。

## 區域、全域與多區域端點

對於區域端點，請求會由您指定的區域提供服務。在
您有資料落地要求，或模型不支援
全域端點的情況下，請使用區域端點。

當您使用全域端點時，Google 可以從您所用模型支援的任何區域
處理並提供您的請求，在某些情況下這可能
導致較高的延遲。全域端點有助於提升
整體可用性，並有助於減少錯誤。

多區域端點讓您能以高可用性存取合作夥伴模型，同時將資料落地維持在較廣的地理範圍內，例如美國。

您選擇的端點類型不同，價格也會有所差異。如要進一步瞭解配額與功能，請查看相關的第三方模型頁面。

### 全域端點

如要使用全域端點，請將區域設為 `global`。

例如，curl 指令的請求 URL 使用下列格式：
`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/PUBLISHER_NAME/models/MODEL_NAME`

對於 Agent Platform SDK，區域端點是預設值。請將
區域設為 `GLOBAL` 以使用全域端點。

**支援全域端點的模型**

全域端點適用於下列模型：

- [Anthropic 的 Claude Sonnet 5.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Fable 5.2 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Fable 5.1 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Sonnet 5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 5.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Fable 5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 4.8 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 4.7 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 4.6 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Sonnet 4.6 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Opus 4.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Sonnet 4.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Claude 3.7 Sonnet on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Claude 3.5 Sonnet v2 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Haiku 5.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Anthropic 的 Claude Haiku 4.5 on Google Cloud](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#regions)
- [Grok 4.20](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-20.md.txt)
- [Grok 4.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-3.md.txt)
- [Grok 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-6.md.txt)
- [Grok 4.7](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/grok-4-7.md.txt)
- [來自 Meta 的 Muse Spark 1.3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-spark-1-3.md.txt)
- [來自 Meta 的 Muse Wonder](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0.md.txt)
- [來自 Meta 的 Muse Ember](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-ember-1-0.md.txt)

<br />

來自 Meta 的 Muse 模型使用與 OpenAI 相容的
[Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.v1.responses.md.txt)，
端點為
`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses`，
而不是
`publishers/PUBLISHER_NAME/models/MODEL_NAME`。
請在 `model` 欄位中傳入裸模型 ID `muse-wonder-1.0`、
`muse-ember-1.0` 或 `muse-spark-1.3`。如要進一步瞭解，請參閱
[使用 Meta 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models)。

> [!NOTE]
> **注意：** 使用全域端點時支援提示詞快取。使用全域端點時不支援 Provisioned Throughput。

**限制全域 API 端點的使用**

如要協助強制使用區域端點，請使用
`constraints/gcp.restrictEndpointUsage` 機構政策限制，封鎖
對全域 API 端點的請求。如要進一步瞭解，請參閱
[限制端點使用](https://docs.cloud.google.com/docs/security/compliance/restrict-endpoint-usage.md.txt)。

### 多區域端點

多區域端點讓您能以高可用性存取合作夥伴模型，同時將資料落地維持在較廣的地理範圍內，例如美國或歐盟。

請選取您要使用的多區域對應的分頁：

### US

如要使用美國多區域端點，請將端點 URL 設為 `aiplatform.us.rep.googleapis.com`。

curl 指令的請求 URL 使用下列格式：
`https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/publishers/anthropic/models/MODEL_NAME`

### EU

如要使用歐盟多區域端點，請將端點 URL 設為 `aiplatform.eu.rep.googleapis.com`。

curl 指令的請求 URL 使用下列格式：
`https://aiplatform.eu.rep.googleapis.com/v1/projects/PROJECT_ID/locations/eu/publishers/anthropic/models/MODEL_NAME`

如要進一步瞭解 `MODEL_NAME` 格式，請參閱 [Anthropic 文件](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai#accessing-vertex-ai)。

**支援多區域端點的模型：**

多區域端點支援所有 4.7 版及更新版本的 Claude 模型（例如 `claude-opus-4-7`、`claude-opus-4-8` 與 `claude-fable-5`）。請使用完整的模型 ID，必要時包括版本日期。

Grok 4.6（`grok-4.6`）與 Grok 4.7（`grok-4.7`）可在美國多區域端點上使用。Grok 模型使用與 OpenAI 相容的 Chat Completions 與 [Responses](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/grok/responses.md.txt) API，因此請求路徑使用 `endpoints/openapi`。例如：`https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/endpoints/openapi/responses`。

**範例請求：**

以下示範如何使用 `curl` 呼叫多區域端點：

```bash
export PROJECT_ID="YOUR_PROJECT_ID"
# Example using claude-opus-4-7

# Option 1: US Region
export LOCATION="us"
export ENDPOINT="aiplatform.us.rep.googleapis.com"

# Option 2: EU Region
# export LOCATION="eu"
# export ENDPOINT="aiplatform.eu.rep.googleapis.com"

export MODEL_ID="claude-opus-4-7"

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:rawPredict" \
  -d '{
    "max_tokens": 300,
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "Why is the sky blue?"
          }
        ]
      }
    ],
    "anthropic_version": "vertex-2023-10-16"
  }'
```

**多區域配額：**

系統會強制執行專用的多區域配額。您可以在 Google Cloud 主控台中查看這些預設配額值並申請提高。

- **美國配額範例：**

  - `UsOnlinePredictionInputTokensPerMinutePerBaseModel`
  - `UsOnlinePredictionOutputTokensPerMinutePerBaseModel`
  - `UsOnlinePredictionRequestsPerMinPerProjectPerBaseModel`
  - `UsOnlinePredictionWebSearchRequestsPerProjectPerPublisher`
- **歐盟配額範例：**

  - `EuOnlinePredictionInputTokensPerMinutePerBaseModel`
  - `EuOnlinePredictionOutputTokensPerMinutePerBaseModel`
  - `EuOnlinePredictionRequestsPerMinPerProjectPerBaseModel`
  - `EuOnlinePredictionWebSearchRequestsPerProjectPerPublisher`

> [!NOTE]
> **注意：** 使用多區域端點時支援提示詞快取。使用多區域端點時不支援 Provisioned Throughput。

## 授予使用者存取合作夥伴模型的權限

為了讓您能啟用合作夥伴模型並發出提示詞請求，Google Cloud
管理員必須[設定必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#set-permissions)，並[確認
機構政策允許使用必要
API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models#set-organization-policy)。

### 設定使用合作夥伴模型所需的權限

使用合作夥伴模型需要下列角色與權限：

- 您必須擁有 Consumer Procurement Entitlement Manager
  Identity and Access Management（IAM）角色。任何獲得這個角色授與的人都可以
  在 Model Garden 中啟用合作夥伴模型。

- 您必須擁有 `aiplatform.endpoints.predict` 權限。這個權限
  包含在 Agent Platform User IAM 角色中。如要
  進一步瞭解，請參閱 [Agent Platform User](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user) 與
  [存取權控管](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control.md.txt#permissions)。

### 主控台

1. 如要將 Consumer Procurement Entitlement Manager IAM
   角色授予使用者，請前往 **IAM** 頁面。

   [前往 IAM](https://console.cloud.google.com/projectselector/iam-admin/iam)
2. 在「主體」欄中，找到您要為其
   啟用合作夥伴模型存取權的使用者[主體](https://docs.cloud.google.com/iam/docs/overview.md.txt#concepts_related_identity)，
   然後按一下該列的
   「編輯主體」。

3. 在「編輯存取權」窗格中，按一下
   「新增其他角色」。

4. 在「選取角色」中，選取「Consumer Procurement Entitlement Manager」。

5. 在「編輯存取權」窗格中，按一下
   「新增其他角色」。

6. 在「選取角色」中，選取「Agent Platform User」。

7. 按一下「儲存」。

### gcloud


1. 在 Google Cloud 主控台中啟用 Cloud Shell。

   [啟用 Cloud Shell](https://console.cloud.google.com/?cloudshell=true)
2. 授予在 Model Garden 中啟用合作夥伴模型所需的 Consumer Procurement Entitlement Manager 角色

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager
   ```
3. 授予包含發出提示詞請求所需的
   `aiplatform.endpoints.predict` 權限的 Agent Platform User 角色：

   ```bash
   gcloud projects add-iam-policy-binding  PROJECT_ID \
   --member=PRINCIPAL --role=roles/aiplatform.user
   ```

   請將 `PRINCIPAL` 換成主體的
   識別碼。識別碼的格式為
   `user|group|serviceAccount:email` 或 `domain:domain`——例如
   `user:cloudysanfrancisco@gmail.com`、
   `group:admins@example.com`、
   `serviceAccount:test123@example.domain.com` 或
   `domain:example.domain.com`。

   輸出是一份政策繫結清單，其中包括下列內容：

       -   members:
         -   user:PRINCIPAL
         role: roles/roles/consumerprocurement.entitlementManager

   如要進一步瞭解，請參閱
   [授予單一角色](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt#grant-single-role)
   與
   [`gcloud projects add-iam-policy-binding`](https://docs.cloud.google.com/sdk/gcloud/reference/projects/add-iam-policy-binding)。

### 設定合作夥伴模型存取的機構政策

如要啟用合作夥伴模型，您的機構政策必須允許下列
API：Cloud Commerce Consumer Procurement API - `cloudcommerceconsumerprocurement.googleapis.com`

如果貴組織設有機構政策來
[限制服務使用](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources)，
那麼機構管理員必須透過
[設定機構政策](https://docs.cloud.google.com/resource-manager/docs/organization-policy/restricting-resources#setting_the_organization_policy)，確認
`cloudcommerceconsumerprocurement.googleapis.com` 已獲允許。

此外，如果您有機構政策限制在
Model Garden 中使用模型，該政策必須允許存取合作夥伴模型。如要
進一步瞭解，請參閱[控管模型
存取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access)。

### 合作夥伴模型的法規遵循

當合作夥伴模型在 Gemini Enterprise Agent Platform 上以受管理 API 的形式使用時，
[Agent Platform 上的生成式 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt) 的[認證](https://cloud.google.com/security/compliance/services-in-scope/)會繼續
適用。如果您需要模型本身的詳細資訊，可以在
各自的模型卡中找到更多資訊，或聯絡各自的模型
發布者。

在 Gemini Enterprise Agent Platform 上，合作夥伴模型的資料會以靜態形式儲存在所選的區域或多區域中，
但資料處理的區域化方式可能有所不同。如需合作夥伴模型資料處理
承諾的詳細清單，請參閱[合作夥伴模型的資料
落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#genai-partner-models)。

使用 Gemini Enterprise API（包括合作夥伴模型）時，客戶提示詞與模型回應不會與第三方分享。Google 僅會
依照客戶的指示處理客戶資料，詳情請見我們的
[Cloud 資料處理增補條款](https://cloud.google.com/terms/data-processing-addendum)。
