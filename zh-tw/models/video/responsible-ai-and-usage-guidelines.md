---
title: "負責任 AI 與使用指南"
original_title: "Responsible AI and Usage Guidelines"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines"
lastmod: "2026-11-20T00:24:58+00:00"
---

Gemini Enterprise Agent Platform 上的 Veo 在設計時已將 Google 的 [AI 原則](https://ai.google/responsibility/principles/) 納入考量。不過，開發人員務必瞭解如何安全且負責任地測試和部署 Google 的模型。為了協助開發人員，Gemini Enterprise Agent Platform 上的 Veo 內建安全功能，協助客戶在其使用案例中封鎖可能有害的輸出。如要進一步瞭解，請參閱[安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines.md.txt#safety-filters)。

我們鼓勵客戶在開發 AI 應用程式時，採用公平性、可解釋性、隱私和安全性的最佳做法。如要進一步瞭解，請參閱 [The People + AI Guidebook](https://pair.withgoogle.com/guidebook/)。

## 安全篩選器

Gemini Enterprise Agent Platform 上的 Veo 提供多種輸入提示詞以生成影片的方式，包括文字、影片和圖片。提供給 Veo 的提示詞會對照一份安全篩選器清單進行評估，其中包括*有害類別*（例如 `violence`、`sexual`、`derogatory` 和 `toxic`）。這些安全篩選器旨在篩除違反 [Google Cloud Platform 可接受的使用政策](https://cloud.google.com/terms/aup?e=48754805)、[生成式 AI 禁止使用政策](https://policies.google.com/terms/generative-ai/use-policy) 或[我們的 AI 原則](https://ai.google/responsibility/principles/) 的輸入圖片和影片。

如果模型以錯誤訊息回應請求，例如 `The prompt couldn't be submitted` 或 `it might violate our policies`，表示輸入內容觸發了安全篩選器。如果傳回的影片數量少於請求的數量，表示部分生成輸出因不符合安全要求而遭到封鎖。

## 安全篩選器代碼類別

視您設定的安全篩選器而定，您的輸出可能包含類似以下的安全代碼：「Veo could not generate videos because the input image violates Agent Platform's usage guidelines. If you think this was an error, send feedback. Support codes: **15236754**」

輸出中列出的代碼對應到特定的有害類別。

下表顯示支援代碼與安全類別的對應關係：

| Support code | Safety category | Description |
|---|---|---|
| `58061214` `17301594` | Child | 如果 `personGeneration` 未設定為 `"allow_all"`，或專案未列入這項功能的允許清單，則拒絕生成描繪兒童內容的請求。 |
| `29310472` `15236754` | Celebrity | 拒絕生成知名人物寫實呈現的請求，或專案未列入這項功能的允許清單時拒絕。 |
| `64151117` `42237218` | Video safety violation | 一般安全違規。 |
| `62263041` | Dangerous content | 可能危險的內容。 |
| `57734940` `22137204` | Hate | 與仇恨相關的內容。 |
| `74803281` `29578790` `42876398` | Other | 請求的其他各類安全問題 |
| `89371032` `49114662` `63429089` `72817394` `60599140` | Prohibited content | 與兒童安全或其他敏感內容相關的禁止內容。 |
| `35561574` `35561575` | Third-party content | 與第三方內容相關的防護機制。 |
| `90789179` `43188360` | Sexual | 性或性暗示內容。 |
| `78610348` | Toxic | 有害言論內容。 |
| `61493863` `56562880` | Violence | 暴力內容。 |
| `32635315` | Vulgar | 粗俗內容。 |

## 後續步驟

- 瞭解 [大型語言模型 (LLM) 的負責任 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai)

- 進一步瞭解 Google 對[負責任 AI 做法](https://ai.google/responsibilities/responsible-ai-practices/?category=general) 的建議

- 閱讀我們的部落格文章 [A shared agenda for responsible AI progress](https://blog.google/technology/ai/a-shared-agenda-for-responsible-ai-progress/)