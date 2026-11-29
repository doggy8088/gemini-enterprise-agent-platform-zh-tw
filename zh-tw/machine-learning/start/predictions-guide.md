---
title: "推論指南"
original_title: "Predictions Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/predictions-guide"
lastmod: "2026-11-20T00:25:38+00:00"
---

這份新手指南介紹如何在 Gemini Enterprise Agent Platform 上從自訂模型取得推論。

## 學習目標

**Gemini Enterprise Agent Platform 經驗程度**：新手

**預估閱讀時間**：15 分鐘

**您將學到**：

- 使用代管推論服務的好處。
- 批次推論在 Gemini Enterprise Agent Platform 中的運作方式。
- 線上推論在 Agent Platform 中的運作方式。

## 為什麼要使用代管推論服務？

想像您接到一項任務：建立一個模型，輸入植物的影像後預測其物種。您可能會先在筆記本中訓練模型，嘗試不同的超參數與架構。訓練好模型後，您可以在選擇的 ML 框架中呼叫 `predict` 方法，測試模型品質。

這個工作流程很適合實驗，但當您想用模型對大量資料取得推論，或即時取得低延遲推論時，單靠筆記本就不夠了。例如，假設您要測量特定生態系的生物多樣性，不再由人類在野外手動辨識與計算植物物種，而是想用這個 ML 模型對大批影像進行分類。如果使用筆記本，您可能會遇到記憶體限制。此外，為所有這些資料取得推論很可能是一項長時間執行的工作，可能會在筆記本中逾時。

或者，如果您想在應用程式中使用這個模型，讓使用者上傳植物影像後立即辨識出來呢？您需要一個筆記本之外的地方來代管模型，讓應用程式可以呼叫以取得推論。此外，模型的流量不太可能保持穩定，因此您會希望服務在必要時能夠自動擴充。

在所有這些情況下，代管推論服務都能降低代管與使用 ML 模型的阻力。本指南介紹如何在 Gemini Enterprise Agent Platform 上從 ML 模型取得推論。請注意，還有其他自訂項目、功能與介接服務的方式未在本指南中介紹。本指南旨在提供概覽。如需更多資訊，請參閱 [Gemini Enterprise Agent Platform 推論文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions.md.txt)。

## 代管推論服務概覽

Agent Platform 支援批次推論與線上推論。

**批次推論**是一種非同步請求。適合不需要立即回應、想在單一請求中處理累積資料的情況。在簡介中討論的範例裡，這就是描述生物多樣性的使用情境。

如果您想從傳遞給模型的資料即時取得低延遲推論，可以使用**線上推論**。在簡介中討論的範例裡，這就是您想將模型嵌入應用程式中，協助使用者立即辨識植物物種的使用情境。

## 將模型上傳至 Gemini Enterprise Agent Platform Model Registry

如要使用推論服務，第一步是將訓練好的 ML 模型上傳至 [Model Registry](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction.md.txt)。這是一個可用來管理模型生命週期的登錄檔。

### 建立模型資源

使用 [Gemini Enterprise Agent Platform 自訂訓練服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-guide.md.txt)訓練模型時，您可以在訓練工作完成後，讓模型自動匯入登錄檔。如果您跳過了這個步驟，或是在 Gemini Enterprise Agent Platform 之外訓練模型，可以使用 Google Cloud console 或 [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk.md.txt)，指向存放已儲存模型成品的 Cloud Storage 位置，手動上傳。這些[模型成品](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/exporting-model-artifacts.md.txt)的格式可能是 `savedmodel.pb`、`model.joblib` 等，取決於您使用的 ML 框架。

將成品上傳至 Gemini Enterprise Agent Platform Model Registry 後，會建立一個 [`Model`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt) 資源，可在 Google Cloud console 中查看：

![模型資源](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/predictions/model_resource.png)

### 選擇容器

將模型匯入 Gemini Enterprise Agent Platform Model Registry 時，您需要將其與容器建立關聯，Gemini Enterprise Agent Platform 才能為推論請求提供服務。

#### 預先建置的容器

