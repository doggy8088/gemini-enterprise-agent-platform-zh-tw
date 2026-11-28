---
title: "超參數"
original_title: "Hyperparameters"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters"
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

超參數控制模型權重在強化學習微調期間的更新方式。預設值已調整為適用於大多數工作負載，但你可以在 Google Cloud 主控台中（建立已微調模型時，位於 **Model details \> Advanced options \> Tuning setting** 下），或在使用 REST API [建立微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/create.md.txt) 時，在請求主體中覆寫其中任何一項。

## 可用的超參數

如需這些參數的 API 定義，請參閱 [`ReinforcementTuningHyperParameters`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt#ReinforcementTuningHyperParameters) API 參考資料。

### `epochCount`

資料集被迭代的次數。這與訓練*步數*不同；每個訓練週期可能產生數量不一的訓練步數。

- **預設值：** 若留空，為 `min(110 * promptsPerBatch / promptsInDataset, 10)`。預設值是動態計算的，讓訓練工作多次處理每個提示詞，並以 10 個訓練週期為上限，以避免在較小的資料集上過度配適。
- **上限：** 整個訓練執行以 500 個*步數*為上限，以確保微調穩定。

### `learningRateMultiplier`

套用至轉接器層基礎學習率的乘數。

- **預設值：** `1`
- **允許的範圍：** `[1/4, 4]`

### `thinkingLevel`

控制生成期間使用的內部思考鏈處理的長度與深度。

- **預設值：** `HIGH`
- **允許的值：** `MINIMAL`、`HIGH`（動態思考）

### `batchSize` 與 `samplesPerPrompt`

這兩個超參數控制提示詞如何分批，以及模型在每個訓練步驟中為每個提示詞生成多少個回應。

- **`batchSize`**：每個批次的提示詞數量（也稱為 `promptsPerBatch`）。批次大小越大，微調速度越慢，但每個步驟的更新可能更穩定。
  - **預設值：** `32`
- **`samplesPerPrompt`**：模型在單一訓練步驟中為每個提示詞生成的不同回應數量。`samplesPerPrompt` 越大，微調速度越慢，但能增加模型探索的回應多樣性。
  - **預設值：** `16`

乘積 `batchSize * samplesPerPrompt` 須遵守各模態專屬的限制：

| 模態 | `batchSize * samplesPerPrompt` 的限制 |
|---|---|
| 文字 | 必須能被 16 整除，且小於或等於 8,192 |
| 多模態（圖片、音訊或影片） | 必須能被 16 整除，且小於或等於 1,024 |

### `evaluateInterval`

微調期間評估模型的頻率。間隔以**步數**計，而非訓練週期。

### `checkpointInterval`

將模型的微調進度儲存為檢查點的頻率，供復原或日後使用。間隔以**步數**計，而非訓練週期。

- **建議：** 設定 `checkpointInterval = evaluateInterval * N`，其中 `N` 為正整數。

### `maxOutputTokens`

已微調模型的輸出生成長度上限。

- **預設值與上限：** `32,768`

### `adapterSize`

LoRA 轉接器大小。轉接器越大，複雜工作的學習能力越強，但代價是額外的訓練時間與記憶體。

- **預設值：** `ADAPTER_SIZE_SIXTEEN`

## 後續步驟

- [準備微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)。
- 為微調工作[定義獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- [監控工作狀態與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
- 依照 [Google Cloud 主控台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，建立你的第一個強化學習微調工作。
