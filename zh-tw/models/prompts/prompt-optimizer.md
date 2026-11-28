---
title: "提示詞最佳化工具"
original_title: "Prompt optimizer"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-optimizer"
lastmod: "2026-11-20T00:24:58+00:00"
---

本文件說明如何使用 Gemini Enterprise Agent Platform 提示詞最佳化工具，透過改善一組提示詞的[系統
指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instructions)，自動最佳化提示詞效能。

Agent Platform 提示詞最佳化工具能幫助您快速、大規模地改善提示詞，無須手動改寫系統指令或個別提示詞。當您在不同模型之間切換，並希望重複使用系統指令與提示詞時，這項工具特別實用。

以下方法可用於最佳化提示詞：

- [**零樣本
  最佳化工具**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/zero-shot-optimizer) 是一種即時、低延遲的最佳化工具，可改善單一提示詞或系統指令範本。它速度快，除了提供原始提示詞或系統指令外，不需要任何額外設定。零樣本最佳化工具與模型無關，可改善大多數 Google 模型的提示詞。此外，它還提供 `gemini_nano` 模式，專門用來[為較小的模型最佳化提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/zero-shot-optimizer.md.txt#optimizing_for_smaller_models)，例如 [Gemini Nano](https://developer.android.com/ai/gemini-nano) 與 [Gemma 3n E4B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt)。
- [**少樣本
  最佳化工具**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-optimizer) 是一種即時、低延遲的最佳化工具，透過分析模型回應未達預期的範例來精進系統指令。只要提供提示詞、模型回應，以及對這些回應的意見回饋等具體範例，您就能有系統地改善提示詞效能。
- [**資料驅動
  最佳化工具**](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer) 是一種批次作業層級的迭代式最佳化工具，透過針對您所選的目標模型，以指定的評估指標評量模型對已標記範例提示詞的回應，來改善提示詞。它適用於較進階的最佳化，讓您設定最佳化參數並提供少量已標記的範例。此外，資料驅動最佳化工具支援為正式推出的 Gemini 模型進行最佳化，例如 [Gemini Nano](https://developer.android.com/ai/gemini-nano) 與 [Gemma 3n E4B](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-gemma.md.txt)，以及在本地部署或從 Gemini Enterprise Agent Platform Model Garden 部署的自訂模型。

使用者可以透過 Google Cloud 主控台或
Vertex AI SDK 使用這些方法。

> [!NOTE]
> 如要查看 Prompt Optimizer 的範例，
> 請在您選擇的環境中執行下列筆記本：
>
> - "Zero-shot optimizer":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
> - "Data-driven optimizer":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer.ipynb)
> - "Data-driven optimizer for custom metrics":
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fprompts%2Fprompt_optimizer%2Fget_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
>   in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)
>
>
>   \|
>
>   [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/prompts/prompt_optimizer/get_started_with_vertex_ai_prompt_optimizer_custom_metric.ipynb)

> [!IMPORTANT]
> **重要：** Prompt Optimizer 雖然已[正式推出](https://cloud.google.com/products#product-launch-stages)，但其 SDK 程式庫仍屬實驗性質。也就是說，SDK 隨時可能在未經通知的情況下變更。我們正持續努力改善並穩定 SDK。您可能會遇到錯誤，或 API 與功能的變更。

## 後續步驟

- 瞭解 [zero-shot optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/zero-shot-optimizer.md.txt)

- 瞭解 [few-shot optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/few-shot-optimizer.md.txt)

- 瞭解 [data-driven optimizer](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/data-driven-optimizer.md.txt)
