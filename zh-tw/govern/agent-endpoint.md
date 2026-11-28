---
title: "Agent Endpoint"
original_title: "Agent Endpoint"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-endpoint"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> **注意：****即將推出**。Agent Endpoint 尚未推出。本頁說明預計在最初的實驗預覽版中提供的功能。功能與限制在正式推出前可能有所變更。

Agent Endpoint 將 Gemini Platform 的治理延伸到在員工受管理裝置上執行的 AI 代理程式。它讓您在 Google Cloud 中一次定義存取、安全、身分與可觀測性政策，並為 Claude Code、Antigravity CLI 等本機程式碼代理程式一致地強制執行這些政策。這個流程使用與您為雲端中執行的代理程式所用的相同控制平面。

本機程式碼代理程式與生產力助理可以讀寫本機檔案系統、執行指令，並呼叫 GitHub、Jira 與 Slack 等企業與外部工具。由於這些代理程式是以已登入使用者的身分執行，它們會繼承使用者的權限、本機憑證，以及專有資料的存取權。這些代理程式通常在您現有的安全與稽核框架之外運作，因此安全與平台團隊幾乎無從得知代理程式以何種身分呼叫了哪些模型與工具，又有哪些資料離開了裝置。

Agent Endpoint 彌補了這個缺口，無須您更換端點安全、網路安全或行動裝置管理（MDM）堆疊，也無須為每個代理程式供應商建立各自獨立的治理模型。

> [!IMPORTANT]
> **重要事項：**Agent Endpoint 不是端點安全產品、不是 MDM，也不是硬體隔離的虛擬機器，也不會取代個別代理程式內建的安全控管。它是一個治理層，與這些系統並行運作，讓政策只需定義一次，就能在各代理程式供應商與裝置之間一致地強制執行。

## 總覽

下圖顯示 Agent Endpoint 如何將 Google Cloud 中 Gemini Enterprise Agent Platform 控制平面上的 Agent Runtime，連結到受管理裝置上的代理程式執行階段。
[![圖示說明 Agent Endpoint 如何將 Google Cloud 中的 Agent Runtime 控制平面連結到受管理裝置上的代理程式執行階段。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-endpoint-overview.svg)](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/agent-endpoint-overview.svg)

## 身分模型

Agent Endpoint 從您已在運作的系統衍生身分，而不是在裝置上引入新的密鑰。當管理員設定代理程式的沙箱設定時，他們會將代理程式以*代理程式系列*的形式核准供整個機隊使用；代理程式系列是指已核准的代理程式類型，例如 Claude Code 或 Antigravity CLI。

- **裝置身分**：您的 MDM 或企業 PKI 已佈建到裝置作業系統金鑰儲存區或 TPM 中的企業 X.509 用戶端憑證。您必須先將企業 CA 註冊為 Workload Identity Pool 中的信任錨點。當 Agent Endpoint 執行階段啟動時，它會透過 mTLS 向 Google Cloud 出示該憑證，以取得短期憑證。Agent Endpoint 不會簽發或推送新的裝置憑證。

- **開發人員身分**：代理程式首次啟動時開發人員的登入身分。開發人員必須在裝置上登入自己的 Google Cloud 帳戶，開發人員的身分會透過與裝置相同的驗證方法進行驗證。

- **代理程式身分**：開發人員的身分，再加上已核准的代理程式系列。代理程式身分是在開發人員的登入驗證通過後建立的。

您可以將 Identity and Access Management（IAM）存取政策套用到管理範圍內的所有代理程式執行個體，或套用到特定的代理程式身分。由於憑證是在裝置上從裝置身分取得的，因此不需要將服務帳戶金鑰或其他靜態 Google Cloud 憑證儲存在代理程式可以讀取到的地方。

## 相關的治理控管

| 治理層 | 政策或機制 | 用途 |
|---|---|---|
| 存取控管 | [IAM 存取政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/iam-overview-uap.md.txt) | 控管哪些代理程式身分有權連線到特定的 MCP 伺服器、工具與已註冊的 API 端點，包括在裝置上執行的代理程式。 |
| 內容安全 | [Model Armor](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/configure-model-armor.md.txt) | 掃描來自本機代理程式的提示詞、回應與工具呼叫，檢查是否有提示詞注入、越獄與敏感資料。 |
| 執行隔離 | 由 Agent Endpoint 設定的程式碼代理程式自身的沙箱（Claude Code、Antigravity CLI） | Claude Code 與 Antigravity CLI 各自隨附自己的沙箱，使用作業系統隔離原語（macOS Seatbelt、Linux bubblewrap 或 namespaces）來限制檔案系統、處理程序與本機網路的存取。在預覽版中，Agent Endpoint 為每個代理程式系列啟用這些沙箱設定的集中管理，強制執行則由代理程式自身的沙箱原生完成（例如 Claude Code 或 Antigravity CLI 內含的沙箱），與您已在執行的作業系統與應用程式層級控管相輔相成。由 Google 管理、隨 Agent Endpoint 一同封裝、隔離整個代理程式處理程序的沙箱已在規劃中。 |
| 工具與端點目錄 | [Agent Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry.md.txt) | 定義本機代理程式可以使用的已核准 MCP 伺服器、API 端點與代理程式系列。 |
| 裝置管理 | 您的 MDM | 在受管理裝置上安裝、啟動、更新 Agent Endpoint 執行階段，並確保其持續存在。 |
| 端點與網路安全 | 您的 EDR/XDR、安全 Web 閘道與零信任網路存取 | 獨立於 Agent Endpoint 之外，持續保護裝置與網路。 |

