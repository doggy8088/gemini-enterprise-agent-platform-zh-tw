---
title: "部署"
original_title: "Deployment"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment"
lastmod: "2026-11-20T00:25:16+00:00"
---

在您能從已訓練的模型[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)之前，必須先將模型部署到[端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。這可以透過 Google Cloud 控制台、Google Cloud CLI 或 Gemini Enterprise API 完成。

本文件說明將模型部署到端點的流程。

## 部署模型時會發生什麼事

部署模型會將實體資源與模型建立關聯，使其能以低延遲提供線上推論。

您可以將多個模型部署到一個端點，也可以將同一個模型部署到多個端點。詳情請參閱[將多個模型部署到同一個端點的理由](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#models-endpoint)。

## 準備將模型部署到端點

在模型部署期間，您需要就如何執行線上推論做出下列重要決定：

| 建立的資源 | 建立資源時指定的設定 |
|---|---|
| Endpoint | 執行推論的位置 |
| Model | 要使用的容器 ([`ModelContainerSpec`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/ModelContainerSpec.md.txt)) |
| DeployedModel | [用於線上推論的運算資源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/configure-compute.md.txt) |

模型部署到端點後，這些部署設定便無法變更。如要變更，您必須重新部署模型。

部署流程的第一步是決定要使用哪一種類型的端點。詳情請參閱[選擇端點類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。

接著，請確認該模型已出現在 Gemini Enterprise Agent Platform Model Registry 中。這是模型可被部署的必要條件。如需 Model Registry 的相關資訊，包括如何匯入模型構件或直接在 Model Registry 中建立模型構件，請參閱 [Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。

下一個要做的決定是使用哪些運算資源來提供模型服務。模型的訓練類型（AutoML 或自訂）與 (AutoML) 資料類型，決定了模型可用的實體資源種類。模型部署後，您可以[`mutate`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/mutateDeployedModel.md.txt)其中部分資源，無需建立新的部署。

端點資源提供您用來請求推論的服務端點 (URL)。例如：

       https://us-central1-aiplatform.googleapis.com/v1/projects/{project}/locations/{location}/endpoints/{endpoint}:predict

## 將模型部署到端點

您可以[使用 Google Cloud 控制台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt#create-dedicated-endpoint)將模型部署到端點，或[使用 gcloud CLI 或 Gemini Enterprise API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment#create-endpoint)。

### 使用 Google Cloud 控制台將模型部署到公開端點

在 Google Cloud 控制台中，您可以將模型部署到現有的專用或共用公開端點，也可以在部署流程中建立新的端點。詳情請參閱[使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。

### 使用 gcloud CLI 或 Gemini Enterprise API 將模型部署到公開端點

使用 gcloud CLI 或 Gemini Enterprise API 部署模型時，您必須先建立專用或共用端點，然後再將模型部署到該端點。詳情請參閱：

1. [建立專用或共用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint.md.txt)
2. [使用 gcloud CLI 或 Gemini Enterprise API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api)

### 將模型部署到 Private Service Connect 端點

詳情請參閱[使用 Private Service Connect 端點進行線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect.md.txt)。

### 使用滾動式部署更新已部署的模型

您可以使用*滾動式部署*，將已部署的模型替換為同一模型的新版本。新模型會重複使用前一個模型的運算資源。詳情請參閱[使用滾動式部署替換已部署的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/rolling-deployment.md.txt)。

### 取消部署模型並刪除端點

您可以取消部署模型並刪除端點。詳情請參閱[取消部署模型並刪除端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model.md.txt)。

## 將多個模型部署到同一個端點的理由

將兩個模型部署到同一個端點，可讓您逐步以一個模型替換另一個模型。例如，假設您正在使用某個模型，並找到以新訓練資料提高該模型準確率的方法。不過，您不想更新應用程式使其指向新的端點 URL，也不想讓應用程式出現突如其來的變化。您可以將新模型加入同一個端點，先提供一小部分流量，再逐步提高新模型的流量分配比例，直到它提供 100% 的流量為止。

由於資源是與模型而非端點建立關聯，您可以將不同類型的模型部署到同一個端點。不過，最佳做法是將特定類型的模型（例如 AutoML 表格或自訂訓練）部署到端點。這種設定更容易管理。

## 將模型部署到多個端點的理由

您可能會想針對不同的應用程式環境（例如測試與正式環境），以不同資源部署模型。您也可能會想為推論請求支援不同的 SLO。或許您的某個應用程式效能需求遠高於其他應用程式。在這種情況下，您可以將該模型部署到機器資源較多的高效能端點。為了最佳化成本，您也可以將模型部署到機器資源較少的低效能端點。

## 擴縮行為

Vertex AI Inference 自動擴縮會依據並行請求的數量，擴縮推論節點的數量。這讓您能在管理成本的同時，動態因應不斷變化的請求負載。詳情請參閱[為 Vertex AI Inference 擴縮推論節點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/autoscaling.md.txt)。

## 後續步驟

- [選擇端點類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。
- [使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。
- 瞭解[專用端點與 Private Service Connect 端點的推論請求-回應記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging.md.txt#dedicated-and-psc)。
- 瞭解如何[取得線上推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt)。
- 瞭解如何[變更推論記錄的預設設定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/online-prediction-logging#enabling-and-disabling)。
