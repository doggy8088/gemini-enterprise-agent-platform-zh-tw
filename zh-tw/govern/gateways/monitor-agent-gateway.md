---
title: "監控 Agent Gateway"
original_title: "Monitor Agent Gateway"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway"
lastmod: "2026-11-20T00:25:38+00:00"
---

使用本頁瞭解如何檢視記錄、監控請求，以及追蹤經由您的 Agent Gateway 部署路由之流量的分散式追蹤。

## Cloud Logging

Agent Gateway 記錄使用 `networkservices.googleapis.com/Gateway` 受監控資源產生。

您可以使用這些記錄監控對 Gateway 的存取請求，包括 Agent Gateway 以試行模式部署時建立的記錄。如要跨 Identity-Aware Proxy (IAP) Unified Access Policies (UAP)、Semantic Governance 政策、Model Armor 與 VPC Service Controls 查詢試行違規記錄，並產生彙整的「原本會被封鎖」報告，請參閱[跨控制措施稽核試行政策違規](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/dry-run-report)。

### 檢視特定 Gateway 的記錄

如要檢視特定 Gateway 的記錄，請完成下列步驟。

### 主控台查詢

1. 在 Google Cloud 主控台中，前往 **Logs Explorer** 頁面。

   [前往 Logs Explorer](https://console.cloud.google.com/logs)
2. 點按 **Show query** 切換開關。

3. 將下列內容貼入查詢欄位。

   ```
   resource.type="networkservices.googleapis.com/Gateway"
   resource.labels.location="REGION"
   resource.labels.gateway_name="AGENT_GATEWAY_NAME"
   ```

   請替換下列項目：
   - `REGION`：您的 Gateway 所在區域。
   - `AGENT_GATEWAY_NAME`：您的 Gateway 名稱。
4. 點按 **Run query**。

### Agent Platform 記錄名稱

如要在 **Logs Explorer** 中查詢特定類型的記錄條目，您可以使用 `logName` 欄位依記錄名稱篩選查詢。下表說明 Agent Gateway 與代理程式端作業產生的主要記錄名稱：

| 記錄名稱 | 說明 |
|---|---|
| `projects/PROJECT_ID/logs/networkservices.googleapis.com%2Fgateway_requests` | Gateway 允許與拒絕決策的記錄。 |
| `projects/PROJECT_ID/logs/cloudaudit.googleapis.com%2Fdata_access` | IAP `AuthorizeUser` 決策的 Cloud Audit Logs。 |
| `projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr` | 代理程式端啟動與執行錯誤（推理引擎 `stderr`）。 |
| `projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout` | 代理程式端標準輸出（推理引擎 `stdout`）。 |

將 `PROJECT_ID` 替換為您的 Google Cloud 專案 ID。

如果您使用 Model Armor 進行內容淨化，這些記錄會分開輸出。查詢 Model Armor 記錄的操作說明請參閱[在 Logs Explorer 中檢視原始內容安全記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/monitor-content-security#view-raw-logs)。
**重要：** 查詢記錄時，過窄的新鮮度視窗（例如指令列查詢中的 `--freshness=6h`）有時即使記錄是最近產生的，也可能回傳零列。如果您的查詢回傳空白結果，請嘗試放寬搜尋視窗（例如放寬至 `--freshness=1d`），確認記錄功能是否已停用。

### 記錄的內容

Agent Gateway 記錄條目包含可用於監控與偵錯 Gateway 進出流量的資訊。

| 欄位 | 欄位格式 | 欄位類型：必填或選填 | 說明 |
| 欄位 | 欄位格式 | 欄位類型：必填或選填 | 說明 |
|---|---|---|---|
| **severity** **insertID** **timestamp** **receiveTimestamp** **trace** **traceSampled** **logName** | [LogEntry](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt) | 必填 | 記錄條目中所述的一般欄位。 |
| **httpRequest** | [HttpRequest](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt#HttpRequest) | 必填 | 記錄 HTTP 請求的通用通訊協定。 |
| **resource** | [MonitoredResource](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/MonitoredResource.md.txt) | 必填 | `MonitoredResource` 是與記錄條目關聯的資源類型。Agent Gateway 的資源類型為 `networkservices.googleapis.com/Gateway`。 |
| **jsonPayload** | 物件（[Struct](https://developers.google.com/protocol-buffers/docs/reference/google.protobuf?_ga#struct) 格式） | 必填 | 以 JSON 物件表達的記錄條目酬載。該 JSON 物件包含下列 Agent Gateway 欄位：- `agentGatewayInfo`：包含 Agent Gateway 請求的相關資訊。- `mcpInfo`：包含請求的 MCP 方法（例如 "tools/list" 或 "tools/call"）資訊，以及與該方法關聯的主要參數（如有）。例如在 "tools/call" 方法的情況下，該參數即為工具名稱。- `agentRegistryResource`：與請求比對到的 MCP 伺服器、代理程式或端點的 Agent Registry 資源名稱。- 您也可以查看 [`serviceExtensionsInfo`](https://docs.cloud.google.com/service-extensions/docs/monitor-lb-callouts.md.txt#what-is-logged-for-callouts) 欄位的詳細資訊，瞭解處理該請求的授權擴充功能（IAP、Model Armor 或其他）的相關資訊。 |

### 政策傳播與記錄擷取延遲

當您更新 Gateway 存取規則或調查安全事件時，請將下列傳播與擷取視窗納入考量：

- **Unified Access Policies (UAPs) (UAPs) 傳播**：由 Agent Gateway 強制執行的 UAP 更新（例如新增 `DENY` 規則，或將 `iamEnforcementMode` 從 `"DRY_RUN"` 切換為 `"ENFORCE"`）為最終一致。直接的政策變更通常在 2 分鐘內生效，但可能需要 7 分鐘以上才能在全球傳播（請參閱[存取變更傳播](https://docs.cloud.google.com/iam/docs/access-change-propagation.md.txt)）。`principalSet` 的成員資格變更可能需要數分鐘至數小時才能同步。
- **緊急流量中止**：UAP 規則會在 Agent Gateway 的新授權檢查時評估，不會終止代理程式容器，也不會強制關閉已建立的串流連線。如要在作用中的事件期間立即中止已遭入侵或行為異常的代理程式，除了套用 Gateway 拒絕規則外，還需刪除代理程式執行階段或重新路由其修訂版本流量。操作說明請參閱[緊急停止與存取權撤銷](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#emergency-stop)。
- **記錄、追蹤與發現項目的延遲**：Agent Gateway 會在請求路徑上同步評估 IAP 與 Model Armor 政策，並近乎即時地寫入 `networkservices.googleapis.com/gateway_requests` 與 `cloudaudit.googleapis.com/data_access`（`AuthorizeUser`）記錄條目（通常在數秒內即可在 Logs Explorer 中搜尋）。匯出至 Trace 的分散式追蹤 span 也會在 span 完成後數秒內出現，而來自 [Agent Anomaly Detection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview.md.txt) 的頻外威脅偵測則是非同步評估（請參閱[遙測與安全發現項目延遲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt#telemetry-finding-latency)）。

### 將 Gateway 稽核記錄保留並匯出至 SIEM

如要將 Agent Gateway 存取決策保存為防竄改的合規證據，並集中進行威脅監控，您可以鎖定 Logging 值區，並將 Gateway 記錄串流至 Security Information and Event Management (SIEM) 平台：

- **防竄改保留（鎖定的記錄值區）**：將 `networkservices.googleapis.com/gateway_requests` 與 `cloudaudit.googleapis.com/data_access` 記錄路由至自訂 Logging 值區，設定保留期限（`--retention-days`）並永久鎖定該值區（`gcloud logging
  buckets update BUCKET_ID --location=LOCATION
  --locked`），以強制執行寫入一次、多次讀取 (WORM) 的合規儲存。逐步操作說明請參閱[稽核記錄的防竄改保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt#tamper-evident-retention)。
- **SIEM 匯出**：建立 Logging sink（或組織層級的[彙整 sink](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks.md.txt)），並設定納入篩選器 `logName:("networkservices.googleapis.com%2Fgateway_requests" OR "cloudaudit.googleapis.com%2Fdata_access")`，將 Gateway 的允許與拒絕決策持續匯出至 Google Security Operations (Google SecOps)、Pub/Sub（供第三方 SIEM 擷取）、BigQuery 或 Cloud Storage。gcloud CLI sink 建立指令與篩選器範例請參閱[將稽核記錄匯出至 SIEM](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview.md.txt#siem-export)。

## Cloud Monitoring

Agent Gateway 會將部分 Service Extensions 指標匯出至 Monitoring。如果您將授權委派給 Service Extensions，可以使用這些指標監控與您的擴充功能之間的流量。詳情請參閱 [Cloud Load Balancing callouts 的記錄與監控](https://docs.cloud.google.com/service-extensions/docs/monitor-lb-callouts#monitoring_metrics_for_callouts)。

### 可觀測性資訊主頁

Agent Gateway 提供可觀測性資訊主頁，讓您監控、稽核並偵錯經由 Gateway 路由的流量：

- **記分卡 (Scorecards)**：追蹤嘗試授權的總次數、授權失敗次數，以及每秒請求數。
- **圖表 (Charts)**：以圖表呈現一段時間內的授權失敗率 (%) 與每秒請求數。
- **輸出流量記錄**：查看輸出查詢的詳細記錄，包括 `403` 拒絕、傳送至未註冊端點的流量，以及整體流量趨勢。

使用下列步驟，在 Google Cloud 主控台中存取某個 Gateway 的可觀測性資訊主頁：

1. 在 Google Cloud 主控台中，前往 **Agent Gateway** 頁面。

   [前往 Agent Gateway](https://console.cloud.google.com/agent-platform/gateways)
2. 點按您要監控的 Gateway 名稱。

3. 點按 **Observability** 分頁。

**資訊主頁資料需求**

Agent Gateway 可觀測性資訊主頁使用 Observability Analytics 顯示資料。如果資訊主頁未載入資料，請確認您已[將 `_Default` 記錄值區升級為使用 Observability Analytics](https://docs.cloud.google.com/logging/docs/buckets#upgrade-bucket)。資訊主頁會從 `_Default` 值區的 [`_AllLogs` 檢視](https://docs.cloud.google.com/logging/docs/logs-views#auto-create-views)擷取資料。

## 使用 Cloud Trace

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Agent Gateway 與 Cloud Trace 整合，為代理程式工作負載提供端對端請求可觀測性。由於 Agent Gateway 是 AI 代理程式的中央控制點，啟用 Trace 後，您就能瞭解請求如何從您的代理程式出發，經由 Gateway 並跨越多個 Google Cloud 服務、工具、代理程式與 MCP 伺服器。透過追蹤跨越這些服務邊界的請求流程，Trace 為您的代理程式架構提供完整的分散式追蹤。

使用 Trace，您可以達成下列目標：

- **精確偵錯代理程式互動**：追蹤請求跨服務邊界的完整歷程，找出延遲瓶頸與失敗的後端呼叫。
- **尊重上游取樣決策**：使用*以父項為基礎的取樣 (parent-based sampling)*，在上游代理程式或用戶端啟動追蹤時維持端對端追蹤連續性，確保高優先順序請求被完整擷取，同時不提高例行流量的基準取樣率。
- **以開放標準統一可觀測性**：以 OpenTelemetry 與 W3C TraceContext 標準為基礎，追蹤能將脈絡無縫傳播至您的 AI 代理程式、Agent Gateway、目標 MCP 伺服器或工具，以及第三方監控平台。
- **加速根本原因分析**：使用 `trace_id` 將追蹤 span 直接與 Gateway 請求記錄及指標相互關聯，更快排解正式環境問題。

如要進一步瞭解 Trace，請參閱 [Cloud Trace 總覽](https://docs.cloud.google.com/trace/docs/overview)。

### 必要的角色

您必須在專案上具有下列 Identity and Access Management (IAM) 角色：

- 如要設定與更新追蹤政策：Compute Network Admin (`roles/compute.networkAdmin`) 或 Compute Admin (`roles/compute.admin`)
- 如要在 Google Cloud 主控台中檢視追蹤：Cloud Trace User (`roles/cloudtrace.user`)

此外，如要允許 Agent Gateway 將追蹤 span 寫入 Trace，您必須將 [Cloud Trace Agent 角色](https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtrace#cloudtrace.agent)（`roles/cloudtrace.agent`）授予下列服務帳戶：

- Compute Engine 服務代理程式：`service-PROJECT_NUMBER@compute-system.iam.gserviceaccount.com`
- Network Security 服務代理程式：`service-PROJECT_NUMBER@gcp-sa-networksecurity.iam.gserviceaccount.com`
- Agent Gateway 服務代理程式：`service-PROJECT_NUMBER@gcp-sa-agentgateway.iam.gserviceaccount.com`
- 代理程式或用戶端工作負載服務帳戶：如果發起呼叫的 AI 代理程式或用戶端工作負載啟動了追蹤，並將自己的父 span 匯出至 Trace，則該工作負載的服務帳戶或附加至代理程式的自訂服務帳戶也必須在專案上獲授 `roles/cloudtrace.agent` 角色。否則，只有 Agent Gateway 的子 span 會被寫入，父 span 將在 Trace 中缺失。

將 `PROJECT_NUMBER` 替換為您的 Google Cloud 專案編號。

如需授予角色的更多資訊，請參閱[管理專案、資料夾與組織的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

### 啟用追蹤

如要為 Agent Gateway 啟用追蹤，請建立可觀測性政策 YAML 檔案，並使用 gcloud CLI 匯入。

1. 建立名為 `tracing-policy.yaml` 的設定檔案：

   ```yaml
   name: "projects/PROJECT_ID/locations/REGION/telemetryPolicies/POLICY_NAME"
   telemetryTarget:
     resources: # You can attach a policy to multiple gateways
     - "//networkservices.googleapis.com/projects/PROJECT_ID/locations/REGION/agentGateways/AGENT_GATEWAY_NAME"
   displayName: "Tracing policy for Agent Gateway traffic"
   tracingConfiguration:
     samplingRate: SAMPLING_RATE
     parentBasedSampling:
       enabled: ENABLE_PARENT_BASED_SAMPLING
       samplingRate: PARENT_BASED_SAMPLING_RATE
   ```

   請替換下列項目：
   - `PROJECT_ID`：您的 Google Cloud 專案 ID。
   - `REGION`：您的 Gateway 所在區域（例如 `europe-west1`）。
   - `POLICY_NAME`：可觀測性政策的名稱（例如 `my-agw-tracing-policy`）。
   - `AGENT_GATEWAY_NAME`：您的 Gateway 名稱。
   - `SAMPLING_RATE`：要追蹤的請求比例。設定為 `0.0` 至 `1.0` 之間的值。對於高流量的正式環境，建議使用 1%（`0.01`）或 0.1%（`0.001`）的比例，以平衡可觀測性與擷取成本。
   - `ENABLE_PARENT_BASED_SAMPLING`：控制是否尊重上游呼叫者傳入的 `traceparent` 標頭中的取樣位元。設定為 `true` 或 `false`。
   - `PARENT_BASED_SAMPLING_RATE`：要追蹤的預先取樣請求比例。設定為 `0.0` 至 `1.0` 之間的值。例如 `1.0` 表示追蹤 100% 的預先取樣請求。
2. 匯入可觀測性政策：

   ```
   gcloud beta network-services telemetry-policies import POLICY_NAME \
      --source=tracing-policy.yaml \
      --location=REGION
   ```

### 檢視追蹤

啟用分散式追蹤並透過 Gateway 傳送流量後，您可以在 Google Cloud 主控台中檢視追蹤詳細資訊：

1. 在 Google Cloud 主控台中，前往
   ![](https://docs.cloud.google.com/static/stackdriver/images/trace-explorer-icon.png)
   **Trace explorer** 頁面：

   [前往 **Trace explorer**](https://console.cloud.google.com/traces/explorer)

   <br />

   您也可以使用搜尋列找到此頁面。
2. 在 **Filter** 列中，輸入追蹤篩選運算式（例如依延遲門檻、HTTP 狀態碼或請求 URI 篩選），或依特定追蹤 ID 搜尋。

   如要進一步瞭解如何使用 Trace explorer UI，請參閱[尋找並探索追蹤](https://docs.cloud.google.com/trace/docs/finding-traces.md.txt)。

   ### Trace explorer

   ![Trace 中的 Trace Explorer 檢視。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/cloud-trace-details-view.png) Trace 中的 Trace explorer 檢視

   ### Trace 時間軸檢視

   ![Trace 中的時間軸檢視。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/cloud-trace-timeline-view.png) Trace 中的時間軸檢視

   ### Trace 圖形檢視

   ![Trace 中的圖形檢視。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/cloud-trace-graph-view.png) Trace 中的圖形檢視

### 將追蹤與記錄及指標相互關聯

Agent Gateway 在追蹤、記錄與指標之間提供無縫的相互關聯：

- **記錄與追蹤關聯**：寫入 Logging 的每個 Gateway 請求記錄條目都包含一個 `trace` 欄位，格式為：`projects/PROJECT_ID/traces/TRACE_ID`。

  - 在 [**Logs Explorer**](https://console.cloud.google.com/logs) 中，點按記錄條目，然後選取 **View trace details**，即可直接前往 Trace 中對應的 span。
  - 在 Trace 中，點按 **Trace Details** 窗格上的 **Show logs**，即可查看與該請求關聯的所有 Gateway 請求記錄。
- **指標關聯**：將 Monitoring 指標（例如 `networkservices.googleapis.com/agentgateway/total_latencies`）中觀察到的延遲尖峰與追蹤 span 明細相互比較，判斷延遲尖峰是發生在 Gateway 內部，還是目的地工具或伺服器。

### 疑難排解

本節說明常見問題及其解決方式。

- **追蹤未出現在 Cloud Trace 中**：

  1. 確認您的專案已啟用 Cloud Trace API (`cloudtrace.googleapis.com`)：

     ```
     gcloud services enable cloudtrace.googleapis.com --project=PROJECT_ID
     ```
  2. 確認所有必要的服務帳戶都已獲授必要的 [Cloud Trace Agent IAM 角色（`roles/cloudtrace.agent`）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/gateways/monitor-agent-gateway#trace-roles)。

  3. 確認可觀測性政策存在於正確的區域，且參照了適當的 Agent Gateway：

     ```
     gcloud beta network-services telemetry-policies describe POLICY_NAME \
         --location=REGION
     ```
  4. 檢查設定的 `samplingRate`。如果流量低或取樣率低，追蹤可能不會立即被擷取。如要確認追蹤功能正常運作，您可以暫時將政策更新為使用 100% 取樣（`samplingRate: 1.00`）。測試完成後，請還原為正式環境的比例。

- **追蹤 span 不完整**：

  如果追蹤 span 以獨立或未連接的根追蹤形式出現，而非您的應用程式請求的子 span，請執行下列操作：
  1. 確認您的可觀測性政策中已啟用 `parentBasedSampling`（設為 `true`）。
  2. 確認發起呼叫的 AI 代理程式或工作負載的服務帳戶已在專案上獲授 Cloud Trace Agent 角色（`roles/cloudtrace.agent`），以便父 span 能匯出至 Trace。
  3. 確認您的應用程式使用已啟用分散式追蹤脈絡傳播的 OpenTelemetry SDK，讓 W3C `traceparent` 標頭能跨服務邊界傳播。如需更多資訊，請參閱 [OpenTelemetry TraceContext propagator 文件](https://opentelemetry.io/docs/concepts/context-propagation/)。

## 後續步驟

程式碼研究室

### [程式碼研究室：使用 Agent Platform 治理代理式工作負載](https://codelabs.developers.google.com/cloudnet-agent-gateway)


瞭解如何使用 Gemini Enterprise Agent Platform 上的 Agent Gateway 治理代理式工作負載。

疑難排解

### [排解 Agent Gateway 疑難](https://docs.cloud.google.com/gemini-enterprise-agent-platform/troubleshooting/troubleshoot-agent-gateway.md.txt)


瞭解如何排解 Agent Gateway 連線問題。
