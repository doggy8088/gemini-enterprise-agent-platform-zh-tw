---
title: "監控語意治理"
original_title: "Monitor Semantic Governance"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/monitor-semantic-governance"
lastmod: "2026-11-20T00:25:16+00:00"
---

語意治理政策引擎在檢查代理程式請求時，會自動收集並處理營運指標。您可以利用這些指標，觀察有多少代理程式請求受到治理、政策產生了哪些判定、政策評估消耗了多少 LLM 推論資源，以及強制執行管線的端到端效能表現。

## 事前準備

在政策引擎執行的專案上，啟用 Cloud Monitoring API（`monitoring.googleapis.com`）。詳情請參閱[啟用 API](https://docs.cloud.google.com/monitoring/api/enable-api.md.txt)。

## 總覽

語意治理政策引擎會自動將指標匯出至 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs.md.txt)。資料點會在兩個層級發出：

- **請求層級** — 政策引擎檢查的每個代理程式請求。以 `semantic_governance/request_*` 回報。
- **評估層級** — 政策引擎對受檢流量執行的每次語意政策評估。單次評估在內部可能會考量多個附加的政策，但只計數一次。以 `semantic_governance/evaluation_*` 回報。

## 支援的內建指標

所有指標都與語意治理政策引擎的受監控資源 [`aiplatform.googleapis.com/SemanticGovernancePolicyEngine`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/SemanticGovernancePolicyEngine) 關聯，並以下列資源標籤識別：

- `resource_container`：消費者專案編號。
- `location`：政策引擎執行的區域，例如 `us-central1`。

| 指標 | 類型 | 單位 | 測量內容 |
|---|---|---|---|
| `aiplatform.googleapis.com/semantic_governance/request_count` | `DELTA` `INT64` | `1{request}` | 政策引擎在該區域檢查的代理程式請求數量。`request_type` 標籤可區分 LLM 呼叫、工具呼叫與其他流量。 |
| `aiplatform.googleapis.com/semantic_governance/request_latencies` | `DELTA` `DISTRIBUTION` | `s` | 政策引擎為每個受檢請求增加的端到端實際執行延遲分布。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_count` | `DELTA` `INT64` | `1{evaluation}` | 政策引擎執行的語意政策評估次數。每次受檢的模型回應計為一次評估，不論考量了多少個附加政策。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_latencies` | `DELTA` `DISTRIBUTION` | `s` | 每次政策引擎評估的延遲分布。 |
| `aiplatform.googleapis.com/semantic_governance/evaluation_token_count` | `DELTA` `INT64` | `1{token}` | 政策引擎評估所消耗的 LLM token 數量。 |

### 各指標的標籤

每個指標都帶有額外標籤，供切分資料使用：

| 指標 | 標籤 | 值 |
|---|---|---|
| `request_count` | `method` | HTTP 方法，例如 `"POST"`、`"GET"`。 |
|   | `status_code` | HTTP 狀態碼，例如 `"200"`。 |
|   | `status` | 語意評估結果，例如 `"OK"`、`"MODEL_ERROR"`、`"EVALUATION_ERROR"`、`"INTERNAL_ERROR"`。 |
|   | `request_type` | 被攔截的輸出流量類型，例如 `"LLM"`、`"TOOL"`、`"OTHER"`、`"UNKNOWN"`。 |
| `request_latencies` | `method`、`status`、`request_type` | 與 `request_count` 相同。 |
| `evaluation_count` | `final_verdict` | 引擎回傳的判定：`"ALLOW"` 或 `"DENY"`。 |
| `evaluation_latencies` | `final_verdict` | 與 `evaluation_count` 相同。 |
| `evaluation_token_count` | `category` | 使用的 token 類型，例如 `"INPUT"`、`"OUTPUT"`、`"THINKING"`。 |

通用的各資源標籤（`resource_container`、`location`）在每個指標上都可使用。

## 查看指標

您可以使用 [Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt)，在 Google Cloud 控制台查看內建的政策引擎指標：

