---
title: "模型"
original_title: "Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 提供多種類別的大型語言模型（LLM）與生成式 AI 模型，包括 Google 第一方模型、合作夥伴模型與開放權重模型。本頁是這些模型文件的索引，依模型類型、存取選項、功能、自訂、評估與安全性分類整理。

<br />

## 開始使用

開始在 Agent Platform 上使用模型。

### [快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)


快速開始呼叫平台上的 API。

### [取得 API 金鑰](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys.md.txt)


瞭解如何建立與管理 API 金鑰。

### [設定驗證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth.md.txt)


設定應用程式預設憑證。

### [Google GenAI 程式庫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt)


下載並安裝主要程式語言的程式庫。

## Model Garden

Model Garden 提供集中式位置，讓您探索、測試與部署各式各樣的第一方、合作夥伴與開放原始碼模型。

### [Model Garden 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)


探索目錄中可用的模型。

### [在 Model Garden 中使用模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models.md.txt)


瞭解如何與模型互動並取用模型。

### [快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart.md.txt)


快速測試模型功能。

### [部署開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden.md.txt)


將開放模型從 Model Garden 部署至端點的操作說明。

<br />

## 模型類型

Agent Platform 提供多種模型，包括：

<br />

### [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)


Google 開發的旗艦模型，包括 Gemini、Gemma、Veo 與 Lyria。

### [合作夥伴模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)


整合至平台的領先 AI 供應商模型，例如 Anthropic Claude、Grok 與 Mistral AI。

### [開放模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option.md.txt)


支援各式各樣的開放權重模型，例如 DeepSeek、Llama 與 Qwen。

## 模型存取與部署

視模型與您的需求而定，您可以透過兩種方式存取模型：

<br />

### [模型即服務（MaaS）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)


使用受管理的 API 取用合作夥伴與開放模型，無需管理基礎架構。

### [Model Garden](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models.md.txt)


探索、測試與自訂各式各樣的第一方、合作夥伴與開放原始碼模型。

## 模型功能

探索模型支援的進階功能：

### [長上下文](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/long-context.md.txt)


瞭解如何使用支援大型上下文視窗的模型。

### [思考模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)


瞭解具備推理與思考能力的模型。

### [電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt)


關於能與電腦介面互動的模型文件。

### [邊界框偵測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/bounding-box-detection.md.txt)


偵測物件並傳回座標。

## 模型自訂（微調）

依您的特定需求調整模型：

### [模型微調總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)


Agent Platform 模型微調簡介。

### [Gemini 監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)


使用監督式訓練微調 Gemini 模型。

### [Gemini 偏好微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)


使用人類回饋或偏好資料對齊模型行為。

### [Gemini 強化學習微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)


使用獎勵函式最佳化多步驟推理與領域效能。

### [微調嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)


自訂文字或多模態嵌入。

## 模型評估

客觀評估模型效能：

### [評估總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)


瞭解 Gen AI 評估服務，包括調適性評分標準。

### [執行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation.md.txt)


如何執行評估工作。

### [使用主控台進行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console.md.txt)


透過網頁 UI 的引導式工作流程。

### [使用 SDK 進行評估](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk.md.txt)


使用 Python 以程式化方式進行評估。

## 安全性與安全防護

建構負責任的 AI 應用程式：

### [安全性總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/safety-overview.md.txt)


安全性功能與內容篩選總覽。

### [負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)


負責任 AI 使用的指南與工具。

### [濫用監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring.md.txt)


濫用監控的處理方式。

## 用量選項

瞭解可用的用量選項：

### [Flex 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt)


瞭解 Flex 定價模式。

### [Priority 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt)


瞭解 Priority 定價模式。

### [Standard 隨用隨付](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)


瞭解 Standard 定價模式。
