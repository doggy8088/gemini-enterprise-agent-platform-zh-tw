---
title: "記錄"
original_title: "Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging"
lastmod: "2026-11-20T00:25:38+00:00"
---

記錄對於瞭解與偵錯代理程式的行為至關重要。當您將代理程式部署至 Agent Runtime 時，可以使用 Cloud Logging 追蹤活動、監控執行情況並最佳化效能。本文說明為代理程式寫入與查看記錄的方法。

<br />

若要在代理程式部署至 Agent Runtime 時搭配使用 [Cloud Logging](https://docs.cloud.google.com/logging/docs.md.txt)，請使用下列其中一種方法：

- **`stdout` 或 `stderr`**：在預設情況下（無需任何額外設定），寫入 stdout 與 stderr 的記錄會分別路由至記錄 ID `reasoning_engine_stdout` 與 `reasoning_engine_stderr`。其限制是內容必須為文字。
- **Python logging**：內建的 Python 記錄器可與 Cloud Logging 整合。相較於寫入 stdout 或 stderr，此方式支援結構化記錄，且只需極少設定。
- **Cloud Logging 用戶端**：使用者可以寫入結構化記錄，並能完整控制記錄器（例如設定 `logName` 與資源類型）。

> [!NOTE]
> **注意：** Agent Runtime 的子資源不支援 Cloud Logging，例如 [Agent Platform Sessions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sessions.md.txt)、[Agent Platform Memory Bank](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank.md.txt)、[Code Execution](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview.md.txt) 與 [Example Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/overview.md.txt)。

## 為代理程式寫入記錄

為代理程式寫入記錄時，請決定下列事項：

- [**severity**](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt#LogSeverity)：例如 info、warn、error
- **payload**：記錄的內容（例如文字或 JSON）
- **additional fields**：用於跨記錄相互關聯的欄位（例如 trace/span、標記、標籤）

例如，在[開發代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-an-agent.md.txt)時，記錄每次查詢的輸入：

### stdout 或 stderr

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        # No set up required. The logs from stdout and stderr are routed to
        # `reasoning_engine_stdout` and `reasoning_engine_stderr` respectively.
        pass

    def query(self, input: Dict):
        import sys

        print(
            f"input: {input}",
            file=sys.stdout,  # or sys.stderr
        )
```

### Python Logging

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        import os
        import google.cloud.logging

        self.logging_client = google.cloud.logging.Client(project="PROJECT_ID")
        self.logging_client.setup_logging(
            name="LOG_ID",  # the ID of the logName in Cloud Logging.
            resource=google.cloud.logging.Resource(
                type="aiplatform.googleapis.com/ReasoningEngine",
                labels={
                    "location": "LOCATION",
                    "resource_container": "PROJECT_ID",
                    "reasoning_engine_id": os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID", ""),
                },
            ),
        )

    def query(self, input: Dict):
        import logging
        import json

        logging_extras = {
            "labels": {"foo": "bar"},
            "trace": "TRACE_ID",
        }

        logging.info( # or .warning(), .error()
            json.dumps(input),
            extra=logging_extras,
        )
```

### Cloud Logging 用戶端

```python
from typing import Dict

class MyAgent:

    def set_up(self):
        import os
        import google.cloud.logging

        self.logging_client = google.cloud.logging.Client(project="PROJECT_ID")
        self.logger = self.logging_client.logger(
            name="LOG_ID",  # the ID of the logName in Cloud Logging.
            resource=google.cloud.logging.Resource(
                type="aiplatform.googleapis.com/ReasoningEngine",
                labels={
                    "location": "LOCATION",
                    "resource_container": "PROJECT_ID",
                    "reasoning_engine_id": os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_ID", ""),
                },
            ),
        )

    def query(self, input: Dict):
        logging_extras = {
            "labels": {"foo": "bar"},
            "trace": "TRACE_ID",
        }

        self.logger.log_struct(
            input,
            severity="INFO",  # or "DEBUG", "WARNING", "ERROR", "CRITICAL"
            **logging_extras,
        )
```

當代理程式完成[部署](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)並被[查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-an-agent.md.txt#sdk)時，便會產生記錄項目。例如，下列程式碼：

```python
remote_agent = agent_engines.create(
    MyAgent(),
    requirements=["cloudpickle==3", "google-cloud-logging"],
)

remote_agent.query(input={"hello": "world"})
```

會產生類似下列的記錄項目：

### stdout 或 stderr

    {
      "insertId": "67a3bb3b000cc2df444361ab",
      "textPayload": "input: {'hello': 'world'}",
      "resource": {
        "type": "aiplatform.googleapis.com/ReasoningEngine",
        "labels": {
          "location": "LOCATION",
          "resource_container": "PROJECT_ID",
          "reasoning_engine_id": "RESOURCE_ID"
        }
      },
      "timestamp": "2025-02-05T19:25:47.836319Z",
      "logName": "projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",  # or `*_stderr`
      "receiveTimestamp": "2025-02-05T19:25:47.842550772Z"
    }

### Python Logging

    {
      "insertId": "1ek9a2jfqh777z",
      "jsonPayload": {"hello": "world"},
      "resource": {
        "type": "aiplatform.googleapis.com/ReasoningEngine",
        "labels": {
          "location": "LOCATION",
          "resource_container": "PROJECT_ID",
          "reasoning_engine_id": "RESOURCE_ID",
        }
      },
      "timestamp": "2025-02-05T20:30:19.348067Z",
      "severity": "INFO",
      "labels": {
        "foo": "bar",
        "python_logger": "root",
      },
      "logName": "projects/PROJECT_ID/logs/LOG_ID",
      "trace": "TRACE_ID",
      "receiveTimestamp": "2025-01-30T21:38:50.776813191Z"
    }

### Cloud Logging 用戶端

    {
      "insertId": "1ek9a2jfqh777z",
      "jsonPayload": {"hello": "world"},
      "resource": {
        "type": "aiplatform.googleapis.com/ReasoningEngine",
        "labels": {
          "location": "LOCATION",
          "resource_container": "PROJECT_ID",
          "reasoning_engine_id": "RESOURCE_ID",
        }
      },
      "timestamp": "2025-01-30T21:38:50.776813191Z",
      "severity": "INFO",
      "labels": {"foo": "bar"},
      "logName": "projects/PROJECT_ID/logs/LOG_ID",
      "trace": "TRACE_ID",
      "receiveTimestamp": "2025-01-30T21:38:50.776813191Z"
    }

## 查看代理程式的記錄

您可以使用 [Logs Explorer](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt) 查看記錄項目：

1. 若要取得在 **Logs Explorer** 中查看記錄的權限，請管理員在您的專案上授予您 [Logs Viewer](https://docs.cloud.google.com/logging/docs/access-control.md.txt#logging.viewer) 角色（`roles/logging.viewer`）。

2. 前往 Google Cloud 主控台中的 **Logs Explorer**：

   [前往 Logs Explorer](https://console.cloud.google.com/logs/query)
3. 在頁面頂端選取您的 Google Cloud 專案（對應 `PROJECT_ID`）。

4. 在 **Resource Type** 中，選取 **Gemini Enterprise Agent Platform Reasoning Engine**。

對於以 Agent Development Kit 為基礎的代理程式，您也可以在 Google Cloud 主控台中使用 [Agent Runtime 儀表板](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-deployed-agents#view-metrics) 查看代理程式的記錄。

### Runtime 查詢

您可以依[已部署代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent.md.txt)各項[支援的操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#supported-operations)，在 Cloud Logging 中篩選記錄。做法是依各操作查詢背後的 REST 端點來篩選記錄：

- `POST /api/reasoning_engine`：對同步與[非同步](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#async-query)方法發出的查詢。
- `POST /api/stream_reasoning_engine`：對[串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#streaming-responses)與[非同步串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/create-a-custom-agent.md.txt#async-stream-responses)方法發出的查詢。
- `POST /api/bidi_reasoning_engine`：對[雙向串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/bidirectional-streaming.md.txt)方法發出的查詢。

[Runtime 查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/use-a-custom-agent.md.txt#query-operations)會依已部署代理程式支援操作清單中的 `api_mode` 欄位，路由至對應的 REST 端點。

### 建構查詢

您可以使用 Logs Explorer 逐步[建構查詢](https://docs.cloud.google.com/logging/docs/view/building-queries.md.txt)。查詢通常會依下列考量來建構：

- **timeline**：依時間搜尋相關的記錄項目
- **scope**：依標準屬性搜尋相關的記錄項目
  - **resource**：將其與專案中的其他資源類型區分開來。
    - `type`：在 Logs Explorer 中顯示為「Gemini Enterprise Agent Platform Reasoning Engine」，在記錄項目中則為 `"aiplatform.googleapis.com/ReasoningEngine"`。
    - `labels`：用於位置（`LOCATION`）、專案 `PROJECT_ID` 與資源 `RESOURCE_ID`。
  - **logName**：記錄項目所屬的記錄：
    - 建置階段的記錄項目，其記錄 ID 為 `reasoning_engine_build`。
    - `stdout` 與 `stderr` 的記錄項目，其記錄 ID 分別為 `reasoning_engine_stdout` 與 `reasoning_engine_stderr`。
    - 來自 Python logging 或 Cloud Logging 用戶端的記錄項目，會依您在[為代理程式寫入記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt#write-logs)中的程式碼使用自訂記錄 ID。
  - **trace** 與 **span**：用於[追蹤查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/tracing.md.txt)時的記錄。
  - **severity**：記錄項目的嚴重程度。
  - **insertId**：記錄項目的唯一識別碼。
- **labels**：由鍵值對組成的對應，提供記錄項目的額外資訊。標籤可由使用者定義或由系統定義，有助於分類記錄，並讓記錄在 Logs Explorer 中更容易搜尋。
- **payload**：記錄項目的內容。

下列是針對已部署代理程式（`RESOURCE_ID`）所有 `INFO` 記錄的[查詢](https://docs.cloud.google.com/logging/docs/view/logging-query-language.md.txt)範例：

    resource.labels.reasoning_engine_id=RESOURCE_ID AND
    severity=INFO

您可以在 Logs Explorer 中查看：

    https://https://console.cloud.google.com/logs/query;query=severity%3DINFO%0Aresource.labels.reasoning_engine_id%3D%22RESOURCE_ID%22;duration=DURATION?project=PROJECT_ID

其中查詢已適當進行 URL 編碼，其他參數如下：

- `DURATION`：例如過去 30 分鐘為 `PT30M`（過去 10 分鐘則為 `PT10M`），以及
- `PROJECT_ID`：Google Cloud 專案。

詳情請參閱[使用 Logging 查詢語言建構並儲存查詢](https://docs.cloud.google.com/logging/docs/view/building-queries.md.txt)。

> [!NOTE]
> **注意：** Logs Explorer 不支援彙總操作，例如計算包含特定模式的記錄項目數量。如需涵蓋彙總操作等更進階的查詢，請參閱[查詢代理程式的記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/logging.md.txt#query-logs)。

## 查詢代理程式的記錄

若要以程式化方式查詢記錄，常見有兩個選項：

- **Structured Query Language (SQL)**。[Log Analytics](https://docs.cloud.google.com/logging/docs/log-analytics.md.txt) 可讓您查詢[記錄檢視](https://docs.cloud.google.com/logging/docs/logs-views.md.txt)或[分析檢視](https://docs.cloud.google.com/logging/docs/analyze/about-analytics-views.md.txt)。
  - [記錄檢視](https://docs.cloud.google.com/logging/docs/logs-views.md.txt)具有固定結構描述，對應[記錄項目](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt)。
  - [分析檢視](https://docs.cloud.google.com/logging/docs/analyze/create-and-manage-analytics-views.md.txt)的結構描述則以 SQL 查詢的結果為基礎。
- **Python**。透過您程式語言的[用戶端程式庫](https://docs.cloud.google.com/logging/docs/reference/libraries.md.txt)呼叫 Cloud Logging API（此處以 Python 為例）。

### Python

```python
from google.cloud import logging

logging_client = logging.Client(project="PROJECT_ID")
logger = logging_client.logger("LOG_ID")  # E.g. "logging_client"
print("Listing entries for logger {}:".format(logger.name))
for entry in logger.list_entries(
    filter_="resource.labels.reasoning_engine_id=RESOURCE_ID"  # Optional
):
    timestamp = entry.timestamp.isoformat()
    print("* {}: {}".format(timestamp, entry.payload))
```

每個 `entry` 都對應一個 [`LogEntry`](https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry.md.txt)。如需 `logger.list_entries` 輸入引數的詳情，請參閱 [API 參考文件](https://docs.cloud.google.com/python/docs/reference/logging/latest/client.md.txt#listentries-resourcenamesnone-filternone-orderbynone-maxresultsnone-pagesizenone-pagetokennone)。

### SQL

[記錄檢視](https://docs.cloud.google.com/logging/docs/logs-views.md.txt)：

```sql
SELECT *
FROM `PROJECT_ID.LOCATION.BUCKET_ID.LOG_VIEW_ID`
```

[分析檢視](https://docs.cloud.google.com/logging/docs/analyze/about-analytics-views.md.txt)：

```sql
SELECT *
FROM `analytics_view.PROJECT_ID.LOCATION.ANALYTICS_VIEW_ID`
```
