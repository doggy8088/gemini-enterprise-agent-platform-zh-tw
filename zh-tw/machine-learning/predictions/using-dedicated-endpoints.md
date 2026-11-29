---
title: "使用專用端點"
original_title: "Using Dedicated Endpoints"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-dedicated-endpoints"
lastmod: "2026-11-20T00:25:24+00:00"
---

*專用公開端點*是一種用於線上推論的公開端點。它提供下列優點：

- **專用網路**：將推論請求傳送至專用公開端點時，請求會與其他使用者的流量隔離。
- **最佳化的網路延遲**
- **支援較大的承載**：最高可達 10 MB。
- **較長的請求逾時**：最長可設定為 1 小時。
- **支援生成式 AI**：支援串流與 gRPC。推論逾時最長可設定為 1 小時。

基於上述原因，建議將專用公開端點做為提供 Gemini Enterprise Agent Platform 線上推論的最佳做法。

> [!NOTE]
> **注意：**經過微調的 Gemini 模型只能部署至共用公開端點。

詳情請參閱
[選擇端點類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。

## 建立專用公開端點並將模型部署至該端點

您可以使用 Google Cloud 控制台建立專用端點並將模型部署至該端點。詳情請參閱
[使用 Google Cloud 控制台部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console.md.txt)。

您也可以使用 Gemini Enterprise API 建立專用公開端點並將模型部署至該端點，步驟如下：

1. [建立專用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint.md.txt)。建立端點時支援設定推論逾時與請求-回應記錄設定。
2. [使用 Gemini Enterprise API 部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api.md.txt)。

## 從專用公開端點取得線上推論

專用端點同時支援 HTTP 與 gRPC 通訊協定。對於 gRPC 請求，必須加入 x-vertex-ai-endpoint-id 標頭，才能正確識別端點。支援下列 API：

- Predict
- RawPredict
- StreamRawPredict
- Chat Completion（僅限 Gemini Enterprise Agent Platform Model Garden）

您可以使用 Agent Platform SDK for Python，將線上推論請求傳送至專用公開端點。詳情請參閱
[將線上推論請求傳送至專用公開端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions.md.txt#inference-request-dedicated)。

## 教學課程

> [!NOTE]
> 如要進一步瞭解，
> 請在下列其中一個環境中執行「Model Garden - Gemma (Deployment)」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fcommunity%2Fmodel_garden%2Fmodel_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/model_garden/model_garden_gemma_deployment_on_vertex.ipynb)

## 限制

- 不支援部署經過微調的 Gemini 模型。
- 不支援 VPC Service Controls。請改用 Private Service Connect 端點。

## 後續步驟

- 瞭解 Gemini Enterprise Agent Platform 線上推論的[端點類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type.md.txt)。
