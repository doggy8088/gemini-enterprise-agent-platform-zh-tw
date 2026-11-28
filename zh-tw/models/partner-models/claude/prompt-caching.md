---
title: "提示詞快取"
original_title: "Prompt caching"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/prompt-caching"
lastmod: "2026-11-20T00:24:58+00:00"
---

Anthropic Claude 模型提供提示詞快取功能，可在多個請求中重複使用相同內容時降低延遲與成本。傳送查詢時，您可以快取輸入的全部或特定部分，讓後續查詢能使用前一個請求的快取結果。這可避免額外的運算與網路成本。快取專屬於您的 Google Cloud 專案，其他專案無法使用。

如需如何組織提示詞的詳細資訊，請參閱 Anthropic 的 [提示詞快取](https://platform.claude.com/en/docs/build-with-claude/prompt-caching) 文件。

## 資料處理

Anthropic 顯式提示詞快取是 Anthropic Claude 模型的一項功能。Gemini Enterprise Agent Platform 提供的這些 Anthropic 模型，其行為如 [Anthropic 文件](https://platform.claude.com/en/docs/build-with-claude/prompt-caching) 所述。

提示詞快取是選用功能。Claude 會計算請求的雜湊（指紋）作為快取金鑰。這些雜湊僅針對已啟用快取的請求計算。

雖然提示詞快取是由 Claude 模型實作的功能，但從資料處理的角度來看，Google 將這些雜湊視為一種 "User Metadata"。它們在 [Google Cloud 隱私權聲明](https://cloud.google.com/terms/cloud-privacy-notice) 下被視為客戶的 "Service Data"，而非 [Cloud Data Processing Addendum (Customers)](https://cloud.google.com/terms/data-processing-addendum) 下的 "Customer Data"。特別是，"Customer Data" 的額外保護不適用於這些雜湊。Google 不會將這些雜湊用於任何其他用途。

如果您想完全停用這項提示詞快取功能，讓它在特定 Google Cloud 專案中無法使用，可以聯絡 [客戶支援](https://console.cloud.google.com/support/createcase/v2) 並提供相關專案編號來提出申請。專案的顯式快取停用後，該專案中啟用了提示詞快取的請求將會遭到拒絕。

## 使用提示詞快取

您可以使用 [Anthropic Claude SDK](https://pypi.org/project/anthropic/) 或 Gemini Enterprise Agent Platform REST API，將請求傳送至 Gemini Enterprise Agent Platform 端點。

如需更多資訊，請參閱 [提示詞快取的運作方式](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#how-prompt-caching-works)。

如需其他範例，請參閱 Anthropic 文件中的 [提示詞快取範例](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#prompt-caching-examples)。

當後續請求包含與第一個請求完全相同的文字、圖片與 `cache_control` 參數時，快取會自動發生。所有請求也必須在相同的區塊中包含 `cache_control` 參數。

依預設，快取的存留時間（TTL）為五分鐘。您可以將 `cache_control` 物件中的 `"ttl": "1h"` 設定，把 TTL 延長為一小時。每當存取快取內容時，快取存留時間就會重新計算。如需更多資訊，請參閱 [1 小時快取持續時間](https://platform.claude.com/en/docs/build-with-claude/prompt-caching#1-hour-cache-duration)。

下列模型不支援一小時 TTL：Claude 3.7 Sonnet on Google Cloud、Claude 3.5 Sonnet v2 on Google Cloud、Claude 3.5 Sonnet on Google Cloud，以及 Claude 3 Opus on Google Cloud。

## 定價

提示詞快取可能影響計費成本。請注意：

- 存留時間五分鐘的快取寫入 tokens 比基本輸入 tokens 貴 25%。
- 存留時間一小時的快取寫入 tokens 比基本輸入 tokens 貴 100%。
- 快取讀取 tokens 比基本輸入 tokens 便宜 90%。
- 一般輸入與輸出 tokens 以標準費率計價。

如需更多資訊，請參閱 [定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#claude-models) 頁面。
