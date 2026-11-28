---
title: "強化學習微調工作"
original_title: "Reinforcement tuning job"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job"
lastmod: "2026-11-20T00:24:58+00:00"
---

> [!WARNING]
>
> This product is a Pre-GA offering, subject to the "Pre-GA Offerings Terms"
> in the General Service Terms section of the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> the "Agentic AI Services" terms in the
> [Service Specific Terms](https://cloud.google.com/terms/service-terms#1),
> and the [Additional Terms for Generative AI Preview Products](https://cloud.google.com/trustedtester/aitos).
> Pre-GA products and features may have limited support, and changes to pre-GA
> products and features may not be compatible with other pre-GA versions.
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).
>
>
> These Pre-GA products are in various stages of internal testing and review.
> As such, **do not use proprietary, sensitive, or other confidential data
> with these products**. These products are made available to Customers
> solely for limited testing and evaluation, and may not be used for commercial
> or production purposes.

Gemini 模型的強化學習微調工作由三個主要構成要素組成：[微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)、控制訓練程序的[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)，以及為每個模型回應評分的一或多個[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。這項服務也提供[用於監控的指標與工作狀態](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring)。

如需建立微調工作、擷取已微調模型並執行推論的端到端範例，請參閱
[Google Cloud 主控台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)
或
[API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)。

## 準備微調資料集

強化學習微調工作由訓練資料集與選填的驗證資料集驅動。每個資料集都是存放在 Cloud Storage 中的 JSONL 檔案。每一行都是一個微調範例，包含
`systemInstruction`、`contents`（模型在微調期間要回應的提示詞），以及 `references` 對應表，其中帶有獎勵函式為模型回應評分所需的任何中繼資料（例如標準答案、評分標準或單元測試輸入）。

強化學習微調支援多模態提示詞（文字、圖片、音訊與影片），但須遵守每個檔案與每個提示詞的限制。

如需完整的資料集結構描述、各模態的資料集限制，以及如何填入 `references` 以計算獎勵的範例，請參閱
[微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)
頁面。

## 設定超參數

超參數控制模型在強化學習微調期間的更新方式，包括生成時使用的思考等級、批次大小、每個提示詞的樣本數、學習率乘數、訓練週期數、評估與檢查點間隔、輸出長度上限，以及 LoRA 轉接器大小。預設值適用於大多數工作負載，但你可以在建立微調工作時覆寫其中任何一項。

如需預設值、允許的範圍、依資料集大小而定的規則與建議組合，請參閱
[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)
頁面。

## 定義獎勵函式

獎勵函式會在微調期間以數值為每個模型回應評分。獎勵訊號是強化學習最佳化的目標，因此其品質會直接決定微調品質。所有獎勵都會裁剪至 `[-1, 1]` 範圍。

強化學習微調支援下列獎勵類型：

- **字串比對獎勵**：將模型回應（或其經剖析的子字串）與 `references` 中提供的標準答案值進行比較。
- **以 Gemini 為基礎的自動評分器獎勵**：使用 LLM-as-a-judge 為每個回應評分，可選擇搭配回應剖析。
- **程式碼執行獎勵**：在受管理的沙箱環境中執行自訂 Python 評估程式碼，回傳純量獎勵。
- **Cloud Run 獎勵**：呼叫由使用者管理的 Cloud Run 服務，回傳純量獎勵，適用於完全自訂的評分邏輯。
- **複合獎勵**：結合上述最多 16 種獎勵類型，並為每個評分器設定權重。

啟動微調工作之前，請先在 Google Cloud 主控台中或使用
`ValidateReinforcementTuningReward` API 方法驗證你的獎勵設定。

如需詳細的設定結構描述、程式碼範例、IAM 設定與獎勵設計最佳做法，請參閱
[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)
頁面。

## 監控工作狀態與指標

微調工作啟動後，你可以追蹤其生命週期狀態（例如
`JOB_STATE_PENDING`、`JOB_STATE_RUNNING`、`JOB_STATE_SUCCEEDED`、
`JOB_STATE_FAILED`、`JOB_STATE_CANCELLING`、`JOB_STATE_CANCELLED`），並以兩種方式查看微調進度：

- **以程式化方式**：發出 `GetTuningJob` 請求，擷取工作的狀態、`tunedModel`、錯誤詳細資訊與中繼資料。`curl` 指令範例請參閱 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt#get-the-tuned-model-endpoint)。
- **以視覺化方式**：在 Google Cloud 主控台的 [**Models \> Tuning**](https://console.cloud.google.com/agent-platform/tuning) 下開啟工作的監控頁面，該頁面會顯示底層的微調實驗，並以圖表呈現每個步驟發出的訓練與評估指標（獎勵、生成長度、獎勵延遲、複合獎勵的個別獎勵明細等）。

強化學習微調也會依 `checkpointInterval` 設定的頻率產生中繼檢查點，你可以在工作完成之前獨立部署與評估這些檢查點。

如需發出指標的完整清單、個別獎勵類型的指標、解讀方式，以及如何存取檢查點，請參閱
[指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)
頁面。

## 後續步驟

- [準備微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)。
- [設定超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
- [定義獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- [監控工作狀態與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
