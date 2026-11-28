---
title: "工作狀態、指標與監控"
original_title: "Job Status Metrics Monitoring"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring"
lastmod: "2026-11-20T00:25:30+00:00"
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

本頁列出強化學習微調工作所輸出的指標，並說明如何查看工作狀態與結果。

## Metrics

下列指標會在每個訓練步驟（針對目前的訓練批次）以及每個評估間隔（針對整個驗證資料集）輸出。

### Reward metrics

會輸出下列獎勵指標：

- **`/train_mean_reward`**：目前訓練步驟中樣本批次的平均獎勵。
- **`/eval_mean_reward`**：整個驗證資料集的平均獎勵。

### Generation length metrics

會輸出下列生成長度指標：

- **`/train_generation_length`**：目前訓練步驟中樣本批次的平均生成長度，以 token 數計（包含思考 token 與非思考 token）。
- **`/eval_generation_length`**：整個驗證資料集的平均生成長度，以 token 數計（包含思考 token 與非思考 token）。
- **`/train_thinking_token_length`**：目前訓練步驟中樣本批次的平均思考 token 長度。
- **`/eval_thinking_token_length`**：整個驗證資料集的平均思考 token 長度。

### Reward latency metrics

會輸出下列獎勵延遲指標：

- **`/train_mean_reward_latency`**：目前訓練步驟中，針對樣本批次計算獎勵的平均延遲。
- **`/eval_mean_reward_latency`**：針對整個驗證資料集計算獎勵的平均延遲。
- **`/train_p95_reward_latency`**：目前訓練步驟中，針對樣本批次計算獎勵的 P95 延遲。
- **`/eval_p95_reward_latency`**：針對整個驗證資料集計算獎勵的 P95 延遲。

### Sampling latency metrics

會輸出下列取樣延遲指標：

- **`/train_mean_sampling_latency`**：目前訓練步驟中，針對樣本批次進行取樣的平均延遲。
- **`/eval_mean_sampling_latency`**：針對整個驗證資料集進行取樣的平均延遲。
- **`/train_p95_sampling_latency`**：目前訓練步驟中，針對樣本批次進行取樣的 P95 延遲。
- **`/eval_p95_sampling_latency`**：針對整個驗證資料集進行取樣的 P95 延遲。

### Batch composition metrics

會輸出下列批次組成指標：

- **`/learnable_prompt_ratio`**：目前訓練步驟的實際批次大小除以全部樣本數（包含被篩除的樣本）。僅限訓練指標。

### Per-reward metrics (for composite rewards)

對於複合獎勵，每個個別獎勵都會輸出自己的一組指標，前綴為 `${reward_name}`。獎勵名稱相同的指標會在監控 UI 中歸為一組，你可以將其摺疊或展開：

