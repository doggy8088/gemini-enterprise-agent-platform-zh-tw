---
title: "HarmCategory"
original_title: "HarmCategory"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HarmCategory"
lastmod: "2026-06-09T17:56:36+00:00"
---

# HarmCategory

可在使用者輸入與模型回應中偵測到的有害內容類別。

| 列舉 ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `HARM_CATEGORY_HATE_SPEECH` | 宣揚暴力或基於特定屬性煽動對個人或群體仇恨的內容。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 宣揚、助長或促成危險活動的內容。 |
| `HARM_CATEGORY_HARASSMENT` | 辱罵、威脅，或意圖霸凌、折磨或嘲笑他人的內容。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 含有露骨性內容的內容。 |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | 已淘汰：選舉篩選器不再受到支援。此有害內容類別為公民誠信。 > [!WARNING] > This item is deprecated! |
| `HARM_CATEGORY_IMAGE_HATE` | 含有仇恨言論的圖片。 |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | 含有危險內容的圖片。 |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | 含有騷擾內容的圖片。 |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | 含有露骨性內容的圖片。 |
| `HARM_CATEGORY_JAILBREAK` | 設計用來規避安全篩選器的提示詞。 |