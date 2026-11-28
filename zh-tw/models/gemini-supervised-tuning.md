---
title: "Gemini 監督式微調"
original_title: "Gemini Supervised Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning"
lastmod: "2026-06-02T17:22:34+00:00"
---

> [!NOTE]
> 如要查看監督式微調的範例，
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

當你有定義明確的工作、且有標記資料可用時，監督式微調是很好的選擇。它對領域特定的應用特別有效，這類應用的語言或內容與大型模型最初訓練所用的資料有顯著差異。你可以微調
[文字](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/text_tune)、
[圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/image_tune)、
[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/audio_tune)、
[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/video_tune)與[文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune_gemini/doc_tune)等資料類型。你也可以建立
以 Gemini 為基礎的應用程式與代理，讓它們能與即時資訊及服務互動，例如資料庫、客戶關係管理系統與文件儲存庫。

監督式微調以標記資料集調整模型行為。這個流程會調整模型的權重，將其預測與實際標籤之間的差異降到最低。例如，它能改善模型在下列類型工作上的效能：

- 分類
- 摘要
- 抽取式問答
- 聊天

如要瞭解熱門的微調使用案例，請查看部落格文章 [Hundreds
of organizations are fine-tuning Gemini models. Here's their favorite
use
cases](https://cloud.google.com/transform/top-five-gen-ai-tuning-use-cases-gemini-hundreds-of-orgs)。

如要瞭解詳情，請參閱 [When to use supervised fine-tuning for
Gemini](https://cloud.google.com/blog/products/ai-machine-learning/supervised-fine-tuning-for-gemini-llm?e=48754805)。

## 支援的模型

下列 Gemini 模型支援監督式微調：

#### 點按展開支援的模型

- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite)
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite)

對於支援[思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking)的模型，請將
思考預算（Gemini 2.5 與更早的模型）或思考層級
（Gemini 3 與更新的模型）設為該設定允許的最小值。
這能改善微調工作的效能並降低成本。在監督式
微調期間，模型會從訓練資料中學習，並省略思考
流程。因此，微調後的模型不需要思考預算，也能有效執行微調工作。

## 限制

監督式微調不是涵蓋服務（Covered Service），且被排除在任何服務水準協議的 SLO 之外。

下表顯示監督式微調資料集的限制：

### Gemini 3.1 Flash-Lite

| 規格 | 值 |
|---|---|
| 每個訓練範例的輸入與輸出 token 上限 | 131,072 |
| 輸入與輸出服務 token 上限 | 與基礎 Gemini 模型相同 |
| 驗證資料集中的範例數量上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| 訓練資料集檔案大小上限 | JSONL 為 1GB |
| 訓練資料集大小上限 | 10M 個純文字範例或 300K 個多模態範例 |
| Adapter 大小 | 支援的值為 1、2、4、8 與 16 |
| 支援的模型微調端點 | `us-central1` 與 `europe-west4` |
| 支援的微調模型服務端點 | 僅 `us` 與 `eu` 多區域端點 |
| CMEK 支援 | 不支援 |

### Gemini 2.5 Flash
Gemini 2.5 Flash-Lite

| 規格 | 值 |
|---|---|
| 每個訓練範例的輸入與輸出 token 上限 | 131,072 |
| 輸入與輸出服務 token 上限 | 與基礎 Gemini 模型相同 |
| 驗證資料集中的範例數量上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| 訓練資料集檔案大小上限 | JSONL 為 1GB |
| 訓練資料集大小上限 | 10M 個純文字範例或 300K 個多模態範例 |
| Adapter 大小 | 支援的值為 1、2、4、8 與 16 |

### Gemini 2.5 Pro

| 規格 | 值 |
|---|---|
| 輸入與輸出訓練 token 上限 | 131,072 |
| 輸入與輸出服務 token 上限 | 與基礎 Gemini 模型相同 |
| 驗證資料集大小上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| 訓練資料集檔案大小上限 | JSONL 為 1GB |
| 訓練資料集大小上限 | 10M 個純文字範例或 300K 個多模態範例 |
| Adapter 大小 | 支援的值為 1、2、4 與 8 |

### Gemini 2.0 Flash
Gemini 2.0 Flash-Lite

| 規格 | 值 |
|---|---|
| 輸入與輸出訓練 token 上限 | 131,072 |
| 輸入與輸出服務 token 上限 | 與基礎 Gemini 模型相同 |
| 驗證資料集大小上限 | 5000 個範例；若驗證範例超過 1000 個，則為訓練範例數量的 30% |
| 訓練資料集檔案大小上限 | JSONL 為 1GB |
| 訓練資料集大小上限 | 10M 個純文字範例或 300K 個多模態範例 |
| Adapter 大小 | 支援的值為 1、2、4 與 8 |

## 已知問題

- 對微調後的 Gemini 模型提出推論請求時套用[受控生成](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output)，可能因微調與推論期間的資料不一致而導致模型品質下降。微調期間不會套用受控生成，因此微調後的模型在推論時無法妥善處理受控生成。監督式微調能有效自訂模型以產生結構化輸出。因此，對微調後的模型提出推論請求時，不需要套用受控生成。

## 使用監督式微調的使用案例

