---
title: "Veo 模型"
original_title: "Veo Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/veo-models"
lastmod: "2026-11-20T00:25:16+00:00"
---

本節說明 Provisioned Throughput 如何適用於 Veo 模型，包括配額強制執行行為與 GSU 最小購買增量。

對於 Veo 模型，[配額強制執行期間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#pt-quota-enforcement-period)會依您為該模型購買的 GSU 數量而異，且可能有所變更。不同 GSU 規模的配額強制執行期間如下：

- 1-9 GSUs: 2000 seconds

- 10-19 GSUs: 400 seconds

- 20-39 GSUs: 200 seconds

- 40-66 GSUs: 100 seconds

- 67 or more GSUs: 60 seconds

請注意，這與請求延遲無關。處理請求所需的時間與配額強制執行期間並不相同。

舉例來說，如果您的工作負載需要在 Veo 模型上產生一段四秒的影片，而您購買了 1 GSU，您可以在幾分鐘內產生該影片。不過，由於 1 GSU 的強制執行視窗為 2000 秒，在該期間結束之前，您無法再產生相同大小的影片。請注意，這是以 Gemini Enterprise Agent Platform 的時鐘時間為準，與您提出請求的時間無關。建議您使用 Provisioned Throughput 頁面上的估算工具，估算工作負載所需的 GSU 數量。如要進一步瞭解如何使用估算工具，請參閱[購買 Provisioned Throughput 訂單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt#place-an-order)。這些較大的強制執行視窗可確保您的請求在特定時間內獲得處理。如果您需要更頻繁地在 Veo 模型上處理輸出，就必須購買足夠的 GSU，並查看對應的強制執行視窗。

## 後續步驟

- [購買標準 Provisioned Throughput。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt)
