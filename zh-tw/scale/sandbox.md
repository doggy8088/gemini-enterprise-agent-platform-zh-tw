---
title: "沙箱"
original_title: "Sandbox"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox"
lastmod: "2026-12-04T00:47:36+00:00"
---

許多代理程式工作都涉及執行不受信任的程式碼、執行指令、使用網頁瀏覽器，或以可能帶來安全風險的方式與外部環境互動。Gemini Enterprise Agent Platform 提供隔離的**沙箱**，以安全地處理這類工作負載。

沙箱提供安全、隔離的執行環境，專為代表代理程式執行特定工作而產生。在沙箱中執行這些操作，可以保護您的基礎架構與資料，免受代理程式潛在惡意或錯誤行為的影響。沙箱透過下列方式降低這些風險：

- **隔離**：每個沙箱都與其他沙箱及主機系統隔離。某個代理程式在沙箱中的行為，不會影響共用相同 runtime 資源的其他代理程式或使用者。
- **安全性**：沙箱內的操作受到限制，可防止未經授權存取您的資源。所有沙箱環境都使用安全的容器沙箱技術，提供強固的安全邊界。惡意程式碼無法存取 runtime 內的敏感資料或憑證。
- **安全防護**：如果代理程式執行了有害指令或無限迴圈，影響範圍會被侷限在沙箱內。舉例來說，寫得不好的程式碼或惡意程式碼可能會耗盡所有可用的 CPU 或記憶體。

## 沙箱與 runtime 的比較

代理程式 runtime 與沙箱在用途和使用方式上有所不同：

- **Agent Runtime**：這是代理程式核心邏輯、決策與協調流程執行的環境。它是受信任的環境，會執行您的程式碼並管理代理程式的生命週期。
- **Sandbox**：這是由代理程式或平台產生的輔助環境，用於執行特定且可能不安全的工作。沙箱可以是短效的、以工作階段為基礎的，或是可維持數天的有狀態環境。

舉例來說，如果代理程式需要透過產生並執行自訂 Python 指令碼來計算複雜公式，就應該在程式碼執行沙箱中執行該指令碼，而不是在自己的 runtime 中執行。此外，如果代理程式使用某項技能與 shell 指令碼，就必須在專為該工作階段佈建的環境中執行它們，並使用最終使用者的存取權限。

## TTL 與沙箱佈建速度

沙箱環境具有下列存留時間（TTL）與佈建特性：

