---
title: "Llama 4 Scout"
original_title: "Llama 4 Scout"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout"
lastmod: "2026-11-20T00:25:09+00:00"
---

Llama 4 Scout 17B-16E 是一個高效率的 Mixture-of-Experts（MoE）模型，在 1090 億個總參數中具有 170 億個啟用參數與 16 位專家。

Llama 4 Scout 17B-16E 適用於長上下文中的檢索工作，以及需要對大量資訊進行推理的工作，例如摘要多份大型文件、分析大量使用者互動記錄以進行個人化，以及對大型程式碼庫進行推理。

## 託管 API（MaaS）規格


[Try in Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=llama-4-scout-17b-16e-instruct-maas)


[View model card in Model Garden](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-4-maverick-17b-128e-instruct-maas)

| Model ID | `llama-4-scout-17b-16e-instruct-maas` ||
| 推出階段 | GA ||
| 支援的輸入與輸出 | - 輸入：文字、程式碼、圖片 - 輸出：文字 ||
| 功能 | - 支援 - [批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/batch-prediction.md.txt) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/function-calling.md.txt) - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output.md.txt) - 不支援 - [Llama Guard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama.md.txt) ||
| 使用類型 | - 支援 - [標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 - [固定配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) ||
| 知識截止日期 | August 2024 ||
| 版本 | - `llama-4-scout-17b-16e-instruct-maas` - **發布階段：** GA - **發布日期：** April 29, 2025 ||
| 支援的區域 |
| 支援的區域 |
| 支援的區域 |
|---|---|---|
| 模型可用性 | - 美國 - `us-east5` |
| ML 處理 | - 美國 - `Multi-region` |

## 部署為自行部署模型

若要自行部署這個模型，請在 Model Garden 主控台前往 [Llama 4 Scout 17B-16E 模型資訊卡](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama4)，然後按一下 **Deploy model**。從 Model Garden 自行部署時，您可以從下列模型變體中選擇：

- `llama-4-scout-17b-16e`：預訓練模型。

- `llama-4-scout-17b-16e-instruct`：指令微調模型。

如需部署與使用合作夥伴模型的詳細資訊，請參閱[部署合作夥伴模型並提出預測請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models#deploy_a_partner_model_and_make_prediction_requests)。

## 注意事項

使用 Llama 4 Scout 17B-16E 時，請留意下列事項：

- 託管的 MaaS 端點（`llama-4-scout-17b-16e-instruct-maas`）以固定的 FP8 精度提供指令微調模型。您無法變更託管端點的量化格式；若要部署自訂或預訓練變體，請從 Model Garden [自行部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-scout.md.txt#self-deploy)。

- 每個請求最多可包含三張圖像。

- 與早期的 Llama 版本不同，MaaS 端點不使用 Llama Guard。若要使用 Llama Guard，請從 Model Garden 部署 Llama Guard，然後將提示詞與回應傳送至該端點。與 Llama 4 相比，Llama Guard 的上下文視窗較小（128,000 個 token），且僅接受在提示詞開頭包含單張圖像的請求。
