---
title: "部署模型並提出預測要求"
original_title: "Deploy predict"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/deploy-predict"
lastmod: "2026-11-20T00:25:16+00:00"
---

AutoML 表格分類模型訓練完成後，
請建立端點並將模型部署到
端點。模型部署到這個新端點後，請提出預測要求來測試
模型。

## 載入模型

模型訓練完成後，會列在 **Models** 分頁中。

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往
   **Models** 頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 在模型清單中，點選您先前建立的受訓模型名稱

3. 模型會依版本整理。點選模型版本編號 1。

## 評估模型

**Evaluate** 面板可協助您瞭解模型在測試集上的表現。完成後，請繼續進行教學課程的下一部分。

### 評估指標

**Optional** . 將指標停留在 `?` 圖示上，瞭解各項評估
指標。

**Optional**. 移動信心閾值滑桿，查看精確率、
召回率與 F1 分數受到的影響。

### 混淆矩陣

**混淆矩陣**顯示預測與測試集（ground
truth）相比的結果。

請注意，標籤「1」為負向類別（客戶未申辦定期存款），「2」為正向類別。您的模型在預測負向類別方面的表現可能優於正向類別。或許只要增加訓練時間、更多資料或更多特徵，就能改善正向類別的預測效能。

### 特徵重要性

**特徵重要性**顯示各項特徵對模型訓練的影響程度：
值越高，影響越大。

您的模型可能顯示 **duration**（銀行與客戶最近一次
通訊持續的時間，以秒為單位）對預測結果有很大的貢獻。

## 將模型部署到端點

如要測試模型或進行線上預測，您必須將模型部署到端點。

1. 開啟 **Deploy \& Test** 面板。

2. 在 **Deploy your model** 下方，點選 **Deploy to endpoint**。

3. 在端點名稱輸入 `Structured_AutoML_Tutorial`。

4. 點選 **Continue**。

5. 將運算節點下限維持在 `1`，不要輸入上限。

6. 選取 `n1-standard-2` 機器類型。

7. 點選 **Continue**。

8. 關閉這個端點的模型監控功能。

9. 如要建立端點並將模型部署到端點，
   請點選 **Deploy**。

   模型部署約需 5 分鐘。端點就緒後，請繼續
   進行教學課程的下一部分。

   > [!NOTE]
   > **注意：** 請務必稍後取消部署模型，以免產生額外的運算資源費用。我們會在本教學課程結尾說明操作方法。

## 提出預測要求

模型部署到端點後，您就可以傳送預測
要求。您可以直接在此頁面測試模型，不必透過 API 或 gcloud 傳送要求。

1. 在 **Test your model** 區段中，您會看到預先填入的 **Value** 資料欄。
   您可以使用這些值，或輸入新的值。

2. 在該區段底部，按下 **Predict**。

   對於這個模型，預測結果為 `1` 代表負向
   結果——客戶未在銀行申辦存款。預測結果為 `2`
   代表正向結果——客戶已在銀行申辦存款。

   您的模型會傳回信心分數，也就是模型對所選標籤正確與否的確定程度。預設值
   可能傳回了較高的信心分數。
3. **Optional** . 嘗試將 **duration** 改為高許多的值，然後再次按下 Predict。

## 後續步驟

- 為避免產生非預期的費用，請依照
  [清理專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/cleanup.md.txt) 中的指示操作

- [進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model.md.txt)
  模型評估。

- [進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions.md.txt)
  模型預測。