- **TTL**：沙箱的 TTL 各有不同，從自訂容器映像檔的 7 天，到程式碼執行沙箱的 14 天不等。這讓您能在數天後恢復沙箱環境的狀態，適用於長時程工作與可恢復的 shell 環境。
- **佈建**：從冷啟動建立新沙箱最多需要 2 分鐘來佈建資源，但佈建完成後，沙箱通常在數秒內即可啟動。您可以在下列開放原始碼專案中查看其底層架構：[AX](https://agentexecutor.io/) 與 [Substrate](https://github.com/agent-substrate/substrate)。

## 功能

沙箱提供多項功能，例如預先定義的沙箱、自訂容器、企業安全控管與生命週期管理：

- **[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt)**：讓代理程式在安全環境中產生並執行程式碼。這適用於複雜的數學計算、資料分析，以及其他需要運算的工作。
- **[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt)**：讓代理程式能與網頁瀏覽器互動，執行填寫表單、搜尋網路，或瀏覽複雜 UI 工作流程等工作。
- **[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)**：您可以「自備容器」（Bring Your Own Container），以特定的程式庫、工具或設定自訂執行環境。用它為您的代理程式提供一個 shell 環境，其中包含自訂映像檔裡的指令與工具。
- **[VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt)**：設定安全邊界，保護敏感資料並防止沙箱環境未經授權的資料外傳。
- **[客戶代管加密金鑰（CMEK）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek.md.txt)**：使用 Cloud Key Management Service (Cloud KMS) 中管理的加密金鑰，保護靜態的沙箱資料。

## 安全性、身分與可觀測性邊界

設計在沙箱中執行不受信任程式碼或指令的代理程式時，請留意 Agent Platform 如何在 Agent Runtime 與沙箱容器之間區分執行身分、網路輸出篩選與稽核記錄。

### 執行身分與憑證邊界

在沙箱內執行的程式碼，運行於 Google 代管租戶專案中受 gVisor 隔離的容器內，不會繼承父代理程式的身分或憑證。下表彙整沙箱操作所涉及的身分：

| 身分層級 | 主體 | 範圍與權限 |
|---|---|---|
| **父代理程式 runtime 身分** | [Agent Identity](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity.md.txt)（`principal://agents.global.org-ORG_ID.system.id.goog/...`）或附加至 `ReasoningEngine` 執行個體的自訂或預設服務帳戶 | 供在 Agent Runtime 中執行的協調程式碼呼叫 Google Cloud API，以及管理或叫用沙箱。絕不會掛載至沙箱容器內。 |
| **沙箱服務代理程式** | `service-PROJECT_NUMBER@gcp-sa-vertex-sandbox.iam.gserviceaccount.com` | Google 代管的每專案服務代理程式，供沙箱控制平面執行基礎架構工作，例如從 Artifact Registry 拉取自訂容器映像檔，或使用 CMEK 金鑰。沙箱內執行的程式碼絕無法存取。 |
| **沙箱內執行環境** | 無特殊權限的容器使用者（例如 shell 沙箱中的 `appuser`），背後是無特殊權限的租戶身分（`sandbox-untrusted`），在您的專案上沒有任何 Identity and Access Management (IAM) 角色 | 在沙箱 Pod 內執行不受信任的程式碼。沒有環境 Google Cloud 憑證，在您的專案或父 `ReasoningEngine` 上也沒有任何權限。 |

在沙箱內執行程式碼時，請牢記下列憑證與驗證邊界：

- **沒有環境憑證或中繼資料伺服器 token 存取權**：沙箱中的程式碼沒有您專案的 Application Default Credentials (ADC)，也無法查詢 Compute Engine 中繼資料伺服器（`169.254.169.254:80`）來鑄造 OAuth 2.0 存取 token、讀取服務帳戶金鑰，或檢查主機專案的中繼資料。
- **輸入呼叫端驗證**：您的代理程式或用戶端使用 IAM（`aiplatform.sandboxEnvironments.execute` 權限，包含在 `roles/aiplatform.user` 等角色中），或由 `generate_access_token` 或 `generate_browser_ws_headers` 產生的短效存取 token，向沙箱控制平面與資料平面進行驗證。
- **從沙箱內部驗證輸出呼叫**：由於沙箱沒有環境身分，任何直接從沙箱內部發出的外部 API 呼叫，都必須使用您明確提供的憑證。建議優先在 Agent Runtime 的父代理程式上執行需要驗證的 Google Cloud API 操作，只將必要的輸入資料傳入沙箱。如果沙箱內的程式碼必須直接呼叫外部服務，請為該次執行注入短效、範圍狹窄的 token，而不是傳入長效的服務帳戶金鑰。

### 網路輸出與網域允許清單

沙箱並未在沙箱或 `SandboxEnvironmentTemplate` 資源上提供內建的網域允許清單屬性。輸出網路行為取決於沙箱類型，以及範本上的 `egress_control_config` 設定：

- **[程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt)沙箱**：在沒有對外網際網路或 Virtual Private Cloud (VPC) 網路存取的情況下執行。
- **以範本為基礎的沙箱（[電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use.md.txt)、[Shell sandbox](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/shell-sandbox-quickstart.md.txt)與[自訂容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)）**：預設停用對外網際網路存取（`internet_access` 為 `False`）。
- **直接網際網路輸出（`internet_access: True` 且無 `network_attachment`）**：授予沙箱對公開 IP 位址（`0.0.0.0/0`）不受限制的對外存取權，同時網路政策會封鎖對私人 RFC 1918 位址範圍（`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`）與 link-local 中繼資料範圍（`169.254.0.0/16`）的存取。您無法在 `egress_control_config` 中直接指定允許或拒絕的網域清單。
- **以 VPC 控管進行網域允許清單與輸出篩選**：若要將沙箱限制在特定網域（FQDN）、URL 或 IP 範圍，請在範本上設定 `egress_control_config.network_attachment`，透過 [Private Service Connect (Private Service Connect) 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#control-egress)將所有沙箱輸出流量橋接至您的 VPC。流量進入您的 VPC 後，可使用下列方式強制執行網域允許清單與輸出政策：
  - **Cloud Next Generation Firewall (Cloud NGFW)**：建立全域網路防火牆政策輸出規則，允許特定的目的地 FQDN 或 IP 範圍，並拒絕所有其他對外流量（`0.0.0.0/0`）。
  - **Secure Web Proxy (Secure Web Proxy)**：將來自 Private Service Connect 子網路的輸出流量，經由 Secure Web Proxy 轉送，進行第 7 層 TLS 檢查與 URL 層級的允許清單控管。
  - **Cloud DNS 對等互連**：設定 `dns_peering_configs` 與私人的 Cloud DNS 區域，讓沙箱只透過您的 VPC 解析已核准的名稱，而不是使用公開 DNS 解析器。

逐步設定說明請參閱[使用沙箱設定 VPC Service Controls 與 Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#control-egress)。

### 稽核記錄與威脅偵測

沙箱的可觀測性與安全監控橫跨 Agent Platform API 的控制平面與資料平面、Agent Runtime 上的父代理程式，以及您的 VPC 網路。

#### Cloud Audit Logs 涵蓋範圍

對於向沙箱資源發出的 API 呼叫，Agent Platform 會以 `aiplatform.googleapis.com` 服務名稱與 `audited_resource` 受監控資源類型，寫入 [Cloud Audit Logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt) 項目，但不會為容器內產生的內部程序產生稽核記錄項目。下表彙整各邊界記錄的內容：

| 活動類型 | API 方法或操作 | 記錄類別 | 附註 |
|---|---|---|---|
| **沙箱與範本生命週期異動** | `CreateSandboxEnvironment`、`DeleteSandboxEnvironment`、`SnapshotSandboxEnvironment`、`PauseSandboxEnvironment`、`ResumeSandboxEnvironment`、`CreateSandboxEnvironmentTemplate`、`UpdateSandboxEnvironmentTemplate`、`DeleteSandboxEnvironmentTemplate`、`DeleteSandboxEnvironmentSnapshot` | Admin Activity（`ADMIN_WRITE`） | 預設一律啟用。記錄呼叫端身分、資源名稱與操作中繼資料。 |
| **沙箱與範本中繼資料讀取** | `GetSandboxEnvironment`、`ListSandboxEnvironments`、`GetSandboxEnvironmentTemplate`、`ListSandboxEnvironmentTemplates`、`GetSandboxEnvironmentSnapshot`、`ListSandboxEnvironmentSnapshots` | Data Access（`ADMIN_READ`） | 預設停用。為 `aiplatform.googleapis.com` 啟用 `ADMIN_READ` 記錄，即可稽核誰在檢查或列出沙箱。 |
| **資料平面指令執行與存取授權** | `ExecuteSandboxEnvironment`、`BidiExecuteSandboxEnvironment`、`AuthorizeSandboxEnvironmentAccess`、`ExecuteCode` | Data Access（`DATA_WRITE`） | 預設停用。為 `aiplatform.googleapis.com` 啟用 `DATA_WRITE` 記錄，即可稽核執行 RPC 與 token 產生。對於位於 VPC Service Controls 邊界內的資源，稽核記錄會省略請求與回應酬載。 |
| **容器內子程序、檔案寫入與互動式串流影格** | 由 shell 指令產生的子程序、檔案系統修改，以及透過開啟的 WebSocket、Chrome DevTools Protocol (CDP) 或 PTY 工作階段傳送的個別影格 | 不記錄於 Cloud Audit Logs | Cloud Audit Logs 記錄的是初始 API 呼叫（`ExecuteSandboxEnvironment`、`BidiExecuteSandboxEnvironment` 或 `AuthorizeSandboxEnvironmentAccess`），而非後續在 guest 內的系統呼叫或串流影格。 |
| **容器 `stdout` 與 `stderr` 輸出** | 在沙箱內執行指令的標準輸出與錯誤串流 | 在執行 API 回應中傳回 | Cloud Logging 的自動收集（例如 `reasoning_engine_stdout`）僅適用於父 `ReasoningEngine` runtime，不會收集沙箱子資源的記錄。請在 Agent Runtime 的父代理程式中記錄指令輸出，或參閱[管理沙箱](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/manage-sandboxes.md.txt#audit-logging-monitoring)。 |

#### 威脅偵測與監控

沙箱在 Google 代管的租戶專案中，使用 gVisor 核心隔離來強制執行 runtime 封閉控管，且不執行內建的 guest 內主機入侵偵測代理程式，也沒有自動化的部署前弱點掃描器。若要監控沙箱活動並偵測威脅，請結合下列控管措施：

- **啟用 Data Access 稽核記錄**：為 `aiplatform.googleapis.com` 啟用 `ADMIN_READ` 與 `DATA_WRITE` [Cloud Audit Logs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/audit-logging.md.txt)，以偵測未經授權的沙箱建立、存取 token 產生（`AuthorizeSandboxEnvironmentAccess`）或執行請求。
- **監控父代理程式行為**：啟用 [Agent anomaly detection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview.md.txt)，分析您各個 Agent Runtime 代理程式的追蹤記錄、工具呼叫與執行模式。
- **檢查 VPC 內的網路輸出**：使用 [Private Service Connect 介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-vpc-sc.md.txt#control-egress)將沙箱輸出流量橋接至您的 VPC，並在 Private Service Connect 子網路上啟用 VPC Flow Logs、Cloud NGFW 規則記錄、Secure Web Proxy 存取記錄與 Cloud DNS 查詢記錄，以偵測異常的對外連線或資料外洩企圖。
- **部署前掃描自訂容器映像檔**：使用[自訂容器（BYOC）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/custom-containers.md.txt)時，請在 Artifact Registry 中啟用弱點掃描，在 `SandboxEnvironmentTemplate` 參照映像檔 URI 之前，先找出有弱點的套件。
