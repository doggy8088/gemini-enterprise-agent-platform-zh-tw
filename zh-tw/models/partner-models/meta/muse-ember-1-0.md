---
title: "Muse Ember 1.0"
original_title: "Muse Ember 1.0"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-ember-1-0"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Meta 的 Muse Ember 是為大量代理任務打造的高效率推理模型，涵蓋工具呼叫、程式編寫子任務、路由、擷取與長文件處理。它接受文字與圖片輸入，具備 1M token 的上下文視窗，輸出 token 上限為 524,288。可將它與 Muse Wonder 或 Muse Spark 1.3 搭配，用於多步驟規劃與推理。

在全域 `/locations/global/publishers/meta/v1/responses` 端點上的請求，須在 `model` 欄位中傳入不帶前綴的模型 ID `muse-ember-1.0`。請求範例請參閱[使用 Meta 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models)。


[在 Model Garden 中查看模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/muse-ember-1.0)

| 模型 ID | `meta/muse-ember-1.0` ||
| 發布階段 | Preview ||
| 支援的輸入與輸出 | - 輸入：文字、圖片 - 輸出：文字 ||
| token 上限 | - 輸入 token 上限：1,048,576 - 輸出 token 上限：524,288 ||
| 功能 | - 支援 - [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt) Preview feature ||
| 使用類型 | - 支援 - [標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) Preview feature - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Preview feature - 不支援 - [佈建輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Preview feature ||
| 版本 | - `meta/muse-ember-1.0` - **發布階段：** Preview - **發布日期：** 2026 年 11 月 9 日 ||
| 支援的區域 |
| 支援的區域 |
|---|---|
| 模型供應情形 | - 全域 - `global endpoint` |

## 推論參數與限制

傳送請求時，請留意以下推論參數與限制：

- **推理強度：** 將 `reasoning.effort` 設為 `minimal`、`low`、`medium`、`high`、`xhigh` 或 `max`（代理與程式編寫工作建議使用 `xhigh` 或 `max`）。不支援 `none`。各強度等級的價格相同。
- **推理輸出：** 推理內容會以加密形式回傳，供多輪重播使用。較高強度等級會回傳推理摘要，較低等級可能不回傳。
- **工具呼叫：** 支援內建工具呼叫與 Model Context Protocol（MCP）。`tool_choice` 僅支援 `auto`（不支援 `none`、`required` 與具名函式選項）。
- **建議取樣設定：** `temperature` 為 `1.0`、`top_p` 為 `1.0`（`top_k` 停用）。
- **建議搭配：** 將 Muse Ember 與 Muse Wonder 搭配，用於複雜的開放式程式編寫；或使用檢索處理知識密集型的回想任務。
- **已知限制：** 不支援音訊、影片與 PDF 輸入、聊天補全，以及有狀態的回應儲存（`store: true`）。完整功能清單請參閱本頁前面的表格。

## 後續步驟

- 使用[使用 Meta 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models)傳送請求。
- 在 [Google Cloud Marketplace 上查看 Muse Ember](https://console.cloud.google.com/marketplace/product/meta/muse-ember-1-0)。
- 瀏覽 [Meta Model API 文件](https://dev.meta.ai/docs)。
- 請查閱 [Meta Model API 服務條款](https://dev.meta.ai/legal/terms-of-service)與[可接受使用政策](https://dev.meta.ai/legal/acceptable-use-policy)，這些條款與 Google Cloud Marketplace 服務條款併同適用。
