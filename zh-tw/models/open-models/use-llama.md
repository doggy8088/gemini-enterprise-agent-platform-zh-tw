---
title: "使用 Llama"
original_title: "Use Llama"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-llama"
lastmod: "2026-11-20T00:25:24+00:00"
---

Llama 是 Meta 開發的一系列開放模型，您可以在 Gemini Enterprise Agent Platform 上微調
並部署。Llama 提供預先訓練與指令微調的生成式文字與多模態模型。

## Llama 4

Llama 4 系列模型是採用 Mixture-of-Experts (MoE) 架構的多模態模型集合。
透過 MoE 架構，參數數量非常龐大的模型可以針對任一輸入只啟用其中一部分參數，
進而帶來更有效率的推論。此外，Llama
4 採用早期融合（early fusion），從最初的處理階段就整合文字與視覺資訊。
這種方法讓 Llama 4 模型能更有效地掌握文字與圖片之間複雜而細微的關係。
Gemini Enterprise Agent Platform 上的 Model Garden 提供兩個 Llama 4 模型：Llama 4
Scout 與 Llama 4 Maverick。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
4](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama4) 模型資訊卡，
或查看 [Introducing Llama 4 on Gemini Enterprise Agent Platform
部落格文章](https://www.googlecloudcommunity.com/gc/Community-Blogs/Introducing-Llama-4-on-Vertex-AI/ba-p/892578)。

### Llama 4 Maverick

Llama 4 Maverick 是最大的 Llama 4 模型，具備程式碼撰寫、推理與
圖片功能。它在總計 4,000 億個參數中具有 170 億個有效參數，並有 128 個專家。
Llama 4 Maverick 採用交替的密集層與
MoE 層，每個 token 都會啟用一個共用專家加上 128 個路由專家中的一個。
從 Model Garden 自行部署時，您可以
部署預先訓練模型（`llama-4-maverick-17b-128e`）、BF16 精確度的
指令微調模型（`llama-4-maverick-17b-128e-instruct`），或採用 FP8 量化的
指令微調模型（`llama-4-maverick-17b-128e-instruct-fp8`）。受管理的
MaaS 端點（`llama-4-maverick-17b-128e-instruct-maas`）以固定的 FP8 精確度提供
指令微調模型。此模型以 200 種語言預先訓練，並透過訓練後管線針對聊天互動最佳化。

Llama 4 Maverick 是多模態模型，上下文長度為 100 萬個 token。它適合用於
圖片說明、視覺分析、視覺問答、創意文字
生成、通用 AI 助理，以及複雜的聊天應用程式。

### Llama 4 Scout

Llama 4 Scout 是高效率的 MoE 模型，上下文視窗為 1,000 萬個 token。
它在總計 1,090 億個參數中具有 170 億個有效參數，並有 16 個專家。從
Model Garden 自行部署時，您可以部署預先訓練模型
（`llama-4-scout-17b-16e`）或指令微調模型
（`llama-4-scout-17b-16e-instruct`）。受管理的 MaaS 端點
（`llama-4-scout-17b-16e-instruct-maas`）以固定的 FP8
精確度提供指令微調模型。Llama 4 Scout 適合用於長脈絡中的擷取工作，以及
需要在大量資訊上進行推理的工作，例如
彙整多份大型文件、分析大量的使用者互動記錄
以進行個人化，以及在大型程式碼集上進行推理。

## Llama 3.3

Llama 3.3 是純文字的 70B 指令微調模型，用於
純文字應用程式時，相較於 Llama 3.1 70B 與 Llama 3.2 90B 提供更佳的
效能。此外，在某些應用程式上，Llama 3.3 70B
的效能已接近 Llama 3.1 405B。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
3.3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-3) 模型資訊卡。

## Llama 3.2

Llama 3.2 讓開發人員能建構並部署運用 Llama 功能的最新生成式 AI 模型
與應用程式，激發新的創新，
例如圖片推理。Llama 3.2 也設計得更適合
裝置端應用程式。下列清單列出 Llama 3.2 的功能重點：

- 提供更私密且個人化的 AI 體驗，較小的模型可在裝置端處理。
- 提供設計上更有效率的模型，延遲更低、效能更好，適合各式各樣的應用程式。
- 建構於 Llama Stack 之上，讓建構與部署應用程式更加容易。Llama Stack 是用於建構標準工具鏈元件與代理程式應用程式的標準化介面。
- 支援視覺工作，採用將圖片編碼器表示整合進語言模型的新模型架構。

1B 與 3B 模型是輕量的純文字模型，支援裝置端使用
情境，例如多語言本地知識擷取、摘要與
改寫。

Llama 11B 與 90B 模型是具備圖片
推理能力的中小型多模態模型。例如，它們可以分析圖表中的視覺資料以提供更
準確的回覆，並從圖片中擷取細節以生成文字
說明。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
3.2](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3-2) 模型資訊卡。

### 注意事項

使用 11B 與 90B 時，傳送
純文字提示詞沒有限制。不過，如果您在提示詞中包含圖片，該圖片
必須位於提示詞的開頭，而且只能包含一張圖片。您
不能例如先放一些文字再放圖片。

## Llama 3.1

Llama 3.1 多語言大型語言模型（LLM）集合是
一組預先訓練與指令微調的生成式模型，大小有 8B、70B 與
405B（文字輸入與輸出）。Llama 3.1 指令微調純文字模型
（8B、70B、405B）針對多語言對話使用情境最佳化，在常見的業界
基準測試上，效能優於許多可用的開放原始碼與封閉聊天模型。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
3.1](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3_1) 模型資訊卡。

## Llama 3

Llama 3 指令微調模型是一組針對
對話使用情境最佳化的 LLM。Llama 3 模型在常見的業界基準測試上，效能優於許多可用的開放原始碼
聊天模型。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
3](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama3) 模型資訊卡。

## Llama 2

Llama 2 LLM 是一組預先訓練與微調的生成式文字
模型，大小從 7B 到 70B 個參數不等。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
2](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama2) 模型資訊卡。

## Code Llama

Meta 的 Code Llama 模型專為程式碼合成、
理解與指令而設計。

如要進一步瞭解，請參閱 Model Garden 中的 [Code
Llama](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/codellama-7b-hf) 模型資訊卡。

## Llama Guard 3

Llama Guard 3 在 Llama Guard 2 的功能基礎上，新增了
三個類別：誹謗、選舉與程式碼解譯器濫用。
此外，此模型支援多語言，且提示詞格式與
Llama 3 或後續的 instruct 模型一致。

如要進一步瞭解，請參閱 Model Garden 中的 [Llama
Guard](https://console.cloud.google.com/agent-platform/publishers/meta/model-garden/llama-guard) 模型資訊卡。

## 資源

如要進一步瞭解 Model Garden，請參閱
[在 Model Garden 中探索 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)。
