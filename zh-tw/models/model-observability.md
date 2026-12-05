---
title: "模型可觀測性"
original_title: "Model observability"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability"
lastmod: "2026-12-04T00:47:31+00:00"
---

本文件說明如何監控您在 Gemini Enterprise Agent Platform 中全代管模型的行為、健康狀態與效能，並介紹如何使用預先建置的模型可觀測性儀表板，深入了解模型用量、找出延遲問題並排解錯誤。

您將了解如何進行下列事項：

- 存取並解讀模型可觀測性儀表板。
- 查看可用的監控指標。
- 使用 Metrics Explorer 監控模型端點流量。

## 存取並解讀模型可觀測性儀表板

Agent Platform 提供預先建置的模型可觀測性儀表板，可查看全代管模型的行為、健康狀態與效能。全代管模型又稱為 Model as a Service (MaaS)，由 Google 提供，包括 Google 的 Gemini 模型，以及具有代管端點的合作夥伴模型。自行託管模型的指標不會納入儀表板。

Agent Platform 會自動收集並回報 MaaS 模型的活動，協助您快速排解延遲問題並監控容量。
![Cloud Console 中的模型可觀測性儀表板範例](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/observability-dashboard.png) ^Model observability dashboard example^

### 使用案例

身為應用程式開發人員，您可以查看使用者如何與您公開的模型互動。舉例來說，您可以查看模型用量（每秒模型請求數）與使用者提示詞的運算強度（模型叫用延遲）如何隨時間變化。因此，由於這些指標與模型用量相關，您也可以估算每個模型的執行成本。

發生問題時，您可以從儀表板快速排解。您可以查看 API 錯誤率、第一個 token 延遲與 token 吞吐量，確認模型是否可靠且及時地回應。

### 可用的監控指標

模型可觀測性儀表板會顯示 Cloud Monitoring 所收集的部分指標，例如每秒模型請求數 (QPS)、token 吞吐量與第一個 token 延遲。[查看儀表板](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability.md.txt#view)即可看到所有可用的指標。

### 限制

Agent Platform 僅會擷取對模型端點的 API 呼叫所產生的儀表板指標。Google Cloud 主控台的使用情形（例如來自 Agent Studio 的指標）不會加入儀表板。

### 查看儀表板

1. 在 Google Cloud 主控台的 Agent Platform 部分，前往 **Overview** 頁面。

   [前往 Agent Platform](https://console.cloud.google.com/agent-platform/)
2. 在 **Overview** 頁面上，於 **Model observability** 下方，按一下 **Show all metrics**，在 Google Cloud Observability 主控台中查看模型可觀測性儀表板。

   > [!NOTE]
   > **注意：** 只有在您或其他使用者曾對專案中的 MaaS 模型發出 API 呼叫時，才會顯示可觀測性部分。

3. 如要查看特定模型或特定位置的指標，請在儀表板頁面頂端設定一或多個篩選器。

   如需各指標的說明，請參閱 [Google Cloud 指標](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)頁面中的「`aiplatform`」部分。

### 查看 1 秒解析度

當推論請求中繼資料記錄功能開啟時，模型可觀測性儀表板會在既有圖表中加入 1 秒解析度選項。1 秒選項讀取的是推論請求中繼資料記錄，而非一分鐘彙總指標，因此能顯示一分鐘平均值所掩蓋的突發流量。

1 秒選項需要專案開啟推論請求中繼資料記錄功能，並將 `_Default` 記錄值區升級至 Observability Analytics。如要開啟記錄功能，請參閱[啟用推論請求中繼資料記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#enable)。

> [!NOTE]
> **注意：** 推論請求中繼資料記錄功能涵蓋 Gemini 與 Claude 模型，適用於 Provisioned Throughput 以及記錄所支援的所有隨用隨付選項。系統會收取 Cloud Logging 費用。

如要查看這些選項，請按一下 **Show all metrics** 開啟模型可觀測性儀表板。支援 1 秒解析度的圖表，其標題列中會有下拉式選單：Model requests per second (QPS)、Token count by model、Model invocations by response code、Model invocations error rate (%)，以及 Tokens 部分中的圖表。每個下拉式選單都保留既有的 **1-minute resolution from metrics** 選項作為預設值，並新增 **1-second resolution from logs** 選項。選取 1 秒選項並將時間範圍設為 200 秒以下，即可看到每秒一個資料點；在較長的時間範圍下，每個資料點是其值區內每秒的平均值。在記錄功能開啟之前，1 秒選項會在圖表圖例中顯示「No inference request logs in this window. Turn on logging to see 1-second data.」，而 1 分鐘選項則照常運作。
![已選取 1 秒解析度選項的模型可觀測性圖表](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/model-observability-1-second-option.png) A model observability chart with its drop-down set to a 1-second resolution from logs option.

## 監控模型端點流量

請按照下列說明，使用 Metrics Explorer 監控端點的流量。

1. 在 Google Cloud 主控台中，前往 **Metrics Explorer** 頁面。

   [前往
   Metrics Explorer](https://console.cloud.google.com/projectselector/monitoring/metrics-explorer?supportedpurview=project,folder,organizationId)
2. 選取要查看指標的專案。

3. 在 **Metric** 下拉式選單中，按一下 **Select a metric**。

4. 在 **Filter by resource or metric name** 搜尋列中，輸入
   `Gemini Enterprise Agent Platform Endpoint`。

5. 選取 **Agent Platform Endpoint \> Prediction** 指標類別。在 **Active metrics** 下方，選取下列任一指標：

   - **`prediction/online/error_count`**
   - **`prediction/online/prediction_count`**
   - **`prediction/online/prediction_latencies`**
   - **`prediction/online/response_count`**

   按一下 **Apply**。如要加入多個指標，請按一下 **Add query**。

   您可以使用下列下拉式選單篩選或彙總指標：
   - 如要根據指定條件選取並查看資料的子集，請使用
     **Filter** 下拉式選單。舉例來說，如要篩選模型
     `gemini-2.0-flash-001`，請使用 `endpoint_id = gemini-2p0-flash-001`（請注意，模型版本中的 `.` 會以 `p` 取代）。

   - 如要將多個資料點合併為單一值並查看彙總檢視畫面，請使用 **Aggregation** 下拉式選單。舉例來說，您可以彙總 `response_code` 的 **Sum**。

6. 您可以選擇為端點設定快訊。如需詳細資訊，
   請參閱[管理快訊政策](https://docs.cloud.google.com/monitoring/alerts/manage-alerts.md.txt)。

如要使用儀表板查看加入專案的指標，請參閱
[儀表板總覽](https://docs.cloud.google.com/monitoring/dashboards.md.txt)。

## 後續步驟

- 如要分析個別請求，包括秒級突發流量與快取命中率，請參閱[記錄推論請求中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)。
- 如要了解如何為儀表板建立快訊，請參閱[快訊總覽](https://docs.cloud.google.com/monitoring/alerts.md.txt)。
- 如要了解指標資料保留政策，請參閱 [Monitoring 配額與限制](https://docs.cloud.google.com/monitoring/quotas.md.txt#data_retention_policy)。
- 如要了解靜態資料，請參閱[保護靜態資料](https://docs.cloud.google.com/monitoring/compliance/data-at-rest.md.txt)。
- 如要查看 Cloud Monitoring 收集的所有指標清單，請參閱 [Google Cloud 指標](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)頁面中的「`aiplatform`」部分。
