---
title: "推論中繼資料記錄"
original_title: "Inference Metadata Logging"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging"
lastmod: "2026-11-20T00:25:09+00:00"
---

Agent Platform 可以為您的專案提供的每個推論請求寫入一個結構化記錄條目。每個條目會記錄該請求的中繼資料：模型、區域、token 計數（包括輸入 token、輸出 token、快取 token、思考 token）、Provisioned Throughput 消耗、端到端請求延遲、錯誤代碼，以及您附加的任何標頭標籤或請求標籤。條目會寫入 Cloud Logging，您可以在 [Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view.md.txt) 中使用 SQL 查詢這些條目。如要開啟記錄功能，請參閱[啟用推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable)。

推論請求記錄只會記錄中繼資料，不會記錄提示詞或回應。如果您需要提示詞與回應內容，請改用[請求-回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt)。

本頁說明如何啟用推論請求中繼資料記錄、每個條目的內容，以及如何查詢這些記錄。

## 使用案例

推論請求中繼資料記錄可以回答彙總指標無法回答的問題：

- 為每個請求附加您自己的標頭標籤、請求標籤或兩者，將 token 支出歸因於團隊、應用程式或租戶。
- 查看哪些個別請求計入您的 Provisioned Throughput 配額，哪些是依需求提供服務的。
- 依標頭標籤或請求標籤，細分輸送量、延遲與錯誤率。
- 逐一請求衡量快取行為，而非僅看彙總數據。
- 取得秒級的使用量可見性，例如專案為何收到 429 錯誤，或 Provisioned Throughput 為何溢出。如需解決 429 錯誤的步驟，請參閱[疑難排解錯誤代碼 429](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt)。如要找出收到這些錯誤的秒數，請參閱[依區域的錯誤率與延遲](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-errors)。

## 記錄功能支援的 API 方法

下列項目支援推論請求中繼資料記錄：