- **`${reward_name}/train_mean_reward`** ：`${reward_name}` 在目前訓練步驟樣本批次上的平均獎勵。
- **`${reward_name}/eval_mean_reward`** ：`${reward_name}` 在整個驗證資料集上的平均獎勵。
- **`${reward_name}/train_processing_time`** ：目前訓練步驟中，針對樣本批次計算 `${reward_name}` 獎勵的平均延遲。
- **`${reward_name}/eval_processing_time`** ：針對整個驗證資料集計算 `${reward_name}` 獎勵的平均延遲。
- **`${reward_name}/train_p95_processing_time`** ：目前訓練步驟中，針對樣本批次計算 `${reward_name}` 獎勵的 P95 延遲。
- **`${reward_name}/eval_p95_processing_time`** ：針對整個驗證資料集計算 `${reward_name}` 獎勵的 P95 延遲。
- **`${reward_name}/train_executing_code_failure_ratio`** ：目前訓練步驟中，針對樣本批次計算名為 `${reward_name}` 的 Code Execution 獎勵的平均失敗比例。僅限程式碼執行獎勵。
- **`${reward_name}/eval_executing_code_failure_ratio`** ：針對整個驗證資料集計算名為 `${reward_name}` 的 Code Execution 獎勵的平均失敗比例。僅限程式碼執行獎勵。
- **`${reward_name}/train_rpc_error_ratio`** ：目前訓練步驟中，針對樣本批次計算名為 `${reward_name}` 的獎勵的平均 RPC 失敗比例。適用於 Code execution、Autorater 與 Cloud Run 獎勵；不適用於字串比對。
- **`${reward_name}/eval_rpc_error_ratio`** ：針對整個驗證資料集計算名為 `${reward_name}` 的獎勵的平均 RPC 失敗比例。適用於 Code execution、Autorater 與 Cloud Run 獎勵；不適用於字串比對。
- **`${reward_name}/train_invalid_rpc_response_ratio`** ：目前訓練步驟中，名為 `${reward_name}` 的獎勵出現無效 RPC 回應的平均比例。適用於 Code execution、Autorater 與 Cloud Run 獎勵；不適用於字串比對。
- **`${reward_name}/eval_invalid_rpc_response_ratio`** ：針對整個驗證資料集，名為 `${reward_name}` 的獎勵出現無效 RPC 回應的平均比例。適用於 Code execution、Autorater 與 Cloud Run 獎勵；不適用於字串比對。
- **`${reward_name}/train_clipping_rewards_ratio`** ：目前訓練步驟中，`${reward_name}` 在樣本批次上的平均裁剪比例。獎勵會裁剪至 `[-1, 1]` 範圍。
- **`${reward_name}/eval_clipping_rewards_ratio`** ：`${reward_name}` 在整個驗證資料集上的平均裁剪比例。獎勵會裁剪至 `[-1, 1]` 範圍。

## View job status and results

你可以在 Google Cloud 控制台或使用 REST API 查看強化學習微調工作的狀態與結果。

### Console

前往 Google Cloud 控制台的 [**Models \> Tuning**](https://console.cloud.google.com/agent-platform/tuning)，並選取你的微調工作。工作詳細資料頁面提供三個分頁供監控與檢視：

- **Monitor tab** ：顯示即時微調進度，以及本頁所列訓練與評估指標的互動式圖表：
  - 使用固定置頂的 **Filter** 列（`Filter metrics by
    name`）或 **Show Category** 選取器，依指標名稱或類別篩選圖表。
  - 展開或摺疊一般微調指標與複合獎勵中個別獎勵函式的圖表群組。
  - 直接在指標圖表上檢視檢查點註記。
  - 使用 **Checkpoints** 表格及其欄位選取器，比較各已儲存檢查點的微調與獎勵指標、複製檢查點端點 ID，或按一下 **Test** 在 Agent Studio 中評估檢查點。
- **Dataset tab** ：檢視訓練與驗證資料集樣本、對話範例、`references` 欄位，以及資料集分布圖表。
- **Details tab** ：查看基礎模型、微調方法、超參數值與獎勵設定。在獎勵設定上按一下 **View
  details**，即可開啟側邊抽屜，顯示非預設的設定。

### REST

發出
[`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/get.md.txt)
請求，即可取得工作的狀態、`tunedModel`、錯誤詳細資料與中繼資料。

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/tuningJobs/TUNING_JOB_ID"
```

請替換下列值：

- `PROJECT_ID`：你的 Google Cloud 專案 ID。
- `TUNING_JOB_ID`：微調工作的 ID。
- `LOCATION_ID`：位置的 ID。

> [!NOTE]
> 強化學習微調僅支援 `v1beta1` API 版本。使用 `v1` API 會收到欄位填入不足的回應。

## Intermediate checkpoints

強化學習微調會依 `checkpointInterval` 超參數所設定的頻率產生中間檢查點。你可以在工作完成之前，獨立部署與評估這些檢查點。如需 `checkpointInterval` 超參數的詳細資訊，請參閱
[Hyperparameters](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt#checkpointinterval)
頁面。

## What's next

- 依照 [Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt) 或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，建立你的第一個強化學習微調工作。
- [定義獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- [設定超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
