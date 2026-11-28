---
title: "批次推論"
original_title: "Batch Inference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/batch-inference"
lastmod: "2026-09-16T08:01:03+00:00"
---

> [!NOTE]
> 如要查看批次推論的使用範例，
> 請在下列任一環境中執行「Intro to Batch Predictions with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

透過批次推論，為您的大規模資料處理需求取得非同步、高輸送量且具成本效益的推論。本指南將帶您瞭解批次推論的價值、運作方式、限制，以及取得最佳結果的最佳做法。

## 為什麼要使用批次推論？

在許多真實情境中，您不需要語言模型立即回應。相反地，您可能有一大批提示詞資料集，需要高效率且經濟實惠地處理。這正是批次推論的優勢所在。

**主要優點包括：**

- **成本效益：** 與即時推論相比，批次處理的費率享有 50% 折扣，非常適合大規模、非緊急的任務。Gemini 2.5 Pro、Gemini 2.5 Flash 與 Gemini 2.5 Flash-Lite 預設啟用隱含快取。與標準輸入 token 相比，隱含快取可讓快取的 token 享有 90% 折扣。不過，快取折扣與批次折扣不會疊加。90% 的快取命中折扣優先於批次折扣。
- **高費率限制：** 在單一批次中處理數十萬個請求，其費率限制高於即時 Gemini API。
- **簡化的工作流程：** 您不必管理由個別即時請求組成的複雜管線，只要提交單一批次工作，待處理完成後再擷取結果即可。服務會處理格式驗證、將請求平行化以便同時處理，並自動重試，力求在 **24 小時**周轉時間內達到高完成率。

批次推論針對下列**大規模處理任務**進行了最佳化：

- **內容生成：** 大量生成產品說明、社群媒體貼文或其他創意文字。
- **資料註記與分類：** 將使用者評論分類、將文件歸類，或對大量文字語料進行情感分析。
- **離線分析：** 摘要文章、從報告中擷取關鍵資訊，或大規模翻譯文件。

## 全域端點模型支援

批次推論支援將[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#global-endpoint)用於基礎 Gemini 模型，但不支援將全域端點用於微調後的 Gemini 模型。

全域端點可從您所用模型支援的任一區域提供您的請求，有助於提升整體可用性。請注意，它不支援資料落地需求。如果您有資料落地需求，請使用區域端點。

## 配額與限制

批次推論雖然強大，但請務必留意下列限制。

- **配額**：您的使用量沒有預先定義的配額限制。相反地，批次服務提供一個龐大的共用資源池，依資源可用性與所有該模型客戶的即時需求動態分配。當有更多客戶處於活躍狀態並使我們的容量飽和時，您的批次請求可能需要排隊等待容量。
- **排隊時間**：當我們的服務流量繁忙時，您的批次工作會排隊等待容量。工作在佇列中最長保留 72 小時，之後即會過期。
- **請求限制**：單一批次工作最多可包含 200,000 個請求。如果您使用 Cloud Storage 作為輸入，另有 1GB 的檔案大小限制。
- **處理時間**：批次工作以非同步方式處理，並非為即時應用程式而設計。大多數工作會在開始執行後 24 小時內完成（不含排隊時間）。24 小時後，未完成的工作將被取消，您只需為已完成的請求付費。
- **已取消的工作**：您可以隨時取消批次推論工作。取消工作時，任何剩餘的工作都會取消，任何已完成的工作都會傳回。您只需為已完成的工作付費。
- **不支援的功能** ：批次推論不支援[明確快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview#explicit-caching)或 [RAG](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) 批次推論隱含快取不支援 Gemini 2.0 Flash 或 Gemini 2.0 Flash-Lite。
- **圖片輸出**：批次推論僅限於預設的 1K 解析度。不支援 2K 與 4K 輸出。

> [!NOTE]
> **注意：** 批次推論不是[涵蓋服務](https://cloud.google.com/vertex-ai/sla)，且不在任何服務等級協議（SLA）的服務等級目標（SLO）涵蓋範圍內。

## 最佳做法

為充分發揮 Gemini 批次推論的效益，我們建議下列最佳做法：

- **合併工作：** 為最大化輸送量，請在系統限制內將較小的工作合併為一個大型工作。例如，提交一個包含 200,000 個請求的批次工作，其輸送量會優於 1000 個各含 200 個請求的工作。
- **監控工作狀態：** 您可以使用 API、SDK 或 UI 監控工作進度。如需更多資訊，請參閱[監控工作狀態](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/batch-prediction-from-cloud-storage#monitor)。如果工作失敗，請查看錯誤訊息以診斷並排解問題。
- **最佳化成本：** 對於任何不需要立即回應的任務，充分利用批次處理帶來的成本節省。

## 後續步驟

- [使用 Cloud Storage 建立批次工作](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/batch-prediction-from-cloud-storage)
- [使用 BigQuery 建立批次工作](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/batch-prediction-from-bigquery)
- 在 [Gemini 模型微調總覽](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/tune-gemini-overview)中瞭解如何微調 Gemini 模型
- 進一步瞭解 [Batch prediction API](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/batch-prediction-api)。
