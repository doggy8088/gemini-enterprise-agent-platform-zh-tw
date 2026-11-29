---
title: "AutoML 訓練總覽"
original_title: "AutoML Training Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview"
lastmod: "2026-11-20T00:25:09+00:00"
---
Gemini Enterprise Agent Platform 上的 AutoML (Automated Machine Learning) 提供了一種方式，只需極少的工作量與機器學習專業知識，即可訓練高品質的機器學習模型。本頁概述在 Gemini Enterprise Agent Platform 上訓練及使用自己的模型的工作流程。

<br />

## 可使用 AutoML 建立的模型類型

您可以建立的模型類型取決於您擁有的資料類型。Gemini Enterprise Agent Platform 針對下列資料類型與模型目標提供 AutoML 解決方案：

| 資料類型 | 支援的目標 |
|---|---|
| 圖片資料 | 分類、物件偵測。 |
| 表格型資料 | 分類／迴歸、預測。 |

> [!NOTE]
> **注意：**如果您需要 Google 資料科學家協助設定機器學習問題，請聯絡您的 Google 客戶經理。

訓練及使用 AutoML 模型的工作流程都相同，無論您的資料類型或目標為何：

1. 準備訓練資料。
2. 建立資料集。
3. 訓練模型。
4. 評估並反覆改善模型。
5. 從模型取得推論。
6. 解讀推論結果。

## 圖片資料

AutoML 使用機器學習來分析圖片資料的內容。您可以使用 AutoML 訓練 ML 模型，對圖片資料進行分類或在圖片資料中尋找物件。

Gemini Enterprise Agent Platform 可讓您從圖片模型取得線上推論與批次推論。線上推論是對模型端點發出的同步請求。當您因應應用程式輸入提出請求，或處於需要及時推論的情況時，請使用線上推論。批次推論是非同步請求。您可直接向模型資源請求批次推論，無須將模型部署至端點。對於圖片資料，當您不需要立即回應，且想透過單一請求處理累積的資料時，請使用批次推論。

### 圖片分類

**分類**模型會分析圖片資料，並傳回適用於該圖片的內容類別清單。例如，您可以訓練模型，將圖片分類為包含貓或不包含貓，也可以訓練模型，依品種分類狗的圖片。

文件：[準備資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt) \| [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/create-dataset.md.txt) \| [訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/train-model.md.txt) \| [評估模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/evaluate-model.md.txt) \| [取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/get-predictions.md.txt) \| [解讀結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/interpret-results.md.txt)

> [!NOTE]
> 如要查看如何訓練圖片分類模型並取得批次預測，做為更完整工作流程的一部分，請在下列其中一個環境中執行「AutoML training image classification model for batch prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_classification_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_classification_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/automl_image_classification_batch_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_classification_batch_prediction.ipynb)

### 圖片物件偵測

**物件偵測**模型會分析您的圖片資料，並傳回圖片中找到的所有物件的註解，包含每個物件的標籤與邊界框位置。例如，您可以訓練模型，找出圖片資料中貓的位置。

文件：[準備資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/prepare-data.md.txt) \| [建立資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/create-dataset.md.txt) \| [訓練模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/train-model.md.txt) \| [評估模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/evaluate-model.md.txt) \| [取得推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/get-predictions.md.txt) \| [解讀結果](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/interpret-results.md.txt)

> [!NOTE]
> 如要查看如何訓練物件偵測模型並取得線上推論，做為更完整工作流程的一部分，請在下列其中一個環境中執行「AutoML training image object detection model for online prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_object_detection_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fautoml_image_object_detection_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/automl_image_object_detection_online_prediction.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/automl_image_object_detection_online_prediction.ipynb)

> [!NOTE]
> 如要查看如何訓練物件偵測模型並取得批次推論，做為更完整工作流程的一部分，請在下列其中一個環境中執行「AutoML training image object detection model for batch prediction」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_image_object_detection_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fautoml%2Fsdk_automl_image_object_detection_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/automl/sdk_automl_image_object_detection_batch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/automl/sdk_automl_image_object_detection_batch.ipynb)

## 表格型資料

Agent Platform 可讓您使用簡單直接的程序與介面，對表格型資料執行機器學習。您可以為表格型資料問題建立下列模型類型：

- **二元分類**模型可預測二元結果（兩種類別之一）。這類模型適用於是非問題。例如，您可能想建立二元分類模型，預測顧客是否會購買訂閱方案。一般而言，二元分類問題所需的資料比其他模型類型少。
- **多類別分類**模型可從三個以上的離散類別中預測一個類別。這類模型適用於分類。例如，身為零售商，您可能想建立多類別分類模型，將顧客區分為不同的角色。
- **迴歸**模型可預測連續值。例如，身為零售商，您可能想建立迴歸模型，預測顧客下個月的消費金額。
- **預測**模型可預測一連串數值。例如，身為零售商，您可能想建立預測模型，預測未來 3 個月產品的每日需求，以便提前適當備貨。

如要瞭解詳情，請參閱[表格型資料總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt)。

如果您的表格型資料儲存在 BigQuery ML 中，您可以直接在 BigQuery ML 中訓練 AutoML 表格型模型。如要瞭解詳情，請參閱[AutoML 表格型參考文件](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-automl.md.txt)。

## 後續步驟

- [AutoML 新手指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt)