---
title: "開放模型"
original_title: "Open Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/open-models"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁列出透過模型即服務（Model as a Service，MaaS）提供的開放模型的淘汰與停用詳情。

## 關鍵用語

- **淘汰（Deprecation）**：當模型達到其**淘汰日期**時，即表示該模型已排定停用。在淘汰期間，模型端點對既有工作負載仍可正常運作，讓您有時間規劃並執行遷移，但不會再新增功能或更新，且端點的新使用可能會受到限制。
- **停用（Retirement）**：當模型達到其**停用日期**時，模型端點將永久停用，無法再存取或獲得支援。呼叫已停用模型 ID 的 API 請求將會失敗。

## Preview 模型的最短可用期間

以 Preview 發布階段提供的開放模型，自發布日起至少可用 45 天。Google 可能會視使用情況與需求，將可用期間延長至超過此期間。

此期間是最短保證，並非排定的淘汰時程。若某個模型遭到淘汰，本頁會公布該淘汰消息以及模型的停用日期，且端點在整個淘汰期間都會保持運作，讓您能規劃並執行遷移。

## 淘汰與停用詳情

下表列出透過模型即服務（MaaS）提供的開放模型的淘汰與停用時程，以及建議的自行部署替代方案。如需進一步瞭解如何在 Model Garden 自行部署模型，請參閱[自行部署模型總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models)。或者，您也可以在停用日期之前，將工作負載遷移至其他受管理的端點。

| 模型 ID | 淘汰日期 | 停用日期 | 自行部署替代方案 |
|---|---|---|---|
| `deepseek-ocr-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 DeepSeek-OCR](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-ocr) |
| `deepseek-r1-0528-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 DeepSeek-R1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-r1) |
| `deepseek-v3.2-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 DeepSeek-V3.2](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3-2) |
| `deepseek-v3.1-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 DeepSeek-V3.1](https://console.cloud.google.com/agent-platform/publishers/deepseek-ai/model-garden/deepseek-v3-1) |
| `glm-5-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 GLM 5](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-5) |
| `glm-4.7-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 GLM 4.7](https://console.cloud.google.com/agent-platform/publishers/zai-org/model-garden/glm-4.7) |
| `gpt-oss-20b-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 GPT OSS](https://console.cloud.google.com/agent-platform/publishers/openai/model-garden/gpt-oss) |
| `kimi-k2-thinking-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Kimi K2](https://console.cloud.google.com/agent-platform/publishers/moonshotai/model-garden/kimi-k2) |
| `llama-3.3-70b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Llama 3.3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3) |
| `minimax-m2-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 MiniMax M2](https://console.cloud.google.com/agent-platform/publishers/minimaxai/model-garden/minimax-m2) |
| `multilingual-e5-large-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 E5 Text Embedding](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5) |
| `multilingual-e5-small-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 E5 Text Embedding](https://console.cloud.google.com/agent-platform/publishers/intfloat/model-garden/e5) |
| `qwen3-235b-a22b-instruct-2507-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Qwen3](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3) |
| `qwen3-coder-480b-a35b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Qwen3 Coder](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-coder) |
| `qwen3-next-80b-a3b-instruct-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Qwen3 Next](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-next) |
| `qwen3-next-80b-a3b-thinking-maas` | 2026 年 7 月 21 日 | 2026 年 10 月 21 日 | [在 Model Garden 自行部署 Qwen3 Next](https://console.cloud.google.com/agent-platform/publishers/qwen/model-garden/qwen3-next) |
