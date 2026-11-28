---
title: "安全性"
original_title: "Safety"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/safety"
lastmod: "2026-11-20T00:25:30+00:00"
---

Gemini Enterprise Agent Platform 包含一個安全分類器，會篩選傳送至所有託管 Anthropic 模型的請求，這些請求可能包含涉及兒童性虐待內容（CSAM）的圖片。Gemini Enterprise Agent Platform 的疑似 CSAM 安全分類器，與 Anthropic 模型直接隨附的 Trust and Safety（T&S）篩選器是分開的。

本文件說明疑似 CSAM 安全分類器會篩選請求與回應的哪些部分，以及分類器封鎖請求時會發生什麼情況。

安全與內容篩選器是防止有害輸出的屏障，但不會直接影響模型的行為。如需瞭解模型可操控性的更多資訊，請參閱 [安全性系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions)。

## 不安全的提示詞

疑似 CSAM 分類器僅篩選 Gemini Enterprise Agent Platform 中傳送至 Anthropic 模型的請求裡的圖片。疑似 CSAM 分類器不會篩選模型的輸出。

觸發疑似 CSAM 分類器的請求會遭到封鎖，並傳回 `200` HTTP 狀態碼與下列訊息：

```json
{
  "promptFeedback": {
    "blockReason": "PROHIBTED_CONTENT"
  }
}
```

如果請求遭到分類器封鎖，請求串流會取消，並傳回下列訊息：

```json
"event": "vertex-block-event",
"data": {"promptFeedback": {"blockReason": "PROHIBITED_CONTENT"}}
```

## 區域可用性

疑似 CSAM 分類器可在所有 [支援的區域](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#genai-partner-models) 中使用。
