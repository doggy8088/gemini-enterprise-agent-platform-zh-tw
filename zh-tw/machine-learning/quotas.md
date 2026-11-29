---
title: "配額"
original_title: "Quotas"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas"
lastmod: "2026-11-20T00:25:24+00:00"
---

Google Cloud 透過配額維持公平性，並減少資源使用量與可用性的劇烈波動。配額會限制您的 Google Cloud 專案可使用多少 Google Cloud
資源。配額適用於各種資源類型，包括硬體、軟體與網路元件。舉例來說，配額可以限制對某項服務的 API 呼叫次數、專案可同時使用的負載平衡器數量，或您可以建立的專案數量。配額可防止服務超載，藉此保護
Google Cloud 使用者社群。配額也有助於您管理自己的 Google Cloud 資源。

Cloud Quotas 系統提供下列功能：

- 監控您對 Google Cloud 產品與服務的使用量
- 限制您對這些資源的使用量
- 提供 [要求變更配額值](https://docs.cloud.google.com/docs/quotas/help/request_increase) 與 [自動調整配額](https://docs.cloud.google.com/docs/quotas/quota-adjuster.md.txt) 的方式

在大多數情況下，當您嘗試使用的資源超出配額上限時，系統會封鎖對該資源的存取，而您嘗試執行的任務也會失敗。

配額一般適用於 Google Cloud 專案層級。您在某個專案中使用資源，不會影響您在另一個專案中的可用配額。在 Google Cloud 專案中，所有應用程式與 IP 位址共用配額。


如需進一步了解，請參閱 [Cloud Quotas 總覽](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。

Gemini Enterprise Agent Platform 資源也有 *上限*。這些上限與配額系統無關，且無法變更。

## 速率配額

下列配額適用於特定專案與支援區域的 Gemini Enterprise Agent Platform 請求。舉例來說，在單一專案中，您可以在某個區域擁有每分鐘最多 30,000
個線上推論請求，在另一個支援區域中也可以擁有每分鐘另外 30,000 個線上推論請求。

如需了解 Gemini 模型的配額，請參閱 [Agent Platform 生成式 AI
配額與系統上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas)。如需了解 OpenMaaS
與 3P MaaS 模型的配額資訊，請參閱 [Gemini Enterprise Agent Platform 代管 MaaS
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models)。如需
Llama 4 Maverick 的範例，請參閱 [Llama 4 Maverick
17B-128E](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/llama/llama4-maverick.md.txt)

| 請求類型 | 每分鐘請求數 |
|---|---|
| 資源管理 (CRUD) 請求^1^ | 600 |
| 工作或長時間執行作業 (LRO) 提交請求^3^ | 60 |
| 線上推論請求^2^ | 30,000 |
| 線上推論請求輸送量 | 1.5 GB |
| 線上解釋請求 | 600 |
| [Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction.md.txt) 時間序列讀取請求 | 60,000 |
| ML Metadata (CRUD) 請求 | 12,000 |
| 生成式 AI 快取 (CRUD) 請求 | 200 |
| Agent Platform Vizier (CRUD) 請求 | 6,000 |
| Vertex AI Feature Store 線上服務請求 | 300,000 |
| Vertex ML Metadata 請求 | 12,000 |
| 計算 token 或運算 token 的請求數量 | 3,000 |

^1^資源管理請求包括任何非工作、LRO、線上推論請求、Agent Platform Vizier 請求、ML 中繼資料請求、Vertex AI TensorBoard Timeseries
Insights API 讀取請求、Vertex AI Feature Store 請求、Vertex AI Feature Store 串流請求或 Vector Search
請求的請求。資源管理請求可以是全域性與區域性。

^2^此配額僅適用於公開端點。 ^3^工作或 LRO 提交請求可以是全域性與區域性。

<br />


工作或 LRO 包括下列請求：

- 建立或刪除資料集。
- 將資料匯入資料集或從資料集匯出資料。
- 建立端點。
- 建立或刪除自訂工作。
- 建立或刪除資料標記工作。
- 建立或刪除超參數調校工作。
- 建立或刪除批次推論工作。
- 建立或刪除模型。
- 上傳、刪除或匯出模型。
- 建立或刪除筆記本執行階段範本。
- 指派、刪除、啟動或升級筆記本執行階段。
- 建立、刪除或更新模型監控。
- 建立或刪除模型監控工作。

## AutoML 模型配額

下列配額適用於特定專案與區域中各資料類型與目標。舉例來說，在特定專案與區域中，您可以部署 10 個 AutoML 圖片分類模型與 10 個 AutoML 圖片物件偵測模型，共計 20 個已部署模型。

### 圖片

### 分類

| 配額 | 值 |
|---|---|
| 並行訓練工作 | 5 |
| 使用可解釋 AI 的並行訓練工作 | 2 |
| 並行批次推論工作 | 5 |
| 並行模型部署工作 | 5 |
| 並行模型取消部署工作 | 5 |
| 已部署模型數量 | 10 |

### 物件偵測

| 配額 | 值 |
|---|---|
| 並行訓練工作 | 5 |
| 並行批次推論工作 | 5 |
| 已部署模型數量 | 10 |

### 表格

| 配額 | 值 |
|---|---|
| 並行訓練工作 | 5 |
| 並行批次推論工作 | 5 |
| 已部署模型數量 | 30 |

## Gemini Enterprise Agent Platform Model Registry

Gemini Enterprise Agent Platform Model Registry 支援的模型大小上限為 1 TB。

## AutoML 模型上限

下列上限適用於特定專案與區域中各資料類型。舉例來說，在特定專案與區域中，批次請求輸入最多可包含 1,000,000 張圖片。

### 圖片

| 上限類型 | 值 |
|---|---|
| 圖片檔案大小 | 上限：30MB |
| 每個資料集的圖片數量 | 上限：1,000,000 |
| 每個資料集的標籤數量 | 下限：2，上限：5000 |
| 每個標籤的圖片數量 | 下限：10，建議值：1000 |
| 批次輸入 CSV 檔案大小 | 上限：100MB |
| 批次輸入中的圖片數量 | 上限：1,000,000 |

### 表格

| 上限類型 | 值 |
|---|---|
| 大小上限 | 100GB |
| 列數 | 介於 1,000 至 100,000,000 列之間 |
| 欄數 | 介於 2 至 1,000 欄之間 |
| 並行執行的資料集匯入數量 | 5 次匯入 |
| CSV 檔案大小 | 上限：每個檔案 10GB，總量上限為 100GB |

## 自訂訓練模型配額

下列配額適用於特定專案與區域的 Gemini Enterprise Agent Platform 自訂訓練模型。

> [!NOTE] **注意：** CPU 或 GPU 的數量不計入 Compute Engine 配額，而是另外計算，且無法合併使用。

### 訓練

| 配額 | 值 |
|---|---|
| 並行自訂訓練管線 | 2,000 |

| 各地區用於訓練的 N1 與 E2 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 2,200 |
| `us-west2` | 20 |
| `us-west3` | 2,200 |
| `us-west4` | 20 |
| `us-central1` | 2,200 |
| `us-east1` | 2,200 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 450 |
| `northamerica-northeast1` | 2,200 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 2,200 |
| `europe-west1` | 2,200 |
| `europe-west4` | 2,200 |
| `europe-west6` | 20 |
| `europe-west3` | 2,200 |
| `europe-north1` | 20 |
| `europe-central2` | 450 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 2,200 |
| `asia-south2` | 20 |
| `asia-southeast1` | 2,200 |
| `asia-southeast2` | 2,200 |
| `asia-east2` | 2,200 |
| `asia-east1` | 2,200 |
| `asia-northeast1` | 2,200 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 2,200 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 2,200 |
| `me-west1` | 450 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 各地區用於訓練的 N2 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 20 |
| `europe-central2` | 20 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 各地區用於訓練的 N2D CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 90 |
| `us-west2` | 180 |
| `us-west3` | 90 |
| `us-west4` | 180 |
| `us-central1` | 180 |
| `us-east1` | 180 |
| `us-east4` | 180 |
| `us-east5` | 180 |
| `us-south1` | 180 |
| `northamerica-northeast1` | 180 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 90 |
| `southamerica-west1` | 180 |
| `europe-west2` | 180 |
| `europe-west1` | 180 |
| `europe-west4` | 180 |
| `europe-west6` | 180 |
| `europe-west3` | 180 |
| `europe-north1` | 180 |
| `europe-central2` | 90 |
| `europe-west8` | 90 |
| `europe-west9` | 90 |
| `europe-southwest1` | 90 |
| `asia-south1` | 180 |
| `asia-south2` | 180 |
| `asia-southeast1` | 180 |
| `asia-southeast2` | 180 |
| `asia-east2` | 90 |
| `asia-east1` | 180 |
| `asia-northeast1` | 180 |
| `asia-northeast2` | 90 |
| `australia-southeast1` | 90 |
| `australia-southeast2` | 90 |
| `asia-northeast3` | 180 |
| `me-west1` | 90 |
| `me-central1` | 90 |
| `me-central2` | 21 |
| `europe-west12` | 90 |
| `africa-south1` | 21 |

| 各地區用於訓練的 N4 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 450 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 450 |
| `europe-central2` | 20 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 180 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 各地區用於訓練的 N4D CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 180 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 450 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 450 |
| `europe-central2` | 20 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 180 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 各地區用於訓練的 M1 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 0 |
| `us-west3` | 0 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 0 |
| `northamerica-northeast1` | 0 |
| `northamerica-northeast2` | 0 |
| `southamerica-east1` | 0 |
| `southamerica-west1` | 0 |
| `europe-west2` | 0 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 0 |
| `europe-west3` | 0 |
| `europe-north1` | 0 |
| `europe-central2` | 0 |
| `europe-west8` | 0 |
| `europe-west9` | 0 |
| `europe-southwest1` | 0 |
| `asia-south1` | 0 |
| `asia-south2` | 0 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 0 |
| `asia-east2` | 0 |
| `asia-east1` | 0 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 0 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 0 |
| `asia-northeast3` | 0 |
| `me-west1` | 0 |
| `me-central1` | 0 |
| `me-central2` | 0 |
| `europe-west12` | 0 |
| `africa-south1` | 0 |

| 各地區用於訓練的 C2 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 20 |
| `us-west2` | 20 |
| `us-west3` | 20 |
| `us-west4` | 20 |
| `us-central1` | 450 |
| `us-east1` | 20 |
| `us-east4` | 20 |
| `us-east5` | 450 |
| `us-south1` | 20 |
| `northamerica-northeast1` | 20 |
| `northamerica-northeast2` | 20 |
| `southamerica-east1` | 20 |
| `southamerica-west1` | 20 |
| `europe-west2` | 20 |
| `europe-west1` | 20 |
| `europe-west4` | 450 |
| `europe-west6` | 20 |
| `europe-west3` | 20 |
| `europe-north1` | 20 |
| `europe-central2` | 20 |
| `europe-west8` | 20 |
| `europe-west9` | 450 |
| `europe-southwest1` | 20 |
| `asia-south1` | 20 |
| `asia-south2` | 20 |
| `asia-southeast1` | 20 |
| `asia-southeast2` | 20 |
| `asia-east2` | 20 |
| `asia-east1` | 450 |
| `asia-northeast1` | 20 |
| `asia-northeast2` | 20 |
| `australia-southeast1` | 20 |
| `australia-southeast2` | 20 |
| `asia-northeast3` | 20 |
| `me-west1` | 20 |
| `me-central1` | 20 |
| `me-central2` | 20 |
| `europe-west12` | 20 |
| `africa-south1` | 20 |

| 各地區用於訓練的 C3 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 21 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 各地區用於訓練的 C4 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 各地區用於訓練的 C4D CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 21 |
| `us-west3` | 21 |
| `us-west4` | 21 |
| `us-central1` | 21 |
| `us-east1` | 21 |
| `us-east4` | 21 |
| `us-east5` | 21 |
| `us-south1` | 21 |
| `northamerica-northeast1` | 21 |
| `northamerica-northeast2` | 21 |
| `southamerica-east1` | 21 |
| `southamerica-west1` | 21 |
| `europe-west2` | 21 |
| `europe-west1` | 21 |
| `europe-west4` | 21 |
| `europe-west6` | 21 |
| `europe-west3` | 21 |
| `europe-north1` | 21 |
| `europe-central2` | 21 |
| `europe-west8` | 21 |
| `europe-west9` | 21 |
| `europe-southwest1` | 21 |
| `asia-south1` | 21 |
| `asia-south2` | 21 |
| `asia-southeast1` | 21 |
| `asia-southeast2` | 21 |
| `asia-east2` | 21 |
| `asia-east1` | 21 |
| `asia-northeast1` | 21 |
| `asia-northeast2` | 21 |
| `australia-southeast1` | 21 |
| `australia-southeast2` | 21 |
| `asia-northeast3` | 21 |
| `me-west1` | 21 |
| `me-central1` | 21 |
| `me-central2` | 21 |
| `europe-west12` | 21 |
| `africa-south1` | 21 |

| 各地區用於訓練的 A2 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 無上限 |
| `us-east1` | 無上限 |
| `us-east4` | 無上限 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 無上限 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 無上限 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 無上限 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 並行 A3 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 無上限 |
| `us-west2` | 無上限 |
| `us-west3` | 無上限 |
| `us-west4` | 無上限 |
| `us-central1` | 無上限 |
| `us-east1` | 無上限 |
| `us-east4` | 無上限 |
| `us-east5` | 無上限 |
| `us-south1` | 無上限 |
| `northamerica-northeast1` | 無上限 |
| `northamerica-northeast2` | 無上限 |
| `southamerica-east1` | 無上限 |
| `southamerica-west1` | 無上限 |
| `europe-west2` | 無上限 |
| `europe-west1` | 無上限 |
| `europe-west4` | 無上限 |
| `europe-west6` | 無上限 |
| `europe-west3` | 無上限 |
| `europe-north1` | 無上限 |
| `europe-central2` | 無上限 |
| `europe-west8` | 無上限 |
| `europe-west9` | 無上限 |
| `europe-southwest1` | 無上限 |
| `asia-south1` | 無上限 |
| `asia-south2` | 無上限 |
| `asia-southeast1` | 無上限 |
| `asia-southeast2` | 無上限 |
| `asia-east2` | 無上限 |
| `asia-east1` | 無上限 |
| `asia-northeast1` | 無上限 |
| `asia-northeast2` | 無上限 |
| `australia-southeast1` | 無上限 |
| `australia-southeast2` | 無上限 |
| `asia-northeast3` | 無上限 |
| `me-west1` | 無上限 |
| `me-central1` | 無上限 |
| `me-central2` | 無上限 |
| `europe-west12` | 無上限 |
| `africa-south1` | 無上限 |

| 各地區用於訓練的 並行 H200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 8 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 0 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 8 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 P4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 6 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 6 |
| `us-east1` | 不適用 |
| `us-east4` | 1 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 6 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 6 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 T4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 2 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 12 |
| `us-east1` | 2 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 6 |
| `europe-west1` | 不適用 |
| `europe-west4` | 2 |
| `europe-west6` | 不適用 |
| `europe-west3` | 0 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 6 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 1 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 6 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 1 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 L4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 0 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 0 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 0 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 0 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 0 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 RTX PRO 6000 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 0 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

> [!CAUTION] **注意：** NVIDIA P100 GPU 將於 2026 年 9 月 15 日終止支援。如需進一步了解，請參閱 [NVIDIA P100 終止支援](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)。

| 各地區用於訓練的 P100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 30 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 56 |
| `us-east1` | 30 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 30 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 30 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 V100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 6 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 6 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 6 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 6 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 A100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 8 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 8 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 8 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 並行 A100 80GB GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

如需進一步了解，請參閱
[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt#managing_your_quota_console)。

| 各地區用於訓練的 並行 H100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 並行 B200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 0 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 0 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 0 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 並行 GB200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 並行 H100 Mega GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

如需進一步了解，請參閱
[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt#managing_your_quota_console)。

| 各地區用於訓練的 TPU V2 核心 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 0 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 TPU V2 Pod 核心 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 不適用 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 TPU V3 核心 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 0 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 TPU V3 Pod 核心 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 不適用 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於訓練的 TPU7x 晶片 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區訓練期間的 HDD 用量 (GB) ||
| 區域 | 值 |
|---|---|
| `us-west1` | 180,000 |
| `us-west2` | 3,600 |
| `us-west3` | 180,000 |
| `us-west4` | 3,600 |
| `us-central1` | 180,000 |
| `us-east1` | 180,000 |
| `us-east4` | 3,600 |
| `us-east5` | 3,600 |
| `us-south1` | 180,000 |
| `northamerica-northeast1` | 180,000 |
| `northamerica-northeast2` | 3,600 |
| `southamerica-east1` | 3,600 |
| `southamerica-west1` | 3,600 |
| `europe-west2` | 180,000 |
| `europe-west1` | 180,000 |
| `europe-west4` | 180,000 |
| `europe-west6` | 3,600 |
| `europe-west3` | 180,000 |
| `europe-north1` | 3,600 |
| `europe-central2` | 180,000 |
| `europe-west8` | 3,600 |
| `europe-west9` | 180,000 |
| `europe-southwest1` | 3,600 |
| `asia-south1` | 180,000 |
| `asia-south2` | 3,600 |
| `asia-southeast1` | 180,000 |
| `asia-southeast2` | 180,000 |
| `asia-east2` | 180,000 |
| `asia-east1` | 180,000 |
| `asia-northeast1` | 180,000 |
| `asia-northeast2` | 3,600 |
| `australia-southeast1` | 180,000 |
| `australia-southeast2` | 3,600 |
| `asia-northeast3` | 180,000 |
| `me-west1` | 180,000 |
| `me-central1` | 3,600 |
| `me-central2` | 3,600 |
| `europe-west12` | 3,600 |
| `africa-south1` | 3,600 |

| 各地區訓練期間的 SSD 用量 (GB) ||
| 區域 | 值 |
|---|---|
| `us-west1` | 75,000 |
| `us-west2` | 450 |
| `us-west3` | 75,000 |
| `us-west4` | 450 |
| `us-central1` | 75,000 |
| `us-east1` | 75,000 |
| `us-east4` | 450 |
| `us-east5` | 450 |
| `us-south1` | 75,000 |
| `northamerica-northeast1` | 75,000 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 450 |
| `southamerica-west1` | 450 |
| `europe-west2` | 75,000 |
| `europe-west1` | 75,000 |
| `europe-west4` | 75,000 |
| `europe-west6` | 450 |
| `europe-west3` | 75,000 |
| `europe-north1` | 450 |
| `europe-central2` | 75,000 |
| `europe-west8` | 450 |
| `europe-west9` | 75,000 |
| `europe-southwest1` | 450 |
| `asia-south1` | 75,000 |
| `asia-south2` | 450 |
| `asia-southeast1` | 75,000 |
| `asia-southeast2` | 75,000 |
| `asia-east2` | 75,000 |
| `asia-east1` | 75,000 |
| `asia-northeast1` | 75,000 |
| `asia-northeast2` | 450 |
| `australia-southeast1` | 75,000 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 75,000 |
| `me-west1` | 75,000 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

| 各地區訓練期間的 Hyperdisk Balanced 用量 (GB) ||
| 區域 | 值 |
|---|---|
| `us-west1` | 75,000 |
| `us-west2` | 450 |
| `us-west3` | 450 |
| `us-west4` | 450 |
| `us-central1` | 75,000 |
| `us-east1` | 450 |
| `us-east4` | 75,000 |
| `us-east5` | 450 |
| `us-south1` | 75,000 |
| `northamerica-northeast1` | 450 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 450 |
| `southamerica-west1` | 450 |
| `europe-west2` | 450 |
| `europe-west1` | 75,000 |
| `europe-west4` | 75,000 |
| `europe-west6` | 450 |
| `europe-west3` | 450 |
| `europe-north1` | 450 |
| `europe-central2` | 450 |
| `europe-west8` | 450 |
| `europe-west9` | 450 |
| `europe-southwest1` | 450 |
| `asia-south1` | 75,000 |
| `asia-south2` | 450 |
| `asia-southeast1` | 450 |
| `asia-southeast2` | 450 |
| `asia-east2` | 450 |
| `asia-east1` | 450 |
| `asia-northeast1` | 450 |
| `asia-northeast2` | 450 |
| `australia-southeast1` | 450 |
| `australia-southeast2` | 450 |
| `asia-northeast3` | 450 |
| `me-west1` | 450 |
| `me-central1` | 450 |
| `me-central2` | 450 |
| `europe-west12` | 450 |
| `africa-south1` | 450 |

### 服務

| 配額 | 值 |
|---|---|
| 已部署自訂模型副本數量 | 100 |

| 各地區用於服務的 CPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 2,200 |
| `us-west2` | 2,200 |
| `us-west3` | 2,200 |
| `us-west4` | 16 |
| `us-central1` | 2,200 |
| `us-east1` | 2,200 |
| `us-east4` | 2,200 |
| `us-east5` | 16 |
| `us-south1` | 450 |
| `northamerica-northeast1` | 2,200 |
| `northamerica-northeast2` | 450 |
| `southamerica-east1` | 2,200 |
| `southamerica-west1` | 450 |
| `europe-west2` | 2,200 |
| `europe-west1` | 2,200 |
| `europe-west4` | 2,200 |
| `europe-west6` | 2,200 |
| `europe-west3` | 2,200 |
| `europe-north1` | 16 |
| `europe-central2` | 450 |
| `europe-west8` | 16 |
| `europe-west9` | 16 |
| `europe-southwest1` | 16 |
| `asia-south1` | 2,200 |
| `asia-south2` | 16 |
| `asia-southeast1` | 2,200 |
| `asia-southeast2` | 2,200 |
| `asia-east2` | 2,200 |
| `asia-east1` | 2,200 |
| `asia-northeast1` | 2,200 |
| `asia-northeast2` | 16 |
| `australia-southeast1` | 2,200 |
| `australia-southeast2` | 16 |
| `asia-northeast3` | 2,200 |
| `me-west1` | 450 |
| `me-central1` | 16 |
| `me-central2` | 16 |
| `europe-west12` | 16 |
| `africa-south1` | 16 |

| 各地區用於服務的 並行 H200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 不適用 |
| `us-south1` | 8 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 0 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 8 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

> [!CAUTION] **注意：** NVIDIA P100 GPU 將於 2026 年 9 月 15 日終止支援。如需進一步了解，請參閱 [NVIDIA P100 終止支援](https://docs.cloud.google.com/compute/docs/eol/p100-eos.md.txt)。

| 各地區用於服務的 P100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 30 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 56 |
| `us-east1` | 30 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 30 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 30 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 P4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 6 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 6 |
| `us-east1` | 不適用 |
| `us-east4` | 6 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 6 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 6 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 6 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 T4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 12 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 12 |
| `us-east1` | 12 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 12 |
| `europe-west1` | 不適用 |
| `europe-west4` | 12 |
| `europe-west6` | 不適用 |
| `europe-west3` | 0 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 6 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 6 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 12 |
| `asia-east1` | 6 |
| `asia-northeast1` | 6 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 6 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 L4 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 28 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 28 |
| `us-east1` | 28 |
| `us-east4` | 28 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 28 |
| `europe-west1` | 28 |
| `europe-west4` | 28 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 28 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 28 |
| `asia-northeast1` | 28 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 V100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 6 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 6 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 6 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 A100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 14 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 14 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 14 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 14 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 14 |
| `me-west1` | 1 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 A100 80GB GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 1 |
| `us-east1` | 不適用 |
| `us-east4` | 1 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 1 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 1 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 並行 B200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 並行 GB200 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 不適用 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 H100 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 8 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 16 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 16 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 16 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 16 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 H100 Mega GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 0 |
| `us-central1` | 0 |
| `us-east1` | 不適用 |
| `us-east4` | 0 |
| `us-east5` | 0 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 0 |
| `europe-west4` | 0 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 0 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 0 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 RTX Pro 6000 GPU 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 0 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 8 |
| `us-east1` | 8 |
| `us-east4` | 0 |
| `us-east5` | 不適用 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 0 |
| `europe-west4` | 8 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 0 |
| `asia-southeast1` | 8 |
| `asia-southeast2` | 8 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 v5e TPU 晶片 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 4 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 0 |
| `us-central1` | 32 |
| `us-east1` | 不適用 |
| `us-east4` | 不適用 |
| `us-east5` | 不適用 |
| `us-south1` | 32 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 32 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 32 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 不適用 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

| 各地區用於服務的 v6e TPU 晶片 數量 ||
| 區域 | 值 |
|---|---|
| `us-west1` | 不適用 |
| `us-west2` | 不適用 |
| `us-west3` | 不適用 |
| `us-west4` | 不適用 |
| `us-central1` | 不適用 |
| `us-east1` | 0 |
| `us-east4` | 不適用 |
| `us-east5` | 0 |
| `us-south1` | 不適用 |
| `northamerica-northeast1` | 不適用 |
| `northamerica-northeast2` | 不適用 |
| `southamerica-east1` | 不適用 |
| `southamerica-west1` | 不適用 |
| `europe-west2` | 不適用 |
| `europe-west1` | 不適用 |
| `europe-west4` | 8 |
| `europe-west6` | 不適用 |
| `europe-west3` | 不適用 |
| `europe-north1` | 不適用 |
| `europe-central2` | 不適用 |
| `europe-west8` | 不適用 |
| `europe-west9` | 不適用 |
| `europe-southwest1` | 不適用 |
| `asia-south1` | 不適用 |
| `asia-south2` | 不適用 |
| `asia-southeast1` | 不適用 |
| `asia-southeast2` | 不適用 |
| `asia-east2` | 不適用 |
| `asia-east1` | 不適用 |
| `asia-northeast1` | 0 |
| `asia-northeast2` | 不適用 |
| `australia-southeast1` | 不適用 |
| `australia-southeast2` | 不適用 |
| `asia-northeast3` | 不適用 |
| `me-west1` | 不適用 |
| `me-central1` | 不適用 |
| `me-central2` | 不適用 |
| `europe-west12` | 不適用 |
| `africa-south1` | 不適用 |

## 自訂訓練模型上限

下列上限適用於特定專案與區域的 Gemini Enterprise Agent Platform 自訂訓練模型。

### 服務

| 上限 | 值 |
|---|---|
| 每個專案的副本數量 | 200 |
| 每個叢集的容器數量 | 25,000 |

## Vertex AI Feature Store

本節列出下列項目的配額與上限：

- [Vertex AI Feature Store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#feature_store)

- [Vertex AI Feature Store (Legacy)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas.md.txt#featurestore_legacy)

### Vertex AI Feature Store

下列配額適用於特定專案與區域。舉例來說，在單一專案中，您可以在 `us-central1` 擁有 200 個線上服務節點，並在 `us-east4` 擁有另外 50 個節點。

| 配額 | 值 |
|---|---|
| 每分鐘線上服務請求 | 300,000 |
| `FeatureOnlineStore` 執行個體數量上限 | 10 |
| 每分鐘搜尋請求數量上限 | 6,000,000 |
| 專案中所有最佳化 `FeatureOnlineStore` 執行個體的線上服務節點數量上限 | 80 |
| 所有 `FeatureOnlineStore` 執行個體中的 `FeatureView` 執行個體數量上限 | 30 |

Vertex AI Feature Store 還有下列上限。您無法要求提高下表中的任何上限：

| 上限 | 值 |
|---|---|
| 專案與位置中的 `FeatureGroup` 資源數量上限 | 250 |
| `FeatureGroup` 內的 `Feature` 資源數量上限 | 10,000 |
| 每個實體的特徵資料大小上限 | 5 MB |
| 每個線上服務請求 (`FetchFeatureValues`) 的實體 ID 數量 | 1 |
| 實體 ID 的長度上限 | 4076 characters |
| 最佳化線上服務 ([已淘汰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/online-serving-types.md.txt#optimized_serving)) 節點的儲存空間上限 | 200 GB |

### Vertex AI Feature Store (Legacy)

下列配額適用於特定專案與區域。舉例來說，在單一專案中，您可以在 `us-central1` 擁有 75 個並行批次工作，並在 `europe-west4` 擁有另外 75 個工作。

| 配額 | 值 |
|---|---|
| 每分鐘線上服務請求 | 300,000 |
| 每分鐘串流擷取請求 | 60,000 |
| 每分鐘串流擷取寫入輸送量 | 1.2 GB |
| 每分鐘特徵建立請求 | 100 |
| 所有 featurestore 的線上服務節點 | 30 |
| 並行批次工作 (擷取、服務與刪除特徵值合計) | 75 |
| 刪除特徵值的並行請求 | 1 |
| 所有 featurestore 的實體類型 | 75 |

Vertex AI Feature Store (Legacy) 還有下列上限。您無法要求提高下表中的任何上限：

| 上限 | 值 |
|---|---|
| 線上服務節點的儲存空間上限 | 5 TB |
| 離線存放區的資料總量 | 無上限 |
| 每個實體類型的特徵數量 | 5,000 |
| 每個專案每個區域每天建立、更新與刪除 featurestore 的請求數量 | 500 |
| 串流擷取時，每個請求的大小 | 1 MB |
| 串流讀取時，每個請求可包含的實體數量 | 100 |
| 批次匯入時，每個請求可包含的檔案數量 | Avro 為 5,000，CSV 為 500 |
| 批次服務與匯出時，可請求的特徵數量 | 5,000 |
| 批次擷取與串流擷取時，可擷取特徵資料的最舊時間戳記 | 自目前日期起 4,000 天 |

Vertex AI Feature Store (Legacy) 的資料保留期限預設值如下，您可以覆寫：

| 資料保留預設值 | 預設值 |
|---|---|
| 離線存放區的資料保留期限 (刪除值時依據的最舊特徵值時間戳記) | 自目前日期起 4,000 天 |
| 線上存放區的資料保留期限 (刪除值時依據的最舊特徵值時間戳記) | 自目前日期起 4,000 天 |

您可以透過下列方式覆寫資料保留期限：

- 如要覆寫線上存放區的資料保留期限，請在建立或更新 featurestore 時設定 `online_storage_ttl_days` 參數。

- 如要覆寫離線存放區的資料保留期限，請在建立或更新實體類型時設定 `offline_storage_ttl_days` 參數。

> [!NOTE] **注意：** Vertex AI Feature Store (Legacy) 使用 BigQuery 的資料欄分割資料表。您的專案每天最多可對 BigQuery 中的資料欄分割資料表進行 30,000 次分割區修改。如果超出此上限，Gemini Enterprise Agent Platform 會傳回錯誤。如需進一步了解此錯誤，請參閱 [資料欄分割資料表的分割區修改次數配額錯誤](https://docs.cloud.google.com/bigquery/docs/troubleshoot-quotas.md.txt#ts-number-column-partition-quota)。 [進一步了解 BigQuery 分割資料表的上限。](https://docs.cloud.google.com/bigquery/quotas.md.txt#partitioned_tables)

## Vector Search

下列配額適用於每個區域中特定專案的 Vector Search。

| 配額 | 值 |
|---|---|
| 並行索引建立作業 | 5 |
| 並行索引更新作業 | 5 |
| 已部署索引節點數量 | 50 |
| 已部署索引 N2D 節點數量 | 5 |
| 索引數量 | 100 |
| 每分鐘串流更新請求 | 6,000 |
| 每分鐘串流更新輸送量 (KB) | 120,000 |

## Vertex ML Metadata

下列上限適用於每個區域中特定專案的 Vertex ML Metadata。

| 上限 | 值 |
|---|---|
| 資源內中繼資料欄位的序列化大小上限 | 204,800 bytes |
| 中繼資料結構描述的序列化大小上限 | 204,800 bytes |

## Gemini Enterprise Agent Platform Pipelines

下列配額與上限適用於每個區域中特定專案的 Gemini Enterprise Agent Platform Pipelines。

| 配額 | 值 |
|---|---|
| 並行執行的管線任務^\*^ | 600 |
| 並行管線執行次數^\*^ | 300 |

^\*^ 超出此上限的管線執行與任務請求會排入佇列，直到資源可用為止。

Agent Platform Pipelines 具有下列上限。請注意，與配額不同，您無法要求提高上限。

| 上限 | 值 |
|---|---|
| 每個工作的管線任務數量 | 10,000 |
| 每個管線任務的輸入與輸出成品 | 100 |
| 每個管線工作的輸入與輸出成品 | 10,000 |
| 每個管線任務中包含輸出參數與成品的 JSON 酬載大小上限 | 131,072 bytes |
| 管線任務的最長執行時間^\*\*^ | 7 天 |

^\*^ 超出此上限執行的管線任務會遭到取消。

## Colab Enterprise 配額與上限

Colab Enterprise 的配額與上限另行列出。請參閱 [Colab Enterprise
配額與上限](https://docs.cloud.google.com/colab/docs/quotas.md.txt)。

## 依區域與模型的配額

### 在 Google Cloud 控制台中查看及編輯配額

> [!CAUTION] **注意：** 開始之前，請確認您已為專案[啟用 Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/cloud-environment)。如果未啟用 API，Agent Platform 配額將不會顯示。

如要在 Google Cloud 控制台中查看及編輯配額，請執行下列操作：

1. 前往 **Quotas and System Limits** 頁面。
2. [前往 Quotas and System Limits](https://console.cloud.google.com/iam-admin/quotas)
3. 如要調整配額，請在 **Filter** 中複製並貼上屬性 `aiplatform.googleapis.com/generate_content_requests_per_minute_per_project_per_base_model`。按下 **Enter** 鍵。
4. 按一下該列末端的三個圓點，然後選取 **Edit quota**。
5. 在窗格中輸入新的配額值，然後按一下 **Submit request**。

### 依區域與模型查看每分鐘請求數 (RPM) 配額

根據預設，Gemini 2.0 及更新版本模型使用 [Standard
PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。

下表列出每個模型的每分鐘請求數。除非另有說明，各區域的配額相同。

| 基礎模型 | 每分鐘請求數 |
|---|---|
| base_model : gemini-2.0-flash-001 | 請參閱 [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。 |
| base_model : gemini-2.0-flash-lite-001 | 請參閱 [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。 |
| base_model : imagegeneration | 100 |
| base_model : imagetext | 500 |
| base_model : multimodalembedding | 120 |
| base_model : textembedding-gecko | 1500 |
| base_model : gemini-embedding | 100000 |
| base_model : videotext | 愛荷華州 (us-central1)：120，其他區域：不適用 |

### 提高配額

如果您想提高 Agent Platform 的任何配額，可以使用 Google Cloud 控制台要求提高配額。

## RAG Engine 配額

> [!WARNING]
> **Preview**
>
> Some of the RAG features are Preview offerings, subject to the "Pre-GA Offerings Terms"
> of the [Google Cloud Service Specific
> Terms](https://cloud.google.com/terms/service-terms). Pre-GA products and features are available "as-is" and may have limited support, and
> changes to Pre-GA products and features may not be compatible with other Pre-GA versions. For
> more information, see the [launch stage descriptions](https://cloud.google.com/products#product-launch-stages).
>
> By using the Gemini API on Gemini Enterprise Agent Platform, you agree to the Generative AI Preview
> [terms and conditions](https://cloud.google.com/trustedtester/aitos)(Preview
> Terms).
>
> <br />
>
對於使用 RAG Engine 執行檢索增強生成 (RAG) 的每項服務，下列配額適用，配額以每分鐘請求數 (RPM) 計量。

| 服務 | 配額 | 指標 |
|---|---|---|
| RAG Engine 資料管理 API | 60 RPM | `VertexRagDataService requests per minute per region` |
| `RetrievalContexts` API | 600 RPM | `VertexRagService retrieve requests per minute per region` |
| `base_model: textembedding-gecko` | 1,500 RPM | `Online prediction requests per base model per minute per region per base_model` 您可以指定的額外篩選條件為 `base_model: textembedding-gecko` |

下列上限適用：

| 服務 | 上限 | 指標 |
|---|---|---|
| 並行 `ImportRagFiles` 請求 | 3 RPM | `VertexRagService concurrent import requests per region` |
| 每個 `ImportRagFiles` 請求的檔案數量上限 | 10,000 | `VertexRagService import rag files requests per region` |

| 服務 | 配額 | 指標 |
|---|---|---|
| `AsyncRetrieveContexts` API | 60 RPM | `VertexRagService async retrieval requests per minute per region` |
| `AskContexts` API | 60 RPM | `VertexRagService ask contexts requests per minute per region` |

## 批次請求

批次推論工作的配額與上限在所有區域皆相同。  

### Gemini 模型的並行批次推論工作上限

Gemini
模型的批次推論沒有預先定義的配額上限。批次服務提供大型共用資源池的存取權，會依據模型的即時可用性，以及所有客戶對該模型的需求動態分配。當更多客戶處於活躍狀態且已用盡該模型的容量時，您的批次請求可能會因容量而排入佇列。  

### 非 Gemini 模型的並行批次推論工作配額

下表列出並行批次推論工作的數量配額，這些配額不適用於 Gemini 模型：

| **配額** | **值** |
|---|---|
| `aiplatform.googleapis.com/textembedding_gecko_concurrent_batch_prediction_jobs` | 4 |

如果提交的工作數量超出已分配的配額，工作會排入佇列，並在配額容量可用時進行處理。

## 自訂訓練模型配額

下列配額適用於特定專案與區域的 Agent Platform 微調模型：

| **配額** | **值** |
|---|---|
| 各地區受限映像檔訓練 TPU V3 Pod 核心 \* *支援的區域 - europe-west4* | 64 |
| 各地區受限映像檔訓練 Nvidia A100 80GB GPU \* *支援的區域 - us-central1* \* *支援的區域 - us-east4* | 8 2 |

\* 微調情境在特定區域設有加速器預留。微調配額受支援，且必須在特定區域中提出申請。

## 嵌入上限

對 `gemini-embedding-001` 與 `gemini-embedding-2` 的請求適用全域配額。

| 基礎模型 | 配額 | 指標 |
|---|---|---|
| base_model: gemini-embedding | 100,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding | 100,000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 200,000,000 | `aiplatform.googleapis.com/global_embed_content_input_tokens_per_minute_per_base_model` |
| base_model: gemini-embedding-2 | 60,000 | `aiplatform.googleapis.com/global_embed_content_requests_per_minute_per_base_model` |

使用 `predict` API 對 `gemini-embedding-001` 發出的請求還適用下列配額：

| 基礎模型 | 配額 | 指標 |
|---|---|---|
| base_model: N/A | 30,000 | `aiplatform.googleapis.com/online_prediction_requests` |

## Gen AI 評估服務服務配額

Gen AI 評估服務使用 Gemini 2.5 Flash 做為模型式指標的預設評判模型。針對模型式指標的單一評估請求，可能會產生多個對 Gen AI
評估服務的底層請求。每個模型的用量按機構層級計算，也就是說，任何導向評判模型以進行模型推論與模型式評估的請求，都會計入該模型的用量。Gen AI 評估服務與底層評判模型的配額如下表所示：

| **請求配額** | **預設配額** |
|---|---|
| 每分鐘 Gen AI 評估服務請求 | 每個專案每個區域 1,000 個請求 |
| Gemini 輸送量 | 取決於模型與 [用量選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt) |
| 並行評估執行 | 每個專案每個區域 20 個並行評估執行 |

如果您在使用 Gen AI 評估服務時收到與配額相關的錯誤，可能需要提交配額提高申請。如需進一步了解，請參閱
[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage)。

| **上限** | **值** |
|---|---|
| Gen AI 評估服務請求逾時 | 60 秒 |

首次在新專案中使用 Gen AI 評估服務時，您可能會遇到最長兩分鐘的初始設定延遲。如果第一次請求失敗，請等待幾分鐘後再試一次。後續的評估請求通常會在 60 秒內完成。

模型式指標的輸入與輸出 token 上限取決於用作評判模型的模型。如需查看模型清單，請參閱 [Google
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)。

## 管線評估配額

如果您在使用
[評估管線服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt)時收到與配額相關的錯誤，可能需要提交配額提高申請。如需進一步了解，請參閱
[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt)。評估管線服務使用 Gemini Enterprise
Agent Platform Pipelines 執行 `PipelineJobs`。請參閱 [Gemini Enterprise Agent Platform Pipelines
的相關配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/quotas#vertex-pipelines)。一般配額建議如下：

| **服務** | **配額** | **建議** |
|---|---|---|
| Agent Platform API | 每個區域的並行 LLM 批次預測工作 | Pointwise：1 \* num_concurrent_pipelines；Pairwise：2 \* num_concurrent_pipelines |
| Agent Platform API | 每個區域每分鐘評估請求 | 1000 \* num_concurrent_pipelines |

此外，模型式指標的相關配額取決於您使用的評判模型：

| **工作** | **配額** | **基礎模型** | **建議** |
|---|---|---|---|
| `summarization` `question_answering` | 每個基礎模型、每個區域、每分鐘的線上預測請求 (base_model) | `text-bison` | 60 \* num_concurrent_pipelines |

## 疑難排解錯誤代碼 429

如要疑難排解 429 錯誤，請參閱 [錯誤代碼
429](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429)。

## 提高配額

如果您想提高 Gemini Enterprise Agent Platform 的任何配額，可以使用 Google Cloud 控制台要求提高配額。

> [!NOTE] **注意：** 請參閱 [可用位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#available-regions) 與 [區域考量事項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#region_considerations)，且僅在支援的位置申請提高配額。

如需進一步了解如何提交配額提高申請，請參閱 [查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt) 的下列各節：

- [要求調整配額](https://docs.cloud.google.com/docs/quotas/help/request_increase)

## 相關資源

- 進一步了解 [Agent Platform 中代理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-quotas.md.txt) 的配額與上限。