Gemini Enterprise Agent Platform 提供[預先建置的容器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/pre-built-containers.md.txt)，可用於推論。預先建置的容器按 ML 框架與框架版本整理，並提供 HTTP 推論伺服器，讓您以最少的設定提供推論服務。這些容器只會執行機器學習框架的推論操作，因此如果您需要預先處理資料，必須在發出推論請求之前完成。同樣地，任何後處理都必須在執行推論請求之後進行。如需使用預先建置容器的範例，請參閱筆記本 [Serving PyTorch image models with prebuilt containers on
Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)。

#### 自訂容器

如果您的使用情境需要預先建置容器中未包含的程式庫，或是您有自訂的資料轉換想在推論請求中執行，可以使用自行建置並推送至 Artifact Registry 的自訂容器。自訂容器雖然可提供更大的自訂彈性，但容器必須執行 HTTP 伺服器。具體來說，容器必須監聽並回應存活檢查、健康狀態檢查與推論請求。在大多數情況下，如果可能的話，建議使用預先建置的容器，因為這是更簡單的選項。如需使用自訂容器的範例，請參閱筆記本
[PyTorch Image Classification Single GPU using Vertex Training with Custom Container](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/community-content/pytorch_image_classification_single_gpu_with_vertex_sdk_and_torchserve/vertex_training_with_custom_container.ipynb)

#### 自訂推論常式

如果您的使用情境確實需要自訂的前處理與後處理轉換，又不想承擔建置與維護自訂容器的負擔，可以使用[自訂推論常式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-prediction-routines.md.txt)。使用自訂推論常式時，您可以將資料轉換以 Python 程式碼的形式提供，而 Agent Platform SDK for Python 會在幕後建置一個自訂容器，讓您可以在本機測試並部署至 Gemini Enterprise Agent Platform。如需使用自訂推論常式的範例，請參閱筆記本
[Custom inference routines with Sklearn](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Preprocess.ipynb)

## 取得批次推論

模型進入 Gemini Enterprise Agent Platform Model Registry 後，您可以從 Google Cloud console 或 Agent Platform SDK for Python 提交[批次推論工作](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_batch_predict)。您需要指定來源資料的位置，以及要在 Cloud Storage 或 BigQuery 中儲存結果的位置。您也可以指定要讓這項工作執行所在的機器類型，以及任何選用的加速器。由於推論服務是完全代管的，Gemini Enterprise Agent Platform 會自動佈建運算資源、執行推論工作，並確保推論工作完成後刪除運算資源。您可以在 Google Cloud console 中追蹤批次推論工作的狀態。

![批次推論狀態](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/predictions/batch_prediction_status.png)

## 取得線上推論

如果您想取得線上推論，需要多做一個步驟：將模型[部署](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Model.md.txt#google_cloud_aiplatform_Model_deploy)至 [Gemini Enterprise Agent Platform 端點](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.Endpoint.md.txt)。這會將模型成品與實體資源建立關聯，以提供低延遲服務，並建立一個
[`DeployedModel`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform_v1.types.DeployedModel.md.txt)資源。

![線上推論](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/start/images/predictions/online_prediction.png)

模型部署至端點後，它會像其他 REST 端點一樣接受請求，也就是說，您可以從 Cloud Run 函式、聊天機器人、網頁應用程式等呼叫它。請注意，您可以將多個模型部署至單一端點，並在模型之間分配流量。例如，如果您想逐步部署新的模型版本，但不想立即將所有流量導向新模型，這項功能就很有用。您也可以將同一個模型部署至多個端點。

## 從 Agent Platform 上的自訂模型取得推論的資源

如要進一步瞭解在 Agent Platform 上代管與提供模型服務，請參閱下列資源，或參閱
[Agent Platform Samples GitHub repo。](https://github.com/GoogleCloudPlatform/vertex-ai-samples)

- [Getting Predictions video](https://www.youtube.com/watch?v=-9fU1xwBQYU)
- [Train and serve a TensorFlow model using a prebuilt container](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/custom/sdk-custom-image-classification-online.ipynb)
- [Serving PyTorch image models with prebuilt containers on Agent Platform](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/prediction/pytorch_image_classification_with_prebuilt_serving_containers.ipynb)
- [Serve a Stable Diffusion model using a prebuilt container](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/vertex_endpoints/torchserve/dreambooth_stablediffusion.ipynb)
- [Custom inference routines with Sklearn](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/community/prediction/custom_prediction_routines/SDK_Custom_Preprocess.ipynb)
