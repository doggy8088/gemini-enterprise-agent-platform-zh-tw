---
title: "Claude 模型（Anthropic 託管）"
original_title: "Anthropic Managed"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed"
lastmod: "2026-12-04T02:03:59+00:00"
---

**重要事項：** Google Cloud 上的 Claude 模型（Anthropic 託管）讓您能在 Anthropic 託管的基礎架構上存取 Claude 開發人員平台，並透過 Google Cloud 計費與存取。Google Cloud 與 Anthropic 就各自負責的服務部分，分別擔任獨立的資料處理者。Google Cloud 與 Google Cloud Marketplace 服務條款（視適用情況）規範 Google Cloud 的整合層（IAM 驗證、API 路由、Cloud Audit Logs 與 Google Cloud Marketplace 計費）。Anthropic 的商業服務條款、資料處理增補條款與使用政策，則規範 Anthropic 託管的 Claude API 與 Console 的使用。


資料儲存與推論在 Anthropic 託管的基礎架構上進行（可能路由至 Google Cloud 之外），且子服務可能在未經通知的情況下變更。您可以在每個請求中設定 `inference_geo` 參數，將推論固定在特定地理區域。詳情請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。


Google Cloud 上的 Claude 模型（Anthropic 託管）遵循與 Anthropic 第一方 Claude API 相同的資料保留政策。零資料保留（ZDR）可依請求提供。請聯絡您的 Google Cloud 或 Anthropic 客戶代表，為您的帳戶啟用此功能。

**Google Cloud 上的 Claude 模型（Anthropic 託管）**是一項服務，讓您能在 Google Cloud 中使用 Anthropic 的 Claude 開發人員平台。透過這項服務，您可以存取 Anthropic 的最新功能，包括新模型與研究預覽版，以及 Claude Console。

本頁涵蓋以下主題：

