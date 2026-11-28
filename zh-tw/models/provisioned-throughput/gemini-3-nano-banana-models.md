---
title: "Gemini 3 Nano Banana 模型"
original_title: "Gemini 3 Nano Banana Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/gemini-3-nano-banana-models"
lastmod: "2026-11-20T00:25:09+00:00"
---

本節說明 Provisioned Throughput 如何適用於
Gemini Image（又稱為 Nano Banana）模型，包括配額強制執行行為與 GSU 最低購買增量。

對於 [Gemini Image
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)，[配額強制執行
時間窗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput#pt-quota-enforcement-period)會依您為該模型購買的 GSU 數量而有所不同，且可能變更。以下各節列出不同 GSU
規模的配額強制執行時間窗。

## Gemini Nano Banana 2.1

以下為 Gemini Nano Banana 2.1 在不同 GSU 規模下的配額強制執行時間窗：

- 1 GSU：615 秒
- 2 GSUs：310 秒
- 3 GSUs：205 秒
- 4 GSUs：155 秒
- 5 GSUs：125 秒
- 6 GSUs：105 秒
- 7-20 GSUs：100 秒
- 21-24 GSUs：30 秒
- 25-30 GSUs：25 秒
- 31-40 GSUs：20 秒
- 41-61 GSUs：15 秒
- 62-122 GSUs：10 秒
- 123+ GSUs：5 秒

## Gemini 3.1 Flash-Lite Image

以下為 Gemini 3.1 Flash-Lite Image 在不同 GSU 規模下的配額強制執行時間窗：

- 1 GSU：100 秒
- 2 GSUs：50 秒
- 3 GSUs：35 秒
- 4 GSUs：25 秒
- 5 GSUs：20 秒
- 6-12 GSUs：15 秒
- 13-24 GSUs：10 秒
- 25+ GSUs：5 秒

## Gemini 3 Pro Image

以下為 Gemini 3 Pro Image 在不同 GSU 規模下的配額強制執行時間窗：

- 1 GSU：1,230 秒
- 2 GSUs：615 秒
- 3 GSUs：410 秒
- 4 GSUs：310 秒
- 5 GSUs：245 秒
- 6 GSUs：205 秒
- 7-12 GSUs：175 秒
- 13-24 GSUs：100 秒
- 25-30 GSUs：50 秒
- 31-40 GSUs：40 秒
- 41-61 GSUs：30 秒
- 62-122 GSUs：20 秒
- 123-244 GSUs：10 秒
- 245+ GSUs：5 秒

## Gemini 3.1 Flash Image

以下為 Gemini 3.1 Flash Image 在不同 GSU 規模下的配額強制執行時間窗：

- 1 GSU：435 秒
- 2 GSUs：220 秒
- 3 GSUs：145 秒
- 4 GSUs：110 秒
- 5-14 GSUs：100 秒
- 15-17 GSUs：30 秒
- 18-21 GSUs：25 秒
- 22-28 GSUs：20 秒
- 29-42 GSUs：15 秒
- 43-99 GSUs：10 秒
- 100+ GSUs：5 秒

## Gemini 2.5 Flash Image

以下為 Gemini 2.5 Flash Image 在不同 GSU 規模下的配額強制執行時間窗：

- 1 GSU：120 秒
- 2 GSUs：60 秒
- 3 GSUs：40 秒
- 4-693 GSUs：30 秒
- 694+ GSUs：5 秒

所列數值與請求延遲無關。處理您請求所需的時間，與配額強制執行時間窗並不相同。

在 GSU 數量較少時，強制執行時間窗較長，以確保較小的
請求能在時間窗內成功處理。隨著模型的 GSU 數量增加，
處理請求便不需要那麼長的時間窗。若要透過
Provisioned Throughput 更頻繁地處理 Gemini Image 模型的輸出，請增加購買的 GSU 數量，
並查看對應的強制執行時間窗。

舉例來說，假設您購買了 1 GSU 的
Gemini Nano Banana 2.1，且工作負載需要產生
一張 4K 解析度的單一圖片。在這種情況下，您通常可以在數秒內產生這張
單一圖片，且流量會以
Provisioned Throughput 處理。不過，若要再產生另一張
相同大小的圖片，您必須等到配額強制執行時間窗結束（1 GSU 為 615 秒
）。這個強制執行時間窗的時間，是由
Gemini Enterprise Agent Platform 的時鐘時間決定，而不是請求發出的時間。

請使用 [Provisioned Throughput
頁面](https://console.cloud.google.com/agent-platform/provisioned-throughput/price-estimate)上的估算工具，
估算您的工作負載所需的 GSU 數量。如要瞭解使用估算工具的更多資訊，請參閱[購買
Provisioned Throughput
訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)。

## 後續步驟

如要瞭解更多資訊，請參閱下列內容：

- [購買標準
  Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput#place-an-order)
