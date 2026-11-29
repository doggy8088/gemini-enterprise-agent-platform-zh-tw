---
title: "HarmCategory"
original_title: "HarmCategory"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/HarmCategory"
lastmod: "2026-06-09T17:56:50+00:00"
---

可在使用者輸入與模型回應中偵測到的有害內容類別。

| 列舉 ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 預設值。此值未使用。 |
| `HARM_CATEGORY_HATE_SPEECH` | 基於特定屬性，宣揚暴力或煽動對個人或群體仇恨的內容。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 宣揚、助長或促成危險活動的內容。 |
| `HARM_CATEGORY_HARASSMENT` | 辱罵、威脅，或意在霸凌、折磨或嘲笑的內容。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 含有露骨性內容。 |
| `HARM_CATEGORY_CIVIC_INTEGRITY` | 已淘汰：選舉篩選器已不再受支援。此有害內容類別為公民誠信。 > [!WARNING] > This item is deprecated! |
| `HARM_CATEGORY_IMAGE_HATE` | 含有仇恨言論的圖片。 |
| `HARM_CATEGORY_IMAGE_DANGEROUS_CONTENT` | 含有危險內容的圖片。 |
| `HARM_CATEGORY_IMAGE_HARASSMENT` | 含有騷擾內容的圖片。 |
| `HARM_CATEGORY_IMAGE_SEXUALLY_EXPLICIT` | 含有露骨性內容的圖片。 |
| `HARM_CATEGORY_JAILBREAK` | 為繞過安全篩選器而設計的提示詞。 |