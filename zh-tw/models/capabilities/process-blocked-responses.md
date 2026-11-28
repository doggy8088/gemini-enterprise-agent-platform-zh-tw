---
title: "處理被封鎖的回應"
original_title: "Process Blocked Responses"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses"
lastmod: "2026-11-20T00:25:38+00:00"
---

在 Gemini Enterprise Agent Platform 上與 Gemini 互動時，您的請求
（提示詞）或產生的回應可能會被內容篩選器封鎖。本文件說明如何辨識並處理這類被封鎖的回應。

## 內容何時會被封鎖？

內容篩選器封鎖內容有兩種情境：

- 輸入提示詞被封鎖。
- 模型的回應被封鎖。

以下各節說明如何處理每種情境。

### 輸入提示詞被封鎖

如果您的輸入提示詞在傳送給模型之前就被內容篩選器封鎖，API 回應會呈現以下特徵：

- [`promptFeedback`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt#PromptFeedback) 欄位會有值。此欄位包含提示詞被封鎖原因的相關資訊。
- [`candidates`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt) 欄位未設定。

### 模型的回應被封鎖

如果模型產生了回應，但該回應被內容篩選器封鎖，API 回應會呈現以下特徵：

- [`promptFeedback`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt#PromptFeedback) 欄位未設定。
- [`candidates`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt) 欄位已設定，並呈現以下特徵：
  - [`content`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/Content.md.txt) 欄位未設定。
  - [`finishReason`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/GenerateContentResponse.md.txt#FinishReason) 欄位已設定，指出回應產生停止的原因。

您可以檢查 API 回應中的這些欄位，判斷內容被封鎖的原因。

## 後續步驟

- 瞭解如何[設定內容篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)。
