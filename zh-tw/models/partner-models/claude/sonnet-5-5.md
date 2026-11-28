---
title: "Claude Sonnet 5.5"
original_title: "Claude Sonnet 5.5"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5"
lastmod: "2026-11-24T22:42:09+00:00"
---

Anthropic 的 Claude Sonnet 5.5 on Google Cloud 專為大規模的程式設計、代理程式與專業工作打造。完整資訊請參閱 [Anthropic 的文件](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)。

**淘汰日期：** 不早於 2027 年 9 月 28 日。

除了 Anthropic 的 Claude Sonnet 5 on Google Cloud 的功能之外，Anthropic 的 Claude Sonnet 5.5 on Google Cloud 還新增了：

- **新的 thinking type 值**：Anthropic 的 Claude Sonnet 5.5 on Google Cloud 新增了一個 `thinking.type` 值 `between_tools`，這是此模型上可用的最低思考設定。Anthropic 的 Claude Sonnet 5.5 on Google Cloud 不支援 `thinking: {"type": "disabled"}`。若您想關閉思考，或盡可能接近關閉，請使用 `between_tools`。使用 `between_tools` 時，模型不會進行延伸思考，而它在工具呼叫之間寫下的簡短進度更新，會以包含更新文字的思考區塊形式回傳。回應格式維持不變。
- **適應性思考**可開啟或關閉。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-5-5)

| Model ID | `claude-sonnet-5-5` ||
| 推出階段 | GA ||
| 支援的輸入與輸出 | - 輸入：文字、圖片、PDF - 輸出：文字 ||
| Token 限制 | - 輸入 token 上限：1,000,000 - 輸出 token 上限：128,000 ||
| 功能 | - 支援 - [電腦使用](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) - [網頁搜尋](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [計算 tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - [記憶體工具](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/memory-tool) - 不支援 ||
| 使用類型 | - 支援 - [共用模型系列配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| 圖片 | - **限制與規格：** 請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| 文件 | - **限制與規格：** 請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us (US multi-region)` - 歐洲 - `eu (Europe multi-region)` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |
