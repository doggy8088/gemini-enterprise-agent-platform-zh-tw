---
title: "監控"
original_title: "Monitoring"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring"
lastmod: "2026-11-20T00:25:24+00:00"
---

Agent Runtime 會自動收集並處理已部署代理程式的
營運指標。您可以使用這些指標瞭解代理程式的效能與
健康狀態，無需手動設定。

本文說明如何在 Google Cloud 主控台中查看
內建指標、建立自訂指標與設定快訊，來監控 Agent Runtime 中的代理程式。如需進階監控，您也可以使用
PromQL 或 Cloud Monitoring API 查詢指標。

## 總覽

您可以直接使用 Agent Runtime 搭配 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs.md.txt)，
無需任何額外設定。代理程式的內建指標會
自動收集，並在 Google Cloud 主控台的 Cloud Monitoring 頁面中視覺化呈現。

### 支援的內建指標

系統支援下列代理程式指標，並與 Agent Runtime 受監控資源
[`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/ReasoningEngine) 關聯：

- 請求數（Request count）
- 請求延遲（Request latencies）
- 容器 CPU 配置時間
- 容器記憶體配置時間

如需指標類型、單位、標籤，以及延遲與
取樣週期的詳細資訊，請參閱 [AI Platform 指標完整清單](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)。

#### ADK 遙測指標

對於版本 \>= 2.6.0 的 Agent Development Kit (ADK) 代理程式，`GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY` 會啟用額外的內建指標，其設計符合 OpenTelemetry 的[生成式 AI 語意慣例](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-metrics.md)。

這些指標會以使用者定義指標的形式，匯出至[設定您的 Google Cloud 專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/setup.md.txt#project)中專案底下的 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs.md.txt)。此環境變數也會啟用追蹤與記錄（請參閱[為代理程式寫入追蹤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt#write-traces)）。

## 查看代理程式的指標

您可以在 Google Cloud 主控台中使用
[Metrics Explorer](https://docs.cloud.google.com/monitoring/charts/metrics-explorer.md.txt) 查看代理程式的內建指標：

1. 若要取得在 **Metrics Explorer** 中查看指標的權限，請您的
   管理員在您的專案上授予您
   [Monitoring Viewer](https://docs.cloud.google.com/monitoring/access-control.md.txt#monitoring.viewer) 角色
   （`roles/monitoring.viewer`）。

2. 在 Google Cloud 主控台中前往 **Metrics Explorer**：

   [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
3. 選取您的 Google Cloud 專案。

4. 點選 **Select a metric**（選取指標）開啟搜尋列。

5. 在搜尋列中輸入 **Gemini Enterprise Agent Platform Reasoning Engine**，然後點選 **Gemini Enterprise Agent Platform Reasoning Engine**。

6. 點選 **Reasoning_engine** 指標類別，然後點選某個指標，例如 **Request count**（請求數）。

7. 選用：設定額外的標籤篩選條件、彙總元素，並調整
   時間範圍。

依預設，Metrics Explorer 中 **Request count** 指標的
圖表會以預設時間間隔對齊資料點，並將資料點繪製為每秒請求數（速率指標）。

> [!NOTE]
> **注意：** 標籤分為資源標籤（所有指標共用，例如 `resource_container`、`location`、`reasoning_engine_id`）與指標標籤（個別指標專屬，例如 **Request Count** 指標的 `response_code`）。如需標籤的詳細資訊，請參閱[指標模型的組成要素](https://docs.cloud.google.com/monitoring/api/v3/metric-model.md.txt)。

對於以 Agent Development Kit 為基礎的代理程式，您也可以在 Google Cloud 主控台中使用
[Agent Runtime
資訊主頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#view-metrics)查看代理程式的指標。

## 查詢代理程式的指標

您也可以透過
[Prometheus Query Language (PromQL)](https://docs.cloud.google.com/monitoring/promql.md.txt) 或
[Cloud Monitoring v3 API](https://docs.cloud.google.com/monitoring/api/v3.md.txt) 查詢指標。PromQL 提供
更多指標篩選、彙總與轉換的選項，而
Cloud Monitoring API 則可讓您以程式化方式列出並查詢所有原始資料
點。

### 使用 PromQL 查詢指標

您可以使用 PromQL 以自訂時間
間隔對齊並彙總資料點，並將轉換後的資料點繪製為絕對請求數
（而非每秒請求數）。下列範例依 Agent
Engine 執行個體 ID（`RESOURCE_ID`）與回應代碼
（`RESPONSE_CODE`）篩選資料：

> [!NOTE]
> **注意：** 在 Metrics Explorer 的 PromQL 查詢中，預設時間間隔以 `${__interval}` 表示，並會依時間範圍自動設定。`${__interval}` 的值與所選時間範圍成正比。如果您查詢較長期間的指標，`${__interval}` 的值會動態設定為較大的值。如需時間序列對齊的詳情，請參閱[對齊：序列內正規化](https://docs.cloud.google.com/monitoring/api/v3/aggregation.md.txt#alignment-intro)。

```promql
sum_over_time(
  increase(
      aiplatform_googleapis_com:reasoning_engine_request_count{
          monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
          reasoning_engine_id='RESOURCE_ID',
          response_code='RESPONSE_CODE'
      }
      [10m]
  )
  [10m:10m]
)
```

您可以計算標示為特定錯誤回應代碼（例如 `500`）的請求
與請求總數的比率，來查詢*錯誤率*（失敗請求的百分比）：

```promql
sum_over_time(
  sum(
    rate(
      aiplatform_googleapis_com:reasoning_engine_request_count{
        monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
        reasoning_engine_id='RESOURCE_ID',
        response_code='500'
      }
      [10m]
    )
  )
  [10m:10m]
)
/
sum_over_time(
  sum(
    rate(
      aiplatform_googleapis_com:reasoning_engine_request_count{
        monitored_resource='aiplatform.googleapis.com/ReasoningEngine',
        reasoning_engine_id='RESOURCE_ID',
      }
      [10m]
    )
  )
  [10m:10m]
)
```

如需比率指標的最佳做法與限制，請參閱[關於指標比率](https://docs.cloud.google.com/monitoring/charts/metric-ratios.md.txt)。如需如何為錯誤率指標設定快訊的範例，請參閱 [JSON 格式的範例政策](https://docs.cloud.google.com/monitoring/alerts/policies-in-json.md.txt)。

### 使用 Cloud Monitoring API 查詢指標

您可以使用 Cloud Monitoring API 進行下列操作：

- 取得 Agent Runtime 受監控資源定義

- 列出可用的代理程式指標定義

- 查詢 `request_count` 的時間序列資料

所有 Agent 指標都與 Agent Platform
受監控資源
[`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/ReasoningEngine) 關聯。

您可以透過
[APIs Explorer](https://docs.cloud.google.com/monitoring/api/apis-explorer.md.txt)、特定語言的用戶端
程式庫或指令列叫用這些 API。請參閱
[文件](https://docs.cloud.google.com/monitoring/custom-metrics/reading-metrics.md.txt)，瞭解如何透過 APIs Explorer 與用戶端程式庫讀取指標
。下列範例示範
在指令列中的用法，具體來說是 `curl` 工具。

> [!TIP]
> **提示：** 使用 `curl` 呼叫 API 時，您需要驗證請求。詳情請參閱[驗證以使用 REST](https://docs.cloud.google.com/docs/authentication/rest.md.txt)。這個 shell 別名可能會派上用場：`$ alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'`。

#### 取得 Agent Platform 受監控資源定義

下列指令使用 [`projects.monitoredResourceDescriptors`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.monitoredResourceDescriptors.md.txt) 擷取受監控資源的定義，
以及所有可用於篩選的標籤：

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/monitoredResourceDescriptors/aiplatform.googleapis.com/ReasoningEngine
```

標籤應包含 `resource_container`、`location` 與
`reasoning_engine_id`。

#### 列出可用的代理程式指標定義

下列指令使用 [`projects.metricDescriptors`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors.md.txt) 擷取 Agent Platform 的所有指標與標籤篩選條件：

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/metricDescriptors?filter='metric.type=starts_with("aiplatform.googleapis.com/reasoning_engine")'
```

結果應包含下列指標的定義及其
專屬標籤：

- `aiplatform.googleapis.com/reasoning_engine/request_count`
- `aiplatform.googleapis.com/reasoning_engine/request_latencies`
- `aiplatform.googleapis.com/reasoning_engine/cpu/allocation_time`
- `aiplatform.googleapis.com/reasoning_engine/memory/allocation_time`

#### 查詢 `request_count` 的時間序列資料

您可以搭配 `interval`、`filter` 與
`aggregation` 等參數，使用 [`projects.timeSeries.list`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries.md.txt) 查詢時間序列資料。

下列範例示範如何查詢特定代理程式執行個體在特定時間窗內的 `request_count`
指標原始資料點：

> [!NOTE]
> **注意：** 某些字元需要進行 URL 編碼。

```bash
gcurl https://monitoring.googleapis.com/v3/projects/PROJECT_ID/timeSeries?filter='metric.type="aiplatform.googleapis.com/reasoning_engine/request_count"%20AND%20resource.labels.reasoning_engine_id="RESOURCE_ID"&interval.endTime=2025-03-26T11:00:0.0-08:00&interval.startTime=2025-03-26T10:00:0.0-08:00'
```

請替換下列項目：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">RESOURCE_ID</var>：Agent Platform 執行個體 ID。這並非永遠都是必要的。您可以在同一個專案內跨多個 Agent Platform 執行個體查詢。
- `interval.startTime` 與 `interval.endTime`：時間間隔的開始（含）與結束（不含），採 RFC 3339 格式。例如，世界協調時間（UTC）為 `"2025-03-26T11:22:33Z"`，太平洋標準時間（PST）為 `"2025-03-26T11:22:33-08:00"`。完整定義與更多範例請參閱 [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339)。

您應該會收到類似下列的回應：

```json
{
  "timeSeries": [
    {
      "metric": {
        "labels": {
          "response_code": "200",
          "response_code_class": "2xx"
        },
        "type": "aiplatform.googleapis.com/reasoning_engine/request_count"
      },
      "resource": {
        "type": "aiplatform.googleapis.com/ReasoningEngine",
        "labels": {
          "reasoning_engine_id": "RESOURCE_ID",
          "location": "LOCATION",
          "project_id": "PROJECT_ID"
        }
      },
      "metricKind": "DELTA",
      "valueType": "INT64",
      "points": [
        {
          "interval": {
            "startTime": "2025-03-26T18:55:27.001Z",
            "endTime": "2025-03-26T18:56:27Z"
          },
          "value": {
            "int64Value": "25"
          }
        },
        {
          "interval": {
            "startTime": "2025-03-26T18:54:27.001Z",
            "endTime": "2025-03-26T18:55:27Z"
          },
          "value": {
            "int64Value": "36"
          }
        }
        // ... more data points ...
      ]
    }
    // ... potentially more time series with other response codes ...
  ],
  "unit": "1"
}
```

如需回應格式的詳情，請參閱
[`projects.timeSeries.list`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries/list.md.txt#body.response_body)
。

## 為代理程式建立自訂指標

如果內建的代理程式指標無法涵蓋您的特定使用案例，您可以定義自訂指標。您可以使用下列方法建立自訂指標：

- [以記錄為基礎的指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt)：觀察大量記錄項目中的趨勢與模式。

- [使用者定義指標](https://docs.cloud.google.com/monitoring/custom-metrics.md.txt)：未由 Google Cloud 定義的指標，例如擷取應用程式專屬資料或用戶端系統資料。

### 以記錄為基礎的指標

下列步驟示範如何為範例工作流程建立並使用以記錄為基礎的指標（`tool_calling_count`），在此工作流程中，多個代理程式會呼叫多個工具，而您
想要計算工具叫用次數：

1. 指定您的工具在每次被呼叫時寫入一筆記錄項目。例如，
   `"tool-\<tool-id\> invoked by agent-\<agent-id\>"`。

2. 透過 Google Cloud 主控台建立新的計數器類型以記錄為基礎的指標：

   1. 在 Google Cloud 主控台中前往 **Log-based Metrics**（以記錄為基礎的指標）頁面：

      [前往 Log-based Metrics](https://console.cloud.google.com/logs/metrics)
   2. 在 **User-defined metrics**（使用者定義指標）一節中，點選 **Create metric**（建立指標）。
      **Create log-based metric**（建立以記錄為基礎的指標）窗格隨即出現。

   3. 在 **Metric type**（指標類型）中，選取 **Counter**（計數器）

   4. 在 **Details**（詳情）一節中，輸入 **Log-based metric name**（以記錄為基礎的指標名稱）。例如
      `tool_calling_count`。選用：輸入 **Description**（說明）與 **Units**（單位）。

   5. 在 **Filter selection**（篩選條件選取）一節中，進行下列操作：

      1. 在 **Select project or log bucket**（選取專案或記錄值區）下拉式清單中，選取
         **Project logs**（專案記錄）

      2. 在 **Build filter**（建構篩選條件）欄位中，使用[記錄查詢語言](https://docs.cloud.google.com/logging/docs/view/logging-query-language.md.txt)輸入記錄篩選條件。
         例如：

         ```sql
         resource.type="aiplatform.googleapis.com/ReasoningEngine"
         resource.labels.reasoning_engine_id="RESOURCE_ID"
         textPayload =~ "tool-\d+ invoked by agent-\d+" -- assuming both tool and agent IDs are numeric
         ```
   6. 在 **Labels**（標籤）一節中，點選
      **Add label**（新增標籤）按鈕，新增兩個標籤。

      1. 對於第一個標籤，進行下列操作：

         1. 在 **Label name**（標籤名稱）欄位中，輸入 `tool`。

         2. 在 **Field name**（欄位名稱）欄位中，輸入 `textPayload`。

         3. 在 **Regular expression**（規則運算式）欄位中，輸入 `(tool-\d+) invoked by agent-\d+`。

      2. 對於第二個標籤，進行下列操作：

         1. 在 **Label name**（標籤名稱）欄位中，輸入 `agent`。

         2. 在 **Field name**（欄位名稱）欄位中，輸入 `textPayload`。

         3. 在 **Regular expression**（規則運算式）欄位中，輸入 `tool-\d+ invoked by (agent-\d+)`。

      > [!TIP]
      > **提示：** 如果專案中已經有這類工具叫用記錄，點選 **Preview**（預覽）即可測試 `tool` 與 `agent` 的規則運算式。

      1. 點選 **Done**（完成）。
   7. 點選 **Create metric**（建立指標）。

3. 若要查看 `tool_calling_count` 指標及其關聯記錄，請在 Google Cloud 主控台中進行下列操作：

   1. 在 Google Cloud 主控台中前往 **Metrics Explorer** 頁面：

      [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
   2. 點選 **Select a metric**（選取指標）開啟搜尋列。

   3. 在搜尋列中輸入 **Gemini Enterprise Agent Platform Reasoning Engine**，然後點選 **Gemini Enterprise Agent Platform Reasoning Engine**。

   4. 點選 **Logs-based metrics**（以記錄為基礎的指標）指標類別，然後點選 **Logging/user/tool_calling_count**。如有需要，調整時間範圍。

   5. （選用）依標籤 `tool` 與 `agent` 篩選。

      - 若要取得所有代理程式對特定工具的總叫用次數，
        將篩選標籤 `tool` 設為該工具 ID 的值。

      - 若要取得特定代理程式對所有工具的總叫用次數，
        將篩選標籤 `agent` 設為該代理程式 ID 的值。

      選用：將 **Sum By** 設為 `tool` 或 `agent`，取得依不同工具或代理程式區分的總計數。

> [!NOTE]
> **注意：** 新的以記錄為基礎的指標與同一個代理程式受監控資源 [`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/ReasoningEngine) 關聯，因此您可以依賴 `reasoning_engine_id` 等標籤進行篩選與彙總。

如需如何寫入代理程式記錄的操作說明，請參閱[記錄代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt)，
如需以記錄為基礎的指標的詳情，請參閱[以記錄為基礎的指標總覽](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt)。

### 使用者定義指標

下列步驟示範如何為範例工作流程建立並使用使用者定義指標（`token_count`），在此工作流程中，多個代理程式會呼叫多個模型，而您
想要計算已消耗 token 的總數（假設您會追蹤自應用程式啟動以來，每個叫用代理程式與目標模型所使用的 token 數量）：

1. 呼叫 [`projects.metricDescriptors.create`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors/create.md.txt)
   並提供下列參數，定義自訂指標類型：

   - `name`：URL 字串，例如 `projects/PROJECT_ID`

   - `Request body`：[`MetricDescriptor`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.metricDescriptors.md.txt#MetricDescriptor)
     物件：

     ```json
     {
       "name": "token_count",
       "description": "Token Consumed by models.",
       "displayName": "Token Count",
       "type": "custom.googleapis.com/token_count",
       "metricKind": "CUMULATIVE",
       "valueType": "INT64",
       "unit": "1",
       "labels": [
         {
           "key": "model",
           "valueType": "STRING",
           "description": "Model."
         },
         {
           "key": "agent",
           "valueType": "STRING",
           "description": "Agent."
         }
       ],
       "monitoredResourceTypes": [
         "generic_node"
       ]
     }
     ```

     新指標 `token_count` 以 `Cumulative`（累積）種類建立，
     代表自應用程式
     啟動以來的 token 總數。如需 `Cumulative` 指標的詳情，請參閱[指標種類與類型](https://docs.cloud.google.com/monitoring/api/v3/kinds-and-types.md.txt)
     。標籤 `model` 與
     `agent` 分別代表目標大型語言模型（LLM）的名稱與叫用代理程式。

   1. 您可以在 **Metrics Explorer** 中找到 `token_count` 指標：

      1. 在 Google Cloud 主控台中前往 **Metrics Explorer** 頁面：

      [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
      1. 點選 **Select a metric**（選取指標）開啟搜尋列。

      2. 在搜尋列中輸入 **Generic node**，然後點選 **Custom metrics**（自訂指標）。

      3. 點選 **Token Count**。

   > [!NOTE]
   > **注意：** 此步驟只需要執行一次。

2. 呼叫 [`projects.timeSeries.create`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.timeSeries/create.md.txt) 並提供下列參數，將資料點寫入新指標：

   - `name`：URL 字串，例如 `projects/PROJECT_ID`

   - `Request body`：[`TimeSeries`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/TimeSeries.md.txt)
     物件清單：

     ```json
     {
       "timeSeries": [
         {
           "metric": {
             "type": "custom.googleapis.com/token_count",
             "labels": {
               "model": "model-1",
               "agent": "agent-1"
             }
           },
           "resource": {
             "type": "generic_node",
             "labels": {
               "project_id": "PROJECT_ID",
               "node_id": "RESOURCE_ID",
               "namespace": "",
               "location": "us-central1"
             }
           },
           "points": [
             {
               "interval": {
                 "startTime": "2025-03-26T10:00:00-08:00",
                 "endTime": "2025-03-26T10:01:00-08:00"
               },
               "value": {
                 "int64Value": 15
               }
             }
           ]
         },
         {
           "metric": {
             "type": "custom.googleapis.com/token_count",
             "labels": {
               "model": "model-1",
               "agent": "agent-2"
             }
           },
           "resource": {
             "type": "generic_node",
             "labels": {
               "project_id": "PROJECT_ID",
               "node_id": "RESOURCE_ID",
               "namespace": "",
               "location": "us-central1"
             }
           },
           "points": [
             {
               "interval": {
                 "startTime": "2025-03-26T10:00:00-08:00",
                 "endTime": "2025-03-26T10:01:00-08:00"
               },
               "value": {
                 "int64Value": 20
               }
             }
           ]
         }
         // ... more time series ...
       ]
     }
     ```

     > [!NOTE]
     > **注意：** 標籤值的每個組合都會形成一個時間序列，需要在 `projects.timeSeries.create` 請求中個別回報。此步驟需要由您的程式碼定期執行。計數 `value` 會持續不遞減，直到應用程式重新啟動時重設為零。如需 `startTime` 與 `endTime` 的具體要求，請參閱 [`TimeInterval`](https://docs.cloud.google.com/monitoring/api/ref_v3/rest/v3/projects.snoozes.md.txt#TimeInterval) 中的 `CUMULATIVE` 指標說明。

3. 資料點透過 Cloud Monitoring API 上傳後，您
   可以透過 Google Cloud 主控台查看新指標 `token_count`：

   1. 在 Google Cloud 主控台中前往 **Metrics Explorer** 頁面：

      [前往 Metrics Explorer](https://console.cloud.google.com/monitoring/metrics-explorer)
   2. 點選 **Select a metric**（選取指標）開啟搜尋列。

   3. 在搜尋列中輸入 **Generic node**，然後點選 **Custom metrics**（自訂指標）。

   4. 點選 **Token Count**。如有需要，調整時間範圍並設定 `model` 或 `agent` 的標籤值。

> [!NOTE]
> **注意：** 新的使用者定義指標與 Agent Engine 受監控資源 [`aiplatform.googleapis.com/ReasoningEngine`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/ReasoningEngine) 沒有關聯。如需建立與使用使用者定義指標的進一步指引，請參閱[使用者定義指標總覽](https://docs.cloud.google.com/monitoring/custom-metrics.md.txt)。

## 為代理程式建立快訊

您可以將指標與快訊搭配使用。詳情請參閱
[快訊總覽](https://docs.cloud.google.com/monitoring/alerts.md.txt)。

下列範例
示範如何為 `request_latencies` 指標建立閾值快訊，
讓您在延遲於指定期間內超過預先定義的值時收到通知：

1. 在 Google Cloud 主控台中前往 **Alerting**（快訊）頁面：

   [前往 Alerting](https://console.cloud.google.com/monitoring/alerting)
2. 點選 **Create Policy**（建立政策）。**Create alerting policy**（建立快訊政策）頁面隨即開啟。

   1. 在 **Policy configuration mode**（政策設定模式）中，選取 **Builder**（建構工具）。

   2. 在 **Select a metric**（選取指標）下拉式選單中，選取
      `Agent Platform Reasoning Engine` -\> `reasoning_engine` -\> `Request Latency`（請求延遲）。

   3. 在 **Add filters**（新增篩選條件）一節中，選用：設定篩選條件（例如
      `reasoning_engine_id`、`response_code`）。

   4. 在 **Transform data**（轉換資料）一節中，將 **Rolling window**（滾動時間窗）與
      **Rolling window function**（滾動時間窗函式）切換為 `5min` 與
      `99th percentile`（第 99 百分位數）等值（監控 5 分鐘對齊期間內
      請求延遲的第 99 百分位數）。

   5. 點選 **Next**（下一步）。

3. 在 **Configure alert trigger**（設定快訊觸發條件）一節中，進行下列操作：

   1. 在 **Condition Types**（條件類型）中選取 **Threshold**（閾值）。

   2. 選取 **Alert trigger**（快訊觸發），例如 **Any time series violates**（任一時間序列違反）。

   3. 選取 **Threshold position**（閾值位置），例如 **Above threshold**（高於閾值）。

   4. 輸入閾值，例如 `5000ms`。

   5. 點選 **Next**（下一步）。

4. 在 **Configure notifications and finalize alert**（設定通知並完成快訊）一節中，進行下列操作：

   1. 選取一或多個通知管道。詳情請參閱
      [管理通知管道](https://docs.cloud.google.com/monitoring/support/notification-options.md.txt)
      。

   2. （選用）設定通知主旨、事件自動關閉期限、
      應用程式標籤、政策標籤、嚴重程度與其他
      文件。

   3. 在 **Name the alert policy**（為快訊政策命名）一節中設定政策名稱，例如
      `latency-99p-alert`。

   4. 點選 **Create policy**（建立政策）。

發生事件時，如需確認與調查事件以及將快訊設為靜音的詳細資訊，請參閱
[以指標為基礎的快訊政策事件](https://docs.cloud.google.com/monitoring/alerts/incidents-events.md.txt)
。

您可以在
[JSON 格式的範例政策](https://docs.cloud.google.com/monitoring/alerts/policies-in-json.md.txt)中找到更多快訊範例。

## 監控代理程式的指標

您可以使用 Agent Runtime Overview 資訊主頁
監控代理程式的營運健康狀態與效能。

### 查看預設資訊主頁

1. 在 Google Cloud 主控台中前往 **Dashboards**（資訊主頁）頁面：

   [前往 Dashboards](https://console.cloud.google.com/monitoring/dashboards)
2. 選取您的 Google Cloud 專案。

3. 在 **My Dashboards**（我的資訊主頁）窗格中，加入篩選條件 `Name:Agent Runtime Overview`。

4. 點選 **Agent Runtime Overview** 顯示預設的代理程式資訊主頁。

### 自訂預設資訊主頁

預設資訊主頁僅包含代理程式的
[內建指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#built-in-metrics)。若要將您自己的
[自訂指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#custom-metrics)加入資訊主頁，請使用下列步驟
複製並自訂預設資訊主頁：

1. [開啟預設資訊主頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#view-dashboard)。

2. 點選 **Copy Dashboard**（複製資訊主頁）。在 **Copy Dashboard** 對話框中，點選 **Copy**（複製）。
   資訊主頁副本隨即開啟。您也可以在 **My Dashboards** 窗格的
   **Custom**（自訂）類別下找到資訊主頁副本。

3. 在資訊主頁副本中，依照下列步驟加入指標：

   1. 點選 **Add widget**（新增小工具）。**Add widget** 側邊面板隨即出現。

   2. 在 **Data**（資料）中，選取 **Metric**（指標）。**Configure widget**（設定小工具）側邊
      面板隨即出現。

   3. 點選 **Select a metric**（選取指標）開啟搜尋列。

   4. 如果您的自訂指標是使用
      [以記錄為基礎的指標](https://docs.cloud.google.com/logging/docs/logs-based-metrics.md.txt)建立的：

      1. 在搜尋列中輸入 **Gemini Enterprise Agent Platform Reasoning Engine**，然後點選
         **Gemini Enterprise Agent Platform Reasoning Engine**。

      2. 點選 **Log-based metrics**（以記錄為基礎的指標）指標類別，然後點選某個指標，
         例如 **Logging/user/tool_calling_count**。

      3. 點選 **Apply**（套用）。

   5. 如果您的自訂指標是使用
      [使用者定義指標](https://docs.cloud.google.com/monitoring/custom-metrics.md.txt)建立的：

      1. 在搜尋列中輸入 **Generic Node**，然後點選 **Generic Node**。

      2. 點選 **Custom metrics**（自訂指標）指標類別，然後點選某個指標，
         例如 **Token Count**。

      3. 點選 **Apply**（套用）。

   6. 資訊主頁中隨即出現顯示您自訂指標的新圖表。

4. 您可以進一步調整資訊主頁的版面配置，例如：

   1. 按住小工具標題並拖曳，將小工具移至同一個資訊主頁上的另一個
      位置。

   2. 按住小工具右下角並調整
      其大小。

如需使用
[Prometheus Query Language (PromQL)](https://docs.cloud.google.com/monitoring/promql.md.txt) 加入指標圖表，以及將
您的指標製成表格的詳情，請參閱[將圖表與表格加入自訂資訊主頁](https://docs.cloud.google.com/monitoring/charts.md.txt)。

如果您已設定[自訂快訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/monitoring.md.txt#create-alerts)，請參閱
[在資訊主頁上顯示快訊政策與快訊](https://docs.cloud.google.com/monitoring/dashboards/alerts-and-incidents.md.txt)，
將這類快訊加入您的資訊主頁。