1. 若要取得在 **Metrics Explorer** 中查看指標的權限，請管理員在您的專案上授予您 [Monitoring Viewer](https://docs.cloud.google.com/monitoring/access-control.md.txt#monitoring.viewer) 角色（`roles/monitoring.viewer`）。

2. 前往 Google Cloud 控制台的 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
3. 選取您的 Google Cloud 專案。

4. 按一下 **Select a metric** 開啟搜尋列。

5. 在搜尋列輸入 **Semantic governance policy engine**，然後按一下該資源。

6. 按一下 **semantic_governance** 指標類別，再按一下某個指標，例如 **Evaluation Count**。

7. 視需要依標籤篩選（例如 `final_verdict = DENY`）、跨標籤彙總，並調整時間範圍。

## 透過 API 查詢指標

您也可以使用 [Cloud Monitoring v3 API](https://docs.cloud.google.com/monitoring/api/v3.md.txt) 或 [Prometheus Query Language (PromQL)](https://docs.cloud.google.com/monitoring/promql.md.txt) 查詢指標。

> [!TIP]
> **提示：** 在 `curl` 範例中，這個 shell 別名可能很方便：`alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'`。

### 列出可用的指標定義

```bash
gcurl "https://monitoring.googleapis.com/v3/projects/PROJECT_ID/metricDescriptors?filter=metric.type=starts_with(%22aiplatform.googleapis.com/semantic_governance%22)"
```

回應應包含[前述表格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/monitor-semantic-governance.md.txt#built-in-metrics)所列五個指標的定義。

### 查詢某個區域的 DENY 比率

下列 PromQL 查詢會回傳某個區域在 5 分鐘滾動視窗內，結果為 `DENY` 的政策評估比例：

```promql
sum(
  rate(
    aiplatform_googleapis_com:semantic_governance_evaluation_count{
      monitored_resource='aiplatform.googleapis.com/SemanticGovernancePolicyEngine',
      location='REGION',
      final_verdict='DENY'
    }
    [5m]
  )
)
/
sum(
  rate(
    aiplatform_googleapis_com:semantic_governance_evaluation_count{
      monitored_resource='aiplatform.googleapis.com/SemanticGovernancePolicyEngine',
      location='REGION'
    }
    [5m]
  )
)
```

關於無流量視窗的除以零處理，以及其他比率指標的最佳做法，請參閱[關於指標比率](https://docs.cloud.google.com/monitoring/charts/metric-ratios.md.txt)。

## 建立快訊

您可以將這些指標用於快訊政策。常見範例如下：

- **MODEL_ERROR 比率升高**：當 `request_count` 樣本中 `status = MODEL_ERROR` 的比例在滾動視窗內超過門檻時發出快訊。
- **延遲 SLO 違規**：當 `evaluation_latencies` 的第 99 百分位數在指定期間內超過目標延遲時發出快訊。
- **DENY 異常暴增**：當 DENY 比率（見前述 PromQL 範例）超過門檻時發出快訊，這可能表示政策設定錯誤或流量模式發生變化。

如需在這些指標上建立門檻快訊的逐步操作說明，請參閱 Gemini Enterprise Agent Platform 上 Agent Runtime 的[設定監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#create-alerts)中的快訊範例。其操作說明可直接套用；只要將範例中使用的 Agent Runtime on Gemini Enterprise Agent Platform 指標，換成政策引擎的受監控資源與前述任一指標即可。

另請參閱 [Alerting 總覽](https://docs.cloud.google.com/monitoring/alerts.md.txt)了解 Cloud Monitoring 快訊的一般概念，並參閱 [JSON 格式的範例政策](https://docs.cloud.google.com/monitoring/alerts/policies-in-json.md.txt)取得更多快訊政策範例。

## 相關文件

- [語意治理政策總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview.md.txt)
- [AI Platform 指標完整清單](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)
- [指標類型與種類](https://docs.cloud.google.com/monitoring/api/v3/kinds-and-types.md.txt)
- [指標模型的組成要素](https://docs.cloud.google.com/monitoring/api/v3/metric-model.md.txt)
