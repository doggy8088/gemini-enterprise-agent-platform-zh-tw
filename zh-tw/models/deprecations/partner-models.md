---
title: "合作夥伴模型淘汰資訊"
original_title: "Partner Models"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/partner-models"
lastmod: "2026-11-24T22:39:26+00:00"
---

經過一段時間後，[MaaS
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models)會被
淘汰，通常由較新的模型版本取代。本頁列出
已淘汰的 MaaS 模型及其關閉日期，協助您規劃並遷移到
較新的模型版本。

## Anthropic's Claude Opus 4.5 on Google Cloud

Anthropic's Claude Opus 4.5 on Google Cloud **自 2026 年 11 月 23 日起淘汰**，並將於
**2027 年 1 月 22 日關閉**。Anthropic's Claude Opus 4.5 on Google Cloud 僅提供給
現有客戶。

Anthropic's Claude Opus 4.5 on Google Cloud 針對程式設計、代理、電腦使用與
企業工作流程最佳化。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-opus-4-5)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-opus-4-5)

| 模型 ID | `claude-opus-4-5` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images, Documents - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：64,000 ||
| 功能 | - 支援 - [Computer use](https://docs.anthropic.com/en/docs/build-with-claude/computer-use) - [Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 亞太地區 - `asia-southeast1` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |

## Anthropic's Claude Sonnet 4.5 on Google Cloud

Anthropic's Claude Sonnet 4.5 on Google Cloud **自 2026 年 9 月 29 日起淘汰**，並將於
**2026 年 11 月 30 日關閉**。Anthropic's Claude Sonnet 4.5 on Google Cloud 僅提供給
現有客戶。

Anthropic's Claude Sonnet 4.5 on Google Cloud 是 Anthropic 的 Sonnet 級模型，用來驅動
實際應用的代理，具備程式設計、電腦使用、網路安全，以及
處理試算表等辦公檔案的能力。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-sonnet-4-5)


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-sonnet-4-5)

| 模型 ID | `claude-sonnet-4-5` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：1M (Preview) 200,000 (GA) - 輸出 token 上限：64,000 ||
| 功能 | - 支援 - [Web search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/web-search.md.txt) - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 亞太地區 - `asia-southeast1` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |

## Anthropic's Claude 3 Haiku on Google Cloud

Anthropic's Claude 3 Haiku on Google Cloud **自 2026 年 2 月 23 日起淘汰**，並將於
**2026 年 8 月 23 日關閉**。Anthropic's Claude 3 Haiku on Google Cloud 僅提供給
現有客戶。

Anthropic's Claude 3 Haiku on Google Cloud 是 Anthropic 最快速的視覺與文字模型，能對
基本查詢近乎即時地回應，旨在提供模擬人類互動的
流暢 AI 體驗。


| 模型 ID | `claude-3-haiku` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：8,000 ||
| 功能 | - 支援 - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 亞太地區 - `asia-southeast1` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |

## Claude 3.5 Haiku on Google Cloud

Claude 3.5 Haiku on Google Cloud **自 2026 年 1 月 5 日起淘汰**，
並將於 **2026 年 7 月 5 日關閉**。Claude 3.5 Haiku on Google Cloud
僅提供給現有客戶。

Claude 3.5 Haiku on Google Cloud 是 Anthropic 最快速、最具成本效益模型的
次世代版本，最適合速度與經濟性至關重要的用途。


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/anthropic/model-garden/claude-3-5-haiku)

| 模型 ID | `claude-3-5-haiku` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：8,000 ||
| 功能 | - 支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` |

## Claude 3.7 Sonnet on Google Cloud

Claude 3.7 Sonnet on Google Cloud **自 2025 年 11 月 11 日起淘汰**，
並將於 **2026 年 5 月 11 日關閉**。Claude 3.7 Sonnet on Google Cloud
僅提供給現有客戶。

Claude 3.7 Sonnet on Google Cloud 是用於實際軟體工程任務與代理功能的尖端模型。


| 模型 ID | `claude-3-7-sonnet` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：128,000 ||
| 功能 | - 支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` |

## Claude 3.5 Sonnet v2 on Google Cloud

Claude 3.5 Sonnet v2 on Google Cloud **自 2025 年 8 月 20 日起淘汰**，
並將於
**2026 年 2 月 19 日關閉**。Claude 3.5 Sonnet v2 on Google Cloud
僅提供給現有客戶。

Claude 3.5 Sonnet v2 on Google Cloud 是用於實際軟體工程任務與代理功能的尖端模型。


