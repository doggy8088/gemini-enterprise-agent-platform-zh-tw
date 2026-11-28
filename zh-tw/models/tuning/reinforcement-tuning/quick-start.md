---
title: "快速入門"
original_title: "Quick start"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start"
lastmod: "2026-11-20T00:25:16+00:00"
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

本頁將逐步引導你使用 Agent Platform API，完成 Gemini 模型強化學習微調的端到端工作流程：建立微調工作、檢查其狀態、擷取已微調模型的端點，以及對該端點執行推論。
如要在 Google Cloud 主控台中完成這些工作，請參閱
[Google Cloud 主控台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)。

開始之前，請先參閱
[關於強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)，
了解這項功能、支援的模型與支援的區域總覽。

## 建立強化學習微調工作

強化學習微調工作是透過向 [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/create.md.txt) 端點傳送 `POST`
請求來建立。如需完整的請求結構描述與所有可設定的欄位，請參閱
[強化學習微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job.md.txt)
頁面。

本頁範例使用 `us-central1` 作為微調區域。產生的已微調模型會由 `us` 多區域端點提供服務。如需支援的微調與服務區域完整清單，請參閱
[支援的模型與區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt#supported-models-and-regions)
一節。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs" \
  -d \
  $'{
    "tunedModelDisplayName": "dai-image-test",
    "baseModel": "gemini-3.5-flash",
    "reinforcementTuningSpec": {
      "trainingDatasetUri": "gs://path/to/my/training_dataset.jsonl",
      "validationDatasetUri": "gs://path/to/my/eval_dataset.jsonl",
      "hyperParameters": {
        "epochCount":15,
        "learningRateMultiplier":1.0,
        "samplesPerPrompt":16,
        "adapterSize":"ADAPTER_SIZE_SIXTEEN",
        "maxOutputTokens":32768,
        "batchSize":32,
        "evaluateInterval":5,
        "checkpointInterval":5,
        "thinkingLevel":"HIGH"
      },
      "singleRewardConfig": {
        "rewardName": "my_reward_function_name",
        "parseResponseConfig": {"parseType":"IDENTITY"},
        "cloudRunRewardScorer": {
          "cloudRunUri":"https://my.cloud.run.uri"
        }
      }
    }
  }'
```

請替換下列內容：

- `<var>PROJECT_ID</var>`：你的 Google Cloud 專案 ID。

> [!NOTE]
> **注意：** 強化學習微調僅支援 `v1beta1` API 版本。

## 檢查強化學習微調工作狀態

你可以在 Google Cloud 主控台的
[**Models \> Tuning**](https://console.cloud.google.com/agent-platform/tuning)
頁面，監控執行中的強化學習微調工作的進度、效能與品質。每個微調工作都有專屬的監控檢視畫面，呈現底層的微調狀態，並以圖表顯示訓練與評估獎勵、生成長度及其他微調指標。如需發出指標的完整清單與解讀方式，請參閱
[指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)
頁面。

### 訓練時間

訓練時間會受下列因素影響：

- **訓練與驗證資料集大小。** 詳情請參閱[微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)頁面。
- **超參數**，包括 `samplesPerPrompt`、批次大小、訓練週期數與學習率乘數。詳情請參閱[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)頁面。

視你的設定而定，Gemini 強化學習微調工作可能需要數小時到數天才能完成。

## 取得已微調模型的端點

微調工作達到 `JOB_STATE_SUCCEEDED` 後，發出 [`tuningJobs.get`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs/get.md.txt) 請求，並讀取回應的
`tunedModel.endpoint` 欄位，即可擷取已部署的已微調模型端點。

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  "https://us-central1-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us-central1/tuningJobs/TUNING_JOB_ID"
```

請替換下列內容：

- `<var>PROJECT_ID</var>`：你的 Google Cloud 專案 ID。
- `<var>TUNING_JOB_ID</var>`：微調工作的 ID。

回應範例（節錄）：

```json
{
  "name": "projects/{PROJECT_ID}/locations/us-central1/tuningJobs/{TUNING_JOB_ID}",
  "tunedModelDisplayName": "my-rl-tuned-model",
  "state": "JOB_STATE_SUCCEEDED",
  "tunedModel": {
    "model": "projects/{PROJECT_ID}/locations/us-central1/models/{MODEL_ID}",
    "endpoint": "projects/{PROJECT_ID}/locations/us/endpoints/{ENDPOINT_ID}"
  },
  "reinforcementTuningSpec": { ... }
}
```

微調工作成功後，回應中會顯示最後一個檢查點的 `endpoint`。

## 在已微調模型端點上執行推論

已微調模型透過傳回端點上的標準 `generateContent` API 提供預測服務。如果微調工作在 `us-central1` 執行，已微調模型會由 `us` 多區域端點提供服務。

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.us.rep.googleapis.com/v1beta1/projects/PROJECT_ID/locations/us/endpoints/ENDPOINT_ID:generateContent" \
  -d \
  $'{
    "contents": [
      {
        "role": "user",
        "parts": [
          { "text": "Why is the sky blue?" }
        ]
      }
    ]
  }'
```

請替換下列內容：

- `<var>PROJECT_ID</var>`：你的 Google Cloud 專案 ID。
- `<var>ENDPOINT_ID</var>`：在 `GetTuningJob` 回應的 `tunedModel.endpoint` 欄位中傳回的端點 ID。

## 後續步驟

- 進一步了解[強化學習微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job.md.txt)。
- 探索支援的[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- 設定強化學習的[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
- 了解如何追蹤[指標與監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
- 試用 [Google Cloud 主控台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)，使用 Google Cloud 主控台建立微調工作。
