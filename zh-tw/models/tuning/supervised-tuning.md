---
title: "監督式微調"
original_title: "Supervised Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning"
lastmod: "2026-12-04T19:57:42+00:00"
---

> [!NOTE]
> 如需查看監督式微調的範例，
> 請在下列任一環境中執行「Supervised Fine Tuning with Gemini 2.0 Flash for Article Summarization」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Ftuning%2Fsft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/tuning/sft_gemini_summarization.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/sft_gemini_summarization.ipynb)

當你有定義明確的任務與可用的已標記資料時，監督式微調是個好選擇。它對領域專屬應用特別有效，這類應用的語言或內容與大型模型最初訓練所用的資料有顯著差異。你可以微調
[文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/text.md.txt)、
[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/image.md.txt)、
[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/audio.md.txt)、
[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/video.md.txt)與 [文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/document.md.txt) 資料類型。你也可以建立能與即時資訊及資料庫、客戶關係管理系統、文件存放庫等服務互動的 Gemini 應用程式與代理程式。

監督式微調以已標記資料集調整模型行為。此程序會調整模型的權重，將其預測與實際標籤之間的差異降到最低。例如，它可以提升模型在下列類型任務上的表現：

- Classification
- Summarization
- Extractive question answering
- Chat

如需了解熱門微調使用案例的討論，請參閱部落格文章 [Hundreds
of organizations are fine-tuning Gemini models. Here's their favorite
use
cases](https://cloud.google.com/transform/top-five-gen-ai-tuning-use-cases-gemini-hundreds-of-orgs)。

如需進一步了解，請參閱 [When to use supervised fine-tuning for
Gemini](https://cloud.google.com/blog/products/ai-machine-learning/supervised-fine-tuning-for-gemini-llm?e=48754805)。

## Supported models

下列 Gemini 模型支援監督式微調：

#### Click to expand supported models

- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

> [!IMPORTANT]
> **重要：** 對於支援[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)的模型，請將思考預算設為 `0`（Gemini 2.5 與更早的模型）、將思考等級設為 `LOW`（Gemini 3.8 Flash），或將思考等級設為 `MINIMAL`（其他 Gemini 3 模型）。這可以提升微調任務的效能並降低成本。在監督式微調期間，模型會適應訓練資料，並省略思考過程。因此，微調過的模型只需很少甚至不需思考預算，就能有效執行微調任務。如要以 `HIGH` 思考等級微調多步驟推理能力，請使用[強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)。

## Limitations

監督式微調不是 Covered Service，且不在任何服務等級協議的 SLO 涵蓋範圍內。

> [!NOTE]
> **注意：** 全域區域不支援客戶管理的加密金鑰（CMEK），也不支援資料駐留區（DRZ）。由於 Cloud Storage 不提供全域值區位置，全域模型的微調模型產物（adapter）會儲存在 US 區域。

下表顯示監督式微調資料集的限制：

### Gemini 3.8 Flash

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 3.5 Flash
Gemini 3.5 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 3.1 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Gemini 2.5 Flash
Gemini 2.5 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |

### Gemini 2.5 Pro

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, and 8 |

## Known issues

- 對微調過的 Gemini 模型提交推論請求時套用[受控生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)，可能會因微調與推論期間的資料不一致而導致模型品質下降。微調期間不會套用受控生成，因此微調過的模型在推論時無法妥善處理受控生成。監督式微調能有效自訂模型以生成結構化輸出。因此，對微調過的模型發出推論請求時，你不需要套用受控生成。

## Use cases for using supervised fine-tuning

當預期輸出或任務能在提示詞中清楚簡潔地定義，且提示詞能穩定產生預期輸出時，基礎模型就能有良好表現。如果你想讓模型學習偏離一般模式的利基或特定事物，則可以考慮微調該模型。例如，你可以使用模型微調來教導模型下列事項：

- 生成輸出的特定結構或格式。
- 特定行為，例如何時提供簡潔或詳盡的輸出。
- 針對特定類型輸入的特定自訂輸出。

下列範例是僅靠提示詞指示難以實現的使用案例：

- **Classification**：預期回應是特定的字詞或片語。

  |---|
  | **Prompt:** Classify the following text into one of the following classes: \[business, entertainment\]. Text: Diversify your investment portfolio **Response:** business |

  微調模型有助於防止模型生成冗長的回應。
- **Summarization**：摘要遵循特定格式。例如，你可能需要在聊天摘要中移除個人識別資訊（PII）。

  |---|
  | **Prompt:** Summarize: Jessica: That sounds great! See you in Times Square! Alexander: See you at 10! **Response:** #Person1 and #Person2 agree to meet at Times Square at 10:00 AM. |

  將發言者姓名替換為 `#Person1` 與
  `#Person2` 的這種格式很難描述，基礎模型也未必會自然產生這樣的回應。
- **Extractive question answering**：問題是關於某段上下文，答案是該上下文的子字串。

  |---|
  | **Prompt:** Context: There is evidence that there have been significant changes in Amazon rainforest vegetation over the last 21,000 years through the Last Glacial Maximum (LGM) and subsequent deglaciation. Question: What does LGM stand for? **Response:** Last Glacial Maximum |

  回應「Last Glacial Maximum」是上下文中的一個特定片語。
- **Chat**：你需要自訂模型回應，使其遵循某個人設、角色或人物。

  |---|
  | **Prompt:** User: What's the weather like today? **Response:** Assistant: As the virtual shopkeeper of Example Organization, I can only help you with the purchases and shipping. |

你也可以在下列情況下微調模型：

- 提示詞無法夠穩定地產生預期結果。
- 任務太複雜，無法在提示詞中定義。例如，你想讓模型對某種難以用提示詞表達的行為進行行為複製。
- 你對某項任務有複雜的直覺，難以在提示詞中形式化。
- 你想移除少樣本範例，以縮短上下文長度。

## Configure a tuning job region

使用者資料（例如轉換後的資料集與微調過的模型）會儲存在微調工作區域中。微調期間，運算可能會卸載至其他 `US` 或
`EU` 區域，以使用可用的加速器。此卸載對使用者是透明的。

- 如果你使用 Google Gen AI SDK，可以透過設定
  `GOOGLE_CLOUD_LOCATION` 環境變數來指定區域。例如：

  ```bash
  export GOOGLE_CLOUD_PROJECT=PROJECT_ID
  export GOOGLE_CLOUD_LOCATION=us # Use us-central1 for Gemini 2.5 and earlier models
  export GOOGLE_GENAI_USE_ENTERPRISE=True
  ```
- 如果你使用
  [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
  方法送出 POST 請求來建立監督式微調工作，則使用 URL 來指定微調工作執行的區域。例如，在下列 URL 中，你可以將兩處 `TUNING_JOB_REGION` 都替換為工作執行的區域，藉此指定區域。

  ### Gemini 3 and later

  ```bash
  https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
  ```

  ### Gemini 2.5 and earlier

  ```bash
  https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
  ```
- 如果你使用 [Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)
  （僅限 Gemini 2.5 與更早的模型），你可以在 **Model details** 頁面的 **Region**
  下拉式欄位中選取區域名稱。你也是在這個頁面選取基礎模型與微調模型名稱。

## Evaluating tuned models

你可以用下列方式評估微調過的模型：

- **Tuning and validation metrics** ：在微調工作完成後，使用[微調與驗證指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#tuning-metrics)[評估微調過的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#evaluate-model)。

- **Integrated evaluation with Gen AI evaluation service** (Preview)：[設定微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)，在微調期間使用 [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) 自動執行評估。與 Gen AI evaluation service 的微調整合支援下列介面、模型與區域：

  - **Supported interfaces**：Google Gen AI SDK 與 REST API。

  - **Supported models** ：`gemini-2.5-pro`、`gemini-2.5-flash` 與 `gemini-2.5-flash-lite`。

  - **Supported regions** ：如需支援區域清單，請參閱 [Supported regions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#supported-regions)。

## Quota

配額會針對同時執行的微調工作數量強制執行。每個專案都附有預設配額，至少可執行一個微調工作。這是全域配額，由所有可用區域與支援的模型共用。如果你想同時執行更多工作，需要為 `Global concurrent tuning jobs` [申請額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

如果你設定 [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) 在微調期間自動執行評估，請參閱 [Gen AI evaluation service quotas](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#eval-quotas)。

## Pricing

Gemini 監督式微調的定價可在此處查看：[Gemini Enterprise Agent Platform pricing](https://cloud.google.com/model-garden/pricing#model-tuning)。

訓練 token 數的計算方式，是將訓練資料集中的 token 數乘以 epoch 數。微調之後，微調過模型的推論（預測請求）費用仍會適用。每個 Gemini 穩定版本的推論定價都相同。如需更多資訊，請參閱
[Available Gemini stable model versions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt#stable-versions-available)。

如果你設定 Gen AI evaluation service 在微調期間自動執行，評估會以批次預測工作的形式計費。如需更多資訊，請參閱 [Pricing](https://cloud.google.com/model-garden/pricing#prediction-prices)。

## What's next

- 了解如何[使用監督式微調來微調 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt)。
- 了解[強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning.md.txt)。
- 了解如何[部署微調過的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