[在 Agent Studio 中試用](https://console.cloud.google.com/agent-platform/generative/multimodal/create/text?model=claude-3-5-sonnet-v2)


| 模型 ID | `claude-3-5-sonnet-v2` ||
| 發布階段 | GA ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：8,000 ||
| 功能 | - 支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 全球 - `global endpoint` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` |

## Claude 3.5 Sonnet on Google Cloud

Claude 3.5 Sonnet on Google Cloud **自 2025 年 8 月 20 日起淘汰**，
並將於
**2026 年 2 月 19 日關閉**。Claude 3.5 Sonnet on Google Cloud
僅提供給現有客戶。

Claude 3.5 Sonnet on Google Cloud 在 Anthropic 的各項評估中，表現廣泛超越 Anthropic 的
Claude 3 Opus on Google Cloud，同時具備 Anthropic 中階模型 Claude 3 Sonnet on Google Cloud 的
速度與成本。


| 模型 ID | `claude-3-5-sonnet` ||
| 發布階段 | GA ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：8,000 ||
| 功能 | - 支援 - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` - 歐洲 - `europe-west1` - 亞太地區 - `asia-southeast1` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` - 亞太地區 - `asia-southeast1` |

## Jamba 1.5 Large

Jamba 1.5 Large **自 2025 年 8 月 27 日起淘汰**，並將於
**2026 年 2 月 27 日關閉**。Jamba 1.5 Large 僅提供給
現有客戶。

AI21 Labs 的 Jamba 1.5 Large 在品質、
吞吐量與低成本之間取得良好平衡。


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/model-garden)

| 模型 ID | `jamba-1.5-large` ||
| 發布階段 | Preview ||
| 支援的輸入與輸出 | - 輸入：Text, Documents - 輸出：Text ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - 不支援 - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) ||
| 知識截止日期 | March 2024 ||
| 版本 | - `jamba-1.5-large` - **發布階段：** Preview - **發布日期：** August 22, 2024 ||
| 支援的區域 |
| 支援的區域 |
| 支援的區域 |
|---|---|---|
| 模型可用區域 | - 美國 - `us-central1` - 歐洲 - `europe-west4` |
| ML 處理 | - 美國 - `Multi-region` |

## Jamba 1.5 Mini

Jamba 1.5 Mini **自 2025 年 8 月 27 日起淘汰**，並將於
**2026 年 2 月 27 日關閉**。Jamba 1.5 Mini 僅提供給現有
客戶。

AI21 Labs 的 Jamba 1.5 Mini 在品質、吞吐量
與低成本之間取得良好平衡。


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/model-garden)

| 模型 ID | `jamba-1.5-mini` ||
| 發布階段 | Preview ||
| 支援的輸入與輸出 | - 輸入：Text, Documents - 輸出：Text ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - 不支援 - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) ||
| 知識截止日期 | March 2024 ||
| 版本 | - `jamba-1.5-mini` - **發布階段：** Preview - **發布日期：** August 22, 2024 ||
| 支援的區域 |
| 支援的區域 |
| 支援的區域 |
|---|---|---|
| 模型可用區域 | - 美國 - `us-central1` - 歐洲 - `europe-west4` |
| ML 處理 | - 美國 - `Multi-region` |

## Claude 3 Opus on Google Cloud

Anthropic's Claude 3 Opus on Google Cloud **自 2025 年 6 月 30 日起淘汰**，並將於
**2025 年 8 月 1 日關閉**。Claude 3 Opus on Google Cloud 僅提供給
現有客戶。

Anthropic's Claude 3 Opus on Google Cloud 是功能強大的 AI 模型，在高度
複雜的任務上具備頂級效能。它能以
出色的流暢度與近似人類的理解力，處理開放式提示詞與未曾見過的情境。Claude 3 Opus on Google Cloud
針對下列用途最佳化：

- 任務自動化，例如互動式程式設計與規劃，或跨 API 與資料庫執行複雜
  動作。

- 研究與開發任務，例如研究審查、腦力激盪與
  假設產生，以及產品測試。

- 策略任務，例如圖表與圖形的進階分析、財務
  與市場趨勢，以及預測。

- 視覺任務，例如處理圖片以傳回文字輸出。此外，
  還有圖表、圖形、技術圖解、報告與其他視覺
  內容的分析。


| 模型 ID | `claude-3-opus` ||
| 發布階段 | deprecated ||
| 支援的輸入與輸出 | - 輸入：Text, Code, Images - 輸出：Text ||
| token 上限 | - 輸入 token 上限：200,000 - 輸出 token 上限：8,000 ||
| 功能 | - 支援 - [Prompt caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching.md.txt) - [Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#tool_use_function_calling) - [Count tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/count-tokens.md.txt) - 不支援 - [Batch predictions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/batch.md.txt) - [Extended thinking](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/use-claude.md.txt#use_a_curl_command) ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) - 不支援 ||
| 技術規格 |
| 技術規格 |
| 技術規格 |
|---|---|---|
| Images | - **限制與規格：**請參閱 Anthropic 文件中的 [Vision](https://docs.anthropic.com/en/docs/build-with-claude/vision) |
| Documents | - **限制與規格：**請參閱 Anthropic 文件中的 [PDF support](https://docs.anthropic.com/en/docs/build-with-claude/pdf-support) |
| 模型可用區域（包括固定配額與 Provisioned Throughput） | - 美國 - `us-east5` |
| ML 處理 | - 美國 - `Multi-region` |
