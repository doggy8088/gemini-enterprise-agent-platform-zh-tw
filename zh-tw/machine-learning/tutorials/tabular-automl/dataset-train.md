---
title: "建立資料集並訓練模型"
original_title: "Dataset train"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/dataset-train"
lastmod: "2026-11-20T00:24:58+00:00"
---

使用 Google Cloud 控制台建立表格資料集並訓練分類
模型。

## 建立表格資料集

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往
   **Datasets** 頁面。

   [前往「資料集」頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 點選按鈕列上的 **Create**，建立新的資料集。

3. 在資料集名稱輸入 `Structured_AutoML_Tutorial`，然後選取
   **Tabular** 分頁。

4. 選取 **Regression/Classification** 目標。

   **Region** 保持設為 **us-central1**。
5. 點選 **Create**，建立資料集。

   在本教學課程中，您將使用 Cloud Storage 上公開提供的銀行資料集。
6. 在 **Select a data source** ，點選 **Select CSV files from Cloud
   Storage**

7. 在 **Import file path** ，輸入 `cloud-ml-tables-data/bank-marketing.csv`

8. 點選 **Continue**。

## 分析資料集

分析區段可讓您查看資料集的更多資訊，例如
缺失或 NULL 值。

由於我們的資料集已針對本教學課程正確設定格式，您不需要
在此頁面執行任何操作，可以跳過本節。

1. **Optional** . 點選 **Generate statistics**，查看資料集中缺失或
   NULL 值的數量。這可能需要 10 分鐘或更久。

2. **Optional**. 點選其中一個特徵資料欄，進一步瞭解資料值。

## 訓練 AutoML 分類模型

1. 點選 **Train new model**。

2. 選取 **Other**。

3. 在 **Training method** 窗格中，確認先前建立的資料集
   已在 **Dataset** 欄位中選取。

4. 在 **Objective** 欄位中，選取 **Classification**。

5. 確認已選取 AutoML 訓練方法。

6. 點選 **Continue**。

7. 在 **Model details** 窗格中，選取 **Deposit** 做為目標資料欄，
   然後點選 **Continue**。

   目標資料欄就是我們要訓練模型預測的對象。在
   `bank-marketing.csv` 資料集中，`Deposit` 資料欄表示客戶是否
   購買了定期存款（2 = 是，1 = 否）。

   **Training options** 窗格可讓您新增特徵並
   轉換資料欄資料。如果未選取任何資料欄，預設會將所有非
   目標資料欄用作訓練特徵。本資料集可直接使用，因此不需要套用任何轉換。
8. 點選 **Continue**。

9. 在 **Compute and pricing** 窗格中，將訓練預算輸入 `1`。

   訓練預算是模型訓練花費的最長時間（可能略有差異）。這個值會乘以
   [每節點小時價格](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#automl_models)
   來計算總訓練成本。訓練時間越長，模型就越準確（但只到某個程度），不過成本也越高。就開發
   用途而言，低預算沒有問題，但就正式環境而言，在成本與準確度之間取得平衡非常重要。
10. 點選 **Start training**。

模型訓練完成後，會在模型分頁中顯示為即時
連結，並帶有綠色勾選狀態圖示。

## 後續步驟

您的模型現正接受訓練，可能需要一小時或更久才能完成。
訓練完成後，您會收到電子郵件。模型訓練完成後，請依照[本教學課程的下一頁](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/deploy-predict.md.txt)，
部署您的模型並提出預測要求。

本教學課程使用的資料集已經過清理與格式化，適合
AutoML 訓練，但大多數資料在使用前都需要經過一些處理。訓練資料的品質會影響您建立的
模型成效。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/prepare-data.md.txt)如何準備資料。

資料來源與準備工作對於確保機器學習模型的準確度至關重要。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/bp-tabular.md.txt)最佳
做法。

[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset.md.txt)
如何建立表格資料集。

Gemini Enterprise Agent Platform 提供兩種模型訓練方法：AutoML 與自訂
訓練。AutoML 可讓您以最少的努力與機器學習經驗進行訓練，自訂訓練則可讓您完整掌控
訓練功能。[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)訓練
方法。

Gemini Enterprise Agent Platform 會檢查來源資料類型與特徵值，並推斷其
在模型訓練中的使用方式。建議您檢查每個資料欄的資料類型，確認解讀正確。如有
需要，您可以為任何特徵指定其他支援的轉換方式。
[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/data-types-tabular.md.txt)轉換方式。

[進一步瞭解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model.md.txt)如何訓練用於分類或迴歸的 AutoML 模型。
