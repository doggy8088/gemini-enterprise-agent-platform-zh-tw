---
title: "評估總覽"
original_title: "Evaluation Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> **注意：** Gemini Enterprise Agent Platform 為代理、預測型 AI 模型與生成式 AI 模型提供評估功能。本文件概述生成式 AI 模型的評估服務。如要瞭解代理評估，請參閱[代理評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation.md.txt)。如要瞭解如何評估預測型 AI 模型，請參閱 [Gemini Enterprise Agent Platform 中的模型評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction)。

Gen AI 評估服務提供企業級工具，能以客觀、數據導向的方式評估生成式 AI 模型。它支援並協助多種開發工作，例如模型遷移、提示詞編輯與微調。

## Gen AI 評估服務功能

Gen AI 評估服務的招牌功能是能使用*自適應評分準則（adaptive rubrics）*，也就是針對每個提示詞量身打造的一組通過或不通過測試。評估準則類似軟體開發中的單元測試，目標是提升模型在各種工作上的表現。

![Gen AI 評估服務功能](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/eval-results.png)

Gen AI 評估服務支援下列常見的評估方法：

- **自適應評分準則（建議）**：為資料集中的每個提示詞產生一組獨一無二的通過或不通過*評分準則*。

- **靜態評分準則**：對所有提示詞套用一組固定的評分標準。

- **以運算為基礎的指標**：在有基準真值（ground truth）可用時，使用 `ROUGE` 或 `BLEU` 等確定性演算法。

- **自訂函式**：以 Python 定義你自己的評估邏輯，滿足特殊需求。

> [!NOTE]
> 如要查看 Getting Started: Quick Gen AI Evaluation 的範例，
> 請在下列任一環境中執行「Getting Started: Quick Gen AI Evaluation」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fquick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb)

## 產生評估資料集

你可以透過下列方法建立評估資料集：

- **上傳檔案**，其中包含完整的提示詞執行個體；或提供提示詞範本，搭配一份變數值檔案，用來填入並完成提示詞。

- **直接從正式環境記錄取樣**，評估模型在真實使用情境下的表現。

- **使用合成資料產生**，為任何提示詞範本產生大量一致的範例。

## 支援的介面

你可以使用下列介面定義並執行評估：

- **Google Cloud 控制台**：一個[網頁使用者介面](https://console.cloud.google.com/agent-platform/evaluation)，提供引導式的端到端工作流程。你可以管理資料集、執行評估，並深入查看互動式報表與視覺化圖表。請參閱[使用控制台執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console.md.txt)。

- **Python SDK**：直接在 Colab 或 Jupyter 環境中以程式化方式執行評估，並呈現並排的模型比較。請參閱[使用 Agent Platform SDK 中的 GenAI Client 執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk.md.txt)

## 使用案例

Gen AI 評估服務讓你瞭解模型在你的特定工作上、依你的獨特標準表現如何，提供公開排行榜與一般基準測試無法得出的寶貴洞察。這支援了多項關鍵開發工作，包括：

- **模型遷移**：比較不同模型版本，瞭解行為差異，並據此微調你的提示詞與設定。

- **找出最佳模型**：在你的資料上對 Google 與第三方模型進行正面對決比較，建立效能基準，找出最適合你使用案例的模型。

- **改善提示詞**：運用評估結果引導你的自訂工作。重新執行評估能形成緊密的回饋循環，讓你立即獲得可量化的變更回饋。

- **模型微調**：對每次執行套用一致的評估標準，評估微調後模型的品質。

- **代理評估**：使用代理專屬指標（例如代理追蹤記錄與回覆品質）評估代理的效能。

> [!NOTE]
> 如要查看 Evaluating third-party models 的範例，
> 請在下列任一環境中執行「Evaluating third-party models with the Gen AI evaluation service」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluating_third_party_llms_vertex_ai_gen_ai_eval_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fevaluating_third_party_llms_vertex_ai_gen_ai_eval_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/evaluating_third_party_llms_vertex_ai_gen_ai_eval_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluating_third_party_llms_vertex_ai_gen_ai_eval_sdk.ipynb)

## 評估工作流程

完成一次評估通常需要經過下列步驟：

- **建立評估資料集**：彙整一份能反映你特定使用案例的提示詞執行個體資料集。如果你打算使用以運算為基礎的指標，可以加入參考答案（基準真值）。

