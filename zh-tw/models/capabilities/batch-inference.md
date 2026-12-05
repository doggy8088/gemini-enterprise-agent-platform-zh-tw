---
title: "批次推論"
original_title: "Batch Inference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference"
lastmod: "2026-12-04T06:09:00+00:00"
---

> [!NOTE]
> 如需查看使用批次推論的範例，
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
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/batch-prediction/intro_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/batch-prediction/intro_batch_prediction.ipynb)

透過 Gemini 的批次推論（舊稱批次預測），您可以為大規模資料處理需求取得非同步、高輸送量且具成本效益的推論。
本指南將帶您瞭解批次推論的價值、運作方式、
其限制，以及取得最佳結果的最佳做法。

## 為什麼要使用批次推論？

在許多實際情境中，您不需要語言模型立即回應。相反地，您可能有一大批提示詞資料集，需要
以有效率且負擔得起的方式處理。這正是批次推論大顯身手之處。

**主要優點包括：**

- **成本效益：** 與即時推論相比，批次處理提供 50% 的折扣費率，
  非常適合大規模、非急迫的
  任務。
  Gemini 2.5 及後續模型預設啟用[隱含快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#implicit-caching)，
  與標準輸入 token 相比，快取輸入 token 可享
  90% 折扣：

  - **Gemini 3 及後續模型**：對於支援的模型，快取與批次折扣可疊加，與標準輸入 token 相比，快取輸入 token 總計可享 95% 折扣。
  - **Gemini 2.5 模型**：快取與批次折扣不可疊加。90% 的快取命中折扣優先於批次折扣。

  如需各模型的費率，請參閱
  [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/model-garden/pricing)。
- **高頻率限制**：在單一批次中處理數十萬個請求，
  頻率限制高於即時 Gemini API。

- **簡化的工作流程**：您無需管理由個別即時請求組成的複雜管線，
  只需提交單一批次工作，待處理完成後擷取結果即可。服務會處理格式驗證、
  將請求平行化以便同時處理，並自動重試，
  力求在 **24 小時**的周轉時間內達到高完成率。

批次推論針對以下**大規模處理任務**進行了最佳化：

- **內容生成：** 大量生成產品說明、社群媒體貼文或其他創意文字。
- **資料標註與分類：** 分類使用者評論、將文件歸類，或對大量文字語料進行情感分析。
- **離線分析：** 大規模摘要文章、從報告中擷取關鍵資訊，或翻譯文件。
- **嵌入生成：** 為大量文件語料生成向量嵌入，以支援語意搜尋、擷取與叢集工作負載。

## 支援批次推論的 Gemini 模型

下列基礎與微調後的 Gemini 模型支援批次推論：

> [!NOTE]
> **注意：** 微調後的 Gemini 3 及後續模型不支援批次推論。

#### 點按以展開支援的模型

- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) 預覽版
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) 預覽版
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

<br />

## 支援批次推論的嵌入模型

批次推論也可用於嵌入模型：

- **Gemini 嵌入模型**（預覽版）：`gemini-embedding-001` 與 `gemini-embedding-2`。每個批次工作最多支援 1,000,000 列，每個專案在佇列中最多支援 10,000 個並行的批次工作。
- **舊版文字嵌入模型**：所有穩定版本，包括 `text-embedding-004`、`text-embedding-005` 與 `text-multilingual-embedding-002`。每個請求最多可包含 30,000 個提示詞。

嵌入批次工作使用的輸入與輸出架構與
Gemini 文字生成批次工作不同，且[配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt#quotas-and-limits)中的請求限制不適用於嵌入批次工作。如需必要的
JSONL 架構、各模型的設定選項與範例，請參閱
[取得批次嵌入推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings.md.txt)。

## 全域端點模型支援

批次推論支援為基礎 Gemini 模型使用
[全域端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#global-endpoint)。
但不支援為微調後的 Gemini 模型使用全域端點。

全域端點會從您所用模型支援的任一區域提供您的請求，
有助於提升整體可用性。請注意，它
不支援資料落地要求。如果您有資料落地
要求，請使用區域端點。

## 配額與限制

批次推論雖然強大，但請務必留意下列
限制。

- **配額**：您的用量沒有預先定義的配額限制。批次服務提供一個龐大的共用資源池，會依據資源可用性與該模型所有客戶的即時需求動態分配。當活躍客戶較多且我們的容量飽和時，您的批次請求可能需要排隊等待容量。
- **佇列時間**：當我們的服務流量繁忙時，您的批次工作將排隊等待容量。工作在佇列中最長保留 72 小時，之後即到期。
- **請求限制**：單一批次工作最多可包含 200,000 個請求。如果您使用 Cloud Storage 作為輸入，另有 1GB 的檔案大小限制。嵌入模型的請求限制不同。詳情請參閱[支援批次推論的嵌入模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt#embedding-models-that-support-batch-inference)。
- **處理時間**：批次工作以非同步方式處理，並非為即時應用程式而設計。大多數工作在開始執行後 24 小時內完成（不含佇列時間）。24 小時後，未完成的工作將被取消，您只需為已完成的請求付費。
- **已取消的工作**：您可以隨時取消批次推論工作。取消工作時，所有剩餘工作都會被取消，已完成的工作則會回傳。您只需為已完成的工作付費。
- **不支援的功能**：批次推論不支援 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)、[明確快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt#explicit-caching) 或 [RAG](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。Gemini 2.0 Flash 與 Gemini 2.0 Flash-Lite 不支援批次推論隱含快取。
- **圖片輸出**：批次推論僅限預設的 1K 解析度。不支援 2K 與 4K 輸出。

> [!NOTE]
> **注意：** 批次推論不是[涵蓋服務](https://cloud.google.com/vertex-ai/sla)，且不在任何服務水準協議（SLA）的服務水準目標（SLO）範圍內。

## 最佳做法

若要充分發揮 Gemini 批次推論的效益，建議您採用下列
最佳做法：

- **合併工作：** 在系統限制內，將較小的工作合併為一個大型工作，以最大化輸送量。例如，提交一個包含 200,000 個請求的批次工作，輸送量優於提交 1,000 個各含 200 個請求的工作。請避免請求數少於 1,000 的工作，因為每個工作的固定額外負擔會占去大部分執行時間。
- **為佇列周轉時間做好規劃：** 將大量工作排入佇列不會讓個別工作執行變慢，但會增加完成全部工作所需的總時間。若要更快完成工作負載，請將請求合併為數量較少、規模較大的批次工作。
- **監控工作狀態：** 您可以使用 API、SDK 或 UI 監控工作進度。詳情請參閱[監控工作狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-cloud-storage.md.txt#monitor)。如果工作失敗，請查看錯誤訊息以診斷並排解問題。
- **最佳化成本：** 對於不需要立即回應的任務，充分利用批次處理帶來的成本節省。

## 後續步驟

- [使用 Cloud Storage 建立批次工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-cloud-storage.md.txt)
- [使用 BigQuery 建立批次工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery.md.txt)
- [取得批次嵌入推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings.md.txt)