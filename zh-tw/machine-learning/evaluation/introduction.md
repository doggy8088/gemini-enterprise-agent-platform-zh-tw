---
title: "簡介"
original_title: "Introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!NOTE]
> **注意：**Agent Platform 為預測式 AI 與生成式 AI 模型都提供模型評估指標。本頁提供預測式 AI 模型評估服務的總覽。如需評估生成式 AI 模型，請參閱[生成式 AI 評估服務總覽](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview)。

推論 AI 評估服務可讓您針對特定用途評估模型效能。您也可以把評估理解為對模型效能的可觀測性。Agent Platform 提供的模型評估，可以用幾種方式融入典型的機器學習工作流程：

- 訓練模型之後，在部署模型之前先檢視模型評估指標。跨多個模型比較評估指標，協助您決定要部署哪個模型。

- 模型部署到正式環境之後，定期以新進資料評估模型。如果評估指標顯示模型效能正在下滑，請考慮重新訓練模型。這個流程稱為*持續評估（continuous evaluation）*。

您如何解讀與運用這些指標，取決於您的業務需求，以及模型要解決的問題。例如，您對假陽性的容忍度可能低於假陰性，或正好相反。這類問題會影響您在反覆改進模型時，應該聚焦哪些指標。

預測式 AI 模型評估服務提供的部分關鍵指標如下：

