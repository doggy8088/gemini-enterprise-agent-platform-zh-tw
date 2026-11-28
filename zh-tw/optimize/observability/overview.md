---
title: "可觀測性總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 中的代理程式可觀測性，能全面掌握
您已部署代理程式與 Model Context
Protocol (MCP) 伺服器的效能、行為與健康狀態。透過監控關鍵指標、追蹤執行路徑，
並從整體角度觀察多代理程式系統，您可以診斷問題、
最佳化資源消耗，並提升代理程式的可靠性。

本文件概述 Gemini Enterprise Agent Platform 中提供的可觀測性工具，包括全系統拓撲、個別代理程式監控，
以及 MCP 伺服器指標。

## 遙測設定

如要填入這些可觀測性資訊主頁、拓撲與追蹤記錄，您的代理程式
必須設定為以 OpenTelemetry 格式，將遙測資料傳送到
Google Cloud Observability 中的儲存系統。

請確認您的代理程式與 MCP 伺服器環境已正確設定，能發出
這類資料。內建的 Google Cloud 元件會自動以
OpenTelemetry 格式發出遙測。例如，Model Armor 原生就會發出
標準化遙測，讓您能直接在追蹤資料中無縫公開並監控即時
政策攔截，無需任何
自訂檢測。

代理程式遙測的設定說明與需求，請參閱下列
資源：

