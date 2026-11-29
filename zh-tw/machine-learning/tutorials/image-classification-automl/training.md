---
title: "訓練"
original_title: "Training"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training"
lastmod: "2026-11-20T00:25:16+00:00"
---

使用 Google Cloud 主控台訓練 AutoML 影像分類模型。建立資料集並匯入資料後，使用 Google Cloud 主控台檢閱訓練圖片並開始模型訓練。

本教學包含以下幾個頁面：

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl.md.txt)

2. [建立影像分類資料集並匯入圖片。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)

3. 訓練 AutoML 影像分類模型。

4. [評估並分析模型效能。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)

5. [將模型部署至端點並傳送預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)

6. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)

每個頁面都假設您已完成本教學前面頁面的操作說明。

## 檢閱匯入的圖片

資料集匯入後，畫面會進入 **Browse** 分頁。您也可以從選單中選取 **Datasets** 來存取這個分頁。選取與新資料集相關聯的 **annotation set**（單一標籤圖片註解的集合）。

> [!IMPORTANT]
> **重點**：*annotation set* 是與資料類型和特定目標相關聯的註解集合（在此案例中為圖片資料類型、分類目標）。如需進一步瞭解 *annotation sets*，請參閱[建立註解集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set)。

[前往 Datasets 頁面](https://console.cloud.google.com/agent-platform/datasets)

![Dataset page](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/dataset-annotation-set.png)

## 開始 AutoML 模型訓練

選擇下列其中一個選項，開始訓練：

- 選擇 **Train new model**。

- 從選單中選取 **Models**，然後選取 **Create**。

1. [前往 Models 頁面](https://console.cloud.google.com/agent-platform/models)

2. 選取 **Create** 以開啟 **Train new model** 視窗。

3. 選取 **Select Training method** ，然後選取 **target Dataset**（若尚未自動選取）。確認已選取 **AutoML** 圓形按鈕選項，然後選擇 **CONTINUE**。

   ![Train new model window step 1](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/train-training-method.png)
4. （選用）選取 **Define your model**，然後輸入 **Model name**。按一下 **CONTINUE**。

   ![Train new model window step 4](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/training-model-details.png)
5. 選取 **Train options**。根據您的準確度與延遲需求選擇模型選項。您可以選擇啟用增量訓練，然後按一下 **CONTINUE**。

   增量訓練注意事項如下：
   - 增量訓練可在專案中至少有一個已使用相同目標訓練的基礎模型時啟用。
   - 增量訓練可讓您使用現有的基礎模型作為起點來訓練新模型，而不必從頭開始訓練新模型。
   - 增量訓練通常有助於加快訓練速度並節省訓練時間。
   - 基礎模型可以是使用不同資料集訓練的模型。

   ![Train new model window step 5](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/training-option-uptrain.png)
6. 選取 **Compute and pricing**。指定節點時數預算為 **8 node hours**。選取 **Start training**。

   節點時數預算是指模型花在訓練上的最長時間（可能略有差異）。這個數值會乘以[每節點時數價格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#automl_models)，以計算總訓練成本。訓練時數越多，模型就越準確（在一定程度上），但成本也越高。就開發用途而言，較低的預算就足夠了；但就正式環境而言，在成本與準確度之間取得平衡非常重要。

訓練需要數小時。模型訓練完成時，系統會傳送電子郵件通知。

## 後續步驟

按照[本教學的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis.md.txt)，檢查訓練好的 AutoML 模型的效能，並探索改善模型的方法。

按照[將模型部署至端點並進行預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)，部署訓練好的 AutoML 模型。圖片會傳送給模型進行預測。