- [Precision](https://developers.google.com/machine-learning/glossary#precision)
- [Recall](https://developers.google.com/machine-learning/glossary#recall)
- [AuPRC](https://developers.google.com/machine-learning/glossary#pr-auc-area-under-the-pr-curve)
- [Confusion matrix](https://developers.google.com/machine-learning/glossary#confusion-matrix)

> [!NOTE]
> **注意：**本頁所述的模型評估服務，與 [AutoML 訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl)過程中自動產生的評估指標是不同的服務。

## 功能

若要使用 Agent Platform 評估模型，您需要一個已訓練的模型、一份批次推論輸出，以及一個真實值（ground truth）資料集。以下是使用 Agent Platform 的典型模型評估工作流程：

1. 訓練模型。您可以在 Gemini Enterprise Agent Platform 中使用 AutoML 或自訂訓練來完成。

2. 對模型執行批次推論工作，產生推論結果。

3. 準備*真實值（ground truth）*資料，也就是由人類判定為「正確標記」的資料。真實值通常是您在模型訓練過程中使用的測試資料集。

4. 對模型執行評估工作，評估批次推論結果與真實值資料相比的準確度。

5. 分析評估工作產生的指標。

6. 反覆改進模型，看看能否提升模型的準確度。您可以執行多個評估工作，並跨模型或模型版本比較多個工作的結果。

您可以用幾種方式在 Agent Platform 中執行模型評估：

- 透過 Google Cloud 主控台中的 Gemini Enterprise Agent Platform Model Registry 建立評估。

- 將 Agent Platform 的模型評估作為 [pipeline 元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt)，搭配 Gemini Enterprise Agent Platform Pipelines 使用。您可以建立包含模型評估的 pipeline 執行與範本，作為自動化 MLOps 工作流程的一部分。

  您可以[單獨執行模型評估元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/model-evaluation-component.md.txt#without-batch)，或搭配其他 pipeline 元件使用，例如[批次推論元件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/batchprediction-component)。

Agent Platform 支援評估下列模型類型：

### Image

### Classification


您可以從下列 Cloud Storage 位置查看並下載結構定義檔案：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

- **AuPRC**：[精確率-召回率（PR）曲線下的面積](https://developers.google.com/machine-learning/glossary#pr-auc-area-under-the-pr-curve)，也稱為平均精確率。這個值介於零與一之間，值越高表示模型品質越高。
- **Log loss**：模型推論與目標值之間的交叉熵。這個值介於零與無限大之間，值越低表示模型品質越高。
- **Confidence threshold**：決定要傳回哪些推論的信心分數。模型會傳回達到或高於這個值的推論。較高的信心門檻會提高精確率，但會降低召回率。Agent Platform 會在不同的門檻值下傳回信心指標，顯示門檻如何影響[精確率](https://developers.google.com/machine-learning/glossary#precision)與[召回率](https://developers.google.com/machine-learning/glossary#recall)。
- **Recall**：模型正確預測出此類別的推論比例。也稱為*真陽性率*。
- **Precision**：模型產生的分類推論中正確的比例。
- **Confusion matrix**：[混淆矩陣](https://developers.google.com/machine-learning/glossary#confusion-matrix)顯示模型正確預測結果的頻率。對於預測錯誤的結果，矩陣會顯示模型改為預測了什麼。混淆矩陣可協助您瞭解模型在哪裡「混淆」了兩個結果。

### Tabular

### Classification


您可以從下列 Cloud Storage 位置查看並下載結構定義檔案：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

- **AuPRC**：[精確率-召回率（PR）曲線下的面積](https://developers.google.com/machine-learning/glossary#pr-auc-area-under-the-pr-curve)，也稱為平均精確率。這個值介於零與一之間，值越高表示模型品質越高。
- **AuROC**：[接收者操作特徵曲線下的面積](https://developers.google.com/machine-learning/glossary#auc-area-under-the-roc-curve)。這個值介於零與一之間，值越高表示模型品質越高。
- **Log loss**：模型推論與目標值之間的交叉熵。這個值介於零與無限大之間，值越低表示模型品質越高。
- **Confidence threshold**：決定要傳回哪些推論的信心分數。模型會傳回達到或高於這個值的推論。較高的信心門檻會提高精確率，但會降低召回率。Agent Platform 會在不同的門檻值下傳回信心指標，顯示門檻如何影響[精確率](https://developers.google.com/machine-learning/glossary#precision)與[召回率](https://developers.google.com/machine-learning/glossary#recall)。
- **Recall**：模型正確預測出此類別的推論比例。也稱為*真陽性率*。
- **Recall at 1**：只考慮每個範例中推論分數最高、且不低於信心門檻的標籤時的召回率（真陽性率）。
- **Precision**：模型產生的分類推論中正確的比例。
- **Precision at 1**：只考慮每個範例中推論分數最高、且不低於信心門檻的標籤時的精確率。
- **F1 score**：精確率與召回率的調和平均數。如果您想在精確率與召回率之間取得平衡，且類別分布不均勻，F1 是很有用的指標。
- **F1 score at 1**：Recall at 1 與 Precision at 1 的調和平均數。
- **Confusion matrix**：[混淆矩陣](https://developers.google.com/machine-learning/glossary#confusion-matrix)顯示模型正確預測結果的頻率。對於預測錯誤的結果，矩陣會顯示模型改為預測了什麼。混淆矩陣可協助您瞭解模型在哪裡「混淆」了兩個結果。
- **True negative count**：模型正確預測負向類別的次數。
- **True positive count**：模型正確預測正向類別的次數。
- **False negative count**：模型錯誤預測負向類別的次數。
- **False positive count**：模型錯誤預測正向類別的次數。
- **False positive rate**：在所有預測結果中，錯誤預測結果所占的比例。
- **False positive rate at 1**：只考慮每個範例中推論分數最高、且不低於信心門檻的標籤時的假陽性率。
- **Model feature attributions：**Agent Platform 會顯示每個特徵對模型的影響程度。這些值以每個特徵的百分比表示：百分比越高，表示該特徵對模型訓練的影響越大。請檢視這項資訊，確保所有最重要的特徵對您的資料與業務問題都合理。

### Regression


您可以從下列 Cloud Storage 位置查看並下載結構定義檔案：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

- **MAE**：平均絕對誤差（MAE）是目標值與預測值之間絕對差異的平均。這個指標介於零與無限大之間；值越低表示模型品質越高。
- **RMSE**：均方根誤差是目標值與預測值之間平方差異平均的平方根。RMSE 對離群值比 MAE 更敏感，因此如果您在意較大的誤差，RMSE 可能是更有用的評估指標。與 MAE 類似，值越小表示模型品質越高（0 代表完美的預測器）。
- **RMSLE**：均方根對數誤差指標與 RMSE 類似，不同之處在於它使用預測值與實際值加 1 後的自然對數。RMSLE 對推論不足的懲罰比對推論過度更重。當您不想對較大推論值的差異施加比小推論值更重的懲罰時，它也可能是很好的指標。這個指標介於零與無限大之間；值越低表示模型品質越高。只有當所有標籤與預測值都為非負數時，才會傳回 RMSLE 評估指標。
- **r\^2**：r 平方（r\^2）是標籤與預測值之間皮爾森相關係數的平方。這個指標介於零與一之間。值越高表示與迴歸線的擬合越接近。
- **MAPE**：平均絕對百分比誤差（MAPE）是標籤與預測值之間絕對百分比差異的平均。這個指標介於零與無限大之間；值越低表示模型品質越高。
  如果目標欄含有任何 0 值，就不會顯示 MAPE。在這種情況下，MAPE 未定義。
- **Model feature attributions：**Agent Platform 會顯示每個特徵對模型的影響程度。這些值以每個特徵的百分比表示：百分比越高，表示該特徵對模型訓練的影響越大。請檢視這項資訊，確保所有最重要的特徵對您的資料與業務問題都合理。

### Forecasting


您可以從下列 Cloud Storage 位置查看並下載結構定義檔案：

[gs://google-cloud-aiplatform/schema/modelevaluation/](https://console.cloud.google.com/storage/browser/google-cloud-aiplatform/schema/modelevaluation)

<br />

- **MAE**：平均絕對誤差（MAE）是目標值與預測值之間絕對差異的平均。這個指標介於零與無限大之間；值越低表示模型品質越高。
- **RMSE**：均方根誤差是目標值與預測值之間平方差異平均的平方根。RMSE 對離群值比 MAE 更敏感，因此如果您在意較大的誤差，RMSE 可能是更有用的評估指標。與 MAE 類似，值越小表示模型品質越高（0 代表完美的預測器）。
- **RMSLE**：均方根對數誤差指標與 RMSE 類似，不同之處在於它使用預測值與實際值加 1 後的自然對數。RMSLE 對推論不足的懲罰比對推論過度更重。當您不想對較大推論值的差異施加比小推論值更重的懲罰時，它也可能是很好的指標。這個指標介於零與無限大之間；值越低表示模型品質越高。只有當所有標籤與預測值都為非負數時，才會傳回 RMSLE 評估指標。
- **r\^2**：r 平方（r\^2）是標籤與預測值之間皮爾森相關係數的平方。這個指標介於零與一之間。值越高表示與迴歸線的擬合越接近。
- **MAPE**：平均絕對百分比誤差（MAPE）是標籤與預測值之間絕對百分比差異的平均。這個指標介於零與無限大之間；值越低表示模型品質越高。
  如果目標欄含有任何 0 值，就不會顯示 MAPE。在這種情況下，MAPE 未定義。
- **WAPE**：加權絕對百分比誤差（WAPE）是模型預測值與觀測值之間的整體差異，相對於觀測值而言。與 RMSE 相比，WAPE 著重整體差異，而非個別差異；個別差異很容易受到低值或間歇性值的影響。值越低表示模型品質越高。
- **RMSPE**：均方根百分比誤差（RMPSE）以實際值的百分比（而非絕對數值）來呈現 RMSE。值越低表示模型品質越高。
- **Quantile**：百分位分位數，表示觀測值低於預測值的機率。例如，在 0.5 分位數下，預期觀測值有 50% 的時間會低於預測值。
- **Observed quantile**：顯示在給定分位數下，真實值小於預測值的百分比。
- **Scaled pinball loss**：在特定分位數下經縮放的 pinball 損失。值越低表示模型在該分位數下的品質越高。

## 筆記本教學

### AutoML：表格

> [!NOTE]
> To learn more,
> run the following notebooks in the environment of your choice:
>
> - ": Evaluating batch prediction results from an AutoML Tabular classification model":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_classification_model_evaluation.ipynb)
> - " Pipelines: Evaluating batch prediction results from AutoML Tabular regression model":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fautoml_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/automl_tabular_regression_model_evaluation.ipynb)

### 自訂訓練：表格

> [!NOTE]
> To learn more,
> run the following notebooks in the environment of your choice:
>
> - " Pipelines: Evaluating BatchPrediction results from a Custom Tabular classification model":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_classification_model_evaluation.ipynb)
> - " Pipelines: Evaluating batch prediction results from custom tabular regression model":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fcustom_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/custom_tabular_regression_model_evaluation.ipynb)

### Gemini Enterprise Agent Platform Model Registry

> [!NOTE]
> To learn more,
> run the "Get started with importing a custom model evaluation to the " notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/get_started_with_custom_model_evaluation_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fget_started_with_custom_model_evaluation_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/get_started_with_custom_model_evaluation_import.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/get_started_with_custom_model_evaluation_import.ipynb)

## 後續步驟

- 瞭解如何[使用 Agent Platform 執行模型評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/using-model-evaluation.md.txt)。