- 使用 `generateContent` 或 `streamGenerateContent` 的 Gemini 模型，包括透過這些方法進行的圖片生成。
- 使用 `rawPredict` 或 `streamRawPredict` 的 Claude 模型。其他合作夥伴模型不會被記錄。Claude 欄位名稱請參閱 [Claude 模型的 token 計數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#claude-models)。

Provisioned Throughput 與所有隨用隨付選項皆受支援。

下列項目不受支援：

- `chatCompletions`.
- `embedContent`、`predict` 與 `countTokens`。透過 `predict` 生成圖片的模型（例如 Imagen）不會被記錄。
- 對微調模型的請求，包括以監督式微調調整的 Gemini 模型。
- 微調工作、批次推論，以及任何其他長時間執行的作業。
- 您自行部署在自訂容器中的模型。

> [!NOTE]
> **注意：** 用戶端在完成前取消的請求不會產生記錄條目。

## 啟用推論請求中繼資料記錄

您可以為整個專案，或為特定區域中的特定模型，設定推論請求中繼資料記錄。如果您需要在機構層級啟用，請聯絡您的客戶團隊。記錄設定可能需要幾分鐘才會生效。

### 開始之前

- 確認您在專案上具有下列 IAM 權限：`aiplatform.endpoints.setPublisherModelConfig` 與 `aiplatform.endpoints.fetchPublisherModelConfig`（用於變更與讀取設定），以及 `logging.buckets.get`、`logging.buckets.list`、`logging.buckets.update` 與 `logging.operations.get`（用於升級記錄值區）。包含這些權限的預先定義角色，請參閱[存取控制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/access-control.md.txt)與 [Logging 的存取控制](https://docs.cloud.google.com/logging/docs/access-control.md.txt)。
- 決定是否要將 `_Default` 記錄值區[升級](https://docs.cloud.google.com/logging/docs/buckets.md.txt#upgrade-bucket)至 Observability Analytics。您需要完成升級，才能使用 SQL 查詢條目，或在 Google Cloud 主控台中查看詳細指標。升級需要幾分鐘，且無法復原。升級前寫入的條目，之後無法使用 SQL 查詢。
- 查看 [Cloud Logging 定價](https://cloud.google.com/stackdriver/pricing)。條目會儲存值區的保留期限（預設 30 天），並會產生 Cloud Logging 擷取與儲存費用。如要估算成本，請參閱[定價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#pricing)。

### 在主控台中啟用

在主控台中啟用，會為專案中的每個模型（Gemini 與 Claude）開啟記錄，涵蓋 Provisioned Throughput 與記錄功能支援的所有隨用隨付選項。如果 `_Default` 記錄值區尚未升級，也會一併升級。它會設定[設定優先順序](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#precedence)中所述的專案層級預設值。開始之前，請先查看[權限與值區升級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-before-you-begin)。

1. 在 Google Cloud 主控台中，前往 **Provisioned Throughput** 頁面。

   [前往 Provisioned Throughput](https://console.cloud.google.com/agent-platform/provisioned-throughput)
2. 執行下列其中一項操作：

   - 在顯示 **Gemini Enterprise Agent Platform is upgrading observability** 的橫幅中，點按 **Enable**。
   - 在工具列中，點按 **Metrics settings**。選取 **Enable detailed metrics**，然後點按 **Save**。

   ![Provisioned Throughput 頁面上的可觀測性升級橫幅](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-upgrade-banner.png) **圖 1.** Provisioned Throughput 頁面上的可觀測性升級橫幅。 ![Metrics settings 面板，已選取 Enable detailed metrics](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-metrics-settings.png) **圖 2.** Metrics settings 面板，已選取 Enable detailed metrics。
3. 在 **Enable detailed metrics?** 對話框中，查看記錄與值區升級的詳細資訊，然後點按 **Enable**。

對話框會在記錄功能開啟後隨即關閉。值區升級會在背景繼續進行，可能需要幾分鐘。升級期間，橫幅會顯示 "Detailed metrics are on, and this project's `_Default` log bucket is being upgraded to Observability Analytics."

如果橫幅反而回報值區尚未升級，請點按 **Upgrade** 重試。如果回報值區無法升級，則逐一請求的記錄將無法查詢。請點按 **Metrics settings** 並選取 **Disable detailed metrics**，以停止產生費用。

> [!NOTE]
> **注意：** 如果您缺少[必要權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-before-you-begin)，**Enable** 與 **Upgrade** 按鈕將無法使用。如要只為單一模型或單一區域啟用記錄，請[使用 REST API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-logging)。啟用後，請[驗證記錄功能是否正常運作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#verify)，然後查看[詳細指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#detailed-metrics)。

### 設定優先順序

Agent Platform 會依下列順序解析每個請求的設定：

1. 單一模型與單一區域的設定（若有設定）。
2. 專案層級的預設值（若未設定單一模型設定）。
3. 若兩者皆未設定，則記錄功能關閉。

單一模型設定的優先順序高於專案預設值。您可以為整個專案啟用記錄，再為單一區域中的某個高流量模型關閉，反之亦然。

### 使用 REST API 啟用

您可以使用 `setPublisherModelConfig` 方法設定推論請求中繼資料記錄，將 `inferenceEventLoggingConfig.state` 設定為 `ENABLED`。

> [!NOTE]
> **注意：** 此設定僅適用於 REST API 的 `v1beta1` 版本。

> [!CAUTION]
> **警告：** 設定單一模型設定時，請送出 `updateMask`。如果省略，系統會取代該模型上的整個發布者模型設定，清除先前在該模型上設定的任何請求-回應記錄設定。專案層級的呼叫只會更新您納入的設定，因此該處的 `updateMask` 為選用。

如要設定專案層級的預設值，請對專案定址：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "ENABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

如要覆寫單一區域中的某個模型，請對發布者模型定址：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "ENABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

Gemini 模型的 `PUBLISHER` 請設定為 `google`，Claude 模型則設定為 `anthropic`。例如，如要在全域端點上為 Claude Sonnet 4.5 啟用記錄，請使用 `publishers/anthropic/models/claude-sonnet-4-5`，並將 `LOCATION` 設定為 `global`。Claude 模型 ID 請參閱 [Claude 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude.md.txt)。

此方法會傳回長時間執行的作業。

> [!NOTE]
> **注意：** `LOCATION` 必須與模型端點的位置相符。在全域端點上提供的發布者模型需要 `global`。不相符時會傳回 `INVALID_ARGUMENT`，並在錯誤中指出有效的位置。

### 取得記錄設定

使用 `fetchPublisherModelConfig` 方法讀取目前的設定。使用專案可讀取專案層級的預設值，使用發布者模型則可讀取其覆寫設定。

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:fetchPublisherModelConfig"
```

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/PUBLISHER/models/MODEL:fetchPublisherModelConfig"
```

回應包含該資源上已設定的設定：

```json
{
  "inferenceEventLoggingConfig": {
    "state": "ENABLED"
  }
}
```

> [!NOTE]
> **注意：** 從未寫入的設定不會出現在回應中。缺少狀態，或狀態為 `STATE_UNSPECIFIED`，都會視為已停用。

### 驗證記錄功能是否正常運作

1. 向您已啟用的模型送出一個請求。
2. 在 [Logs Explorer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#logs-explorer) 中執行下列查詢。大多數條目會在 12 秒內出現；請預留最多 5 分鐘。

       logName="projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Finference_request"

3. 如要確認 SQL 可正常運作，請開啟 Observability Analytics 並執行任一[範例查詢](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#observability-analytics)。如果查詢回報找不到資料集，表示[記錄值區升級](https://docs.cloud.google.com/logging/docs/buckets.md.txt#upgrade-bucket)尚未完成。

![Logs Explorer 中的 inference_request 條目，展開為 jsonPayload](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/inference-logging-logs-explorer-entry.png) **圖 3.** Logs Explorer 中的 inference_request 條目，展開為 jsonPayload。

### 停用記錄

在 Google Cloud 主控台中，前往 **Provisioned Throughput** 頁面，點按 **Metrics settings**，選取 **Disable detailed metrics**，然後點按 **Save**。此操作會還原[在主控台中啟用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable-console)的設定。

使用 REST API 時，請依照下列步驟操作。

在您當初啟用記錄的同一個資源上，將 `inferenceEventLoggingConfig.state` 設定為 `DISABLED`，即可停用記錄。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID:setPublisherModelConfig" \
  -d '{
        "publisherModelConfig": {
          "inferenceEventLoggingConfig": {"state": "DISABLED"}
        },
        "updateMask": "inferenceEventLoggingConfig"
      }'
```

由於單一模型設定的優先順序高於專案預設值，在專案層級停用，並不會關閉已明確啟用的模型。請一併清除或停用單一模型設定。

> [!NOTE]
> **注意：** 停用會停止寫入新條目。已寫入的條目會保留在記錄值區中，直到其保留期限到期為止。

## 記錄的寫入位置

條目會寫入下列記錄：

    projects/PROJECT_NUMBER/logs/aiplatform.googleapis.com%2Finference_request

在該處，您可以使用標準的 Cloud Logging 目的地：

- **Observability Analytics**：在 Google Cloud 主控台的 [Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view.md.txt) 中使用 SQL 查詢條目。
- **連結的 BigQuery 資料集**：連結資料集，即可從 BigQuery 讀取相同資料。詳情請參閱[查詢連結的 BigQuery 資料集](https://docs.cloud.google.com/logging/docs/analyze/query-linked-dataset.md.txt)。
- **匯總接收器**：使用單一接收器，收集資料夾或機構下每個專案的條目。依 `logName="projects/*/logs/aiplatform.googleapis.com%2Finference_request"` 篩選。

如要從資料夾或機構中的每個專案收集條目，請參閱[匯總接收器總覽](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks_overview.md.txt)。

條目在請求完成後不久即可查詢。大多數條目在 12 秒內即可查詢；請預留最多 5 分鐘。

## 記錄條目架構

每個條目包含兩個部分，您需要分別查詢：受監控的資源及其標籤（用於識別提供請求服務的對象），以及 JSON 酬載（記錄請求的行為）。下列各節將分別說明這兩者。

### 資源標籤

對於共用發布者模型，受監控的資源類型為 `aiplatform.googleapis.com/PublisherModel`，具有下列標籤。

| 標籤 | 類型 | 附註 |
|---|---|---|
| `resource_container` | `STRING` | 提供請求服務的專案。 |
| `location` | `STRING` | 提供請求服務的區域，例如 `us-central1`。送往全域端點的請求會回報 `global`。 |
| `publisher` | `STRING` | 模型發布者，例如 `google` 或 `anthropic`。 |
| `model_user_id` | `STRING` | 模型，例如 `gemini-2.5-pro`。 |

> [!NOTE]
> **注意：** 對於送往全域端點的任何請求，`location` 標籤都會回報 `global`。如要將輸送量歸因於特定區域，請將請求送往該區域的端點。

### 酬載欄位

| 欄位名稱 | 類型 | 附註 |
|---|---|---|
| `method` | `ENUM` | `GENERATE_CONTENT`、`STREAM_GENERATE_CONTENT`、`RAW_PREDICT` 或 `STREAM_RAW_PREDICT`。 |
| `trafficType` | `ENUM` | 提供請求服務的消耗選項。目前的值為 `PROVISIONED_THROUGHPUT`、`ON_DEMAND`、`ON_DEMAND_FLEX` 與 `ON_DEMAND_PRIORITY`。失敗的請求上不會出現。 |
| `requestStartTime` | `TIMESTAMP` | 服務前端接受請求的時間。 |
| `requestDuration` | `STRING` | 端到端服務延遲，格式為持續時間字串，例如 `3.53s`。 |
| `generateContentDetails.usageMetadata` | `JSON` | `generateContent` 與 `streamGenerateContent` 的 token 計數，包括各模態的明細。圖片輸出會在此處以 `candidatesTokensDetails` 中的 `IMAGE` 條目呈現。 |
| `rawPredictDetails.usageMetadata` | `JSON` | `rawPredict` 與 `streamRawPredict` 的 token 計數，包括合作夥伴模型。 |
| `provisionedThroughput` | `JSON` | 出現在 Provisioned Throughput 流量中。 |
| `httpHeaders` | `JSON` | 擷取的請求標頭。 |
| `error` | `JSON` | 僅在嚴重程度為 `ERROR` 時出現。 |
| `principal` | `JSON` | 發出請求的服務帳戶（若可用）。 |

> [!NOTE]
> **注意：** 失敗的請求只會記錄其失敗的事實，而不會記錄它原本會消耗的資源。錯誤條目上不會出現 `trafficType` 欄位與 `usageMetadata` 物件。您不需要標籤也能找出溢出或降級：兩者都可以從成功的條目中，運用擷取的路由標頭與 `trafficType` 識別。詳情請參閱[識別溢出請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#spillover)與[識別降級請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#downgrades)。失敗的條目也會擷取您送出的 `X-Vertex-AI-LLM-Request-Type` 與 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭，讓您可以依您要求的消耗選項將失敗分組。

`LogEntry.labels` 欄位帶有 `gen_ai.operation.name`，遵循 OpenTelemetry GenAI 語義慣例。`generateContent` 與 `streamGenerateContent` 都會回報 `generate_content`。`rawPredict` 與 `streamRawPredict` 都會回報 `raw_predict`。

### Provisioned Throughput 欄位

| 欄位名稱 | 類型 | 附註 |
|---|---|---|
| `ptChargedInputTokenCount` | `INT64` | 套用消耗率後，計入 Provisioned Throughput 配額的輸入 token。 |
| `ptChargedOutputTokenCount` | `INT64` | 套用消耗率後，計入 Provisioned Throughput 配額的輸出 token。 |
| `accountingResource` | `STRING` | 該請求所支用的 Provisioned Throughput 承諾所屬的專案。 |

> [!IMPORTANT]
> **重要：** 這些計數已針對快取、模態轉換與消耗率比例調整過。它們是權威的消耗數據。請勿再次對其套用消耗乘數。

> [!NOTE]
> **注意：** 這些是配額計數，不是計費金額。Provisioned Throughput 採訂閱制計費，因此這些欄位衡量的是每個請求使用了多少您購買的輸送量。

### 識別溢出請求

當請求符合 Provisioned Throughput 的資格，但因您的輸送量已用盡而改以依需求方式提供服務時，該請求即為溢出。溢出條目的 `trafficType` 為 `ON_DEMAND`，且沒有 `provisionedThroughput` 物件。一般的隨用隨付請求看起來也一樣，因此請使用下列規則區分兩者：

- 如果您送出的 `X-Vertex-AI-LLM-Request-Type` 值為 `shared`，表示您是刻意將請求路由至隨用隨付。這不是溢出。
- 如果您沒有送出 `X-Vertex-AI-LLM-Request-Type` 標頭，或送出的值不是 `dedicated` 或 `shared`，且條目回報 `ON_DEMAND`，則該請求已溢出，前提是您在該區域中為該模型具有 Provisioned Throughput。
- 如果您沒有該模型的 Provisioned Throughput，則每個 `ON_DEMAND` 條目都是一般的隨用隨付。

標頭值請參閱[使用 Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt)。

> [!NOTE]
> **注意：** 擷取的 `x-vertex-ai-llm-request-type` 標頭可以包含多個值。對於 Claude 模型，平台會在您送出的值之外，再加上 `standard` 值。請檢查 `values` 陣列中的每個值，而不只是第一個。

計算溢出請求數量的查詢，請參閱[每分鐘溢出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-spillover)。

### 識別降級請求

當您要求某個隨用隨付選項，但請求改以另一個選項提供服務時，該請求即為降級。請將您送出的 `X-Vertex-AI-LLM-Shared-Request-Type` 標頭，與提供請求服務的 `trafficType` 進行比較：

| 您送出的標頭值 | 按請求提供服務時的 `trafficType` |
|---|---|
| `priority` | `ON_DEMAND_PRIORITY` |
| `flex` | `ON_DEMAND_FLEX` |

成功條目上的任何其他 `trafficType`，都表示該請求已降級，或該模型不提供您要求的選項。查詢請參閱[依模型的降級](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-downgrades)。

### 錯誤代碼

失敗的請求會以 `ERROR` 嚴重程度寫入，並帶有包含 gRPC 狀態代碼與標準原因的 `error` 物件。原因是固定的字串，絕不會包含提示詞文字、回應文字或您的標頭值。

| 代碼 | 狀態 | 典型的 HTTP 狀態 |
|---|---|---|
| `8` | 資源已耗盡，例如配額限制。 | `429` |
| `4` | 作業完成前期限已到期。 | `504` |
| `14` | 服務無法使用。 | `503` |
| `13` | 發生內部錯誤。 | `500` |
| `3` | 請求包含無效的引數。 | `400` |
| `7` | 呼叫者沒有權限。 | `403` |
| `5` | 找不到要求的實體。 | `404` |

## 附加自訂標頭標籤

如要將使用量歸因於您自己的維度，例如團隊、應用程式或租戶，請送出帶有前置字串 `x-goog-agent-platform-observability-label-` 的請求標頭：

    x-goog-agent-platform-observability-label-team: payments
    x-goog-agent-platform-observability-label-application: invoice-ocr

每個標頭都會出現在條目的 `jsonPayload.httpHeaders` 下。標頭標籤適用於使用 `generateContent` 與 `streamGenerateContent` 的 Gemini 模型，以及使用 `rawPredict` 與 `streamRawPredict` 的 Claude 模型，涵蓋 Provisioned Throughput 與所有隨用隨付選項。

如需帶有標頭標籤的範例 API 呼叫、它們產生的記錄條目、支援的模型、限制，以及標頭標籤與請求標籤的比較，請參閱[自訂中繼資料標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)。如要查詢這些標籤，請參閱[依自訂標頭標籤的使用量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-labels)。

## 使用 Logs Explorer 查詢記錄

使用 Logs Explorer 找出並檢查個別的推論請求。除了啟用記錄功能之外，它不需要任何設定，而且會直接讀取記錄，因此條目一到達即可見。

在 Google Cloud 主控台中，前往 **Logs Explorer** 頁面，並在查詢編輯器欄位中使用 Logging 查詢語言輸入查詢。如需窗格與控制項的詳細資訊，請參閱 [Logs Explorer 介面](https://docs.cloud.google.com/logging/docs/view/logs-explorer-interface.md.txt)。

從記錄名稱開始，它會選取專案中的每個推論請求條目：

    logName="projects/PROJECT_ID/logs/aiplatform.googleapis.com%2Finference_request"

加入條件以縮小結果範圍。不同行的條件會以 AND 組合。

- 如要選取由單一區域提供服務的請求，請加入 `resource.labels.location="us-central1"`。
- 如要選取單一 API 方法，請加入 `jsonPayload.method="GENERATE_CONTENT"`。
- 如要只選取 Provisioned Throughput 流量，請加入 `jsonPayload.trafficType="PROVISIONED_THROUGHPUT"`。
- 如要只選取配額錯誤，請加入 `severity=ERROR` 與 `jsonPayload.error.code=8`。
- 如要選取單一自訂標頭標籤值，請加入 `jsonPayload.httpHeaders."x-goog-agent-platform-observability-label-team".values="payments"`。

> [!NOTE]
> **注意：** 包含連字號的欄位名稱必須加上引號，如自訂標頭標籤範例所示。

Logs Explorer 會篩選並顯示條目，但不會彙總它們。如要計數、分組或繪製條目圖表，請使用 Observability Analytics。在 **Query results** 工具列中，點按 **Analyze results**，即可將目前的查詢帶過去。該按鈕只會在記錄值區升級後出現。

## 使用 Observability Analytics 查詢與分析記錄

您可以使用 Observability Analytics 查詢與分析記錄。

### 開始之前

Observability Analytics 可以回答 Logs Explorer 無法回答的問題。Logs Explorer 會找出並顯示個別條目，適合追蹤單一請求的場合。Observability Analytics 會對整個集合執行 SQL，因此可以計數、分組、聯結並計算百分位數。本節的每個問題都需要彙總：每個團隊的支出、每個專案的消耗，以及每個區域的 p95 延遲，都無法逐一條目回答。

這需要您專案中的 `_Default` 記錄值區已升級為使用 [Observability Analytics](https://docs.cloud.google.com/logging/docs/analyze/query-and-view.md.txt)。如需詳細資訊，請參閱[設定記錄值區](https://docs.cloud.google.com/logging/docs/buckets.md.txt)。

> [!IMPORTANT]
> **重要：** 請在送出要分析的流量之前升級值區。在升級之前寫入的條目不會回填，之後也無法查詢。

> [!NOTE]
> **注意：** 表格路徑中的 `global` 是 `_Default` 記錄值區的位置，而不是提供服務的區域。該值區保存來自每個區域的條目。如要依提供服務的區域篩選，請使用 `resource.labels.location`，如[依區域與模型的輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#query-throughput)所示。如果您的機構將 `_Default` 值區儲存在其他位置，請將 `global` 取代為該位置。

下列範例在 Observability Analytics 中執行。請將 `PROJECT_ID` 取代為您的專案。

### 依區域與模型的輸送量

```sql
SELECT
  JSON_VALUE(resource.labels.location)      AS region,
  JSON_VALUE(resource.labels.model_user_id) AS model,
  JSON_VALUE(json_payload.trafficType)      AS traffic_type,
  COUNT(*)                                  AS requests,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64))     AS input_tokens,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.candidatesTokenCount) AS INT64)) AS output_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY region, model, traffic_type
ORDER BY requests DESC
```

### 依專案的 Provisioned Throughput 消耗

```sql
SELECT
  JSON_VALUE(resource.labels.location) AS region,
  JSON_VALUE(json_payload.provisionedThroughput.accountingResource) AS pt_project,
  COUNTIF(JSON_VALUE(json_payload.trafficType) = "PROVISIONED_THROUGHPUT") AS pt_requests,
  COUNTIF(JSON_VALUE(json_payload.trafficType) = "ON_DEMAND")              AS on_demand_requests,
  SUM(CAST(JSON_VALUE(json_payload.provisionedThroughput.ptChargedInputTokenCount)  AS INT64)) AS pt_input_tokens,
  SUM(CAST(JSON_VALUE(json_payload.provisionedThroughput.ptChargedOutputTokenCount) AS INT64)) AS pt_output_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY region, pt_project
ORDER BY pt_input_tokens DESC
```

### 依自訂標頭標籤的使用量

```sql
SELECT
  JSON_VALUE(json_payload.httpHeaders
    ["x-goog-agent-platform-observability-label-team"].values[0]) AS team,
  COUNT(*) AS requests,
  SUM(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.totalTokenCount) AS INT64)) AS total_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
GROUP BY team
ORDER BY total_tokens DESC
```

> [!NOTE]
> **注意：** 包含連字號的標頭名稱需要使用括號標記法。點標記法不適用於這些鍵。

### 每分鐘消耗的 token，Gemini 與 Claude 並列

此查詢會以每個發布者一欄的方式，回報每分鐘消耗的 token。每欄對 token 類型的加權方式，與該發布者的 `publisher/online_serving/consumed_token_throughput` 指標相同，因此每欄都與 Cloud Monitoring 相符。Gemini 與 Claude 對輸出與快取 token 的加權方式不同，因此請勿將兩欄相加。Claude 欄位請參閱 [Claude 模型的 token 計數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#claude-models)。

```sql
SELECT
  TIMESTAMP_TRUNC(timestamp, MINUTE) AS minute_ts,
  SUM(IF(JSON_VALUE(resource.labels.publisher) = "google",
    IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.toolUsePromptTokenCount) AS INT64), 0)
      - 0.9 * IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.candidatesTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.thoughtsTokenCount) AS INT64), 0), 0)) AS gemini_consumed_tokens,
  SUM(IF(JSON_VALUE(resource.labels.publisher) = "anthropic",
    IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.input_tokens) AS INT64), 0)
      + 0.1  * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)
      + 1.25 * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation_input_tokens) AS INT64), 0)
      + 0.75 * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation.ephemeral_1h_input_tokens) AS INT64), 0)
      + 5    * IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.output_tokens) AS INT64), 0), 0)) AS claude_consumed_tokens
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
GROUP BY minute_ts
ORDER BY minute_ts DESC
```

### Gemini 與 Claude 的快取命中率

快取命中率等於快取輸入 token 除以總輸入 token。Gemini 的輸入包括工具使用 token，因為快取可以涵蓋這些 token。Claude 的輸入則是未快取輸入加上快取讀取與快取寫入。每個發布者的快取方式，請參閱[脈絡快取總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview.md.txt)與 [Claude 提示詞快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt)。

```sql
SELECT
  JSON_VALUE(resource.labels.model_user_id) AS model,
  JSON_VALUE(json_payload.trafficType)      AS traffic_type,
  ROUND(100 * SAFE_DIVIDE(
    SUM(IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)),
    SUM(GREATEST(
          IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.promptTokenCount) AS INT64), 0)
          + IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.toolUsePromptTokenCount) AS INT64), 0),
          IFNULL(CAST(JSON_VALUE(json_payload.generateContentDetails.usageMetadata.cachedContentTokenCount) AS INT64), 0))
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.input_tokens) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_read_input_tokens) AS INT64), 0)
      + IFNULL(CAST(JSON_VALUE(json_payload.rawPredictDetails.usageMetadata.cache_creation_input_tokens) AS INT64), 0))), 1) AS cache_hit_rate_pct
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND JSON_VALUE(json_payload.trafficType) IS NOT NULL
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
GROUP BY model, traffic_type
ORDER BY model, traffic_type
```

### 依模型的降級

此查詢會比較每個請求要求的隨用隨付選項，與實際提供服務的選項。降級的識別方式，請參閱[識別降級請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#downgrades)。

```sql
WITH entries AS (
  SELECT
    JSON_VALUE(resource.labels.model_user_id) AS model,
    severity,
    JSON_VALUE(json_payload.trafficType)      AS served,
    (SELECT LOWER(v)
     FROM UNNEST(JSON_VALUE_ARRAY(json_payload.httpHeaders["x-vertex-ai-llm-shared-request-type"].values)) AS v
     WHERE LOWER(v) IN ("priority", "flex")
     LIMIT 1)                                 AS requested
  FROM `PROJECT_ID.global._Default._Default`
  WHERE log_id = "aiplatform.googleapis.com/inference_request"
    AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
)
SELECT
  model,
  requested,
  COUNTIF(served = CONCAT("ON_DEMAND_", UPPER(requested))) AS served_as_requested,
  COUNTIF(served IS NOT NULL
          AND served != CONCAT("ON_DEMAND_", UPPER(requested))) AS downgraded,
  COUNTIF(severity = "ERROR")                              AS failed
FROM entries
WHERE requested IS NOT NULL
GROUP BY model, requested
ORDER BY downgraded DESC
```

### 每分鐘溢出

此查詢會計算在該時間窗內具有 Provisioned Throughput 流量的每個模型，每分鐘的溢出請求數量。溢出的識別方式，請參閱[識別溢出請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#spillover)。

```sql
WITH entries AS (
  SELECT
    timestamp,
    JSON_VALUE(resource.labels.location)      AS region,
    JSON_VALUE(resource.labels.model_user_id) AS model,
    JSON_VALUE(json_payload.trafficType)      AS traffic_type,
    EXISTS(
      SELECT 1
      FROM UNNEST(JSON_VALUE_ARRAY(json_payload.httpHeaders["x-vertex-ai-llm-request-type"].values)) AS v
      WHERE LOWER(v) IN ("dedicated", "shared")) AS routed_by_header
  FROM `PROJECT_ID.global._Default._Default`
  WHERE log_id = "aiplatform.googleapis.com/inference_request"
    AND severity = "INFO"
    AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 24 HOUR)
),
pt_models AS (
  SELECT DISTINCT region, model FROM entries WHERE traffic_type = "PROVISIONED_THROUGHPUT"
)
SELECT
  TIMESTAMP_TRUNC(e.timestamp, MINUTE) AS minute_ts,
  e.region,
  e.model,
  COUNTIF(e.traffic_type = "PROVISIONED_THROUGHPUT")              AS pt_requests,
  COUNTIF(e.traffic_type = "ON_DEMAND" AND NOT e.routed_by_header) AS spillover_requests
