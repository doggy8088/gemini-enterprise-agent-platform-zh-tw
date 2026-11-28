---
title: "微調資料集"
original_title: "Tuning Dataset"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset"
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

強化學習微調工作由一個訓練資料集與一個選用的驗證資料集驅動。每個資料集都是儲存在
Cloud Storage 中的 JSONL 檔案，其中每一行是一個微調範例。

本頁說明資料集結構描述、如何使用 `references` 欄位進行獎勵計算，以及服務所強制執行的各模態資料集限制。

## Dataset schema

JSONL 資料集檔案的每一行都遵循下列結構描述：

```json
{
  "systemInstruction": {
    "role": string,
    "parts": [
      {
        "text": string
      }
    ]
  },
  "contents": [
    {
      "role": string,
      "parts": [
        {
          // Union field data: text or fileData.
          "text": string,
          "fileData": {
            "mimeType": string,
            "fileUri": string
          }
        }
      ]
    }
  ],
  "references": {
    string: string,
    ...
  }
}
```

`contents` 與 `systemInstruction` 欄位使用的結構描述與 Gemini Enterprise Agent Platform
[`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent.md.txt)
API 相同。`systemInstruction` 僅接受文字。`contents` 可包含文字或檔案資料（圖片、音訊或影片），但須受
[資料集限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt#dataset-limits)的規範。

### The `references` field

`references` 欄位是強化學習微調專屬的欄位。它儲存你的獎勵函式為模型回應評分所需的任何中繼資料。它接受字串對字串的字典。

例如，一個將模型答案與已知標準答案比對的字串比對獎勵，可能會使用如下的資料集行：

```json
{
  "systemInstruction": {
    "role": "system",
    "parts": [{ "text": "You are a helpful math tutor." }]
  },
  "contents": [
    {
      "role": "user",
      "parts": [{ "text": "What is 17 * 23? Put your final answer in $\\text{your answer}$." }]
    }
  ],
  "references": {
    "ground_truth_answer": "391"
  }
}
```

你的獎勵函式可以讀取 `references["ground_truth_answer"]`，並將其與模型產生的值比對。如需了解每種獎勵類型如何使用
`references`，請參閱
[Reward functions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)
頁面。

## Dataset limits

下列限制適用於強化學習微調資料集：

| Specification | Value |
|---|---|
| Maximum number of examples in a training dataset | 5,000 |
| Maximum number of examples in a validation dataset | 30% of the number of training examples if there are more than 1,000 validation examples |
| Maximum dataset file size | 1 GB |
| Maximum input tokens per example | 32,768 |
| Maximum output tokens per example (including thinking tokens) | 32,768 |

### Multimodal limits

當你的資料集包含圖片、音訊或影片資料時，下列各模態限制適用：

### Audio

| Specification | Value |
|---|---|
| Maximum number of audio files per prompt | 15 |
| Maximum total audio length per example (across all files) | 10 minutes |
| Maximum audio file size | 100 MB |

### Video

| Specification | Value |
|---|---|
| Supported models | Gemini 3.5 Flash only |
| Maximum number of video files per prompt | 10 |
| Maximum total video length per example (across all files) | 5 minutes |
| Maximum video file size | 20 MB |

### Image

| Specification | Value |
|---|---|
| Maximum number of images per prompt | 15 |
| Maximum image file size | 20 MB |

## What's next

- 為你的微調工作[設定超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)。
- [定義獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- [監控工作狀態與指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/job-status-metrics-monitoring.md.txt)。
- 依照 [Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt) 或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，建立你的第一個強化學習微調工作。
