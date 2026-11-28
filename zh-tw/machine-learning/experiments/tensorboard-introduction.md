---
title: "Vertex AI TensorBoard 簡介"
original_title: "TensorBoard introduction"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction"
lastmod: "2026-11-20T00:24:58+00:00"
---

Vertex AI TensorBoard 是企業級的受管理版本，源自
[Open Source TensorBoard](https://www.tensorflow.org/tensorboard/get_started)
（TB），後者是 Google 的開放原始碼專案，用於機器學習實驗
視覺化。

透過 Vertex AI TensorBoard，您可以追蹤、視覺化並比較
ML 實驗，並與團隊分享。

![TensorBoard view appears](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/experiments/images/tb-view-appears.png)

Vertex AI TensorBoard 提供多種精細的視覺化功能，
包括：

- 隨時間追蹤並視覺化損失與準確率等指標、
- 將模型運算圖（運算與層）視覺化、
- 檢視權重、偏差或其他張量隨時間變化的直方圖、
- 將嵌入投影至較低維度的空間、
- 以及顯示圖片、文字與音訊範例。

除了 TensorBoard 強大的視覺化功能外，Vertex AI TensorBoard 還提供：

- 指向實驗的 Vertex AI TensorBoard 實驗的持久、可分享連結、
- 與 Gemini Enterprise Agent Platform 模型訓練服務的緊密整合、
- 企業級的安全性、隱私權與法規遵循。

與 Gemini Enterprise Agent Platform Experiments 整合後，您可以：

- 使用可搜尋且可比較的專案中所有實驗清單、
- 在 Google Cloud 控制台中檢視時間序列指標、
- 跨實驗與實驗執行比較純量、
- 直接存取 Vertex AI TensorBoard。

## Vertex AI TensorBoard 與 Google Cloud 控制台

Google Cloud 控制台可用於：

- 建立或刪除 Vertex AI TensorBoard 執行個體、
- 建立 [Vertex AI Experiments](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.md.txt#google-cloud-console)、
- 檢視 Vertex AI TensorBoard 執行個體的儲存空間大小 → 相關費用、
- 檢視相關聯的 [Vertex AI Experiments、Custom Jobs 與
  Pipeline Runs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs)、
- 將部分[時間序列指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-view.md.txt#visualize_metrics_console)視覺化。

## 後續步驟

- [設定 Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup.md.txt)
- 查看 [TensorBoard API 文件](https://www.tensorflow.org/tensorboard/get_started)。
