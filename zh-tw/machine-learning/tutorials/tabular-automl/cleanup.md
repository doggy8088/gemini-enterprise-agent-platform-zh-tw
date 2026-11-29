---
title: "清理"
original_title: "Cleanup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/cleanup"
lastmod: "2026-11-20T00:25:30+00:00"
---

清理您在本教學課程中建立的 Google Cloud 資源。
請依照下列步驟操作，避免部分資源產生非預期的費用。

## 刪除 Agent Platform 資源

本節說明如何刪除下列專案資源：端點、模型和資料集。

### 刪除端點

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往
   **Endpoints** 頁面。

   [前往「端點」頁面](https://console.cloud.google.com/agent-platform/endpoints)
2. 點選您的端點，開啟其詳細資料頁面。

3. 在您的模型所在列上，點選 **Undeploy model**。

4. 在 **Undeploy model from endpoint** 對話方塊中，點選 **Undeploy**。

5. 返回 **Endpoints** 分頁，找到您的端點。點選 **View more**。

6. 點選 **Remove endpoint** 並確認操作。

### 刪除模型

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往
   **Models** 頁面。

   [前往「模型」頁面](https://console.cloud.google.com/agent-platform/models)
2. 找到您的模型。在該列上，點選 **View
   more**。

3. 點選 **Delete model** 並確認操作。

### 刪除資料集

1. 在 Google Cloud 控制台中，於 Agent Platform 區段前往
   **Datasets** 頁面。

   [前往「資料集」頁面](https://console.cloud.google.com/agent-platform/datasets)
2. 找到您的資料集。在該列上，點選 **View
   more**。

3. 點選 **Delete dataset**。

## 後續步驟

- 如要瞭解在 Agent Platform 上訓練 ML 模型的更多方式，
  請試試其他 [Agent Platform 教學課程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials.md.txt)。

- 閱讀 [Agent Platform 運作方式總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning)。
