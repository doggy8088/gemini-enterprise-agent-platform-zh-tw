---
title: "透過主控台建立 AutoML Edge 模型"
original_title: "AutoML Edge Console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console"
lastmod: "2026-11-20T00:25:24+00:00"
---
您可以直接在 UI 中為特定資料類型建立 AutoML Edge（可匯出）模型，或啟動訓練管道工作來[透過程式建立](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api.md.txt)。您可以使用已準備好的資料集建立這個模型。請在 Google Cloud 控制台中建立這個資料集，或使用 [API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api.md.txt) 建立。Agent Platform API 會使用資料集中的項目來訓練模型、測試模型並評估模型成效。請檢視評估結果，視需要調整訓練資料集，並使用改善後的資料集建立新的訓練工作。

訓練工作可能需要數小時才能完成。Google Cloud 控制台的 Agent Platform 頁面會顯示訓練狀態。

> [!NOTE]
> **注意：**AutoML Edge 物件偵測處於維護模式。僅會處理嚴重故障。建議您遷移至開放原始碼 (OSS) 模型等替代解決方案。

## 訓練 AutoML Edge 模型

1. 在 Google Cloud 控制台的 Agent Platform 部分中，前往**資料集**頁面。

   [前往「資料集」頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 按一下您要用來訓練模型的資料集名稱，開啟其詳細資料頁面。

3. 如果您的資料類型使用註解集，請選取要用於這個模型的註解集。

4. 按一下**訓練新模型**。

5. 在**訓練新模型**頁面中，完成下列步驟：

   1. 選取
      **AutoML Edge** 做為訓練方法，然後按一下**繼續**。

   2. 輸入新模型的顯示名稱。

   3. 如果您想手動設定訓練資料的分割方式，請展開
      *進階選項* \* 並選取資料分割選項。詳情請參閱[關於 AutoML 模型的資料分割](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use)。

   4. 按一下**繼續**。

   5. 選取最符合您需求的最佳化目標。您可以針對準確率、延遲時間或兩者進行最佳化。

   6. 按一下**繼續**。

   7. 在**運算與定價**視窗中，輸入您希望模型訓練的最長時數。

      這項設定有助於限制訓練費用。實際經過的時間可能會比這個值長，因為建立新模型還涉及其他操作。
6. 如果您想在模型不再改善時停止訓練，請選取**啟用提早停止**。

7. 按一下**開始訓練**。

   模型訓練可能需要數小時，視您的訓練預算（僅限圖片）以及資料的大小與複雜度而定。您可以關閉這個分頁，稍後再回來。當模型完成訓練時，您會收到一封電子郵件。

## 後續步驟

- [評估 AutoML 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training-overview.md.txt#automl)。
- [匯出 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-edge-model.md.txt)。