- 如要為使用 ADK 建構的代理程式進行檢測，請參閱 [使用 OpenTelemetry 為 ADK 應用程式進行檢測](https://docs.cloud.google.com/stackdriver/docs/instrumentation/ai-agent-adk.md.txt)。
- 如要為 Gemini Enterprise Agent Platform 上 Agent Runtime 中未使用 ADK 建構的代理程式進行檢測，請參閱 [AI 代理程式開發人員的可觀測性](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/ai-agent-developers.md.txt)。
- MCP 伺服器遙測請參閱 [使用 Cloud Trace 監控 MCP 工具使用情形](https://docs.cloud.google.com/mcp/monitor-mcp-tool-use-with-cloud-trace.md.txt)。
- Model Armor 遙測請參閱 [設定 Model Armor 記錄](https://docs.cloud.google.com/model-armor/configure-logging.md.txt)。

## 可觀測性訊號

Gemini Enterprise Agent Platform 透過指標、追蹤記錄與記錄檔提供可觀測性。

當您從 Registry 選取特定代理程式時，**Observability** 分頁
會提供一組針對性的資訊主頁，監控其運作健康狀態、
效能與基礎架構使用情形。使用 **Observability** 分頁內的左側導覽，
在下列檢視之間切換：

- **Overview：** 追蹤所選時間範圍內的高階使用情形，包括工作階段總數、每個工作階段的平均輪次，以及代理程式呼叫總數。時間序列圖表會顯示 token 使用量（輸入與輸出）、整體代理程式流量、延遲百分位數（p50、p95、p99）與錯誤率。
- **Evaluation：** 顯示用於持續品質評估的線上監控工具。其中包括追蹤平均回應品質、安全指標、幻覺率與工具使用品質的時間序列小工具。
- **Models：** 依底層基礎模型細分效能。您可以監控依特定模型區隔的 p95 延遲、呼叫總數、錯誤率、配額失敗與 token 使用量。
- **Tools：** 監控與代理程式連線的外部工具與服務。此檢視會詳列每個工具的 p95 延遲、呼叫次數與錯誤率，以及未呼叫任何工具的互動頻率。
- **Usage：** 提供代理程式執行階段環境的基礎架構層級指標，包括容器 CPU 配置、容器記憶體配置與 token 使用量。
- **Logs：** 顯示可篩選的原始代理程式記錄檔串流，包括嚴重程度、時間戳記與執行摘要，以便深入疑難排解。如需更多資訊，請參閱 [查看代理程式記錄檔](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt#view-logs)。

除了 **Observability** 分頁上的資訊主頁之外，您也可以使用
代理程式的 **Traces** 分頁，檢查特定
工作階段的逐步執行情形，包括 span 與輸入／輸出的有向無環圖。如需
更多資訊，請參閱 [查看 Agent Traces](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)。您也可以使用
**Topology** 分頁，查看該單一代理程式的特定傳入與傳出依附關係。

對於 MCP 伺服器，您可以監控請求次數與 p95 請求持續時間，以追蹤
使用情形與回應能力。

## 稽核代理程式動作

為了支援企業安全與法規遵循稽核，Gemini Enterprise Agent Platform 使用
*雙重歸屬記錄*，將代理程式活動記錄在 Cloud Logging 中。當
代理程式代表某人執行某個動作或呼叫工具時（使用者委派
權限），稽核與執行記錄檔會同時記錄以 SPIFFE 為基礎的
[代理程式身分](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-identity-overview.md.txt#spiffe-identity)
（稽核記錄檔中為 `principal://...`，或執行記錄檔中為 `spiffe://...`），以及
發起該動作的人類使用者身分。當代理程式以自身
權限自主行動時，記錄檔會將該動作直接歸屬到唯一的代理程式身分。

稽核人員與安全管理員可以在 Cloud Logging 中，透過篩選記錄
查詢中的 `is_agentic=true` 旗標，隔離並檢視代理程式發起的
事件。將 `is_agentic=true` 與代理程式身分或使用者主體結合，
讓您能追蹤端對端執行路徑，並驗證所有
代理程式互動中的政策執行情形。

### 緊急停止與政策傳播預期

因應安全事件或代理程式異常行為時，Agent Platform
提供兩個互補層級來停止代理程式活動：

- **立即終止執行階段或重新導向流量**：刪除 Agent Runtime 上已部署的代理程式（`runtimes.delete` 或 `reasoningEngines.delete`），會立即終止其容器執行個體、停止進行中的工作階段與串流呼叫，並在刪除作業完成後，永久使該代理程式的 SPIFFE 代理程式身分失效。或者，您可以使用 `trafficSplitManual`，將 100% 的根流量重新導向到已知良好的修訂版本，或透過更新 `spec.deployment_spec.agent_gateway_config`，封存先前存在的修訂版本。
- **以政策為基礎的存取權撤銷**：在 Agent Gateway 執行的 Unified Access Policies (UAPs) (UAPs) 中新增 `DENY` 規則（`iamEnforcementMode: "ENFORCE"`），或套用 Identity and Access Management (IAM) (IAM) 拒絕政策或撤銷角色，會封鎖傳出的工具與 API 呼叫，同時保留執行階段容器以供鑑識分析。不過，UAP 與 IAM 政策更新是最終一致的：直接的政策變更通常在 2 分鐘內生效，但全球傳播可能需要長達 7 分鐘或更久（請參閱 [存取權變更傳播](https://docs.cloud.google.com/iam/docs/access-change-propagation.md.txt)），而 `principalSet` 或群組成員資格更新可能需要數分鐘到數小時才能同步。政策更新會在新的授權檢查時評估，除非重新授權，否則不會強制關閉已建立的串流連線。

在進行中的事件期間如需立即的緊急停止開關，除了套用政策拒絕規則外，請刪除代理程式執行階段
或重新導向其修訂版本的流量。逐步說明請參閱
[緊急停止與存取權撤銷](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents.md.txt#emergency-stop)。

### 遙測與安全發現延遲

不同的可觀測性與安全控制措施，運作在不同的擷取與
評估排程上。瞭解這些延遲預期，有助於事件
應變人員區分內嵌執行與非同步威脅
偵測。

下表彙整 Agent Platform 中每個遙測與安全訊號的評估模型與預期延遲：

| 訊號或控制措施 | 評估與擷取模型 | 典型延遲 |
|---|---|---|
| **Cloud Audit Logs 與 Agent Gateway 請求記錄檔** (`cloudaudit.googleapis.com/*`, `networkservices.googleapis.com/gateway_requests`) | 在評估 API 呼叫與閘道授權檢查時同步產生，然後擷取到 Logging。 | 接近即時（通常在數秒內即可在 Logs Explorer 中搜尋）。狹窄的 CLI 新鮮度篩選條件（例如 `--freshness=6h`）偶爾可能遺漏最近才建立索引的項目；驗證近期事件時請使用 `--freshness=1d`。 |
| **Agent Runtime 執行記錄檔** (`aiplatform.googleapis.com/reasoning_engine_stdout`, `reasoning_engine_stderr`) | 從執行階段容器非同步串流到 Logging。 | 通常在發出後數秒內可見。 |
| **Cloud Trace 中的分散式追蹤記錄** | 在 OpenTelemetry span 完成時非同步匯出，並受設定的 `samplingRate` 與 `parentBasedSampling` 規則影響。 | 通常在 span 完成後數秒內即可搜尋。 |
| **Cloud Monitoring 指標** | 定期從 Agent Runtime、Agent Gateway 與異常偵測管線取樣。 | 每 60 到 120 秒取樣一次，在 Metrics Explorer 與資訊主頁中的可見延遲最高為 180 到 420 秒。 |
| **內嵌政策執行** (Agent Gateway, Identity-Aware Proxy, Model Armor) | 在即時請求路徑上同步評估，在工具呼叫、MCP 請求或模型提示詞完成之前進行。 | 即時內嵌攔截（後處理延遲為零）。 |
| **[Agent Anomaly Detection](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview.md.txt) 與 Security Command Center (Security Command Center) 發現** (`AGENT_SESSION_ANOMALY`) | 在工作階段記錄檔與追蹤記錄擷取之後，透過多層偵測管線以頻外方式非同步評估，為即時代理程式回應增加的延遲為零。 | 初始範圍啟用約需 40 分鐘。異常指標每 120 秒取樣一次（可見延遲最高 420 秒），且在確認的發現出現在 [Security Command Center](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/view-security-findings.md.txt) 之前，還會套用額外的同步延遲。 |

### 稽核記錄檔的防竄改保留

Cloud Audit Logs 項目在設計上不可變：Logging
寫入稽核記錄檔項目後，其酬載與中繼資料無法修改。Admin
Activity 與 System Event 稽核記錄檔儲存在 `_Required` 記錄檔值區中，
該值區強制執行固定的 400 天保留期限，且無法修改或
刪除。

根據預設，Data Access 稽核記錄檔 (`cloudaudit.googleapis.com/data_access`)、
Policy Denied 記錄檔 (`cloudaudit.googleapis.com/policy_denied`)、
Agent Gateway 請求記錄檔
(`networkservices.googleapis.com/gateway_requests`)，以及雙重歸屬代理程式
執行記錄檔 (`is_agentic=true`)，會路由到 `_Default` 記錄檔值區，
保留期限為 30 天。

如要為法規遵循
證據強制執行防竄改、寫入一次、多次讀取 (WORM) 的保留，請將代理程式稽核與閘道記錄檔路由到自訂 Logging
值區，設定自訂保留期限（1 到 3,650 天），並
永久鎖定該值區。鎖定 Logging 值區是
不可逆的動作，會防止任何人（包括專案擁有者與
組織管理員）刪除該值區、在保留期限到期前刪除記錄檔項目，或縮短保留期限。

如要使用 Google Cloud CLI 為代理程式稽核記錄檔建立並鎖定自訂 Logging 值區，
請執行下列指令：

```bash
gcloud logging buckets create BUCKET_ID \
    --location=LOCATION \
    --retention-days=RETENTION_DAYS \
    --project=PROJECT_ID

gcloud logging buckets update BUCKET_ID \
    --location=LOCATION \
    --locked \
    --project=PROJECT_ID
```

請替換下列項目：

- `BUCKET_ID`：稽核記錄檔值區的唯一識別碼（例如 `agent-audit-worm-bucket`）。
- `LOCATION`：值區位置（例如 `global`、`us` 或 `eu`）。
- `RETENTION_DAYS`：保留記錄檔項目的天數（介於 `1` 與 `3650` 之間）。
- `PROJECT_ID`：您的 Google Cloud 專案 ID。

如要保護已鎖定的記錄檔值區，避免其父專案被
刪除時一併遭到移除，請在該
專案上放置 [專案留置權](https://docs.cloud.google.com/resource-manager/docs/project-liens.md.txt)。或者，您可以將稽核記錄檔匯出到設定了鎖定保留政策的 Cloud Storage 值區（[Bucket Lock](https://docs.cloud.google.com/storage/docs/bucket-lock.md.txt)）。
如需更多資訊，請參閱 [設定與管理記錄檔值區](https://docs.cloud.google.com/logging/docs/buckets.md.txt)。

### 將稽核記錄檔匯出到 SIEM

為了集中安全監控、關聯與長期法規遵循
封存，您可以持續將代理程式稽核記錄檔、Agent Gateway
授權決策與 `is_agentic=true` 執行記錄檔匯出到
Google Security Operations (Google SecOps)，或第三方 Security
Information and Event Management (SIEM) 系統。

您可以設定專案層級的 Logging 接收器，或
組織層級或資料夾層級的
[彙總接收器](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks.md.txt)，將記錄檔路由到
下列目的地：

- **Google Security Operations**：將 Cloud Audit Logs、Agent Gateway 記錄檔，以及來自 Security Command Center 的 `AGENT_SESSION_ANOMALY` 發現，原生或透過 Pub/Sub 或 Cloud Storage 資訊提供，擷取到 Google SecOps，以便與企業安全遙測一同調查代理程式工作階段。設定說明請參閱 [將 Google Cloud 資料匯出到 Google SecOps](https://docs.cloud.google.com/chronicle/docs/ingestion/cloud/ingest-gcp-logs)。
- **Pub/Sub (Pub/Sub)**：將代理程式稽核記錄檔即時串流到 Pub/Sub 主題，供第三方 SIEM 平台（例如 Splunk、Datadog 或 QRadar）透過 Pub/Sub 訂閱或 Dataflow 連接器擷取。詳情請參閱 [將記錄檔路由到 Pub/Sub](https://docs.cloud.google.com/logging/docs/export/configure_export_v2.md.txt#dest-create)。
- **BigQuery (BigQuery) 或 Observability Analytics**：將記錄檔匯出到 BigQuery 資料集，或將已啟用 Observability Analytics 的記錄檔值區連結到 BigQuery，跨代理程式身分、使用者委派與閘道政策拒絕執行 SQL 法規遵循查詢。
- **Cloud Storage**：將批次 JSON 記錄檔匯出到已啟用 [Bucket Lock](https://docs.cloud.google.com/storage/docs/bucket-lock.md.txt) 的 Cloud Storage 值區，進行長期不可變封存。

如要建立將代理程式稽核與閘道
記錄檔串流到 Pub/Sub 主題以供 SIEM 擷取的 Logging 接收器，請完成下列
步驟：

1. 建立記錄檔接收器，並使用包含篩選條件來擷取
   Cloud Audit Logs、Agent Gateway 請求記錄檔、
   Agent Runtime 記錄檔與雙重歸屬項目 (`is_agentic=true`)：

   ```bash
   gcloud logging sinks create SINK_NAME \
       pubsub.googleapis.com/projects/DESTINATION_PROJECT_ID/topics/TOPIC_ID \
       --log-filter='logName:("cloudaudit.googleapis.com" OR "networkservices.googleapis.com%2Fgateway_requests" OR "aiplatform.googleapis.com%2Freasoning_engine") OR jsonPayload.is_agentic=true OR labels.is_agentic="true"' \
       --project=PROJECT_ID
   ```

   請替換下列項目：
   - `SINK_NAME`：記錄檔接收器的名稱（例如 `agent-audit-siem-sink`）。
   - `DESTINATION_PROJECT_ID`：託管目的地 Pub/Sub 主題的專案 ID。
   - `TOPIC_ID`：您的 SIEM 訂閱的 Pub/Sub 主題 ID。
   - `PROJECT_ID`：您要從中匯出記錄檔的專案 ID。如要跨整個組織匯出，請將 `--project=PROJECT_ID` 替換為 `--organization=ORGANIZATION_ID --include-children`。
2. 擷取接收器的寫入者服務帳戶身分，並在目的地主題上授予它
   Pub/Sub Publisher 角色 (`roles/pubsub.publisher`)：

   ```bash
   WRITER_IDENTITY=$(gcloud logging sinks describe SINK_NAME \
       --project=PROJECT_ID \
       --format='value(writerIdentity)')

   gcloud pubsub topics add-iam-policy-binding TOPIC_ID \
       --project=DESTINATION_PROJECT_ID \
       --member="${WRITER_IDENTITY}" \
       --role="roles/pubsub.publisher"
   ```

## OpenTelemetry 生成式 AI 慣例

代理程式追蹤記錄與提示詞及回應記錄檔，高度仰賴
[生成式 AI 系統的 OpenTelemetry 語意慣例](https://opentelemetry.io/docs/specs/semconv/gen-ai/)，
以標準化生成式 AI 遙測的擷取、結構化與回報方式。

遵循這些慣例對代理程式追蹤至關重要，因為它建立了
一種通用、與供應商無關的格式，用於描述複雜的多步驟代理程式
工作流程，例如工具執行、擷取步驟與 token 消耗。這種
標準化有助於在 Google Cloud 內外不同的可觀測性
後端與分析工具之間無縫互通。

## 後續步驟

- 以拓撲圖 [查看代理程式關係](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/topology.md.txt)。
- [查看代理程式追蹤記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/observability/traces.md.txt)，以偵錯代理程式行為。
- [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)。
