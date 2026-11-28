---
title: "設定"
original_title: "Setup"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/setup"
lastmod: "2026-11-20T00:24:58+00:00"
---

Vertex AI Experiments 由 Agent Platform SDK for Python 與
Google Cloud 控制台支援。Vertex AI Experiments 需要並仰賴
[Vertex ML Metadata](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/introduction.md.txt)。

## 設定

1. 建立服務帳戶。請參閱[建立具備必要權限的服務帳戶](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-training.md.txt#create_a_service_account_with_required_permissions)。
2. 安裝 [Agent Platform SDK for Python。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk.md.txt)
3. 確認專案中是否存在 `default` Metadata Store。（必要）
   - 如要查看專案是否已有 `default` Metadata Store，請前往 Google Cloud 控制台的 `Metadata` 頁面。
   - 若 `default` Metadata Store 不存在，會在下列時機建立：
     - 您執行第一個 時，
     - 或在 Agent Platform SDK for Python 中建立第一個實驗時。  
       選用：如要設定 CMEK，請參閱[設定專案的中繼資料存放區。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/configure.md.txt)

## 支援的位置

[功能可用性](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/locations.md.txt#americas_1)表格列出了 Vertex AI Experiments 可用的位置。使用
Agent Platform Pipelines 或 Vertex AI TensorBoard 時，
它們必須與您的 Agent Platform 實驗位於相同位置。

## 後續步驟

- [建立實驗](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment.md.txt)

## 相關筆記本教學

1. [比較已訓練與已評估的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-models.md.txt)
2. [使用預先建置的資料預處理程式碼進行模型訓練](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-model-training.md.txt)
3. [比較管線執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-compare-pipeline-runs.md.txt)
4. [自動記錄](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/user-journey/uj-autologging.md.txt)
