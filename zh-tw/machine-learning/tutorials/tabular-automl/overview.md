---
title: "總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/overview"
lastmod: "2026-11-20T00:25:16+00:00"
---

在本教學課程中，您將瞭解如何使用 Gemini Enterprise Agent Platform，透過
表格資料建立二元分類模型。

整個流程需要幾個小時才能完成。其中大部分時間並非實際操作時間；您可以關閉瀏覽器視窗，稍後再回來繼續。

受訓模型的目標是使用年齡、收入與職業等特徵，預測銀行客戶是否會購買
定期存款（一種投資）。這類模型可協助銀行判斷應將行銷資源集中在哪些對象上。

本教學課程使用
[Bank marketing](https://www.kaggle.com/datasets/janiobachmann/bank-marketing-dataset)
開放原始碼資料集，該資料集採用 Creative Commons CCO：公有領域授權。資料欄名稱已更新，以提高清晰度。

如要完成本教學課程，您可以依照後續頁面的指示操作，或使用控制台內建的逐步導覽教學課程，也就是 Google Cloud 控制台中類似的教學課程。

## 教學課程頁面

本教學課程包含下列步驟：

| 步驟 | 說明 |
|---|---|
| 1. [設定專案與環境](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/setup.md.txt) | 設定專案與環境。 |
| 2. [建立資料集並訓練 AutoML 分類模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/dataset-train.md.txt) | 建立表格資料集並訓練分類模型。 |
| 3. [部署模型並提出預測要求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/deploy-predict.md.txt) | 建立端點並將模型部署到端點。模型部署到這個新端點後，請提出預測要求來測試模型。 |
| 4. [清理專案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/cleanup.md.txt) | 清理您在本教學課程中建立的 Google Cloud 資源，避免部分資源產生非預期的費用。 |

## 控制台內建逐步導覽教學課程

這兩份教學課程可在 Google Cloud 控制台中找到。

### 第 1 部分

在本教學課程中，您將瞭解如何使用 Google 的 AutoML 技術，透過
表格資料建立二元分類模型。


*** ** * ** ***

如要在 Google Cloud 控制台中直接依照逐步指引完成這項工作，請點選 **Guide me**：

[Guide me](https://console.cloud.google.com/?walkthrough_id=vertex_tabular_part1)

*** ** * ** ***

### 第 2 部分

這是第二份建立 AutoML 表格模型的教學課程。本教學課程
接續上一份教學課程結束之處。您需要使用
在第 1 部分中訓練的模型，才能繼續使用這個版本。


*** ** * ** ***

如要在 Google Cloud 控制台中直接依照逐步指引完成這項工作，請點選 **Guide me**：

[Guide me](https://console.cloud.google.com/?walkthrough_id=vertex_tabular_part2)

*** ** * ** ***
