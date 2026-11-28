---
title: "錯誤代碼 429"
original_title: "Error Code 429"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429"
lastmod: "2026-11-20T00:25:09+00:00"
---

如果您的請求數量超過分配給處理請求的容量，系統會傳回錯誤代碼 `429`。下表顯示每種配額架構產生的錯誤訊息：

| 配額架構 | 訊息 |
|---|---|
| 隨用隨付 | `Resource exhausted, please try again later.` |
| Provisioned Throughput | `Too many requests. Exceeded the Provisioned Throughput.` |

透過 Provisioned Throughput 訂閱，您可以為特定的生成式 AI 模型保留一定量的輸送量。如果您沒有 Provisioned Throughput 訂閱，且資源無法供您的應用程式使用，系統會傳回錯誤代碼 `429`。雖然您沒有保留容量，仍可再次嘗試您的請求。不過，如您的[服務等級協議（SLA）](https://cloud.google.com/vertex-ai/generative-ai/sla)所述，該請求不會計入您的錯誤率。

對於已購買 Provisioned Throughput 的專案，Gemini Enterprise Agent Platform 會測量專案的輸送量，並為專案的實際使用保留所購買的輸送量。

對於標準 Provisioned Throughput，當您的使用量低於所購買的數量時，原本可能傳回 `429` 的錯誤會改以 `5XX` 傳回，並計入 SLA 錯誤率。對於 Single Zone Provisioned Throughput，當您的使用量低於所購買的數量時，與容量相關的 `429` 錯誤會視為 `5XX`，但不計入 SLA 錯誤率。當您超過所購買的數量時，額外的請求會以隨用隨付方式依需求處理。

## 隨用隨付

在隨用隨付配額架構下，您可以透過下列方式解決 `429` 錯誤：

- 盡可能使用[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)，而非區域端點。
- 使用截斷式指數退避，實作[重試策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy.md.txt)。
- 如果您的模型使用配額，您可以提交配額調升請求（QIR）。如果您的模型使用[標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)，平滑化流量並減少大幅尖峰將有所幫助。
- 如果您的專案使用量急遽增加，您可能會因加速限制而遇到 `429` 錯誤。為避免觸及加速限制，請逐步增加流量，並維持一致的使用模式。
- 訂閱 Provisioned Throughput，以獲得更一致的服務水準。如需更多資訊，請參閱 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
- 如要查看哪些秒數與哪些模型收到 `429` 錯誤，請開啟[推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)，並執行[錯誤率查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-errors)。

## Provisioned Throughput

如要修正 Provisioned Throughput 產生的 429 錯誤，請執行下列操作：

- 使用[預設行為範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput#default)，該範例不會在預測請求中設定標頭。任何超額部分都會依需求處理，並以隨用隨付方式計費。
- 增加 Provisioned Throughput 訂閱中的 GSU 數量。
- 如要查看哪些秒數與哪些模型收到 `429` 錯誤，請開啟[推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)，並執行[錯誤率查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-errors)。如要查看哪些請求發生溢出，請執行[每分鐘溢出查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-spillover)。

## 後續步驟

- 如要進一步瞭解標準隨用隨付，請參閱[標準隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。
- 如要進一步瞭解 Provisioned Throughput，請參閱 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
- 如要瞭解 Agent Platform 上生成式 AI 的配額與限制，請參閱[配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。
- 如要進一步瞭解 Google Cloud 配額與系統限制，請參閱 [Cloud Quotas 文件](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。
