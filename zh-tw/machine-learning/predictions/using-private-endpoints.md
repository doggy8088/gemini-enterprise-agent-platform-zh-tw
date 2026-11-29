---
title: "使用私人端點"
original_title: "Using private endpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用私人服務存取端點，透過 Agent Platform 提供線上推論，可獲得低延遲且安全的連線，連接至 Agent Platform 線上推論服務。本指南說明如何使用 [VPC Network Peering](https://docs.cloud.google.com/vpc/docs/vpc-peering.md.txt) 將您的網路與 Agent Platform 線上推論服務對接，在 Agent Platform 上設定私人服務存取。

<br />

## 總覽

使用私人端點提供線上推論之前，您必須[設定私人服務存取，以建立您的網路與 Agent Platform 之間的對接連線](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-peering)。如果您已設定完成，可以使用現有的對接連線。

本指南涵蓋下列工作：

- 驗證現有對接連線的狀態。
- 驗證必要的 API 已啟用。
- 建立私人端點。
- 將模型部署至私人端點。
  - 每個私人端點僅支援一個模型。這與公開的 Agent Platform 端點不同，公開端點可將流量分配到部署於同一端點的多個模型。
  - 私人端點支援 AutoML 表格型模型與自訂訓練模型。
- 將推論傳送至私人端點。
- 清理資源

## 檢查現有對接連線的狀態

如果您已有與 Agent Platform 搭配使用的對接連線，可以列出這些連線來檢查狀態：

```bash
gcloud compute networks peerings list --network NETWORK_NAME
```

