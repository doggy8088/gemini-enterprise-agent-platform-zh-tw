---
title: "偏好微調"
original_title: "Preference Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning"
lastmod: "2026-11-24T18:09:42+00:00"
---

> [!NOTE]
> 如要查看偏好微調的範例，
> 請在下列任一環境中執行「Get Started with Gemini Preference Optimization」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fdpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/dpo_gemini_get_started.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)

Gemini Enterprise Agent Platform 偏好微調可讓你運用人類回饋資料來微調 Gemini 模型。

偏好微調讓模型能從難以用特定標籤定義、或僅靠監督式微調難以傳達的主觀使用者偏好中學習。

偏好微調的輸入資料集包含多個範例，每個範例由一個提示詞與一對回應組成，標明哪一個是偏好的、哪一個是不偏好的。模型會學會以較高機率生成偏好的回應，並以較低機率生成不偏好的回應。

如要瞭解如何準備資料集，請參閱[為 Gemini 模型準備偏好微調資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/prepare-data.md.txt)。

## 支援的模型

下列 Gemini 模型支援偏好微調：

#### 點擊展開支援的模型

- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 限制

| 規格 | 值 |
|---|---|
| 模態 | 文字 |
| 訓練資料集的檔案大小 | 1GB |
| 每個訓練範例的輸入與輸出 token 數量上限 | 131,072 |
| 服務時輸入與輸出 token 數量上限 | 與基礎 Gemini 模型相同 |
| 訓練資料集中的訓練範例數量上限 | 10M 個純文字訓練範例 |
| 驗證資料集大小上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| 轉接器大小 | 支援的值為 1、2、4、8 與 16 |

## 最佳做法

在將偏好最佳化演算法套用到模型之前，我們強烈建議你先完成下列事項：

1. 使用[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/prepare-data.md.txt)，以偏好回應資料微調模型。這能教導模型在推論時生成偏好的回應。
2. 從步驟 1 產生的檢查點[繼續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/continuous-tuning.md.txt)，改用偏好微調。這能教導模型拉大偏好回應與不偏好回應之間的可能性差距。

建立監督式微調資料集時，請將偏好資料集中的提示詞與被接受的回應配對，作為監督式微調資料集的提示詞與目標。通常監督式微調進行一到兩個 epoch 即已足夠，不過這會依資料集大小，以及訓練資料集一開始與 Gemini 模型的契合程度而有所不同。

如要使用監督式微調來微調模型，請按照[使用監督式微調微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)中的步驟操作。

## 配額

配額會套用在並行微調工作的數量上。每個專案都有預設配額，至少可執行一個微調工作。這是全域配額，由所有可用區域與支援的模型共用。如果你想並行執行更多工作，必須為 `Global concurrent tuning jobs` [申請額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

## 定價

Gemini 偏好微調的定價可在此查看：[Gemini Enterprise Agent Platform 定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#model-tuning)。

基於定價目的，每個微調範例的 token 數量計算方式為：提示詞中的 token 數量乘以 2，再加上完成內容的 token 數量。

## 後續步驟

- 準備[偏好微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/preference-tuning/prepare-data.md.txt)。
- [瞭解如何部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
