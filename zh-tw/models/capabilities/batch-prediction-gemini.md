---
title: "使用 Gemini 進行批次預測"
original_title: "Batch Prediction with Gemini"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-gemini"
lastmod: "2026-05-28T17:28:32+00:00"
---

> [!NOTE]
> 如要查看批次推論的使用範例，
> 請在下列任一環境中執行「Intro to Batch Predictions with the Gemini API」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fbatch-prediction%2Fintro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在
> Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

透過 Gemini 的批次推論（前稱批次預測），您可以為
大規模資料處理需求取得非同步、高輸送量且具成本效益的推論。
本指南將帶您瞭解批次推論的價值、運作方式、
限制，以及獲得最佳結果的最佳做法。

## 為什麼使用批次推論？

在許多實際情境中，您不需要語言模型
立即回應。相反地，您可能有一大批提示詞資料集，需要
以高效率且經濟實惠的方式處理。這正是批次推論的優勢所在。

**主要優點包括：**

- **成本效益：**與即時推論相比，批次處理享有 50% 的折扣費率，非常適合大規模、非急迫的工作。Gemini 2.5 與 Gemini 3 模型預設啟用隱含快取。與標準輸入 token 相比，隱含快取可為已快取的 token 提供 90% 的折扣。不過，快取折扣與批次折扣不會疊加。90% 的快取命中折扣優先於批次折扣。
- **高費率限制**：在單一批次中處理數十萬個請求，費率限制高於即時 Gemini API。
- **簡化的工作流程** ：您不需要管理由個別即時請求組成的複雜管線，只要提交單一批次工作，待處理完成後再擷取結果即可。服務會處理格式驗證、將請求平行化以便同時處理，並自動重試，力求在 **24 小時**內完成並達到高完成率。

批次推論針對**大規模處理工作**進行了最佳化，例如：

- **內容生成：**大量生成產品說明、社群媒體貼文或其他創意文字。
- **資料標註與分類：**分類使用者評論、將文件分類，或對大量文字語料進行情感分析。
- **離線分析：**大規模摘要文章、從報告中擷取關鍵資訊，或翻譯文件。

## 支援批次推論的 Gemini 模型

下列基礎與微調 Gemini 模型支援批次推論：

- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image) preview
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro) preview
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash) preview
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image-preview) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro)
- [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite)

## 全域端點的模型支援

批次推論支援為基礎 Gemini 模型使用
[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations#global-endpoint)。
它不支援為微調 Gemini 模型使用全域端點。

全域端點會從您所用模型支援的任一區域提供您的請求，有助於提升整體可用性。請注意，它
不支援資料落地需求。如果您有資料落地
需求，請使用區域端點。

## 配額與限制

雖然批次推論功能強大，但請務必瞭解下列
限制。

- **配額**：您的用量沒有預先定義的配額限制。相反地，批次服務提供一個龐大的共用資源池，會依據資源可用性與所有該模型客戶的即時需求動態分配。當有更多客戶處於活躍狀態且我們的容量達到飽和時，您的批次請求可能會被排入佇列等待容量。
- **佇列時間**：當我們的服務流量過高時，您的批次工作會排入佇列等待容量。工作在過期之前，最多會在佇列中停留 72 小時。
- **請求限制**：單一批次工作最多可包含 200,000 個請求。如果您使用 Cloud Storage 做為輸入，還有 1GB 的檔案大小限制。
- **處理時間**：批次工作以非同步方式處理，不適合用於即時應用程式。大多數工作會在開始執行後 24 小時內完成（不含佇列時間）。24 小時後，未完成的工作會遭到取消，您只需為已完成的請求付費。
- **已取消的工作**：您可以隨時取消批次推論工作。取消工作時，任何剩餘工作都會遭到取消，任何已完成的工作則會傳回。您只需為已完成的工作付費。
- **不支援的功能** ：批次推論不支援 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput)、[明確快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview#explicit-caching) 或 [RAG](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)。Gemini 2.0 Flash 或 Gemini 2.0 Flash-Lite 不支援批次推論隱含快取。
- **圖片輸出**：批次推論僅限於預設的 1K 解析度。不支援 2K 與 4K 輸出。

> [!NOTE]
> **注意：**批次推論不是 [Covered Service](https://cloud.google.com/vertex-ai/sla)，且不在任何服務等級協議（SLA）的服務等級目標（SLO）涵蓋範圍內。

## 最佳做法

如要充分發揮 Gemini 批次推論的效益，我們建議採用下列
最佳做法：

- **合併工作：**在系統限制內，將較小的工作合併成一個大型工作，以最大化輸送量。舉例來說，提交一個包含 200,000 個請求的批次工作，其輸送量會優於提交 1000 個各含 200 個請求的工作。
- **監控工作狀態：**您可以使用 API、SDK 或 UI 監控工作進度。詳情請參閱[監控工作狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-cloud-storage#monitor)。如果工作失敗，請查看錯誤訊息以診斷並排解問題。
- **針對成本最佳化：**對於任何不需要立即回應的工作，充分利用批次處理帶來的成本節省。

## 後續步驟

- [使用 Cloud Storage 建立批次工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-cloud-storage)
- [使用 BigQuery 建立批次工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-prediction-from-bigquery)