您應該會看到對接連線的狀態為 `ACTIVE`。進一步瞭解[啟用中的對接連線](https://docs.cloud.google.com/vpc/docs/peer-two-networks.md.txt#peering-becomes-active)。

## 啟用必要的 API

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable dns.googleapis.com
```

## 建立私人端點

如要建立私人端點，請在[使用 Google Cloud CLI 建立端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api#create-endpoint)時加上 `--network` 旗標：

```bash
gcloud beta ai endpoints create \
  --display-name=ENDPOINT_DISPLAY_NAME \
  --network=FULLY_QUALIFIED_NETWORK_NAME \
  --region=REGION
```

將 <var translate="no">NETWORK_NAME</var> 替換為完整限定的網路名稱：

    projects/PROJECT_NUMBER/global/networks/NETWORK_NAME

如果您建立端點時未指定網路，則會建立公開端點。

### 私人端點的限制

請留意私人端點的下列限制：

- 私人端點不支援流量分配。您可以將模型部署至多個私人端點，並在各私人端點產生的推論網址之間手動分配流量，以此作為因應做法。
- 私人端點不支援 SSL/TLS。
- 如要在私人端點上啟用存取記錄，請聯絡 vertex-ai-feedback@google.com。
- 在同一個 Google Cloud 專案中，所有私人端點只能使用一個網路。如果您想改用另一個網路，請聯絡 `vertex-ai-feedback@google.com`。
- 強烈建議針對可復原的錯誤進行用戶端重試。這些錯誤可能包括下列情況：
  - 空白回應（HTTP 錯誤代碼 `0`），可能是因為暫時性連線中斷。
  - HTTP 錯誤代碼 `5xx`，表示服務可能暫時無法使用。
- 對於表示系統過載的 HTTP 錯誤代碼 `429`，請考慮放慢流量來緩解這個問題，而不是重試。
- 不支援來自預測服務（例如 [`PredictionServiceClient`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.services.prediction_service.PredictionServiceClient.md.txt) 和 [`PredictionServiceClient`](https://docs.cloud.google.com/java/docs/reference/google-cloud-aiplatform/latest/com.google.cloud.aiplatform.v1.PredictionServiceClient.md.txt)）的推論請求。
- Private Service Access 端點不支援微調基礎模型。如要使用微調基礎模型，請使用 [Private Service Connect 端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/psc-endpoints.md.txt)進行部署。

### 監控私人端點

您可以使用指標資訊主頁來檢查傳送至私人端點的流量可用性與延遲。

如要自訂監控，請在 Cloud Monitoring 中查詢下列指標：

- `aiplatform.googleapis.com/prediction/online/private/response_count`

  推論回應的數量。您可以依 `deployed_model_id` 或 HTTP 回應代碼篩選這項指標。
- `aiplatform.googleapis.com/prediction/online/private/prediction_latencies`

  推論請求的延遲（以毫秒為單位）。您只能針對成功的請求依 `deployed_model_id` 篩選這項指標。

瞭解[如何在 Metrics Explorer 中選取、查詢及顯示這些指標](https://docs.cloud.google.com/monitoring/charts/metrics-selector.md.txt)。

## 部署模型

您可以匯入新模型，或部署已上傳的現有模型。如要上傳新模型，請使用 [`gcloud ai models upload`](https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload.md.txt)。詳情請參閱[將模型匯入 Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model.md.txt)。

1. 如要將模型部署至私人端點，請參閱[部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt#deploy-model)指南。除了流量分配與手動啟用存取記錄之外，您可以使用部署自訂訓練模型時提供的任何其他選項。請參閱[私人端點的限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt#limitations-private-endpoints)，進一步瞭解私人端點與公開端點的差異。

2. 部署端點之後，您可以從私人端點的中繼資料取得推論 URI。

   1. 如果您有私人端點的顯示名稱，請執行下列指令以取得端點 ID：

      ```bash
      ENDPOINT_ID=$(gcloud ai endpoints list \
                --region=REGION \
                --filter=displayName:ENDPOINT_DISPLAY_NAME \
                --format="value(ENDPOINT_ID.scope())")
      ```

      否則，如要查看所有端點的端點 ID 與顯示名稱，請執行下列指令：

      ```bash
      gcloud ai endpoints list --region=REGION
      ```
   2. 最後，如要取得推論 URI，請執行下列指令：

      ```bash
      gcloud beta ai endpoints describe ENDPOINT_ID \
        --region=REGION \
        --format="value(deployedModels.privateEndpoints.predictHttpUri)"
      ```

### 私人推論 URI 格式

> [!NOTE]
> **注意：** 對於較舊的私人端點，您可能會看到 `http://aiplatformHASH_ID.googleapis.com/v1/models/DEPLOYED_MODEL_HASH_ID:predict` 格式，其中：<var translate="no">HASH_ID</var> 是推論網址中的雜湊 ID，包含 6 個英數字元；<var translate="no">DEPLOYED_MODEL_HASH_ID</var> 是已部署模型的雜湊 ID，包含 21 個字元（兩組各 10 個英數字元，以連字號連接）。

私人端點的推論 URI 與 Agent Platform 公開端點不同：

`http://ENDPOINT_ID.aiplatform.googleapis.com/v1/models/DEPLOYED_MODEL_ID:predict`

如果您選擇取消部署目前的模型並重新部署新的模型，網域名稱會重複使用，但路徑會包含不同的已部署模型 ID。

## 將推論傳送至私人端點

1. 在您的 VPC 網路中[建立 Compute Engine 執行個體](https://docs.cloud.google.com/compute/docs/instances/create-start-instance.md.txt)。請務必[在已與 Agent Platform 對接的同一個 VPC 網路中建立執行個體](https://docs.cloud.google.com/compute/docs/instances/create-start-instance#creating_an_instance_in_a_specific_subnet)。

2. 使用 SSH 連線至您的 Compute Engine 執行個體，並視需要安裝推論用戶端。否則，您可以使用 curl。

3. 進行預測時，請使用從模型部署取得的推論網址。在這個範例中，您要從位於同一個 VPC 網路中的 Compute Engine 執行個體上的推論用戶端傳送請求：

   ```bash
   curl -X POST -d@PATH_TO_JSON_FILE  http://ENDPOINT_ID.aiplatform.googleapis.com/v1/models/DEPLOYED_MODEL_ID:predict
   ```

   在這個範例請求中，<var translate="no">PATH_TO_JSON_FILE</var> 是推論請求的路徑，儲存為 JSON 檔案。例如，`example-request.json`。

## 清理資源

您可以[用與公開模型和端點相同的方式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model.md.txt)取消部署模型並刪除私人端點。

## 範例：在共用 VPC 中測試私人端點

這個範例使用兩個具有共用 VPC 網路的 Google Cloud 專案：

- *主專案*代管共用 VPC 網路。
- *用戶端專案*代管 Compute Engine 執行個體，您可在該執行個體上執行推論用戶端（例如 curl，或您在 Compute Engine 執行個體中的自有 REST 用戶端），以傳送推論請求。

當您在用戶端專案中建立 Compute Engine 執行個體時，該執行個體必須位於主專案共用 VPC 網路中的自訂子網路內，且位於模型部署所在的區域。

1. 在主專案中建立私人服務存取的對接連線。執行 [`gcloud services vpc-peerings connect`](https://docs.cloud.google.com/sdk/gcloud/reference/services/vpc-peerings/connect)：

   ```bash
   gcloud services vpc-peerings connect \
     --service=servicenetworking.googleapis.com \
     --network=HOST_SHARED_VPC_NAME \
     --ranges=PREDICTION_RESERVED_RANGE_NAME \
     --project=HOST_PROJECT_ID
   ```
2. 在用戶端專案中建立端點，使用主專案的網路名稱。執行 [`gcloud beta ai endpoints create`](https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai/endpoints/create.md.txt)：

   ```bash
   gcloud beta ai endpoints create \
     --display-name=ENDPOINT_DISPLAY_NAME \
     --network=HOST_SHARED_VPC_NAME \
     --region=REGION \
     --project=CLIENT_PROJECT_ID
   ```
3. [傳送推論請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints.md.txt#send-inference-private-endpoint)，使用用戶端專案內的推論用戶端。
