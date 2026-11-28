---
title: "強化學習微調"
original_title: "Reinforcement Tuning"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning"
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

強化學習是一種強大的技術，能調整大型語言模型（LLM），使其盡可能提高由使用者定義的獎勵函式所提供的回饋獎勵。模型會探索許多可能的答案，觀察每個答案的數值獎勵，並逐漸調整其行為，讓高獎勵的答案更常出現、低獎勵的答案更少出現。這種方法特別適合需要多步驟推理、複雜決策，或理解提示詞中細微差異的情境。

Gemini 的強化學習微調可讓你使用自己的提示詞與自行定義的獎勵函式來微調 Gemini。你可以用它提升 Gemini 模型在自身使用案例與代理工作流程中的推理能力與輸出品質。

## 運作方式

強化學習微調以迭代方式精進 LLM 的行為。在每一輪迭代中，模型會針對一組提示詞生成回應。這些回應接著會由使用者定義的獎勵函式評估，該函式會依據你的目標標準，量化生成輸出的品質。服務會運用這個獎勵訊號，透過強化學習演算法更新模型參數，鼓勵能帶來更高獎勵的行為。這種生成、評估與參數更新的迭代過程，會讓模型逐步適應你的特定使用案例。

下圖顯示強化學習微調的整體工作流程：
![強化學習微調回饋迴圈：模型從未標記的輸入中取樣輸出，獎勵函式（以函式為基礎、以 LLM 為基礎或自訂）為每個輸出評分，RL 微調步驟則透過政策梯度下降更新模型權重。此迴圈會產生微調後的 LLM 檢查點。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/images/reinforcement-tuning-overview.png) Gemini 模型的強化學習微調回饋迴圈。

## 主要功能

強化學習微調包含下列主要功能：

- **可自訂的獎勵函式：** 定義你自己的獎勵函式，針對各種自訂使用案例進行精確最佳化，讓模型行為符合特定目標。如需支援的獎勵類型詳情，請參閱[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)頁面。

- **用於高效率微調的轉接器：** 強化學習微調使用轉接器，能在重複使用現有服務基礎架構的同時，實現有效的調整。

- **多種思考層級：** 本服務支援在兩種思考層級下微調，分別是 `MINIMAL` 與 `HIGH`（動態思考），你可以選擇最符合最佳化目標與目標回應生成模式的方式。如需詳情，請參閱[超參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/hyperparameters.md.txt)頁面。

- **持續微調：** 加入額外的訓練範例或 epoch，進一步精進先前微調過的模型。以現有的微調模型或檢查點為基礎，能讓微調實驗流程更有效率。如需詳情，請參閱[持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning.md.txt)頁面。

- **多模態資料集：** 支援文字、圖片、影片（僅限 Gemini 3.5 Flash）與音訊資料模態。

## 何時使用強化學習微調

在最佳策略無法透過監督式學習輕易得知的情況下，強化學習微調是微調 LLM 的首選。這包括：目標是最佳化特定指標但沒有現成的真實標籤、與人類偏好的對齊至關重要（且存在評判方法），以及能從迭代改進與探索中受益的推理密集型任務。

以下列舉一些適合使用強化學習微調的情境：

- **複雜指令遵循：** 當模型需要遵循複雜指令，而「正確」輸出不是單一答案、而是需要一組檢查時。強化學習能調整模型，使其能應對這些複雜的指令集。

- **創意內容生成：** 適用於生成創意寫作、詩歌或高度專業化程式碼等難以定義客觀指標的任務。強化學習搭配設計良好的獎勵函式（可能涉及人類回饋或專家評估），能引導模型產出更有效、更具創新性的輸出。

- **推理任務：** 對於需要大量推理的任務，例如解文字謎題或數學問題，強化學習能激勵模型探索不同的推理序列，找出最能有效解決問題的模式。

## 支援的模型與區域

下列 Gemini 模型支援強化學習微調：

### Gemini 3.5 Flash

| 規格 | 值 |
|---|---|
| 支援的模型微調端點 | - `us-central1`: `us-central1-aiplatform.googleapis.com` - `europe-west4`: `europe-west4-aiplatform.googleapis.com` |
| 支援的微調模型服務端點 | - 在 `us-central1` 微調時，使用 `us` 多區域端點（`aiplatform.us.rep.googleapis.com`） - 在 `europe-west4` 微調時，使用 `eu` 多區域端點（`aiplatform.eu.rep.googleapis.com`） |
| API 版本 | 僅限 [`v1beta1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt) |

### Gemini 3.1 Flash-Lite

| 規格 | 值 |
|---|---|
| 支援的模型微調端點 | - `us-central1`: `us-central1-aiplatform.googleapis.com` - `europe-west4`: `europe-west4-aiplatform.googleapis.com` |
| 支援的微調模型服務端點 | - 在 `us-central1` 微調時，使用 `us` 多區域端點（`aiplatform.us.rep.googleapis.com`） - 在 `europe-west4` 微調時，使用 `eu` 多區域端點（`aiplatform.eu.rep.googleapis.com`） |
| API 版本 | 僅限 [`v1beta1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.tuningJobs.md.txt) |

## 支援的微調模態

強化學習微調在微調資料集中支援下列資料模態：

- 文字
- 音訊
- 圖片
- 影片（僅 Gemini 3.5 Flash 支援）

如需各模態的資料集限制（例如每個提示詞的檔案數量上限、檔案大小上限與總長度上限），請參閱[微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)頁面。

## 持續微調

你可以將先前微調工作的輸出作為新的強化學習微調工作的基礎。支援下列持續微調模式：

- 監督式微調 → 強化學習微調
- 強化學習微調 → 強化學習微調

如需設定詳情，請參閱[持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/continuous-tuning.md.txt)頁面。

## 提供微調後的模型服務

在基礎 Gemini 模型上成功完成強化學習微調工作後，系統會將以最後一個檢查點為基礎的微調模型部署到你專案中的端點。微調模型使用與基礎模型相同的服務端點策略。舉例來說，如果你在 `us-central1` 執行微調工作，微調模型會部署到 `us` 多區域端點（mREP）。

如要在 Google Cloud 控制台或使用 API 取得已部署的微調模型端點，並對其執行推論，請參閱 [Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)。

## 定價

### 微調定價

Gemini 的強化學習微調會在兩個階段生成 token：取樣階段與訓練階段。訓練階段生成的 token，會依照 [Gemini Enterprise Agent Platform 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)頁面中的「Model Tuning」一節收費。

### 推論定價

微調後，微調模型的推論（預測請求）費用仍會適用。對於 Gemini 3 與後續模型，微調模型端點的預測價格是基礎模型的 1.5 倍。如需更多資訊，請參閱[可用的 Gemini 穩定版模型版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt#stable-versions-available)。

如果你設定 Gen AI 評估服務在微調期間自動執行，評估會以批次預測工作的形式收費。如需更多資訊，請參閱 [Agent Platform 定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)頁面中的「Model Tuning」一節。

## 後續步驟

- 按照 [Google Cloud 控制台快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start-console.md.txt)或 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/quick-start.md.txt)，建立你的第一個強化學習微調工作。
- 瞭解如何準備[微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/tuning-dataset.md.txt)並設定[獎勵函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/reinforcement-tuning/reinforcement-tuning-job/reward-functions.md.txt)。
- 瞭解[部署微調後的 Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt#deploy-a-tuned-model)。
