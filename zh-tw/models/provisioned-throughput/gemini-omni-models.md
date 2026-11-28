---
title: "Gemini Omni 模型"
original_title: "Gemini Omni Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/gemini-omni-models"
lastmod: "2026-11-20T00:25:09+00:00"
---

本節說明 Provisioned Throughput 如何適用於
Gemini Omni 模型，包括配額強制執行行為與生成式 AI 規模單位（GSU）的最低
購買增量。

對於 [Gemini Omni 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)，
[配額強制執行
時間窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput#pt-quota-enforcement-period)
會依您為該模型購買的 GSU 數量而有所不同，且可能
變更。以下各節列出不同 GSU
規模的配額強制執行時間窗。

## Gemini Omni 模型：配額強制執行時間窗

以下為 Gemini Omni 模型在不同 GSU 規模下的配額強制執行時間窗：

- 1-9 GSUs：2,000 秒
- 10-19 GSUs：200 秒
- 20-39 GSUs：100 秒
- 40-66 GSUs：50 秒
- 67+ GSUs：30 秒

所列數值與請求延遲無關。處理您請求所需的時間，與配額強制執行時間窗並不相同。

在 GSU 數量較少時，強制執行時間窗較長，以確保較小的
請求能在時間窗內成功處理。隨著模型的 GSU 數量增加，
處理請求便不需要那麼長的時間窗。如果您需要透過 Provisioned Throughput 更頻繁地處理 Gemini Omni 模型的輸出
，請增加購買的 GSU 數量，
並查看對應的強制執行時間窗。

舉例來說，假設您購買了 1 GSU 的
Omni 1.2 Flash，用於需要
產生單一 10 秒 1080p 影片的工作負載。在這種情況下，您通常可以
在 60 秒內產生這部影片，且流量會以
Provisioned Throughput 處理。不過，如果您想再產生另一部
相同長度的影片，您必須等到配額強制執行時間窗結束（1 GSU 為 2,000
秒）。這個強制執行時間窗的時間，是由
Gemini Enterprise Agent Platform 的時鐘時間決定，而不是請求發出的時間。強制執行
時間窗取決於後端演算法，且可能變更。

發出請求時，請設定
[duration 與 resolution API 參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/interactions-api.md.txt#Resource:ResponseFormat)
。提供這些參數時，Provisioned Throughput 可以提供
更準確的體驗。如果未提供這些參數，
Provisioned Throughput 的請求大小估算會假設預設的
長度與解析度，這可能導致過早且可避免地溢流至
隨用隨付，並降低您所購買的
Provisioned Throughput 的利用率。

## 估算 GSU 需求

請使用 [Provisioned Throughput
頁面](https://console.cloud.google.com/agent-platform/provisioned-throughput/price-estimate)上的估算工具，
估算您的工作負載所需的 GSU 數量。此工具需要您
輸入特定頻率時間窗內的總輸入 tokens 與輸出 tokens 估算值。如要瞭解使用估算工具的更多資訊，請參閱
[下標準 Provisioned Throughput
訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)。

如要估算 token 數量，請使用下列方法：

- **輸入文字 tokens**：使用 SDK tokenizer 或 [countTokens
  API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count)。
- **其他模態的輸入 tokens**：使用依[定價頁面](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#gemini-omni)假設所做的估算。
- **現有工作負載**：加總特定時間窗內產生的回應的 token 使用量。

舉例來說，假設某個工作負載每 30 秒產生五部 10 秒 720p 影片與
五部 10 秒 1080p 影片（共 10 個請求）。假設每個
請求有 20 個輸入文字 tokens、一張圖片（1,120 tokens），以及 100 個回應
思考 tokens。GSU 估算工具的輸入如下：

- **頻率**：30s
- **總輸入文字 tokens**：20 × 10（請求）= 200
- **總圖片 tokens**：1,120 × 10（請求）= 11,200
- **總輸出推理 tokens**：100 × 10（請求）= 1,000
- **總輸出影片 tokens**：10s（長度）× 5,792（tokens/s）× 5 部影片（720p）+ 10s（長度）× 8,688（tokens/s）× 5 部影片（1080p）= 724,000
- **估算 GSUs**：283（`gemini-omni-1.2-flash`）或 434（`gemini-omni-1.1-flash-preview`）

## 高解析度與長時長情境

單一大型請求無法跨兩個強制執行時間窗拆分。如果某個
請求所需的量超過您的強制執行時間窗所能容納的量，它每次都會以
PayGo 提供服務，無論您發送的頻率多低，
也無論後續時間窗中可能存在多少未使用的 Provisioned Throughput 配額。

### Gemini Omni

對於 `gemini-omni-1.2-flash`，這只影響 10 秒或更長的 4K
影片。在 360p、720p 與 1080p 下，每種受支援的
長度（最長 15 秒）在任何購買規模下都能容納於單一時間窗內，
9 秒或更短的 4K 影片亦然（假設典型的輸入與
推理 tokens 少於 118k tokens）。

如果您產生 10 秒或更長的 4K 影片，請將
估算工具的結果與下表比較，並訂購
兩者中較大的數字：

| 最長 4K 影片 | 1-9 GSUs | 10-19 GSUs | 20-39 GSUs | 40-66 GSUs | 67+ GSUs |
|---|---|---|---|---|---|
| 10 秒 | 2 | 11 | 22 | 43 | 71 |
| 11 秒 | 2 | 12 | 24 | 47 | 78 |
| 12 秒 | 2 | 13 | 26 | 51 | 85 |
| 13 秒 | 2 | 14 | 28 | 55 | 92 |
| 14 秒 | 2 | 15 | 30 | 59 | 98 |
| 15 秒 | 2 | 16 | 32 | 63 | 105 |

請讀取與您估算的 GSU 數量相符的欄位。舉例來說，假設
您每 2,000 秒產生六部 15 秒 4K 影片。估算工具
回傳 10 GSUs，足以應付平均吞吐量。不過，在
10 GSUs 時，強制執行時間窗為 200 秒，而您的
15 秒影片沒有一部能容納於單一時間窗內。將六個請求
拉開間隔並不能解決這個問題。若要成功處理這些
請求且不溢流至 PayGo，請訂購 16 GSUs。

這些數字假設典型的提示詞與推理 tokens，例如
文字或圖片提示詞，或最長 10 秒待編輯的影片（如果在 40+ GSUs 下編輯 15 秒的輸入影片，請在 40-66 GSUs 與 67+
GSUs 欄位各加 1 GSU）。

### Gemini Omni

對於 `gemini-omni-1.1-flash-preview`，這只
影響 7 秒或更長的 4K 影片。在 360p、720p 與 1080p 下，每種
受支援的長度在任何購買規模下都能容納於單一時間窗內，6 秒或更短的 4K
影片亦然（假設典型的輸入與推理
tokens 少於 88k tokens）。

如果您產生 7 秒或更長的 4K 影片，請將
估算工具的結果與下表比較，並訂購
兩者中較大的數字：

| 最長 4K 影片 | 1-9 GSUs | 10-19 GSUs | 20-39 GSUs | 40-66 GSUs | 67+ GSUs |
|---|---|---|---|---|---|
| 7 秒 | 2 | 12 | 23 | 46 | 76 |
| 8 秒 | 2 | 13 | 26 | 52 | 87 |
| 9 秒 | 2 | 15 | 29 | 58 | 97 |
| 10 秒 | 2 | 17 | 33 | 65 | 107 |

請讀取與您估算的 GSU 數量相符的欄位。舉例來說，假設
您每 2,000 秒產生六部 10 秒 4K 影片。估算工具
回傳 10 GSUs，足以應付平均吞吐量。不過，在
10 GSUs 時，強制執行時間窗為 200 秒，而您的
10 秒影片沒有一部能容納於單一時間窗內。將六個請求
拉開間隔並不能解決這個問題。若要成功處理這些
請求且不溢流至 PayGo，請訂購 17 GSUs。

這些數字假設典型的提示詞與推理 tokens，例如
文字或圖片提示詞，或最長 10 秒待編輯的影片。

## 後續步驟

- [購買
  Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)
