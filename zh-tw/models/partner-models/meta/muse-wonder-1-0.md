---
title: "Muse Wonder 1.0"
original_title: "Muse Wonder 1.0"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta/muse-wonder-1-0"
lastmod: "2026-11-20T00:25:16+00:00"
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

Meta 的 Muse Wonder 是為複雜軟體工程與長時間執行的代理工作打造的高能力推理模型。在多步驟程式編寫、自主代理與電腦使用工作流程中，它能規劃任務、委派給子代理、平行呼叫工具，並從錯誤中復原。它接受文字與圖片輸入，具備 1M token 的上下文視窗。

在全域 `/locations/global/publishers/meta/v1/responses` 端點上的請求，須在 `model` 欄位中傳入不帶前綴的模型 ID `muse-wonder-1.0`。請求範例請參閱[使用 Meta 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models)。


[在 Model Garden 中查看模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/muse-wonder-1.0)

| 模型 ID | `meta/muse-wonder-1.0` ||
| 發布階段 | Preview ||
| 支援的輸入與輸出 | - 輸入：文字、圖片 - 輸出：文字 ||
| token 上限 | - 輸入 token 上限：1,048,576 ||
| 功能 | - 支援 - [Responses API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - 不支援 - [Chat Completions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models) Preview feature - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt) Preview feature ||
| 使用類型 | - 支援 - [標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) Preview feature - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) Preview feature - 不支援 - [佈建輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) Preview feature ||
| 版本 | - `meta/muse-wonder-1.0` - **發布階段：** Preview - **發布日期：** 2026 年 11 月 9 日 ||
| 支援的區域 |
| 支援的區域 |
|---|---|
| 模型供應情形 | - 全域 - `global endpoint` |

## 推論參數與限制

傳送請求時，請留意以下推論參數與限制：

- **推理強度：** 將 `reasoning.effort` 設為 `minimal`、`low`、`medium`、`high` 或 `xhigh`。`max` 在 Google Cloud 上無法使用，且不支援 `none`。各強度等級的價格相同。
- **推理輸出：** 不回傳推理摘要。推理內容僅以加密形式回傳，供多輪重播使用。
- **工具呼叫：** 支援內建工具呼叫與平行工具呼叫。`tool_choice` 僅支援 `auto`（不支援 `none`、`required` 與具名函式選項）。
- **建議取樣設定：** `temperature` 為 `1.0`、`top_p` 為 `1.0`（`top_k` 停用）。
- **已知限制：** 不支援音訊、影片與 PDF 輸入、聊天補全，以及有狀態的回應儲存（`store: true`）。此模型的視覺與空間推理能力有限，尤其是 3D 任務。完整功能清單請參閱本頁前面的表格。
- **使用限制：** Muse Wonder 不適用於 18 歲以下的個人。

## 後續步驟

- 使用[使用 Meta 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/meta.md.txt#use-meta-models)傳送請求。
- 在 [Google Cloud Marketplace 上查看 Muse Wonder](https://console.cloud.google.com/marketplace/product/meta/muse-wonder-1-0)。
- 閱讀 [Muse Wonder 模型資訊卡](https://research.meta.ai/static/muse-wonder-model-card)，並瀏覽 [Meta Model API 文件](https://dev.meta.ai/docs)。
- 請查閱 [Meta Model API 服務條款](https://dev.meta.ai/legal/terms-of-service)與[可接受使用政策](https://dev.meta.ai/legal/acceptable-use-policy)，這些條款與 Google Cloud Marketplace 服務條款併同適用。
