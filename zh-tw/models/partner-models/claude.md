---
title: "Claude"
original_title: "Claude"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude"
lastmod: "2026-11-24T22:39:09+00:00"
---

> [!NOTE]
> **注意：** Anthropic 模型並非 Google 產品，其在 Gemini Enterprise Agent Platform 上的供應受[服務專屬條款](https://cloud.google.com/terms/service-terms)中 AI/ML 服務章節「Separate Offerings」條款規範，以及相關模型資訊卡中的個別條款約束。

Google Cloud 上的 Anthropic Claude 模型以 API 形式提供全代管、無伺服器的模型。如要在 Agent Platform 上使用 Claude 模型，請直接將請求傳送至 Agent Platform API 端點。由於 Anthropic Claude 模型使用代管 API，無須佈建或管理基礎架構。如要改在 Anthropic 代管的基礎架構上使用 Anthropic 的 Claude 開發人員平台，請參閱[在 Google Cloud 上使用 Claude 模型（Anthropic 代管）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt)。

您可以串流 Claude 回應，以降低終端使用者感受到的延遲。串流回應使用伺服器傳送事件（SSE）逐步串流回應內容。

Claude 模型採隨用隨付（pay as you go）計費，或使用[佈建輸送量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)時支付固定費用。隨用隨付的定價請參閱 [Google Cloud 定價頁面上的 Anthropic Claude 模型](https://cloud.google.com/model-garden/partner-models/pricing#anthropics-claude-models)。

## Google Cloud 上可用的 Claude 模型

> [!IMPORTANT]
> **重要：** 透過 Agent Platform 存取 Google Cloud 上的 Claude 模型符合 FedRAMP High 要求，並在 Google Cloud FedRAMP High 授權邊界內運作。

下列模型由 Anthropic 提供，可在 Gemini Enterprise Agent Platform 中使用。如要存取 Google Cloud 上的 Claude 模型，請前往其 Model Garden 模型資訊卡。

Anthropic 的 Claude 模型支援 Agent Platform 請求與回應記錄功能。啟用 30 天的請求與回應記錄，記錄您的提示詞與補全活動，以追蹤使用者對模型的任何濫用情形。如要進一步瞭解，請參閱[記錄請求與回應](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/request-response-logging)。

如要記錄每個 Claude 請求的 token 數量、延遲與錯誤，但不儲存提示詞或回應，請參閱[記錄推論請求中繼資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt)。Claude 的欄位名稱請參閱 [Claude 模型的 token 數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/inference-metadata-logging.md.txt#claude-models)。

### 驗證模型啟用狀態

合作夥伴模型的啟用是依專案而定，透過 Google Cloud Marketplace 授權管理，而非專案層級的 Agent Platform API 設定。所需角色與機構政策請參閱[授予使用者存取合作夥伴模型的權限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt#grant-permissions)。

如要驗證 Claude 模型是否已啟用，請在 Google Cloud 控制台中選取您的專案，並在 Model Garden 中開啟模型資訊卡：

- 如果模型已為該專案啟用，模型資訊卡會顯示「View code」或「Open notebook」等使用操作。

- 如果模型尚未為該專案啟用，模型資訊卡會顯示「Enable」或「Request access」。

不支援使用 Google Cloud CLI 或 Agent Platform API 列出專案已啟用的合作夥伴模型。`gcloud ai model-garden models list` 指令列出的是公開的 Model Garden 目錄，並不會依您專案的 Cloud Marketplace 授權篩選。

## Claude Fable 模型

cognition [Google Cloud 上的 Anthropic Claude Fable 5.2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-2.md.txt) 專為技術與科學工作設計，包括程式碼撰寫與財務。cognition [Google Cloud 上的 Anthropic Claude Fable 5.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5-1.md.txt) 針對自主知識工作與程式碼撰寫最佳化，能處理長時間執行、複雜且非同步的工作。cognition [Google Cloud 上的 Anthropic Claude Fable 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/fable-5.md.txt) 針對自主知識工作與程式碼撰寫最佳化，能透過代理 harness 處理長時間執行、複雜且非同步的工作。

## Claude Opus 模型

[Google Cloud 上的 Anthropic Claude Opus 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-5-5.md.txt) Anthropic 最先進的 Opus 模型，驅動長時間執行的代理，同時在程式碼撰寫與專業工作上帶來提升。[Google Cloud 上的 Anthropic Claude Opus 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-5.md.txt) Anthropic 的高智慧模型，專為程式碼撰寫、代理與專業工作打造。[Google Cloud 上的 Anthropic Claude Opus 4.8](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-8.md.txt) 專為程式碼撰寫與代理打造的高智慧 Opus 模型，具備適用於企業工作流程的深度推理能力。[Google Cloud 上的 Anthropic Claude Opus 4.7](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-7.md.txt) 針對程式碼撰寫、企業代理、UI 設計與多日的企業工作流程最佳化。[Google Cloud 上的 Anthropic Claude Opus 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-6.md.txt) 針對程式碼撰寫、企業代理、即時營運工作流程與專業工作最佳化。[Google Cloud 上的 Anthropic Claude Opus 4.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-4-5.md.txt) 針對程式碼撰寫、代理、電腦操作與龐雜的企業工作流程最佳化。

## Claude Sonnet 模型

[Google Cloud 上的 Anthropic Claude Sonnet 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5.md.txt) 專為大規模的程式碼撰寫、代理與專業工作打造。[Google Cloud 上的 Anthropic Claude Sonnet 5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5.md.txt) 專為大規模的程式碼撰寫、代理與專業工作打造。[Google Cloud 上的 Anthropic Claude Sonnet 4.6](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-4-6.md.txt) 以大規模提供前沿智慧——專為程式碼撰寫、代理、網路安全與企業工作流程打造。[Google Cloud 上的 Anthropic Claude Sonnet 4.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-4-5.md.txt) 專為驅動真實世界的代理打造，在程式碼撰寫、電腦操作與辦公檔案方面具備強大能力。

## Claude Haiku 模型

[Google Cloud 上的 Anthropic Claude Haiku 5.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/haiku-5-5.md.txt) 高效能、具成本效益的模型，專為大規模的程式碼撰寫、子代理與對延遲敏感的體驗打造。[Google Cloud 上的 Anthropic Claude Haiku 4.5](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/haiku-4-5.md.txt) 高效能模型，兼具速度與成本效益，能大規模驅動免費產品與對延遲敏感的體驗。

## Google Cloud 上的 Claude 模型（Anthropic 代管）

**Google Cloud 上的 Claude 模型（Anthropic 代管）**是一項服務，讓您在 Google Cloud 中使用 Anthropic 的 Claude 開發人員平台。透過它，您可以在 Anthropic 發布最新功能的同一天就存取這些功能——包括新模型與研究預覽版。

如要進一步瞭解，請參閱[在 Google Cloud 上使用 Claude 模型（Anthropic 代管）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/anthropic-managed.md.txt)。