## 支援的平台、代理程式與政策

在預覽期間，Agent Endpoint 支援下列平台、代理程式與治理控管。

| 元件 | 支援的選項 |
|---|---|
| 作業系統 | - macOS - Linux |
| 本機代理程式 | - Claude Code - Antigravity CLI |
| 沙箱 | - 程式碼代理程式自身的沙箱（例如 Claude Code 的沙箱，使用 macOS Seatbelt 或 Linux bubblewrap）。Agent Endpoint 在預覽版中不隨附自己的沙箱；它會集中設定並強制執行代理程式的沙箱設定 |
| 裝置部署 | - 透過企業 MDM 散佈 Agent Endpoint 執行階段與啟動設定 - 來自您現有 MDM 或企業 PKI 的裝置憑證 |
| 身分 | - 使用 Google Workspace 或 Cloud Identity 帳戶登入 - 來自裝置作業系統金鑰儲存區或 TPM 中企業 X.509 憑證的裝置身分，透過 X.509 Workload Identity Federation 取得信任 - 每台裝置上每個已核准代理程式系列的代理程式身分（SPIFFE ID），由 Google 管理的代理程式身分集區簽發 |
| 受治理的流量 | - 前往 Gemini Enterprise Agent Platform 上 Gemini 模型與外部模型供應商的模型流量，由 Model Armor 檢查 - 在 Agent Registry 中註冊的遠端 MCP 伺服器（Streamable HTTP）與 API 端點 |
| 政策 | - 針對 MCP 伺服器、工具與已註冊 API 端點的 IAM 存取政策 - 針對提示詞、回應與工具呼叫的 Model Armor |
| 可觀測性 | - 匯出到 Google Cloud Observability 的代理程式活動追蹤與使用量遙測資料 |

## 請求強制執行流程

當受治理的代理程式呼叫模型或遠端 MCP 工具時，Agent Endpoint 會依下列階段處理請求：

- **代理程式啟動（裝置）**：

  1. 開發人員透過 Agent Endpoint 用戶端啟動代理程式。
  2. 用戶端讓開發人員登入，或重複使用開發人員已儲存的登入狀態，並用它向 Agent Registry 驗證開發人員是否有權執行所請求的代理程式系列，並將開發人員的代理程式註冊在該系列之下。
  3. 在該代理程式系列首次啟動時，用戶端會以企業憑證驗證裝置，並取得該系列的代理程式身分：一個會在後續啟動時重複使用的憑證與 SPIFFE ID。
  4. 用戶端在代理程式自身的沙箱中啟動代理程式，套用為其代理程式系列定義的沙箱設定，以及 IT 管理員散佈到裝置的檔案系統存取規則（唯讀、可讀寫與拒絕的路徑），並將其網路輸出設定為使用本機代理程式閘道。
- **請求路徑（裝置與 Google Cloud）**：

  1. 代理程式傳送模型或工具請求。本機代理程式閘道會將代理程式身分附加到請求上；代理程式本身從不處理憑證。
  2. 對於遠端 MCP 呼叫，閘道會對照 Agent Registry 目錄解析目標，因此只有已註冊的伺服器與工具可以連線。
  3. 請求會對照附加到管理專案的 IAM 存取政策（範圍為該代理程式系列，或專案中的所有代理程式），以及您的 Model Armor 範本進行評估。對於 Google Cloud 目的地，目標服務也會檢查授予代理程式身分的 IAM 角色。被政策拒絕或被 Model Armor 標記的請求，會在到達目的地之前遭到封鎖。
- **回應路徑與遙測**：

  1. 模型回應與工具結果會依照您的範本由 Model Armor 檢查，然後傳回給代理程式。
  2. 本機遙測收集器會將互動的追蹤與使用量屬性（包括代理程式身分、代理程式系列、裝置與使用者）匯出到 Google Cloud Observability。

## 部署生命週期

Agent Endpoint 將管理員的設定與開發人員的日常使用區分開來：

- **部署之前**：
  - 建立管理專案。
  - 將您的企業 CA 註冊到 Workload Identity Pool，讓受管理裝置能以現有憑證進行驗證。
  - 在 Agent Registry 中註冊已核准的 MCP 伺服器與 API 端點。
  - 定義代理程式系列。
  - 附加 IAM 存取政策與 Model Armor 範本。
- **裝置部署**：
  - 透過您的 MDM，將 Agent Endpoint 執行階段與啟動設定散佈到受管理裝置。
  - 使用現有的 MDM 與作業系統控管，讓 Agent Endpoint 成為受治理代理程式的核准啟動路徑。
- **部署之後**：
  - 開發人員啟動代理程式。
  - 代理程式在自身的沙箱中執行，設定由 Agent Endpoint 提供。
  - 代理程式的模型與遠端工具流量會透過本機代理程式閘道路由。開發人員不需要選擇沙箱或政策。
