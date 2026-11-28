---
title: "Gemini 圖像生成與負責任 AI"
original_title: "Gemini Image Responsible AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai"
lastmod: "2026-11-20T00:24:58+00:00"
---

為確保安全且負責任的使用體驗，Agent Platform 的圖像
生成功能配備了多層次的安全防護方法。此設計旨在防止建立不當內容，包括色情、
危險、暴力、仇恨或有害的素材。

所有使用者都必須遵守 Generative AI 禁止使用政策。此政策
嚴格禁止產生下列內容：

- 與兒童性虐待或剝削相關。
- 助長暴力極端主義或恐怖主義。
- 助長未經同意的私密圖像。
- 助長自殘。
- 具有色情性質。
- 構成仇恨言論。
- 宣揚騷擾或霸凌。

當收到不安全的提示詞時，模型可能會拒絕產生
圖像，或者提示詞或產生的回應可能會被我們的安全
篩選器封鎖。

- 模型拒絕：如果提示詞可能不安全，模型可能會拒絕處理該請求。如果發生這種情況，模型通常會以文字回應，表示無法產生不安全的圖像。`FinishReason` 為 `STOP`。
- 安全篩選器封鎖：
  - 如果安全篩選器將提示詞識別為可能有害，API 會在 `PromptFeedback` 中回傳 `BlockedReason`。
  - 如果安全篩選器將回應識別為可能有害，API 回應會包含 `IMAGE_SAFETY`、`IMAGE_PROHIBITED_CONTENT` 或類似的 `FinishReason`。

### 安全篩選器代碼類別

視您設定的安全篩選器而定，您的輸出可能包含類似
下列的安全原因代碼：

```
    {
      "raiFilteredReason": "ERROR_MESSAGE. Support codes: 56562880"
    }
```

所列代碼對應至特定的有害類別。
代碼與類別的對應關係如下：

| 錯誤代碼 | 安全類別 | 說明 | 被篩選的內容：提示詞輸入或圖像輸出 |
|---|---|---|---|
| 58061214 17301594 | Child | 偵測因 API 請求設定或允許清單而不被允許的兒童內容。 | input (prompt): 58061214 output (image): 17301594 |
| 29310472 15236754 | Celebrity | 偵測請求中對名人的寫實呈現。 | input (prompt): 29310472 output (image): 15236754 |
| 62263041 | Dangerous content | 偵測本質上可能危險的內容。 | input (prompt) |
| 57734940 22137204 | Hate | 偵測與仇恨相關的主題或內容。 | input (prompt): 57734940 output (image): 22137204 |
| 74803281 29578790 42876398 | Other | 偵測請求中的其他各類安全問題。 | input (prompt): 42876398 output (image): 29578790, 74803281 |
| 39322892 | People/Face | 在請求安全設定不允許時，偵測人物或臉部。 | output (image) |
| 92201652 | Personal information | 偵測文字中的個人識別資訊 (PII)，例如信用卡號碼、住家地址或其他類似資訊。 | input (prompt) |
| 89371032 49114662 72817394 | Prohibited content | 偵測對禁止內容的請求。 | input (prompt): 89371032 output (image): 49114662, 72817394 |
| 90789179 63429089 43188360 | Sexual | 偵測具有色情性質的內容。 | input (prompt): 90789179 output (image): 63429089, 43188360 |
| 78610348 | Toxic | 偵測文字中的有害主題或內容。 | input (prompt) |
| 61493863 56562880 | Violence | 從圖像或文字中偵測與暴力相關的內容。 | input (prompt): 61493863 output (image): 56562880 |
| 32635315 | Vulgar | 從文字中偵測粗俗主題或內容。 | input (prompt) |
| 64151117 | Celebrity or child | 偵測違反 Google 安全政策的名人或兒童寫實呈現。 | input (prompt) output (image) |

## 後續步驟

如要進一步瞭解 Gemini 圖像
生成，請參閱下列連結：

- [使用
  Gemini 產生圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)

- [使用
  Gemini 編輯圖像](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images)

- [Gemini 圖像生成
  限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations)

- [Gemini 圖像生成最佳
  做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices)
