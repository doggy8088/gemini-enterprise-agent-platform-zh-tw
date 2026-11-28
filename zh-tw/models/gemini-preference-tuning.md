---
title: "Gemini 偏好微調"
original_title: "Gemini Preference Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-preference-tuning"
lastmod: "2026-06-01T20:08:48+00:00"
---

> [!NOTE]
> 如要查看偏好微調的範例，
> 請在下列任一環境中執行「Get Started with Gemini Preference Optimization」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fdpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/dpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)

Gemini Enterprise Agent Platform 偏好微調讓你使用人類回饋資料微調你的 Gemini 模型。

偏好微調讓模型能從主觀的使用者偏好中學習，這類偏好難以用特定標籤定義，也難以僅靠監督式微調達成。

偏好微調的輸入資料集包含多個範例，每個範例由一個提示詞與一對回覆組成，指出哪一個是偏好的回覆、哪一個是不偏好的回覆。模型會學習以較高機率產生偏好的回覆、以較低機率產生不偏好的回覆。

如要瞭解如何準備資料集，請參閱
[為 Gemini 模型準備偏好微調資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-preference-tuning-prepare)。

## 支援的模型

下列 Gemini 模型支援偏好微調：

#### 點按展開支援的模型

- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite)

## 限制

| 規格 | 值 |
|---|---|
| 模態 | 文字 |
| 訓練資料集的檔案大小 | 1GB |
| 每個訓練範例的輸入與輸出 token 上限 | 131,072 |
| 輸入與輸出服務 token 上限 | 與基礎 Gemini 模型相同 |
| 訓練資料集中的訓練範例數量上限 | 10M 個純文字訓練範例 |
| 驗證資料集大小上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| Adapter 大小 | 支援的值為 1、2、4、8 與 16 |

## 最佳實務

在對模型套用偏好最佳化演算法之前，我們強烈建議你先做下列事項：

1. 使用偏好回覆資料，透過[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning-prepare)微調模型。這能教導模型在推論時產生偏好的回覆。
2. 從步驟 1 產生的檢查點[繼續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-continuous-tuning)，改用偏好微調。這能教導模型拉大偏好回覆與不偏好回覆之間的可能性差距。

建立監督式微調資料集時，使用偏好資料集中的提示詞與被接受的回覆配對，作為監督式微調資料集的提示詞與目標。通常監督式微調一到兩個 epoch 就已足夠，不過這會依資料集大小，以及你的訓練資料集一開始與 Gemini 模型的契合程度而有所不同。

如要使用監督式微調來微調模型，請按照
[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning)中的步驟操作。

## 配額

配額會限制同時執行的微調工作數量。每個專案都有預設配額，至少可執行一個微調工作。這是全域配額，在所有可用區域與支援的模型之間共用。如果你想同時執行更多工作，你需要為
`Global concurrent tuning jobs` [申請額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

## 定價

Gemini 偏好微調的定價
可在此查看：[Gemini Enterprise Agent Platform 定價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/pricing#model-tuning)。

基於定價目的，每個微調範例的 token 數計算方式為：提示詞中的 token 數乘以 2，再加上完成 token 數。

## 後續步驟

- 準備[偏好微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-preference-tuning-prepare)。
- [瞭解如何部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview#deploy_a_tuned_model)。
