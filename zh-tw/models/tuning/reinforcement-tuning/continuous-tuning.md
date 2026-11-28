---
title: "持續微調"
original_title: "Continuous tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning"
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

持續微調讓你透過增加更多訓練週期或訓練範例，繼續微調已微調的模型或模型檢查點。使用已微調的模型或檢查點作為基礎模型，能讓微調實驗更有效率。

你可以將持續微調用於以下目的：

- 當現有的已微調模型欠配適時，使用更多資料進行微調。
- 提升效能，或讓模型隨新資料保持最新狀態。
- 進一步客製化現有的已微調模型。

## 支援的持續微調模式

支援以下持續微調模式：

- 監督式微調 → 強化學習微調
- 強化學習微調 → 強化學習微調

## 設定持續微調

你可以在 Google Cloud 主控台或使用 REST API 設定持續微調工作。

### 主控台

如要在 Google Cloud 主控台設定持續微調工作：

1. 在 Google Cloud 主控台中，前往 **Models \> Tuning**
   頁面。

   [前往 **Tuning**](https://console.cloud.google.com/agent-platform/tuning)
2. 按一下 **Create tuned model**。
3. 在 **Tuning method** 下，選取 **Reinforcement learning fine
   tuning**。
4. 在 **Base model** 區段中，選取 **Tune a pre-tuned
   model**。
5. 按一下 **Select model**，選擇先前微調的模型，並選取要繼續微調的版本或檢查點。
6. 繼續完成其餘步驟，設定獎勵函式、訓練資料集與超參數。詳情請參閱 [Google Cloud 主控台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)。

### REST

如要以程式化方式設定持續微調工作，請在請求主體中加入
`preTunedModel` 區塊，指向先前微調的模型（以及選擇性的特定檢查點）。請求的其餘部分與新的強化學習微調工作使用相同的結構描述。

```json
{
  "description": "DESCRIPTION",
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAY_NAME",
  "reinforcementTuningSpec": {
    "trainingDatasetUri": "TRAINING_DATASET",
    "validationDatasetUri": "VALIDATION_DATASET",
    "hyperParameters": HYPERPARAMETERS,
    "singleRewardConfig": REWARD_CONFIG
  },
  "preTunedModel": {
    "tunedModelName": "projects/PROJECT_ID/locations/LOCATION_ID/models/PRETUNED_MODEL_ID",
    "checkpointId": "CHECKPOINT_ID"
  }
}
```

請替換下列內容：

- `DESCRIPTION`：微調工作的說明。選填。
- `TUNED_MODEL_DISPLAY_NAME`：已微調模型的顯示名稱。
- `TRAINING_DATASET`：訓練資料集 JSONL 檔案的 Cloud Storage URI。
- `VALIDATION_DATASET`：驗證資料集 JSONL 檔案的 Cloud Storage URI。選填。
- `HYPERPARAMETERS`：持續微調工作的超參數設定。詳情請參閱[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)頁面。
- `REWARD_CONFIG`：獎勵設定。詳情請參閱[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)頁面。
- `PROJECT_ID`：你的 Google Cloud 專案 ID。
- `LOCATION_ID`：位置 ID。
- `PRETUNED_MODEL_ID`：要繼續微調的先前已微調模型的模型 ID。
- `CHECKPOINT_ID`：先前已微調模型之特定檢查點的 ID。選填；若省略，將使用預先微調模型的最新檢查點。

## 後續步驟

- 為持續微調工作[準備微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)。
- 為持續微調工作[設定超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)與[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- 在持續微調執行期間[監控工作狀態與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