當預期輸出或工作能在提示詞中清楚、簡潔地定義，且提示詞能穩定產生預期輸出時，基礎模型就能有良好表現。如果你想讓模型學習某種小眾或特定的事物、偏離一般模式，那麼你可能會想考慮微調該模型。例如，你可以使用模型微調教導模型下列事項：

- 產生輸出的特定結構或格式。
- 特定行為，例如何時提供簡潔或詳盡的輸出。
- 針對特定類型輸入的特定自訂輸出。

下列範例是僅靠提示詞指示難以捕捉的使用案例：

- **分類**：預期回覆是特定的字詞或片語。

  |---|
  | **Prompt:** Classify the following text into one of the following classes: \[business, entertainment\]. Text: Diversify your investment portfolio **Response:** business |

  微調模型有助於防止模型產生冗長的回覆。
- **摘要**：摘要遵循特定格式。例如，你可能需要在聊天摘要中移除個人識別資訊（PII）。

  |---|
  | **Prompt:** Summarize: Jessica: That sounds great! See you in Times Square! Alexander: See you at 10! **Response:** #Person1 and #Person2 agree to meet at Times Square at 10:00 AM. |

  這種將說話者姓名替換為 `#Person1` 與
  `#Person2` 的格式很難描述，基礎模型也可能不會自然產生這樣的回覆。
- **抽取式問答**：問題是關於某段上下文，答案是上下文的子字串。

  |---|
  | **Prompt:** Context: There is evidence that there have been significant changes in Amazon rainforest vegetation over the last 21,000 years through the Last Glacial Maximum (LGM) and subsequent deglaciation. Question: What does LGM stand for? **Response:** Last Glacial Maximum |

  回覆「Last Glacial Maximum」是上下文中的特定片語。
- **聊天**：你需要自訂模型回覆，使其遵循某種人設、角色或人物。

  |---|
  | **Prompt:** User: What's the weather like today? **Response:** Assistant: As the virtual shopkeeper of Example Organization, I can only help you with the purchases and shipping. |

在下列情況下，你也可以微調模型：

- 提示詞無法夠穩定地產生預期結果。
- 工作太複雜，無法在提示詞中定義。例如，你想讓模型對某種難以用提示詞表達的行為進行行為複製。
- 你對某項工作有複雜的直覺，難以在提示詞中形式化。
- 你想移除少樣本範例，以縮短上下文長度。

## 設定微調工作區域

使用者資料（例如轉換後的資料集與微調後的模型）會儲存在微調工作區域中。微調期間，運算可能會卸載到其他 `US` 或
`EU` 區域，以使用可用的加速器。卸載過程對使用者是透明的。

- 如果你使用 Vertex AI SDK，你可以在初始化時指定區域。例如：

      import https://docs.cloud.google.com/python/docs/reference/vertexai/latest
      https://docs.cloud.google.com/python/docs/reference/vertexai/latest.init(project='myproject', location='us-central1')

- 如果你透過使用
  [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create)
  方法傳送 POST 請求來建立監督式微調工作，那麼你會使用 URL 指定微調工作執行的區域。例如，在下列 URL 中，你可以將兩個 <var translate="no">`TUNING_JOB_REGION`</var> 都替換為工作執行的區域，來指定區域。

       https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs

- 如果你使用 [Google Cloud 控制台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#create_a_text_model_supervised_tuning_job)，
  你可以在 **Model details** 頁面的 **Region**
  下拉式欄位中選取區域名稱。這與你選取基礎模型與微調模型名稱的是同一頁。

## 評估微調後的模型

你可以用下列方式評估微調後的模型：

- **微調與驗證指標**：在微調工作完成後，使用[微調與驗證指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#tuning-metrics)[評估微調後的模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#evaluate_the_tuned_model)。

- **與 Gen AI 評估服務整合的評估**（Preview）：[設定微調工作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-supervised-tuning#create_a_text_model_supervised_tuning_job)，在微調期間使用 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)自動執行評估。與 Gen AI 評估服務的微調整合支援下列介面、模型與區域：

  - **支援的介面**：Google Gen AI SDK 與 REST API。

  - **支援的模型**：`gemini-2.5-pro`、`gemini-2.5-flash` 與 `gemini-2.5-flash-lite`。

  - **支援的區域**：如需支援區域清單，請參閱[支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview#supported-regions)。

## 配額

配額會限制同時執行的微調工作數量。每個專案都有預設配額，至少可執行一個微調工作。這是全域配額，在所有可用區域與支援的模型之間共用。如果你想同時執行更多工作，你需要為 `Global concurrent tuning jobs` [申請額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

如果你設定 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview)在微調期間自動執行評估，請參閱 [Gen AI 評估服務配額](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#eval-quotas)。

## 定價

Gemini 監督式微調的定價
可在此查看：[Gemini Enterprise Agent Platform 定價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/pricing)。

訓練 token 數的計算方式為：訓練資料集中的 token 數乘以 epoch 數。微調後，微調模型的推論（預測請求）費用仍會適用。每個 Gemini 穩定版本的推論定價都相同。
如要瞭解詳情，請參閱
[可用的 Gemini 穩定模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#stable-versions-available)。

如果你設定 Gen AI 評估服務在微調期間自動執行，評估會以批次預測工作的形式收費。如要瞭解詳情，請參閱[定價](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices)。

## 後續步驟

- 瞭解[監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning)。
- 瞭解[部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview#deploy_a_tuned_model)。
