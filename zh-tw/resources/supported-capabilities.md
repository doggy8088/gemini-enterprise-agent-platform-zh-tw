---
title: "支援的功能"
original_title: "Supported Capabilities"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities"
lastmod: "2026-12-04T00:47:42+00:00"
---

Gemini Enterprise Agent Platform 為 Gemini 模型系列提供一整套進階功能。為了協助您滿足特定的法規與架構需求，我們區分了標準區域端點與轄區多區域端點各自支援的功能。

## 支援哪些模型？

模型與功能的可用性取決於您使用的端點：

- **標準區域端點**：如需標準區域端點上可用模型的完整清單，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。
- **轄區多區域端點**：這類端點專為 Gemini 3 系列及未來版本設計。較舊的模型（例如 Gemini 2.5 及更早版本）不支援這類端點。
- **全域端點**：大多數模型都支援全域端點。如需全域端點上可用模型的完整清單，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。

如需可用端點類型的詳細資訊，請參閱
[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

## ML 處理承諾

Gemini 模型的 ML 處理依功能提供下列承諾：

- **保證支援**：下列章節所列的功能，保證在指定的區域或轄區邊界內提供 ML 處理支援。
- **未列出的功能**：若某項功能未明確列出，則不保證 ML 處理會在特定位置進行。

如需 Agent Platform 中 ML 處理的詳細資訊，請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。

## 端點支援

下列章節涵蓋下列模型面向的端點支援：

- [模型可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#model-availability)
- [功能、用量選項與特色](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#capabilities-and-features)
- [已知限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/supported-capabilities.md.txt#known-constraints)

### 模型可用性

模型可用性是指特定模型能否在某種端點上使用。下表涵蓋各類端點支援的模型系列。如需個別模型的資訊，請參閱
[位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

若使用多區域端點，對於要求嚴格轄區 ML 處理的工作負載，您必須使用 Gemini 3 或更新的系列。Gemini 3 之前的模型不支援轄區多區域端點，將繼續透過標準區域端點提供服務。

| 模型系列 | 標準區域端點（美國與歐盟） | 轄區多區域端點 |
|---|---|---|
| Gemini 3.x (Pro and Flash) |   |   |
| Gemini 2 (all versions) |   |   |

### 功能、用量選項與特色

下表涵蓋不同模型功能在各地端點與轄區多區域端點的可用性。若某項功能或特色未明確列為支援，則不保證在地化的 ML 處理。

| 功能、特色或用量選項 | 標準區域端點（美國與歐盟以外） | 標準區域端點（美國與歐盟） | 轄區多區域端點 |
|---|---|---|---|
| 功能、工具與特色 ||||
| [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt) |   |   |   |
| [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution.md.txt) |   |   |   |
| [可控制的參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/adjust-parameter-values.md.txt) |   |   |   |
| [上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt) |   |   |   |
| [計算 tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/list-token.md.txt) |   |   |   |
| [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt) |   |   |   |
| [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api.md.txt) |   |   |   |
| [使用 Agent Platform Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-vertex-ai-search.md.txt) |   |   |   |
| [使用 Google Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search.md.txt) |   |   |   |
| [長上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/long-context.md.txt) |   |   |   |
| [模型微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt) |   |   |   |
| [Gemini Enterprise Agent Platform 上的 RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt) |   |   |   |
| [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt) |   |   |   |
| [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions.md.txt) |   |   |   |
| [思考預算](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) |   |   |   |
| [思考摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt) |   |   |   |
| 用量選項 ||||
| [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/batch-prediction-api.md.txt) |   |   |   |
| [標準 PayGo（無用量層級）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [含用量層級的標準 PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) |   |   |   |
| [Flex PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |   |   |   |
| [Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) |   |   |   |
| [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) |   |   |   |
| [Single Zone PT (SZPT)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt.md.txt) |   | N/A | N/A |
| 平台功能 ||||
| [Private Google Access](https://docs.cloud.google.com/vpc/docs/configure-private-google-access.md.txt) |   |   |   |
| [安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) |   |   |   |
| [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt) |   |   |   |

如需在 Gemini Enterprise Agent Platform 中停用不支援功能的說明，請參閱 [organization policy constraints](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview)。

### 已知限制

下列功能不在支援範圍內，或涉及無法在地化至轄區邊界的全域基礎架構：

- **UI 控制台 (Agent Studio)**：不支援
- **評估服務 (SxS)**：尚無規劃

## 後續步驟

- 如需透過自訂模型來改善模型效能，請參閱[微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning)。
- 如需瞭解區域資料處理方式，請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。
- 如需瞭解如何保護您的生成式 AI 應用程式，請參閱[安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls)。
- 如需探索各種模型，請參閱[在 Gemini Enterprise Agent Platform Model Garden 中探索模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)。
