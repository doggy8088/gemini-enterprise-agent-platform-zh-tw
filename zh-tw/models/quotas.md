---
title: "配額"
original_title: "Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas"
lastmod: "2026-12-04T00:47:20+00:00"
---

本文件列出適用於 Agent Platform 上 Generative AI
模型的配額與系統限制。

- **配額**有預設值，但你通常可以申請調整。
- **系統限制**是固定值，無法變更。

Google Cloud 使用配額來協助維持公平性，並減少
資源用量與可用性出現尖峰的情況。配額會限制你的 Google Cloud 專案可以使用的
Google Cloud 資源量。配額
適用於多種資源類型，包括硬體、軟體與網路
元件。舉例來說，配額可以限制對某項服務的 API 呼叫次數、你的專案同時使用的負載平衡器數量，或
你可以建立的專案數量。配額能避免服務過載，保護 Google Cloud 使用者社群。配額也能
協助你管理自己的 Google Cloud 資源。

Cloud Quotas 系統會執行下列事項：

- 監控你對 Google Cloud 產品與服務的消耗量
- 限制你對這些資源的消耗量
- 提供[申請變更配額值](https://docs.cloud.google.com/docs/quotas/help/request_increase)與[自動調整配額](https://docs.cloud.google.com/docs/quotas/quota-adjuster.md.txt)的方式

在大多數情況下，當你嘗試消耗的資源量超過配額
允許的範圍時，系統會封鎖對該資源的存取，而你嘗試
執行的工作也會失敗。

配額通常套用在 Google Cloud 專案
層級。你在某個專案中使用資源，不會影響
你在另一個專案中的可用配額。在同一個 Google Cloud 專案內，配額
會由所有應用程式與 IP 位址共用。


如需更多資訊，請參閱
[Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。


Agent Platform 資源也有*系統限制*。
系統限制無法變更。

Gemini Enterprise Agent Platform 資源也有*限制*。系統限制
無法變更。

## 微調模型的配額

微調模型的推論與基礎模型共用相同配額。
微調模型推論沒有個別的配額。

## 嵌入限制

對 `gemini-embedding-001` 與 `gemini-embedding-2` 的請求受到全域配額限制。

| 基礎模型 | 配額 | 指標 |
|---|---|---|
| base_model: gemini-embedding | 100,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding | 100,000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 200,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 60,000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |

使用 `predict` API 對 `gemini-embedding-001` 發出的請求，也受到下列配額限制：

| 基礎模型 | 配額 | 指標 |
|---|---|---|
| base_model: N/A | 30,000 | `aiplatform.googleapis.com/online_prediction_requests` |

## Agent Runtime 配額

下列配額適用於特定專案在各區域的 [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime.md.txt)：

| 說明 | 配額 | 指標 |
|---|---|---|
| 每分鐘建立、刪除或更新 Agent Runtime 資源 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_write_requests` |
| 每分鐘建立、刪除或更新 Agent Runtime 工作階段 | 500 | `aiplatform.googleapis.com/session_write_requests` |
| 每分鐘取得、列出或擷取 Agent Runtime 工作階段 | 10000 | `aiplatform.googleapis.com/session_read_requests` |
| 每分鐘 `Query` 或 `StreamQuery` Agent Runtime | 90 | `aiplatform.googleapis.com/reasoning_engine_service_query_requests` |
| 每分鐘將事件附加到 Agent Runtime 工作階段 | 1000 | `aiplatform.googleapis.com/session_event_append_requests` |
| Agent Runtime 資源數量上限 | 100 | `aiplatform.googleapis.com/reasoning_engine_service_entities` |
| 每分鐘建立、刪除或更新 Agent Runtime 記憶體資源 | 100 | `aiplatform.googleapis.com/memory_bank_write_requests` |
| 每分鐘從 Agent Runtime Memory Bank 取得、列出或擷取 | 300 | `aiplatform.googleapis.com/memory_bank_read_requests` |
| 每分鐘沙箱環境（程式碼執行）執行請求 | 1000 | `aiplatform.googleapis.com/sandbox_environment_execute_requests` |
| 每個區域的沙箱環境（程式碼執行）實體 | 1000 | `aiplatform.googleapis.com/sandbox_environment_entities` |
| 每分鐘沙箱環境（程式碼執行）寫入請求 | 500 | `aiplatform.googleapis.com/sandbox_environment_write_requests` |
| 每分鐘 A2A Agent 發布請求，例如 `sendMessage` 與 `cancelTask` | 60 | `aiplatform.googleapis.com/a2a_agent_post_requests` |
| 每分鐘 A2A Agent 取得請求，例如 `getTask` 與 `getCard` | 600 | `aiplatform.googleapis.com/a2a_agent_get_requests` |
| 每分鐘使用 `BidiStreamQuery` API 的並行即時雙向連線 | 10 | `aiplatform.googleapis.com/reasoning_engine_service_concurrent_query_requests` |

## 多模態輸入配額

下列配額適用於特定專案在各區域對 `generateContent` 與 `streamGenerateContent` 請求的多模態輸入。每項配額依基礎模型與解析度分別強制執行。透過全域端點提供的請求也適用相同限制，並使用對應的 `..._global` 指標。

| 說明 | 配額 | 指標 |
|---|---|---|
| 每分鐘每個基礎模型與解析度含圖片輸入的內容生成請求 | 34,000,000 | `aiplatform.googleapis.com/generate_content_image_input_per_base_model_id_and_resolution` |
| 每分鐘每個基礎模型與解析度含影片輸入的內容生成請求 | 192,000,000 | `aiplatform.googleapis.com/generate_content_video_input_per_base_model_id_and_resolution` |
| 每分鐘每個基礎模型與解析度含音訊輸入的內容生成請求 | 11,000,000 | `aiplatform.googleapis.com/generate_content_audio_input_per_base_model_id_and_resolution` |
| 每分鐘每個基礎模型與解析度含文件輸入的內容生成請求 | 1,200,000 | `aiplatform.googleapis.com/generate_content_document_input_per_base_model_id_and_resolution` |

如要申請提高這些配額的限制，請聯絡你的 Google Cloud 客戶
團隊；這些配額無法從 Google Cloud 控制台調高。

## 生成式媒體配額


如要在 Google Cloud 控制台中查看及編輯生成式媒體配額，請
執行下列步驟：

1. 確認你已為專案[啟用 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment.md.txt)。如果尚未啟用該 API，Agent Platform 配額就不會顯示。
2. 前往「配額與系統限制」頁面。

   [前往配額與系統限制](https://console.cloud.google.com/iam-admin/quotas/list)
3.
   在「篩選器」文字框中，輸入下列查詢：

   `
   Metric: METRIC_NAME


   Dimensions (e.g. location): MODEL_NAME
   `


   請替換下列內容：
   - <var translate="no">METRIC_NAME</var>：要搜尋的指標名稱，擇一如下：
     - **Gemini Omni**：`global_generate_content_requests_per_minute_per_project_per_base_model`
     - **Veo**：`long_running_online_prediction_requests_per_base_model`
     - **Lyria**：`global_generate_content_requests_per_minute_per_project_per_base_model`
   - <var translate="no">MODEL_NAME</var>：你正在使用的模型名稱。
4. 如要調整配額，請按一下「更多」，然後選取「編輯配額」。
5. 在窗格中輸入新的配額值，然後按一下「提交申請」。

## 批次推論

批次推論工作的配額與限制在所有區域都相同。  

### Gemini 模型的並行批次推論工作限制

Gemini 模型的批次推論沒有預先定義的配額限制。批次服務會提供一個大型共用資源池，依該模型在所有客戶間的即時可用性與需求動態分配。當有更多客戶處於活躍狀態並使模型容量飽和時，你的批次請求可能會排入佇列等待容量。  

### 非 Gemini 模型的並行批次推論工作配額

下表列出並行批次推論工作數量的配額，這些配額不適用於 Gemini 模型：

| **配額** | **值** |
|---|---|
| `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs` | 4 |

如果提交的工作數量超過分配到的配額，工作會排入佇列，並在配額容量可用時處理。

### 在 Google Cloud 控制台中查看及編輯配額

> [!CAUTION]
> **注意：**開始之前，請確認你已為專案[啟用
> Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)。如果尚未啟用該 API，Agent Platform 配額就不會顯示。

如要在 Google Cloud 控制台中查看及編輯配額，請執行下列步驟：

1. 前往「配額與系統限制」頁面。
2. [前往配額與系統限制](https://console.cloud.google.com/iam-admin/quotas)
3. 如要調整配額，請將屬性 `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs` 複製並貼到「篩選器」中。按下 **Enter** 鍵。
4. 按一下該列末尾的三個點，然後選取「編輯配額」。
5. 在窗格中輸入新的配額值，然後按一下「提交申請」。

## Deferred 層級配額與限制

[Deferred tier](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier.md.txt) 沒有專屬的模型呼叫配額。Deferred 模型呼叫會共用 Flex 隨用隨付的每基礎模型請求配額。下表列出適用於延後互動的配額、酬載限制與保留限制：

| 配額或限制 | 預設值 | 範圍與強制執行方式 |
|---|---|---|
| 互動建立速率（`stateful_genai_interaction_creations`） | 每分鐘 100 次請求，或無上限，視專案的配額層級而定 | 每個專案。呼叫 `interactions.create` 時檢查。 |
| 模型請求速率（`flex_requests_per_minute_per_project_per_base_model`） | 每分鐘 3,000 次請求 | 每個專案與基礎模型，與 Flex PayGo 共用。在回合排入佇列後，每次模型呼叫時檢查。 |
| 並行互動生成數（`concurrent_interaction_generations`） | 最多 500，視專案的配額層級而定 | 在專案中同時產生輸出的互動。 |
| 有狀態建立輸送量 | 每天 240 GiB | 每天寫入每個專案的互動資料。此限制為固定值，無法提高。 |
| 有狀態擷取輸送量 | 每天 480 GiB | 每天透過 `interactions.get` 或 `previous_interaction_id` 讀取的已儲存互動資料。此限制為固定值，無法提高。 |
| 未壓縮的 HTTP 請求主體 | 9.75 MiB | 每次 `interactions.create` 呼叫。較大的請求會傳回 HTTP `400`（`"code": "invalid_request"`）。 |
| Cloud Storage（`gs://`）URI 參照 | 100 個 URI，每個 URI 最多 2 GiB 減 500 KiB | 依目前回合及其連結的 `previous_interaction_id` 記錄合計。 |
| 伺服器端狀態保留 | 7 天 | `store=true` 互動的存留時間（TTL），自建立時起算。 |

由於模型請求速率是在 `interactions.create` 傳回 `queued` 後才檢查，因此 `interactions.create` 不會因這項配額而傳回 `429`。這項配額的錯誤包括 `Flex API request quota exceeded`。

在 Google Cloud 控制台中，前往「配額與系統限制」頁面，即可查看配額值、依配額名稱篩選，或為可調整的配額申請調整。

[前往配額與系統限制](https://console.cloud.google.com/iam-admin/quotas)

## 語意治理政策配額

下列配額適用於特定專案在各區域的[語意治理政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)：

| 說明 | 配額 | 指標 |
|---|---|---|
| 每分鐘取得或列出語意治理政策資源 | 600 | `aiplatform.googleapis.com/semantic_governance/policy_read_requests` |
| 每分鐘建立、更新或刪除語意治理政策資源 | 60 | `aiplatform.googleapis.com/semantic_governance/policy_write_requests` |
| 每分鐘取得語意治理政策引擎資源 | 600 | `aiplatform.googleapis.com/semantic_governance/engine_read_requests` |
| 每分鐘更新或取消佈建語意治理政策引擎資源 | 60 | `aiplatform.googleapis.com/semantic_governance/engine_write_requests` |
| 每個專案每個位置的語意治理政策資源數量。 | 1,000 | `aiplatform.googleapis.com/semantic_governance/policy_count` |

### 在 Google Cloud 控制台中查看及編輯配額

> [!CAUTION]
> **注意：**開始之前，請確認你已為專案[啟用
> Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)。如果尚未啟用該 API，Agent Platform 配額就不會顯示。

如要在 Google Cloud 控制台中查看及編輯配額，請執行下列步驟：

1. 前往「配額與系統限制」頁面。
2. [前往配額與系統限制](https://console.cloud.google.com/iam-admin/quotas)
3. 如要調整配額，請將屬性 `aiplatform.googleapis.com/semantic_governance/policy_write_requests` 複製並貼到「篩選器」中。按下 **Enter** 鍵。
4. 按一下該列末尾的三個點，然後選取「編輯配額」。
5. 在窗格中輸入新的配額值，然後按一下「提交申請」。

## Gemini Enterprise Agent Platform 上的 RAG Engine

RAG Engine on Gemini Enterprise Agent Platform 支援 [VPC-SC 安全控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt) 與
CMEK。不支援資料落地與 AXT 安全控制。
對於各項使用 RAG Engine 執行檢索增強生成（RAG）的服務，適用下列配額，配額以每分鐘請求數（RPM）計量。

| 服務 | 配額 | 指標 |
|---|---|---|
| RAG Engine 資料管理 API | 60 RPM | `VertexRagDataService requests per minute per region` |
| `RetrievalContexts` API | 600 RPM | `VertexRagService retrieve requests per minute per region` |
| `base_model: textembedding-gecko` | 1,500 RPM | `Online prediction requests per base model per minute per region per base_model` 你還可以指定一項額外篩選條件：`base_model: textembedding-gecko` |

下列限制適用：

| 服務 | 限制 | 指標 |
|---|---|---|
| 並行 `ImportRagFiles` 請求 | 3 RPM | `VertexRagService concurrent import requests per region` |
| 每個 `ImportRagFiles` 請求的檔案數量上限 | 10,000 | `VertexRagService import rag files requests per region` |

## Gen AI 評估服務

Gen AI 評估服務使用 Gemini 2.5 Flash 作為模型式指標的預設評審模型。單一針對模型式指標的評估請求，可能會對 Gen AI 評估服務產生多個底層請求。每個模型的消耗量是在機構層級計算，也就是說，任何導向評審模型的模型推論與模型式評估請求，都會計入該模型的消耗量。Gen AI 評估服務與底層評審模型的配額如下表所示：

| **請求配額** | **預設配額** |
|---|---|
| Gen AI 評估服務每分鐘請求數 | 每個專案每個區域 1,000 個請求 |
| Gemini 輸送量 | 取決於模型與[消耗選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |
| 並行評估執行 | 每個專案每個區域 20 個並行評估執行 |

如果你在使用 Gen AI 評估服務時收到與配額相關的錯誤，你可能
需要提出調高配額的申請。如需更多資訊，請參閱[查看及管理
配額](https://docs.cloud.google.com/docs/quotas/view-manage)。

| **限制** | **值** |
|---|---|
| Gen AI 評估服務請求逾時 | 60 秒 |

當你在新專案中首次使用 Gen AI 評估服務時，你可能會
遇到最長兩分鐘的初始設定延遲。如果第一個請求失敗，請等幾分鐘
後再重試。後續的評估請求通常會在 60 秒內完成。

模型式指標的輸入與輸出 token 上限，取決於用作評審模型的模型。請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)，
查看模型清單。

### Gemini Enterprise Agent Platform Pipelines 配額

每個調校工作都會使用 Gemini Enterprise Agent Platform Pipelines。如需更多資訊，
請參閱 [Agent Platform Pipelines 配額與限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#vertex-ai-pipelines)。

## 後續步驟

Overview

### [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)


瞭解 Standard PayGo，這是一種 Agent Platform 消耗選項，讓你只需為實際消耗的資源付費，無須預先做出財務承諾。

Resource

### [Agent Platform 配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt)


與 Agent Platform 相關的配額與系統限制，不含產品專屬的配額與系統限制。

Overview

### [Google Cloud 配額](https://docs.cloud.google.com/docs/quotas/overview.md.txt)


瞭解 Google Cloud 如何限制你的 Google Cloud 專案可以使用的資源量，以及配額如何適用於多種資源類型，包括硬體、軟體與網路元件。

<br />
