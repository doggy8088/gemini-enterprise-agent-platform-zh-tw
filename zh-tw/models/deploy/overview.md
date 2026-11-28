---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview"
lastmod: "2026-11-20T00:25:09+00:00"
---

部分生成式 AI 模型（例如 [Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models.md.txt)）具有受管理的 API，無需部署即可接受提示詞。如需模型清單，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。

其他生成式 AI 模型必須先部署至端點，才能接受提示詞。必須部署的生成式模型有兩種類型：

- [微調模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)，也就是您使用自己的資料微調受支援的基礎模型所建立的模型。

- [沒有受管理 API 的生成式模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#not-managed)。在 Model Garden 中，這類模型不會標示為 **API available** 或 **Agent Studio**，例如 Llama 2。

將模型部署至端點時，Gemini Enterprise Agent Platform 會為該模型關聯運算資源與 URI，使其能夠處理提示詞請求。

## 部署微調模型

微調模型會自動上傳至 [Gemini Enterprise Agent Platform Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)，並部署至 Agent Platform 共用公開 [`endpoint`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints.md.txt)。微調模型不會出現在 Model Garden 中，因為它們是使用您的資料微調而成。詳情請參閱[模型微調總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)。

端點進入 *active* 狀態後，即可在其 URI 接受提示詞請求。微調模型的 API 呼叫格式，與其微調來源的基礎模型相同。舉例來說，若您的模型是以 Gemini 微調而成，提示詞請求應遵循 [Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt)。

請務必將提示詞請求傳送至微調模型的端點，而非受管理的 API。微調模型的端點格式如下：

```
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/endpoints/ENDPOINT_ID
```

如需取得端點 ID，請參閱[查看或管理端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#view-or-manage-an-endpoint)。

## 部署沒有受管理 API 的生成式模型

若要使用 Model Garden 中沒有受管理 API 的模型，您必須先將模型上傳至 Model Registry 並部署至端點，才能傳送提示詞請求。這與在 Agent Platform 中上傳及[部署自訂訓練模型進行線上預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)的做法類似。

如要部署這類模型，請前往 Model Garden 並選取您要部署的模型。

[前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)

每張模型卡片都會顯示下列一或多個部署選項：

- **Deploy** 按鈕：Model Garden 中的大多數生成式模型都有 **Deploy** 按鈕，可引導您完成部署至 Agent Platform 的程序。若您沒有看到 **Deploy** 按鈕，請看下一個項目。

  部署至 Agent Platform 時，您可以使用建議的設定，或自行修改。您也可以設定 **Advanced** 部署設定，例如選取 Compute Engine [保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#reservation)。

  > [!NOTE]
  > **注意：** 部分模型也支援部署至 Google Kubernetes Engine，這是一種非受管理的解決方案，可讓您擁有更高的控制權。詳情請參閱 [Serve a model with a single GPU in GKE](https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/online-ml-inference.md.txt)。

- **Open Notebook** 按鈕：此選項會開啟 Jupyter 筆記本。每張模型卡片都會顯示此選項。Jupyter 筆記本內含操作說明與範例程式碼，涵蓋將模型上傳至 Model Registry、將模型部署至端點，以及傳送提示詞請求。

部署完成且端點進入 *active* 狀態後，即可在其 URI 接受提示詞請求。API 的格式為 [`predict`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt)，請求主體中每個 [`instance`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/predict.md.txt#body.request_body.FIELDS.instances) 的格式則取決於模型。詳情請參閱下列資源：

- [線上預測的請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#request-body-details)
- [格式化線上預測的輸入資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#formatting-prediction-input)

請確認您有足夠的機器配額可部署模型。如要查看目前的配額或申請更多配額，請在 Google Cloud 主控台前往 **Quotas** 頁面。

[前往 Quotas](https://console.cloud.google.com/iam-admin/quotas)

接著以配額名稱 `Custom Model Serving` 篩選，即可查看線上預測的配額。詳情請參閱[查看及管理配額](https://docs.cloud.google.com/docs/quotas/view-manage.md.txt)。

### 使用 Compute Engine 保留，確保已部署模型的容量

您可以將 Model Garden 模型部署至透過 Compute Engine 保留所配置的 VM 資源上。保留有助於確保在模型預測請求需要時，容量隨時可用。詳情請參閱[搭配預測使用保留](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations.md.txt)。

## 查看或管理模型

對於微調模型，您可以在 Google Cloud 主控台的 **Tune and Distill** 頁面查看模型及其微調工作。

[前往 Tune and Distill](https://console.cloud.google.com/agent-platform/)

您也可以在 Model Registry 中查看及管理所有已上傳的模型。

[前往 Model Registry](https://console.cloud.google.com/agent-platform/models)

在 Model Registry 中，微調模型的分類為 *Large Model*，並帶有標籤，註明微調所使用的基礎模型，以及 pipeline 或微調工作。

使用 **Deploy** 按鈕部署的模型，其 [`Source`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models.md.txt#Model.FIELDS.model_source_info) 會顯示為 **Model Garden**。請注意，若模型在 Model Garden 中更新，您在 Model Registry 中上傳的模型並不會隨之更新。

詳情請參閱 [Gemini Enterprise Agent Platform Model Registry 簡介](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction)。

## 查看或管理端點

如要查看及管理端點，請前往 Agent Platform 的 **Online prediction** 頁面。端點的名稱預設與模型名稱相同。

[前往 Online prediction](https://console.cloud.google.com/agent-platform/online-prediction/endpoints)

詳情請參閱[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)。

## 監控模型端點流量

如需瞭解如何監控模型端點流量，請參閱[監控模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability.md.txt#monitor-traffic)。

## 限制

- 微調過的 Gemini 模型只能部署至共用公開端點。不支援部署至專用公開端點、Private Service Connect 端點及私用端點。

## 定價

對於微調模型，您需依 token 按與微調來源基礎模型相同的費率付費。端點不另外收費，因為微調是以基礎模型之上的一層小型 adapter 實作而成。

對於沒有受管理 API 的模型，您需依端點所使用的機器時數付費，費率與 Agent Platform 線上預測相同，不會依 token 計費。詳情請參閱 [Agent Platform 預測定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#prediction-prices)。

## 後續步驟

- [模型微調總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)
- [將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/deployment.md.txt)
