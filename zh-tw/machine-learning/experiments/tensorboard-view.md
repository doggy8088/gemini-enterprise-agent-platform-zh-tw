---
title: "檢視 TensorBoard"
original_title: "Tensorboard View"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view"
lastmod: "2026-11-20T00:24:58+00:00"
---

Vertex AI TensorBoard 網頁應用程式可將與 Vertex AI TensorBoard 實驗相關聯的
記錄檔視覺化呈現。
這個網頁應用程式提供多種工具與儀表板，可視覺化並
比較各次實驗執行的資料，也能
[分析模型訓練效能](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/tensorboard-profiler.md.txt)。

    注意：如果您無法順利查看結果，請確認您的使用者帳戶
    已指派 [Agent Platform Viewer](/gemini-enterprise-agent-platform/machine-learning/general/access-control#aiplatform.viewer)（或更高）角色。

![TensorBoard 檢視畫面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-view-appears.png)

如需進一步瞭解每個儀表板，請參閱
「The Visualization」的 [README](https://github.com/tensorflow/tensorboard/blob/master/README.md#the-visualizations)。

## 存取 Vertex AI TensorBoard 網頁應用程式

Vertex AI TensorBoard 網頁應用程式可透過下列
地址格式存取：

`https://REGION.tensorboard.googleusercontent.com/experiment/projects+PROJECT_NAME_OR_ID+locations+REGION+tensorboards+TENSORBOARD_ID+experiments+EXPERIMENT_NAME`

- `REGION`：您的 TensorBoard 所在的區域
- `PROJECT_ID`：建立 TensorBoard 的專案
- `TENSORBOARD_ID`：[TensorBoard ID](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#tensorboard_id)
- `EXPERIMENT_NAME`：TensorBoard 實驗的名稱

這個連結可以共用給任何有權限的人使用。

您可以填入適當的值直接前往，
也可以透過下列方式提供的連結前往。

### gcloud CLI 與 Agent Platform SDK for Python

建立或上傳記錄檔至 Vertex AI TensorBoard 時，
gcloud CLI 與 SDK 會輸出 Vertex AI TensorBoard
執行個體的連結。

### Google Cloud console

您可以使用 Google Cloud console 存取 TensorBoard 網頁應用程式。

### Experiments

如果您的 Vertex AI TensorBoard 與 Gemini Enterprise Agent Platform
Experiment 相關聯（使用
[預設執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#use_default_instance)
時會自動關聯），您可以直接從 Experiments 頁面存取 TensorBoard 網頁應用程式。
![tensorboard 檢視畫面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/experiments-tb-view.png)

### 自訂訓練

如果您將 Vertex AI TensorBoard 用於
[自訂訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt)，
可以直接從自訂訓練工作存取 TensorBoard 網頁應用程式。

1. 在 Google Cloud console 的 Gemini Enterprise Agent Platform 區段中，前往 **Training** 頁面。[前往 Training](https://console.cloud.google.com/agent-platform/training)
2. 按一下 **Custom Jobs** 分頁。
3. 從訓練執行清單中選取您的訓練工作。隨即會顯示詳細資料頁面
4. 按一下 **Open TensorBoard** 按鈕。  
   ![開啟 tensorboard 按鈕](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/custom-job-link.png)

### Gemini Enterprise Agent Platform Pipelines

如果您將 Vertex AI TensorBoard 用於 [Agent Platform Pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-with-pipelines.md.txt)，可以直接從
元件資訊畫面存取 TensorBoard 網頁應用程式。

1. 在 Google Cloud console 的 Gemini Enterprise Agent Platform 區段中，前往 **Pipelines** 頁面。[前往 Pipelines](https://console.cloud.google.com/agent-platform/pipelines)
2. 在管線分頁中，捲動或篩選管線清單，找到您的管線。
3. 在管線畫面上，選取擷取 TensorBoard 指標的元件，通常是訓練元件。
4. 選取右上角的 **Open TensorBoard** 按鈕。  
   ![分類用的 tensorboard 檢視畫面](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/image-classification-pipeline.png)

## 在 Google Cloud console 中視覺化 Vertex AI TensorBoard 指標

如果您的 TensorBoard 執行個體與
Vertex AI Experiments 相關聯（使用
[預設 TensorBoard 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt#use_default_instance) 時會自動關聯），某些
指標可以直接在 Google Cloud console 中視覺化呈現，不必使用
網頁應用程式。

[比較與分析執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs.md.txt#console-compare-analyze-runs)
文件說明如何在 Google Cloud console 中查看實驗執行的詳細資料，並
互相比較各次實驗執行。
TensorBoard 時間序列指標會顯示在 Gemini Enterprise Agent Platform Experiments console 導覽列的 **Charts** 分頁下方。

![含有時間序列資料圖表的 Agent Platform 導覽列](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/compare-runs-single-run-details.png)