- **定義評估指標**：選擇你想用來衡量模型效能的[指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt#metrics)。

- **產生模型回覆**：選擇一個或多個模型，為你的資料集產生回覆。**Agent Platform SDK** 支援任何可透過 `LiteLLM` 呼叫的模型，控制台則支援 Gemini 模型。

- **執行評估**：執行評估工作，依你選定的指標評量每個模型的回覆。

- **解讀結果**：查看彙總分數與個別回覆，分析模型效能。

## 評估指標

以下是與評估指標相關的核心概念：

- **評分準則（Rubrics）**：評量 LLM 模型或應用程式回覆的標準。

- **指標（Metrics）**：依評分準則衡量模型輸出的分數。

Gen AI 評估服務提供下列類別的指標：

- **以評分準則為基礎的指標**：將 LLM 納入評估工作流程，評量模型回覆的品質。以評分準則為基礎的評估適用於多種工作，尤其是寫作品質、安全性與指令遵循，這些通常難以用確定性演算法評估。

  - **自適應評分準則（建議）**：為每個提示詞動態產生評分準則，就像單元測試一樣。系統會用一組針對資料集中每個提示詞的獨特通過或不通過測試來評估回覆。評分準則讓評估與所要求的工作保持相關，目標是提供客觀、可解釋且一致的結果。

    自適應評分準則通常是開始評估最快的方式，能確保每次評估都與所評估的特定工作相關。
  - **靜態評分準則**：明確定義評分準則，且同一組準則適用於所有提示詞。系統會用同一組以數值評分為基礎的評估器來評估回覆，每個提示詞得到單一數值分數（例如 1-5）。當評估需要在非常特定的面向進行，或需要在所有提示詞之間使用完全相同的評分準則時，使用靜態評分準則。

- **以運算為基礎的指標**：使用確定性演算法評估回覆，通常會搭配基準真值。每個提示詞得到一個數值分數（例如 0.0-1.0）。適用於有基準真值可用、且能以確定性方法比對的情況。

- **自訂函式指標**（僅限 **Agent Platform SDK**）：透過 Python 函式定義你自己的指標。

### 自適應評分準則範例

每個提示詞的評估流程採用兩步驟系統：

1. **產生評分準則**：服務先分析你的提示詞，產生一份具體、可驗證的測試清單，也就是評分準則，好的回覆應該符合這些準則。

2. **驗證評分準則**：模型產生回覆後，服務會逐項以評分準則評量回覆，給出明確的 `Pass` 或 `Fail` 判定與理由。

最終結果是彙總的通過率，以及模型通過了哪些評分準則的詳細明細，讓你獲得可據以行動的洞察，用來診斷問題並衡量改善成效。

從高層次、主觀的分數轉向細粒度、客觀的測試結果，你就能採用評估驅動的開發循環，把軟體工程的最佳實務帶進建構生成式 AI 應用程式的流程。

以下範例展示為一組提示詞產生的自適應評分準則樣本：

**使用者提示詞**：`Write a four-sentence summary of the provided article about renewable energy, maintaining an optimistic tone.`

對這個提示詞，*產生評分準則*步驟可能會產生下列評分準則：

- **準則 1**：回覆是所提供文章的摘要。

- **準則 2**：回覆恰好包含四個句子。

- **準則 3**：回覆維持樂觀的語氣。

你的模型可能會產生下列回覆：`The article highlights significant growth in solar and wind power. These advancements are making clean energy more affordable. The future looks bright for renewables. However, the report also notes challenges with grid infrastructure.`

在*驗證評分準則*階段，Gen AI 評估服務會逐項以評分準則評量回覆：

- **準則 1**：回覆是所提供文章的摘要。

  - **判定**：`Pass`

  - **理由**：回覆準確摘要了文章的重點。

- **準則 2**：回覆恰好包含四個句子。

  - **判定**：`Pass`

  - **理由**：回覆由四個獨立的句子組成

- **準則 3**：回覆維持樂觀的語氣。

  - **判定**：`Fail`

  - **理由**：最後一個句子引入了負面觀點，削弱了樂觀的語氣。

這個回覆的最終通過率為 66.7%。如要比較兩個模型，你可以用同一組產生的測試評估它們的回覆，再比較整體通過率。

## 開始使用評估

你可以[使用控制台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console.md.txt)開始使用評估。

或者，下列程式碼示範如何使用 Agent Platform SDK 中的 GenAI Client 完成一次評估：

```python
from vertexai import Client
from vertexai import types
import pandas as pd

client = Client(project=PROJECT_ID, location=LOCATION)

# Create an evaluation dataset
prompts_df = pd.DataFrame({
    "prompt": [
        "Write a simple story about a dinosaur",
        "Generate a poem about Agent Platform",
    ],
})

# Get responses from one or multiple models
eval_dataset = client.evals.run_inference(model="gemini-2.5-flash", src=prompts_df)

# Define the evaluation metrics and run the evaluation job
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.RubricMetric.GENERAL_QUALITY]
)

# View the evaluation results
eval_result.show()
```

Gen AI 評估服務提供兩種 **Agent Platform SDK** 介面：

- **Agent Platform SDK 中的 GenAI Client**（建議）（Preview）

  `from vertexai import client`

  GenAI Client 是較新、建議使用的評估介面，透過統一的 Client 類別存取。它支援所有評估方法，專為包含模型比較、筆記本內視覺化，以及模型自訂洞察的工作流程而設計。
- **Agent Platform SDK 中的評估模組**（GA）

  `from vertexai.evaluation import EvalTask`

  評估模組是[較舊的介面](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-quickstart.md.txt)，為與既有工作流程的向後相容性而保留，但已不再積極開發。它透過 `EvalTask` 類別存取。這個方法支援標準的 LLM-as-a-judge 與以運算為基礎的指標，但不支援自適應評分準則等較新的評估方法。

> [!NOTE]
> 如要查看 Model migration with the Gen AI evaluation service 的範例，
> 請在下列任一環境中執行「Model migration with the Gen AI evaluation service」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/model_migration_with_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fevaluation%2Fmodel_migration_with_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/evaluation/model_migration_with_gen_ai_eval.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/model_migration_with_gen_ai_eval.ipynb)

