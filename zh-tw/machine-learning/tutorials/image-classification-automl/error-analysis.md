---
title: "錯誤分析"
original_title: "Error Analysis"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/error-analysis"
lastmod: "2026-11-20T00:25:09+00:00"
---

使用 Google Cloud 主控台檢查模型效能。分析測試錯誤，透過修正資料問題反覆改善模型品質。

本教學包含以下幾個頁面：

1. [設定專案與環境。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl.md.txt)

2. [建立影像分類資料集並匯入圖片。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/dataset.md.txt)

3. [訓練 AutoML 影像分類模型。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)

4. 評估並分析模型效能。

5. [將模型部署至端點並傳送預測。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)

6. [清理專案。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/cleanup.md.txt)

每個頁面都假設您已完成本教學前面頁面的操作說明。

## 1. 瞭解 AutoML 模型評估結果

訓練完成後，系統會自動根據測試資料切分評估您的模型。按一下模型名稱，即可查看相應的評估結果，模型名稱可從 **Model Registry** 頁面或 **Dataset** 頁面進入。

您可以在該處找到衡量模型效能的指標。

![Evaluation page](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/eval-page.png)

如需進一步瞭解不同評估指標的詳細介紹，請參閱 [Evaluate, test, and deploy your model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt#evaluate_model) 一節。

## 2. 分析測試結果

如果想繼續改善模型效能，第一步通常是檢查錯誤案例並調查可能的原因。每個類別的評估頁面會呈現該類別詳細的測試圖片，並依偽陰性、偽陽性與真陽性分類。各類別的定義可參閱 [Evaluate, test, and deploy your model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt#evaluate_model) 一節。

針對每個類別下的每張圖片，您可以按一下圖片進一步查看預測詳細資料，並存取詳細的分析結果。您會在頁面右側看到 **Review similar images** 面板，其中會呈現訓練集中最接近的樣本，並以特徵空間中的距離衡量。

![Error_analysis page](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/images/error-analysis.png)

您可能需要注意以下兩種資料問題：

1. 標籤不一致。如果訓練集中視覺上相似的樣本，與測試樣本的標籤不同，可能是其中一個標籤有誤，或是細微差異需要更多資料，模型才能學會，又或是目前的類別標籤根本不夠精確，無法描述該樣本。查看相似圖片有助於瞭解正確的標籤資訊，您可以修正錯誤案例，或是將有問題的樣本從測試集中排除。您可以在同一頁面的 **Review similar images** 面板上，方便地變更測試圖片或訓練圖片的標籤。

2. 離群值。如果測試樣本被標記為離群值，可能是訓練集中沒有視覺上相似的樣本可協助模型訓練。查看訓練集中的相似圖片，有助於識別這些樣本，並將相似圖片加入訓練集，進一步改善模型在這些案例上的效能。

## 後續步驟

如果您對模型效能感到滿意，請按照[本教學的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/deploy-predict.md.txt)，將訓練好的 AutoML 模型部署至端點，並將圖片傳送給模型進行預測。否則，如果您對資料做了任何修正，請使用[訓練 AutoML 影像分類模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-automl/training.md.txt)教學訓練新的模型。