- Google Cloud 上的 Claude 模型（Anthropic 託管）的[主要優勢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#key-benefits)
- [Anthropic 託管與 Google 託管 Claude 模型的比較](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#compare)
- 如何[開始使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#get-started)
- 如何[發出 API 呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#use-claude-platform)
- 如何[查看稽核記錄並監控活動](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#monitoring-and-logging)

## 主要優勢

使用 Google Cloud 上的 Claude 模型（Anthropic 託管）的主要優勢包括：

- **存取最新創新成果**：Anthropic 的最新模型、功能、研究預覽版與 beta 版一發布，即可立即存取。
- **Google Cloud 計費與身分整合**：善用您既有的 Google Cloud 投資。這項服務與 Cloud Billing 及 Identity and Access Management 整合，並依 [Google Cloud Marketplace 承諾抵扣政策](https://cloud.google.com/terms/marketplace/commit-policy)抵扣您的 Google Cloud 承諾用量。
- **統一支援**：由 Google Cloud Support 提供 Agent Platform 相關問題的第一線支援，託管服務的專業後線支援則由 Anthropic 提供。
- **Anthropic 的原生體驗**：存取 Claude Console 以管理資源並探索新功能。

## 比較 Anthropic 託管與 Google 託管的 Claude 模型

Google Cloud 上的 Claude 模型（Anthropic 託管）與 Agent Platform 上的 Claude 模型（Google 託管），在技術堆疊的營運者、API 介面、功能可用性與資料處理者方面有所不同。

使用 Google Cloud 上的 Claude 模型（Anthropic 託管）（`claude.googleapis.com`）時，API 與底層平台由 Anthropic 在其自有系統上管理，並受 Anthropic 商業服務條款（包括其中的資料處理條款）規範，其中 Anthropic 為資料處理者。

若您需要下列任一條件，應使用 Google 託管的 Claude 模型：

- 由 Google 營運的推論，且 Google Cloud 為唯一的資料處理者
- 資料與推論保留在 Google Cloud 的安全邊界內（搭配 VPC Service Controls、客戶管理的加密金鑰與區域資料落地）
- 納入 Google Cloud 合規計畫的涵蓋範圍（包括 FedRAMP High、IL4、IL5、SOC、ISO 與 HIPAA 資格）
- 內建的 Google Cloud 配額與計費
- 與 BigQuery、Model Armor、Agent Engine 等 Google Cloud 服務的內建整合。

若您需要下列任一條件，請使用 Google Cloud 上的 Claude 模型（Anthropic 託管）：

- Anthropic 的 Claude 模型、功能、研究預覽版與 beta 版一經發布，即可立即存取
- 僅在 Anthropic 託管基礎架構上提供的功能：託管代理程式（beta）、Skills、Files API、程式碼執行、Web Fetch、遠端 MCP（beta）與 Advisor 工具（beta）
- 用於管理工作區、用量與成本的 Claude Console
- Google Cloud IAM、Cloud Audit Logs 與 Cloud Billing，Anthropic 擔任資料處理者

### 比較一覽

下表概述 Anthropic 託管與 Google 託管 Claude 模型的主要差異：

| 模型類型 | Anthropic 託管 | Google 託管 |
| 技術堆疊營運者 | Anthropic | Google |
| 推論執行位置 | 依每個請求以 `inference_geo` 設定。回應會在 `usage.inference_geo` 中回報推論的執行位置。 | 區域與多區域端點，包括歐盟。請參閱[資料落地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency.md.txt)。 |
| API 介面 | 使用 `claude.googleapis.com` 的 `/v1/messages` | Agent Platform 預測端點、`/v1/messages` |
| 功能可用性 | 目標為與第一方 Claude API 一致 | 依 Agent Platform 與 Model Garden 的發布時程 |
| Beta 功能 | 透過 `anthropic-beta` 標頭透傳 | `anthropic-beta` 標頭的支援程度依 Model Garden 發布版本而異 |
| 驗證 | Google Cloud IAM、應用程式預設憑證、服務帳戶，或 `gcloud auth print-access-token`。不使用 `x-api-key` | Google Cloud IAM（相同的憑證模式） |
| 計費 | Google Cloud Marketplace（以 CCU 計） | Google Cloud（Agent Platform 計費） |
| 基礎 URL | `claude.googleapis.com` | `REGION-aiplatform.googleapis.com` |
| SDK 用戶端 | 平台專屬用戶端類別（`AnthropicGoogleCloud`） | Agent Platform 用戶端 |
| Console | 用於 IAM、指標與監控的 Google Cloud console，以及 Claude Console（`platform.claude.com`，透過 Google Cloud 存取） | Google Cloud console（Agent Platform 與 Model Garden） |
| 速率限制與配額 | 由 Anthropic 管理，不受 Agent Platform 配額規範。若要查看您的限制並請求提高限制，請使用 Claude Console 中的 **Rate limits** 頁面。 | 由 Google Cloud 管理（Agent Platform 配額） |
|---|---|---|

### 比較支援的 API 功能

下表比較 Anthropic 託管與 Google 託管 Claude 模型對各項 API 功能的支援程度：

| 功能 | 說明 | Anthropic 託管 | Google 託管 |
|---|---|---|---|
| 思考（延伸、適應性） | 在回答前先推理問題，提升複雜任務的準確率。 | 是 | 是 |
| 提示詞快取（自動與明確） | 重複使用重複出現的提示詞內容，無須重新處理，降低成本與延遲。可自動套用，也可自行選擇要快取的內容。 | 是 | 是 |
| 任務預算（beta） | 透過給予 Claude 執行任務的 token 額度，管理長時間執行代理程式的花費。Claude 能更妥善地排定優先順序並收尾工作。 | 是 | 是 |
| 工具使用（用戶端定義） | 連接外部工具，呼叫客戶自有的函式、API 與系統。 | 是 | 是 |
| 引文 | 傳回支持每項主張的確切段落，以驗證答案並呈現來源。 | 是 | 是 |
| 一百萬上下文、圖片/PDF（支援的模型） | 每個請求最多可處理一百萬個 token（足以涵蓋整個程式碼庫或數百份文件）。可讀取圖片與 PDF。 | 是 | 是 |
| 提示詞快取（五分鐘、一小時、自動） | 定義快取內容的保留時間（5 分鐘、1 小時），以減少重複性任務的處理時間與成本。 | 是 | 是 |
| 結構化輸出 | 保證 Claude 的回應一律符合指定的 JSON 結構定義或自訂工具定義，無須重試或處理剖析錯誤。 | 是 | 是 |
| 批次處理 | 將多個請求一起提交進行非同步處理。適用於大量資料、以成本效率為優先，且不需要立即回應的情境。 | 是 | 使用 Agent Platform 批次推論 |
| 服務層級 | 提供不同的服務層級，可依應用程式需求在可用性、效能與可預測成本之間取得平衡。 | Priority、Standard、Batch | Provisioned Throughput、Batch |
| 上下文編輯（beta） | 隨著對話記錄增長，清除其中的特定內容，以最佳化成本、維持在限制之內，並協助代理程式保持專注、執行更久。 | 是 | 是 |
| 網頁搜尋 | 提供即時網頁存取以搜尋最新資訊。回應包含引文。 | 是 | 是 |
| 網頁擷取 | 提供即時網頁存取，從特定網頁與 PDF 擷取內容。 | 是 | 否 |
| 遠端 MCP（beta） | 直接透過 API，經由遠端 MCP 伺服器連接外部工具與資料。 | 是 | 否 |
| 記憶 | 跨對話儲存與擷取資訊，讓代理程式隨時間累積知識。 | 是 | 是 |
| Files API | 將檔案上傳並管理一次即可供 API 使用，無須每次重新傳送相同內容。 | 是 | 否 |
| 電腦使用 | 賦予 Claude 桌面環境的截圖、滑鼠與鍵盤控制能力，進行自主互動。 | 是 | 是 |
| Skills | 可重複使用的資源，賦予 Claude 特定領域的專業能力：工作流程、上下文與最佳實務，將通用型代理程式轉變為專家。 | 是 | 否 |
| 程式碼執行 | 允許 Claude 在沙箱環境中撰寫並執行程式碼，以分析資料、產生檔案並反覆迭代解決方案。 | 是 | 否 |
| 託管代理程式（beta） | 使用預先建構、可設定的代理程式框架，在託管基礎架構中執行。最適合長時間執行的任務與非同步工作。 | 是 | 否 |
| Advisor 工具（beta） | 讓速度較快、成本較低的執行者模型（Haiku、Sonnet）在生成過程中諮詢智慧更高的 advisor 模型（Opus）以取得策略指引，再由執行者模型繼續任務。 | 是 | 否 |

## 開始使用

> [!NOTE]
> **注意：** 若要使用 Google Cloud 上的 Claude 模型（Anthropic 託管），您必須擁有 Claude Platform 帳戶。

> [!NOTE]
> **注意：** 為維持整體服務效能與可接受的使用方式，Google Cloud 上的 Claude 模型（Anthropic 託管）與 Claude Console 的可用性可能因帳戶而異，在某些情況下，存取可能會受到限制。

若要開始使用 Google Cloud 上的 Claude 模型（Anthropic 託管），請依照下列步驟為您的專案啟用 Google Cloud 上的 Claude 模型（Anthropic 託管）：

1. 在 Google Cloud console 中，前往 **Claude models** 頁面：

   [開啟 Google Cloud console](https://console.cloud.google.com/agent-platform/claude-platform)
2. 在管理選項清單中，選取 **Anthropic managed**。

3. 若您尚未為專案啟用 Claude API，請在 **Enable the Claude API** 區段中按一下 **Enable API**，然後依照指示操作。

   若要從指令列為其他專案啟用兩項必要服務（`claude.googleapis.com` 與 Google Cloud Marketplace 服務 `anthropic-managed-claude.cloudpartnerservices.goog`），請執行下列 Google Cloud CLI 指令：

   ```bash
   gcloud services enable claude.googleapis.com \
       anthropic-managed-claude.cloudpartnerservices.goog \
       --project=PROJECT_ID
   ```

4. 在 **Purchase the product** 區段中，按一下 **Purchase via Marketplace**。您將被重新導向至 Marketplace 頁面。您可以選擇以定價購買產品，或透過議價折扣或私人優惠購買。成功購買產品後，按一下 **Manage on Console** 返回 Model Garden 頁面。

5. 在 **Activate Claude Console** 區段中，按一下 **Activate**，為您的 Google Cloud 專案佈建新的 Anthropic 組織。輸入一次性的聯絡電子郵件地址以接收設定連結，從該收件匣開啟連結，填寫組織詳細資料表單（組織名稱、實體類型、國家與預期用途），並接受 Anthropic 的商業服務條款與使用政策。請注意，這會建立一個獨立的 Anthropic 組織：既有第一方 Anthropic 組織的 API 金鑰、工作區、HIPAA 控制、零資料保留（ZDR）與設定不會移轉過來。

## 使用 Google Cloud 上的 Claude 模型（Anthropic 託管）

啟用 Claude API 並購買產品後，您可以透過 Claude Console 或使用 Claude API 來使用 Google Cloud 上的 Claude 模型（Anthropic 託管）。

### Claude Console

若要使用 Claude Console：

1. **授予 `roles/claude.admin`（Claude Platform Admin）角色**：若要使用 Claude Console，您必須先[為專案授予 `roles/claude.admin`（Claude Platform Admin）Identity and Access Management（IAM）角色](https://docs.cloud.google.com/iam/docs/grant-role-console)。

2. 在 Google Cloud console 中，前往 **Claude models on Google Cloud (Anthropic managed)** 頁面：

   [開啟 Google Cloud console](https://console.cloud.google.com/agent-platform/claude-platform)
3. 在 **Activate Claude Console** 區段中，按一下 **Open Claude Console**。

### Claude API

您可以使用標準 Google Cloud 驗證與 Google Cloud 上的 Claude 模型（Anthropic 託管）互動。工作區範圍端點的 API 基礎 URL 為 `https://claude.googleapis.com/v1/projects/PROJECT_ID/locations/global/workspaces/ANTHROPIC_WORKSPACE_ID/invoke`（組織層級端點請參閱[API 參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt#api-reference)）。這個網域僅提供 API 請求，因此在瀏覽器中開啟 `https://claude.googleapis.com/` 會傳回 `404` 錯誤。若要在瀏覽器中使用 Claude，請開啟 Claude Console。

1. **授予 `roles/claude.user`（Claude Platform User）角色**：若要發出 API 呼叫，您必須先[為專案授予 `roles/claude.user`（Claude Platform User）Identity and Access Management（IAM）角色](https://docs.cloud.google.com/iam/docs/grant-role-console)。

   若要使用 gcloud CLI 將角色授予服務帳戶，請執行下列指令：

   ```bash
   gcloud projects add-iam-policy-binding PROJECT_ID \
       --member="serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com" \
       --role="roles/claude.user"
   ```

2. **使用 Google Cloud 驗證**：若您使用用戶端程式庫或 [gcloud CLI](https://docs.cloud.google.com/sdk/gcloud.md.txt)，驗證會自動處理。若是直接發出 API 呼叫，請確保您已完成驗證並能取得 OAuth 2.0 token。您可以使用 gcloud CLI 取得 token：

   ```bash
   gcloud auth print-access-token
   ```
3. **呼叫 Messages API**：API 結構與 Anthropic Messages API 相同。您可以使用 Anthropic 的 Google Cloud 用戶端 SDK（`AnthropicGoogleCloud`）發出請求，或直接呼叫 `https://claude.googleapis.com/v1/projects/PROJECT_ID/locations/global/workspaces/ANTHROPIC_WORKSPACE_ID/invoke/v1/messages` 下的工作區範圍端點。

   以下為使用 curl 的範例：

   ```bash
   curl -X POST "https://claude.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/workspaces/${ANTHROPIC_WORKSPACE_ID}/invoke/v1/messages" \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "anthropic-version: 2023-06-01" \
   -H "content-type: application/json" \
   -d '{
     "model": "claude-haiku-4-5",
     "max_tokens": 1024,
     "messages": [
       {"role": "user", "content": "Hello, Claude"}
     ]
   }'
   ```

## 監控與記錄

Cloud Audit Logs 會記錄 `claude.googleapis.com` 服務的 API 活動：

- **Data Access 稽核記錄**：涵蓋推論與工作區範圍的資源操作（包括訊息、批次、檔案、skills、模型、工作階段、代理程式、環境與保存庫），以及工作區、組織與操作讀取呼叫。這些記錄預設為停用。若要記錄請求，請在專案的稽核記錄設定中，為 `claude.googleapis.com` [啟用 Data Access 稽核記錄](https://docs.cloud.google.com/logging/docs/audit/configure-data-access.md.txt)。
- **Admin Activity 稽核記錄**：涵蓋組織管理、外部金鑰（`externalKeys.*`）、外部儲存空間（`externalStorages.*`）與遙測目的地（`telemetryDestinations.*`）操作、工作區寫入，以及長時間執行操作的取消或刪除。這些記錄一律為啟用。

若要在 Logs Explorer 中篩選特定服務帳戶的稽核記錄，請使用下列查詢：

    protoPayload.serviceName="claude.googleapis.com"
    protoPayload.authenticationInfo.principalEmail:"SERVICE_ACCOUNT_NAME@"

每筆稽核記錄都會指出呼叫者，以及針對該請求檢查的 IAM 權限，例如 `claude.googleapis.com/sessions.create`。若要查看用量與成本指標，請開啟 Claude Console。若要匯出 OpenTelemetry 追蹤記錄（beta），請參閱 Anthropic 文件。

如需稽核的服務方法清單，請參閱[Anthropic 託管 Claude API 稽核記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/audit-logging.md.txt)。

## API 參考資料

如需訊息、檔案與 skills 的詳細 API 參考資料，請參閱 [Anthropic API 文件](https://platform.claude.com/docs/en/api/overview)。

若要直接以 REST 呼叫工作區範圍端點（例如 `/v1/messages`、`/v1/files` 或 `/v1/skills`），請使用 `https://claude.googleapis.com/v1/projects/PROJECT_ID/locations/global/workspaces/ANTHROPIC_WORKSPACE_ID/invoke` 作為基礎 URL，再接上 Anthropic API 路徑（例如 `.../invoke/v1/files`）。

若是組織層級端點（例如 `/v1/organizations/workspaces`），請使用 `https://claude.googleapis.com/v1/projects/PROJECT_ID/locations/global/claudeOrganization/invoke` 作為基礎 URL。
