---
title: "持續性資源總覽"
original_title: "Persistent resource overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-overview"
lastmod: "2026-11-20T00:25:09+00:00"
---
Gemini Enterprise Agent Platform 持續性資源是可長期執行的叢集，可用來
執行無伺服器訓練工作。訓練工作
完成後，
持續性資源仍可繼續用來執行其他訓練工作，直到您
將其刪除為止。您可以使用持續性資源來確保運算資源可用性，並縮短運算資源建立時
所需的作業啟動時間。持續性資源支援無伺服器訓練工作支援的所有 VM 與 GPU。
本頁說明何時使用
持續性資源，並提供計費與配額相關資訊。

## 何時使用持續性資源

建議您在下列情境中使用持續性資源：

- 您想為重要的機器學習工作負載確保容量可用性，或在尖峰季節確保容量可用性。與自訂工作不同，自訂工作完成後訓練服務會釋出資源，而持續性資源會持續可用，直到遭到刪除為止。
- 您多次提交相同的工作，且在同一個持續性資源上執行這些工作時，可受惠於資料與映像檔快取。
- 您執行許多生命週期短暫的訓練工作，而實際訓練時間比工作啟動時間短。

如要進一步瞭解何時使用持續性資源及其原因，請參閱網誌文章
[為 Gemini Enterprise Agent Platform 訓練帶來容量保證與更快的啟動時間](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-persistent-resources-and-capacity-assurance)。

## 計費詳細資訊

無論持續性資源上是否有工作正在執行，只要持續性資源處於執行中狀態，
系統就會針對整個持續期間向您收費。針對持續性資源集區中的每個執行個體，系統會按
核心小時計費。在持續性資源上執行的所有工作不會另外收費。
系統僅針對持續性資源向您收費。

如果您為持續性資源設定自動調整資源配置，系統只會針對已佈建的執行個體收費。舉例來說，如果 `min-replica-count` 設為 `4`，
系統一律會佈建 `4` 個執行個體，這是您須支付的最低金額。當工作負載增加時，資源集區可能會擴充至 `6` 個
以因應增加的需求。此時，系統會針對 `6` 個已佈建的執行個體向您收費，
直到資源集區再次縮減為止。如要避免為閒置節點付費，
請為持續性資源使用自動調整資源配置，或在不再需要時將其刪除。如要進一步瞭解定價，請參閱 Gemini Enterprise Agent Platform 定價頁面中的[自訂訓練模型](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#custom-trained_models)
一節。

## 配額

持續性資源會使用您的訓練配額，因此請確認您有足夠的
配額可建立持續性資源。如要進一步瞭解配額，請參閱[訓練配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#training)。

## 後續步驟

- [建立及使用持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-create.md.txt)。
- [在持續性資源上執行訓練工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-train.md.txt)。
- [取得持續性資源的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-get.md.txt)。
- [重新啟動持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-reboot.md.txt)。
- [刪除持續性資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/persistent-resource-delete.md.txt).