FROM entries AS e
JOIN pt_models USING (region, model)
GROUP BY minute_ts, e.region, e.model
HAVING spillover_requests > 0
ORDER BY minute_ts DESC
```

### 依區域的錯誤率與延遲

```sql
SELECT
  JSON_VALUE(resource.labels.location) AS region,
  TIMESTAMP_TRUNC(timestamp, MINUTE)   AS minute_ts,
  COUNT(*)                             AS total,
  COUNTIF(severity = "ERROR")          AS errors,
  COUNTIF(CAST(JSON_VALUE(json_payload.error.code) AS INT64) = 8) AS resource_exhausted,
  APPROX_QUANTILES(
    CAST(REGEXP_REPLACE(JSON_VALUE(json_payload.requestDuration), r"s$", "") AS FLOAT64),
    100)[OFFSET(95)] AS p95_latency_seconds
FROM `PROJECT_ID.global._Default._Default`
WHERE log_id = "aiplatform.googleapis.com/inference_request"
  AND timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 6 HOUR)
GROUP BY region, minute_ts
ORDER BY minute_ts DESC
```

> [!NOTE]
> **注意：** `requestDuration` 欄位是持續時間字串，例如 `3.53s`。在將其轉換為數字之前，請先去除尾端的 `s`。

## Claude 模型的 token 計數

Claude 模型會在 `rawPredictDetails.usageMetadata` 下，使用 Claude API 欄位名稱回報用量。`rawPredict` 與 `streamRawPredict` 寫入的欄位相同；對於串流，記錄會合併串流中回報的用量。

| 欄位 | 計數內容 |
|---|---|
| `input_tokens` | 未從快取讀取或寫入快取的輸入 token。 |
| `cache_read_input_tokens` | 從提示詞快取讀取的輸入 token。 |
| `cache_creation_input_tokens` | 寫入提示詞快取的輸入 token，兩種 TTL 合計。 |
| `cache_creation.ephemeral_5m_input_tokens` | TTL 為 5 分鐘的快取寫入。 |
| `cache_creation.ephemeral_1h_input_tokens` | TTL 為 1 小時的快取寫入。 |
| `output_tokens` | 輸出 token，包括延伸思考。請勿另外加上思考 token。 |

Claude 的總輸入是 `input_tokens` 加上 `cache_read_input_tokens` 再加上 `cache_creation_input_tokens`。Gemini 則不同：`promptTokenCount` 已包含快取的 token。

Claude 條目不帶有模態明細。標頭標籤在 Gemini 與 Claude 上的運作方式相同；請參閱[附加自訂標頭標籤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#labels)。

> [!NOTE]
> **注意：** 對 Claude Count Tokens API 的呼叫會以 `RAW_PREDICT` 條目呈現，`model_user_id` 為 `count-tokens`，且沒有用量欄位。計算請求數量時請將其排除。

## 定價

推論請求中繼資料記錄會寫入 Cloud Logging，並以 Cloud Logging 擷取與儲存計費。透過 Observability Analytics 查詢，會以 Cloud Monitoring 使用量計費。連結 BigQuery 資料集不會增加 BigQuery 儲存費用。

條目大小取決於您的請求，例如它們帶有多少標頭標籤。如要估算成本，請為具代表性的工作負載啟用記錄一天，使用[記錄量分析](https://docs.cloud.google.com/logging/docs/analyze/log-volume.md.txt)測量擷取的量，然後在 [Google Cloud 定價計算機](https://cloud.google.com/products/calculator)中推估您的每月用量。

## 後續步驟

- 瞭解如何使用指標[監控模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability.md.txt)。
- 瞭解如何[使用自訂中繼資料標籤監控成本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls.md.txt)。
- 如果您需要提示詞與回應內容，請使用[請求-回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging.md.txt)。
- 閱讀 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) 相關說明。
- 在 Google Cloud 主控台中查看 Provisioned Throughput 的[詳細指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#detailed-metrics)。
- 疑難排解 [429 錯誤](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429.md.txt)。
- 使用[匯總接收器](https://docs.cloud.google.com/logging/docs/export/aggregated_sinks_overview.md.txt)，從資料夾或機構中的每個專案收集條目。