## 支援的區域

Gen AI 評估服務支援下列區域：

- 愛荷華州（`us-central1`）

- 南卡羅來納州（`us-east1`）

- 北維吉尼亞州（`us-east4`）

- 俄亥俄州哥倫布（`us-east5`）

- 德州達拉斯（`us-south1`）

- 奧勒岡州（`us-west1`）

- 內華達州拉斯維加斯（`us-west4`）

- 波蘭華沙（`europe-central2`）

- 芬蘭（`europe-north1`）

- 西班牙馬德里（`europe-southwest1`）

- 比利時（`europe-west1`）

- 荷蘭（`europe-west4`）

- 義大利米蘭（`europe-west8`）

- 法國巴黎（`europe-west9`）

- 全球（`global`）

## 可用的筆記本

| 筆記本連結 | 說明 |
|---|---|
| [Getting Started: Quick Gen AI Evaluation](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/quick_start_gen_ai_eval.ipynb) | 介紹 Gen AI 評估服務。 |
| [Evaluating third-party models with the Gen AI evaluation service](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluating_third_party_llms_vertex_ai_gen_ai_eval_sdk.ipynb) | 示範如何使用 \*\*Agent Platform SDK\*\* 評估各種類型的第三方模型，包括透過 API 存取的模型（如 OpenAI、Anthropic）、Gemini Enterprise Agent Platform Model Garden 的模型即服務（MaaS），以及自備模型（BYOM）端點。 |
| [Model migration with the Gen AI evaluation service](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/model_migration_with_gen_ai_eval.ipynb) | 示範如何使用 Gen AI 評估服務的 \*\*Agent Platform SDK\*\* 比較兩個第一方模型（例如 Gemini 2.0 Flash 與 Gemini 2.5 Flash）。內容重點包括使用預先定義的自適應評分準則指標，以及評估結果如何引導提示詞最佳化。另涵蓋多候選評估、筆記本內視覺化與非同步批次評估等重要功能。 |
| [Evaluating text-to-image quality with the Gen AI evaluation service](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_images_with_predefined_gecko.ipynb) | 示範如何使用 Vertex AI SDK 的 Gen AI 評估服務，依文字提示詞評估產生圖片的品質。內容示範使用預先定義、以自適應評分準則為基礎的 [Gecko](https://arxiv.org/abs/2404.16820) 指標。 |
| [Evaluating text-to-video quality with the Gen AI evaluation service](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaluate_videos_with_predefined_gecko.ipynb) | 示範如何使用 Gen AI 評估服務的 \*\*Agent Platform SDK\*\*，依文字提示詞評估產生影片的品質。內容示範使用預先定義、以自適應評分準則為基礎的 [Gecko](https://arxiv.org/abs/2404.16820) 指標。 |

## 後續步驟

- [使用控制台執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console.md.txt)

- [使用 SDK 執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk.md.txt)
