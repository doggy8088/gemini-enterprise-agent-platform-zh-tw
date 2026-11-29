---
title: "監控指標"
original_title: "Monitoring Metrics"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/monitoring-metrics"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform 會將指標匯出至 [Cloud Monitoring](https://docs.cloud.google.com/monitoring/docs.md.txt)。Agent Platform 也會在 Agent Platform Google Cloud 主控台中顯示其中部分指標。您可以使用 Cloud Monitoring，依指標建立資訊主頁或設定快訊。例如，當 Agent Platform 中模型的預測延遲過高時，您可以收到快訊。

下列各節說明 Agent Platform Google Cloud 主控台中提供的指標，這些指標可能是 Agent Platform 傳送至 Cloud Monitoring 的直接指標或計算指標。

如要查看 Agent Platform 匯出至 Cloud Monitoring 的大多數指標清單，請參閱 [`aiplatform`](https://docs.cloud.google.com/monitoring/api/metrics_gcp_a_b.md.txt#gcp-aiplatform)。如需自訂訓練指標，請參閱 [`ml`](https://docs.cloud.google.com/monitoring/api/metrics_gcp_i_o.md.txt#gcp-ml) 區段中以 `training` 開頭的指標類型。

## 自訂訓練監控指標

當您[執行自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview.md.txt)時，您可以監控每個訓練節點的下列資源用量類型：

- 每個訓練節點的 CPU 或 GPU 使用率
- 每個訓練節點的記憶體使用率
- 網路用量（每秒傳送的位元組數與每秒接收的位元組數）

如果您正在使用[超參數調整](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview.md.txt)，您可以查看每個試驗的指標。

如要在啟動自訂訓練後查看這些指標，請執行下列步驟：

1. 在 Google Cloud 主控台中，依您是否使用超參數調整，前往下列其中一個頁面：

   - 如果您未使用超參數調整，請前往 **Custom jobs** 頁面。

     [前往 Custom jobs](https://console.cloud.google.com/agent-platform/training/custom-jobs)
   - 如果您正在使用超參數調整，請前往 **Hyperparameter tuning jobs** 頁面。

     [前往 Hyperparameter tuning jobs](https://console.cloud.google.com/agent-platform/training/hyperparameter-tuning-jobs)
2. 按一下您的自訂訓練資源名稱。

   如果您建立了[自訂 `TrainingPipeline` 資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline.md.txt)，請按一下由 `TrainingPipeline` 建立的工作名稱；例如 `TRAINING_PIPELINE_NAME-custom-job` 或 `TRAINING_PIPELINE_NAME-hyperparameter-tuning-job`。
3. 按一下 **CPU**、**GPU** 或 **Network** 分頁標籤，查看您感興趣指標的使用率圖表。

   如果您正在使用超參數調整，您可以在 **Hyperparamater tuning trials** 表格中按一下某一列，查看特定試驗的指標。

如要查看較舊的指標，或自訂指標的查看方式，請使用 Monitoring。Agent Platform 會將自訂訓練指標匯出至 Monitoring，作為[前置字元為 `ml.googleapis.com/training` 的指標類型](https://docs.cloud.google.com/monitoring/api/metrics_gcp_i_o.md.txt#gcp-ml)。受監控的資源類型為 [`cloudml_job`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_cloudml_job)。

請注意，[AI Platform Training](https://docs.cloud.google.com/ai-platform/training/docs) 會以相同的指標類型與資源類型，將指標匯出至 Monitoring。

## 端點監控指標

將模型部署至[端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)後，您可以監控該端點，以了解模型的效能與資源用量。您可以追蹤流量模式、錯誤率、延遲與資源使用率等指標，確保您的模型能持續且可預測地回應請求。例如，您可能會以不同的機器類型重新部署模型，以最佳化成本。變更後，您可以監控模型，檢查變更是否對其效能造成不利影響。

在 Cloud Monitoring 中，已部署模型的受監控資源類型為 [`aiplatform.googleapis.com/Endpoint`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/Endpoint)。

### 效能指標

效能指標可協助您找出模型流量模式、錯誤與延遲的相關資訊。您可以在 Google Cloud 主控台中查看下列效能指標。

- **Predictions per second**：線上預測與批次預測合計的每秒預測次數。如果每個請求有多個執行個體，每個執行個體都會計入此圖表。
- **Prediction error percentage**：您的模型產生錯誤的比率。錯誤率過高可能表示模型有問題，或傳送至模型的請求有問題。請查看回應碼圖表，以判斷發生了哪些錯誤。
- **Model latency (for tabular and custom models only)**：執行運算所花費的時間。
- **Overhead latency (for tabular and custom models only)**：處理請求所花費的總時間（運算以外）。
- **Total latency duration**：請求在服務中所花費的總時間，即模型延遲加上額外負荷延遲。

### 資源用量

資源用量指標可協助您追蹤模型的 CPU 用量、記憶體用量與網路用量。您可以在 Google Cloud 主控台中查看下列用量指標。

- **Replica count**：已部署模型使用的有效副本數量。
- **Replica target**：已部署模型所需的有效副本數量。
- **CPU usage**：已部署模型副本目前的 CPU 核心使用率。100% 代表一個完全使用的 CPU 核心，因此如果副本的機器類型有多個核心，其使用率可能超過 100%。
- **Memory usage**：已部署模型副本已分配且目前正在使用的記憶體量。
- **Network bytes sent**：已部署模型副本透過網路傳送的位元組數。
- **Network bytes received**：已部署模型副本透過網路接收的位元組數。
- **Accelerator average duty cycle**：在過去取樣期間內，一或多個加速器主動處理的平均時間比例。
- **Accelerator memory usage**：已部署模型副本已分配的記憶體量。

### 查看端點監控指標圖表

1. 在 Google Cloud 主控台中，前往 Agent Platform **Endpoints** 頁面。

   [前往 Endpoints 頁面](https://console.cloud.google.com/agent-platform/endpoints)
2. 按一下端點名稱以查看其指標。

3. 在圖表間隔下方，按一下 **Performance** 或 **Resource usage**，查看效能或資源用量指標。

   您可以選取不同的圖表間隔，查看特定時間期間（例如 1 小時、12 小時或 14 天）的指標值。

   如果您有多個模型部署至該端點，您可以選取或取消選取模型，以查看或隱藏特定模型的指標。如果您選取多個模型，主控台會將部分模型指標分組到單一圖表中。例如，如果某個指標每個模型只提供一個值，主控台會將模型指標分組到單一圖表中，例如 CPU 用量。對於每個模型可能有多個值的指標，主控台會為每個模型提供一個圖表。例如，主控台會為每個模型提供一個回應碼圖表。

## Vertex AI Feature Store (Legacy) 監控指標

在您[使用 Vertex AI Feature Store (Legacy) 建立特徵商店](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore#vaifs)後，您可以監控其效能與資源使用率，例如線上儲存空間的供應延遲或線上儲存節點的數量。例如，您可能會想在更新特徵商店的線上儲存節點數量後，監控線上儲存供應指標的變化。

在 Cloud Monitoring 中，特徵商店的受監控資源類型為 [`aiplatform.googleapis.com/Featurestore`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/Featurestore)。

### 指標

- **Request size**：您的特徵商店中依實體類型區分的請求大小。
- **Offline storage write for streaming write**：為離線儲存空間處理的串流寫入請求數量。
- **Streaming write to offline storage delay time**：呼叫寫入 API 與寫入離線儲存空間之間經過的時間（以秒為單位）。
- **Node count**：您的特徵商店的線上供應節點數量。
- **Latency**：線上供應或串流擷取請求在服務中所花費的總時間。
- **Queries per second**：您的特徵商店處理的線上供應或串流擷取查詢數量。
- **Errors percentage**：您的特徵商店在處理線上供應或串流擷取請求時產生錯誤的百分比。
- **CPU utilization**：特徵商店已分配的 CPU 中，正由線上儲存空間使用的比例。如果線上供應儲存空間過載，此數值可能超過 100%。請考慮增加特徵商店的線上供應節點數量，以降低 CPU 使用率。
- **CPU utilization - hottest node**：特徵商店線上儲存空間中最忙碌節點的 CPU 負載。
- **Total offline storage**：特徵商店的[離線儲存空間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#offline_serving_for_batch_predictions_or_model_training)中儲存的資料量。
- **Total online storage**：特徵商店的[線上儲存空間](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview.md.txt#online_serving)中儲存的資料量。
- **Online serving throughput**：線上供應請求的處理量，以 MBps 為單位。

### 查看特徵商店監控指標圖表

1. 在 Google Cloud 主控台中，前往 Agent Platform **Features** 頁面。

   [前往 Features 頁面](https://console.cloud.google.com/agent-platform/features)
2. 在 **Featurestore** 欄中，按一下特徵商店的名稱以查看其指標。

   您可以選取不同的圖表間隔，查看特定時間期間（例如 1 小時、1 天或 1 週）的指標值。

   對於部分線上供應指標，您可以選擇查看特定方法的指標，進一步依實體類型細分指標。例如，您可以查看 `ReadFeatureValues` 方法或 `StreamingReadFeatureValues` 方法的延遲。

## Vertex AI Feature Store 監控指標

在您[使用 Vertex AI Feature Store 設定線上供應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore.md.txt#vaifs)後，您可以監控其效能與資源使用率。例如，您可以監控 CPU 負載、Optimized 線上供應的節點數量，以及供應請求的數量。

在 Cloud Monitoring 中，線上商店執行個體的受監控資源類型為 [`aiplatform.googleapis.com/FeatureOnlineStore`](https://docs.cloud.google.com/monitoring/api/resources.md.txt#tag_aiplatform.googleapis.com/FeatureOnlineStore)。

### 指標

- **Bytes stored**：線上商店執行個體中以位元組為單位的資料量。

- **CPU load**：線上商店執行個體中節點的平均 CPU 負載。

- **CPU load (hottest node)**：線上商店執行個體中最忙碌節點的 CPU 負載。

- **Node count**：設定為 Bigtable 線上供應的線上商店執行個體的線上供應節點數量。

- **Optimized node count**：設定為 Optimized 線上供應的線上商店執行個體的線上供應節點數量。

- **Request count**：線上商店執行個體收到的請求數量。

- **Request latency**：線上商店執行個體的伺服器端請求延遲。

- **Response byte count**：線上供應回應中傳送的資料量（以位元組為單位）。

- **Serving data ages**：供應資料的年齡（以秒為單位），計算方式為目前時間與上次同步時間之間的差異。

- **Running syncs**：在特定時間點正在執行的同步數量。

- **Serving data by synced time**：依同步時間戳記細分的線上商店執行個體資料。
