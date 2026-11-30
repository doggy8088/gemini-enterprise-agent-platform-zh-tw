---
title: "Agent 異常偵測總覽"
original_title: "Agent Anomalies Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview"
lastmod: "2026-11-26T04:22:37+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product is subject to the "Pre-GA Offerings Terms" in the General Service
> Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1)
> and the
> [Generative AI Service Specific Terms](https://cloud.google.com/terms/service-terms#20),
> as well as the
> [Additional Terms
> for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos?e=48754805).
>
>
> When you use this product with AI Agents, the terms applicable to AI Agents in
> the Agreement apply.
>
>
> Pre-GA products are available "as is" and might have limited support. For more
> information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

> [!CAUTION]
> **注意：**本產品僅開放給已核准的使用者，且使用者須在瀏覽器中以白名單中的電子郵件地址登入。如要申請使用本產品，請先閱讀本頁瞭解必要條件，並填寫本頁底部的表單。

Agent Anomaly Detection（Agent 異常偵測）提供以推理為基礎的動態監督與稽核層，專為自主企業 AI agent 設計。傳統應用程式安全工具只會掃描靜態程式碼中的漏洞，或在網路邊界檢查流量；相較之下，Agent Anomaly Detection 會評估 agent 即時的推理追蹤、工具互動與執行流程，並使用內建偵測器偵測可疑意圖、政策違規與行為異常。

Agent Anomaly Detection 的核心是一套多層式異常分析架構，以非同步方式分析 agent 工作階段活動。透過擷取 OpenTelemetry 記錄與執行追蹤，這項服務能判斷 agent 是否超出預期運作範圍，且不會為即時的 agent 工作流程增加執行延遲。

## 主要優勢

Agent Anomaly Detection 包含下列功能：

| 優勢或功能 | 說明 |
|---|---|
| **非同步近即時安全防護** | 遙測資料（記錄與追蹤）在頻外處理，維持 agent 的快速回應時間。多層式分析模型能在維持成本效益的同時，提供近即時的評估。 |
| **以推理為基礎的意圖分析** | 異常分析會針對標記的追蹤進行推理，區分複雜的業務邏輯與未經授權的行為。 |
| **全面威脅偵測** | 內建預設偵測器，開箱即用地稽核 agent 專屬的安全風險，涵蓋 [OWASP Agentic 安全威脅 Top 10 中列出的威脅模式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview.md.txt#threat-categories)，包括工具濫用、權限濫用、agent 連鎖故障、失控行為與資源耗竭。 |
| **與 Security Command Center 整合** | Google Cloud 上 agent 的異常發現結果會直接呈現在 Security Command Center 中，便於集中安全管理、搜尋與事件追蹤。如需 Security Command Center 的相關資訊，請參閱 [Security Command Center 總覽](https://docs.cloud.google.com/security-command-center/docs/activate-scc-overview.md.txt)。**注意：**這項整合需要 [Security Command Center 支援的方案層級](https://docs.cloud.google.com/security-command-center/docs/service-tiers.md.txt)之一：Standard、Premium 或 Enterprise。 |
| **與 Cloud Monitoring 整合** | 偵測與涵蓋範圍指標會寫入 Cloud Monitoring，你可以在其中繪製圖表、加入資訊主頁，並用於快訊政策。如需詳細資訊，請參閱[在 Cloud Monitoring 中監控異常指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/audit/agent-anomalies#cloud-monitoring)。 |

## 最新消息

Agent Anomaly Detection（預覽版）於 **2026 年 11 月 12 日**新增下列功能：支援以 ADK for Python 2.12.0 以上版本建構、且在 Google Cloud 之外執行的 agent，例如在 Amazon Web Services（AWS）或 Microsoft Azure 上執行。這類 agent 會將追蹤與記錄匯出至你的 Google Cloud 專案，並透過 Workload Identity Federation 進行驗證。如需詳細資訊，請參閱
[Agent Anomaly Detection：保護其他雲端上的 agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/audit/agent-anomalies-other-clouds)。

Agent Anomaly Detection（預覽版）於 **2026 年 11 月 2 日**新增下列功能：支援自動註冊 agent，會自動為專案中發現的符合資格 agent 啟用監控。

Agent Anomaly Detection 預覽版功能於 **2026 年 10 月 22 日**新增下列功能：

- **支援 Google Kubernetes Engine 上的 ADK**：監控以 Agent Development Kit（ADK）（2.1.0 以上版本）建構、並部署在你的 [GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/kubernetes-engine-overview.md.txt) 叢集（`GKE_WORKLOAD`）上的 agent。
- **支援 Cloud Run**：監控部署為 [Cloud Run](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run.md.txt) 服務（`CLOUD_RUN_SERVICE`）的 agent。只要將 OpenTelemetry 追蹤匯出至 Cloud Trace、將記錄匯出至 Cloud Logging，Cloud Run 服務就會自動被發現並列在「設定」頁面中，你可以在該頁面為其啟用 Agent Anomaly Detection。

## 多層式偵測系統

為了在評估涵蓋範圍與成本之間取得平衡，Agent Anomaly Detection 採用多層式偵測系統，分析 agent 記錄以找出並回報異常工作階段：

- **第 1 層（輕量 ML 偵測器）**：高速的統計模型與輕量機器學習模型可找出初步的離群值與下游遙測趨勢，對基準流量進行降採樣。
- **第 2 層（異常分析）**：異常分析以非同步方式評估標記的工作階段，產生威脅判定結果與自然語言說明推理。
- **第 3 層（呼叫層級分析）**：深入分析對話追蹤中個別工具的執行、執行狀態與參數歷史記錄。

## 可用性

Agent Anomaly Detection 適用於符合下列條件的 agent。符合條件的 agent 會自動被 Agent Anomaly Detection 認定為**受監控 agent**（服務知道該 agent 的存在，但除非啟用該 agent，否則不會對其記錄執行任何分析，也不會產生費用）。受監控的 agent 可以啟用主動異常分析：當區域 `AgentAnomalyDetectionScope` 啟用自動註冊 agent 時，於發現時自動啟用；或在
Google Cloud console 中或透過 API 逐一手動啟用。

- **相容的執行環境**：部署在 Agent Runtime（Reasoning Engine）、Cloud Run（`CLOUD_RUN_SERVICE`）、Google Kubernetes Engine（`GKE_WORKLOAD`），或 Amazon Web Services（AWS）、Microsoft Azure 等其他雲端平台（`AGENT_TYPE_OTHER`）。如為其他雲端平台上的 agent，請參閱 [Agent Anomaly Detection：保護其他雲端上的 agent](https://docs.cloud.google.com/gemini-enterprise-agent-platform/audit/agent-anomalies-other-clouds)。
- **ADK 版本**：使用 ADK for Python 2.1.0 以上版本建構（Google Cloud 之外的 agent 需 2.12.0 以上版本）。
- **記錄與可觀測性值區**：兩個值區都必須與你的 Agent Anomaly Detection 範圍位於相同位置（例如美國或歐盟多區域）。如為美國多區域的範圍，記錄值區也可以位於 `global` 位置（例如預設的 `_Default` 記錄值區），但可觀測性值區不行。如為歐盟多區域的範圍，請使用位於 `eu` 位置的記錄值區。
- **遙測擷取**：使用 ADK 啟用 OpenTelemetry 追蹤與記錄。Google Cloud 之外的 agent 必須透過 Telemetry API（`telemetry.googleapis.com`）匯出 span 與記錄。
- **中繼資料擷取**：原始遙測已設定為擷取提示詞輸入與回應輸出內容。
- **主動追蹤**：ADK 設定中的 `enable_tracing` 旗標未明確設為 `false`。
- **權限與存取**：區域掃描器的服務帳戶對使用中的記錄與可觀測性值區具有足夠的讀取權限。記錄值區應已[啟用 Log Analytics 與 Observability Analytics](https://docs.cloud.google.com/logging/docs/log-analytics.md.txt)。
- **主動資料流**：agent 必須有主動的資料；系統無法驗證設定，也無法註冊沒有遙測資料的 agent。

不符合這些條件的 agent 無法被
Agent Anomaly Detection 發現，也不會出現在
可啟用的受監控 agent 清單中。

## 威脅類別

Agent Anomaly Detection 持續監控 agent 活動，
並依與 agentic 安全架構對齊的關鍵類別標記風險：

- **工具濫用（OWASP ASI02）**：偵測工具以不安全或非預期方式使用的情形，例如危險的工具鏈接、參數操縱，或間接提示詞注入。
- **身分權限濫用（OWASP ASI03）**：識別因動態信任委派、人格偽造、記憶體升級，或混淆代理人（confused deputy）漏洞所導致的未經授權行為。
- **Agentic 連鎖故障（OWASP ASI08）**：監控 agent 工作流程中的故障傳播、無限執行迴圈、震盪重試與回饋迴圈放大。
- **失控 agent（OWASP ASI10）**：當 agent 拋棄其宣告的角色、繞過安全護欄，或偏離指定的系統指令時進行標記。
- **資源耗竭**：偵測蓄意或失控的運算、LLM tokens 或網路頻寬過度消耗。

## 申請試用 Agent Anomaly Detection

如要申請試用 Agent Anomaly Detection，請填寫此表單：
[Agent Anomaly Detection 存取申請表單](https://forms.gle/rS5haEt4mHPFnRqe9)。

## 使用 Agent Anomaly Detection

如果你已申請並獲准使用 Agent Anomaly Detection，請參閱
[Agent Anomaly Detection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/audit/agent-anomalies)
瞭解使用說明。

如需動手實作的逐步教學——部署範例 agent、啟用
Agent Anomaly Detection，並產生第一筆異常發現結果——
請參閱部落格文章
[Securing Your Agents: A Hands-On Guide to Agent Anomaly Detection](https://developers.googleblog.com/securing-your-agents-a-hands-on-guide-to-agent-anomaly-detection/)
及其
[配套筆記本](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_agent_anomaly_detection.ipynb)。
