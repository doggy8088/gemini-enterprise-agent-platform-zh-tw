---
title: "使用 Google Cloud 主控台標記"
original_title: "Label Using Console"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/label-using-console"
lastmod: "2026-11-20T00:24:58+00:00"
---

對於圖片資料，您可以匯入已標記或未標記的資料，並使用 Google Cloud 主控台新增標籤。您也可以刪除現有已標記資料集的標籤，或為其新增標籤。

如要瞭解如何匯入資料，請參閱 [AutoML 訓練總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt#data) 頁面中，您所使用的資料類型與目標對應的*準備資料*頁面。接著繼續參閱該資料類型與目標對應的*建立資料集*頁面。

建立資料集並匯入未標記的資料後，您會進入 **Browse** 模式。

![Browse mode view of the dataset in the Google Cloud console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/browse-mode.png)

## 如何新增標籤

本節提供各標記目標的操作說明。


您剛匯入資料集的圖片如預期尚未標記。

### 分類


在 Browse 模式下，選取含有未標記圖片的資料集後，您可以看見已上傳的圖片。

1. 按一下 **Add new label**，並輸入新標籤。
2. 按一下 **Done**。  
   每個要新增的標籤都重複此步驟。
3. 選取您要標記的圖片。  
   隨即會顯示標籤清單。
4. 選取您要與圖片建立關聯的標籤。
5. 按一下 **Save**。

### 分類


在 **Browse** 模式下，選取含有未標記圖片的資料集後，您可以看見已上傳的圖片。

1. 按一下 **Add new label**，並輸入新標籤。
2. 按一下 **Done**。  
   每個要新增的標籤都重複此步驟。
3. 選取您要標記的圖片。  
   隨即會顯示標籤清單。
4. 選取您要與圖片建立關聯的標籤。
5. 按一下 **Save**。
6. 您可以在 **Browse** 分頁中查看套用到每張圖片的標籤。 ![multi-labeled images](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/multi-labeled-images.png)

### 物件偵測


在 **Browse** 模式下，選取含有未標記圖片的資料集後，您可以看見已上傳的圖片。

1. 按一下 **Add new label**，並輸入新標籤。
2. 按一下 **Done**。  
   每個要新增的標籤都重複此步驟。
3. 選取您要標記的圖片。
4. 如果有任何標籤物件，隨即會顯示標籤物件清單。
5. 在新增註解視窗中，選取 Add bounding box 按鈕，將物件邊界框新增到圖片。  
   ![add bounding box to image](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/add-bounding-box-image.png)
6. 繪製邊界框後，隨即會顯示可套用到該物件的標籤清單。請選擇適當的標籤。  
   ![add label bounding boxed image](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/image-bounding-box-label.png)
7. 新增所有標籤與邊界框後，按一下 **Save** 以更新圖片的註解。  
   ![save added labels for bounding boxed image](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/datasets/images/image-save-bounding-box-labels.png)

## 後續步驟

- [訓練 AutoML 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview.md.txt)。
- [使用 Google Cloud 主控台訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console.md.txt)。(image only)
- [使用 Agent Platform API 訓練 AutoML Edge 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api.md.txt)。(image only)
