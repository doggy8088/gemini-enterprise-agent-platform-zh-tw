---
title: "生成式 AI 入門指南"
original_title: "Beginner's guide to generative AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide"
lastmod: "2026-11-20T00:25:38+00:00"
---

[Video](https://www.youtube.com/watch?v=cZaNf2rA30k)

本入門指南介紹生成式 AI 的核心技術，並說明這些技術如何彼此配合，為聊天機器人與應用程式提供動力。
生成式 AI（又稱 *genAI* 或 *gen AI*）是機器學習
（ML）的一個領域，負責開發並運用 ML 模型來生成新內容。

生成式 AI 模型常被稱為大型語言模型（LLM），因為這類模型規模龐大，且能理解與生成自然語言。
不過，視模型訓練所用的資料而定，這類模型也能理解並生成來自多種模態的內容，包括文字、
圖片、影片與音訊。能處理多種模態資料的模型稱為*多模態*模型。

Google 提供 [Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)
系列生成式 AI 模型，專為*多模態*用途設計，能處理來自多種模態的資訊，包括圖片、影片
與文字。

## 內容生成

生成式 AI 模型要在實際應用中生成有用的內容，必須具備下列能力：

- **學會執行新任務：**

  生成式 AI 模型是為執行通用任務而設計的。如果您希望模型執行您用途特有的任務，就必須能自訂模型。在
  Gemini Enterprise Agent Platform 上，您可以透過模型微調來自訂模型。
- **存取外部資訊：**

  生成式 AI 模型以大量資料訓練而成。不過，為了讓這些模型真正實用，它們必須能存取訓練資料以外的資訊。例如，如果您想建立一個由生成式 AI 模型驅動的客服聊天機器人，模型就需要能存取您所提供產品與服務的相關資訊。在 Gemini Enterprise Agent Platform 中，您可以使用接地與函式呼叫功能，協助模型存取外部資訊。
- **封鎖有害內容：**

  生成式 AI 模型可能生成出乎意料的輸出，包括冒犯性或不恰當的文字。為了維護安全並防止濫用，模型需要安全篩選器，封鎖被判定為可能有害的提示詞與回應。Gemini Enterprise Agent Platform 內建安全功能，推動生成式 AI 服務的負責任使用。

### Prompt

<br />

|---|---|
| ![Prompt](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/prompt.svg) | 生成式 AI 工作流程通常從提示開始。提示詞是傳送給生成式 AI 模型的自然語言請求，用來引出回應。視模型而定，提示詞可以包含*文字*、*圖片*、*影片*、*音訊*、*文件*及其他模態，甚至多種模態（多模態）。設計提示詞以從模型取得理想回應的做法，稱為[提示詞設計](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/introduction-prompt-design.md.txt)。雖然提示詞設計是不斷嘗試的過程，但您可以運用一些提示詞設計原則與策略，引導模型以理想的方式行事。[Agent Studio](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-studio/quickstart.md.txt) 提供提示詞管理工具，協助您管理提示詞。 |

<br />

### Foundation models

<br />

|---|---|
| ![Foundation models](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/model.svg) | 提示詞會傳送給生成式 AI 模型來生成回應。Gemini Enterprise Agent Platform 提供多種[生成式 AI 基礎模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)，可透過代管 API 存取，包括： - **Gemini API：** 進階推理、多輪對話、程式碼生成與多模態提示詞。這些模型在大小、模態與成本上各有不同。您可以在 [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt) 中探索 Google 模型，以及開放模型與 Google 合作夥伴的模型。 |

<br />

### Model customization

<br />

|---|---|
| ![Model customization](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/tune.svg) | 您可以自訂 Google 基礎模型的預設行為，讓模型穩定生成理想結果，無需使用複雜的提示詞。這個自訂過程稱為[模型微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tune-models)。模型微調能讓您簡化提示詞，進而降低請求的成本與延遲。Gemini Enterprise Agent Platform 也提供[模型評估工具](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)，協助您評估微調後模型的效能。微調後的模型準備好投入生產環境後，您可以[將模型部署至端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/overview.md.txt)，並比照標準 MLOps 工作流程監控其效能。 |

<br />

### Access external information

<br />

|---|---|
| ![Augmentation](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/ground.svg) | Gemini Enterprise Agent Platform 提供多種方式，讓模型存取外部 API 與即時資訊。 - **[Grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)：** 將模型回應連結至事實來源，例如您自己的資料或網路搜尋，有助於減少幻覺。 - **[RAG](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)：** 將模型連結至外部知識來源，例如文件與資料庫，以生成更準確、資訊更豐富的回應。 - **[Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)：** 讓模型與外部 API 互動，取得即時資訊並執行實際任務。 <br /> |

<br />

### Citation check

<br />

|---|---|
| ![Citation check](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/cite.svg) | 回應生成後，Gemini Enterprise Agent Platform 會檢查是否需要在回應中附上[引用來源](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#citation-filter)。如果回應中有相當比例的文字來自某個特定來源，該來源會加入回應的引用中繼資料中。 |

<br />

### Responsible AI and safety

<br />

|---|---|
| ![Responsible AI and safety](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/safe.svg) | 提示詞與回應在回傳前會經過的最後一層檢查是[安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#configurable-filters)。Gemini Enterprise Agent Platform 會檢查提示詞與回應，判斷其屬於某個[安全類別](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt#harm-categories)的程度。如果有一個或多個類別超過門檻，回應會被封鎖，Gemini Enterprise Agent Platform 會回傳[備用回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses.md.txt#when-blocked)。 |

<br />

### Response

<br />

|---|---|
| ![Response](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/icons/spark.svg) | 如果提示詞與回應通過安全篩選器檢查，回應就會回傳。通常回應會一次全部回傳。不過，在 Agent Platform 上，您也可以啟用[串流](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt#streaming-and-non-streaming-responses)，在回應生成過程中逐步接收。 |

<br />

## Get started

試試下列任一快速入門，開始在
Agent Platform 上使用生成式 AI：

- **[Generate text using the Agent Platform Gemini
  API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start)：** 使用 SDK 將請求傳送至 Gemini API
- **[Generate an image by using Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)：** 根據文字提示詞生成圖片
