---
title: "安全性總覽"
original_title: "Safety overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/safety-overview"
lastmod: "2026-11-20T00:25:09+00:00"
---

像 Gemini 這樣的生成式 AI 模型需要健全的安全措施，以降低產生有害內容、洩漏敏感資訊或遭到濫用等風險。Google Cloud 的 Gemini Enterprise Agent Platform 提供一整套工具與做法，協助您為 Gemini 模型落實全方位的安全防護。

## 潛在安全風險與緩解策略

部署 Gemini 模型時，識別並緩解各種潛在風險至關重要。主動瞭解這些風險，能讓安全措施的落實更有效。多層次的安全防護方法非常關鍵，因為它能緩解或預防：

- **內容風險：** 包括有害內容、髒話與性化內容，以及暴力與血腥內容。
- **品牌安全風險：** 產生的內容可能不符合您品牌的語氣或價值觀，可能背書競爭對手或不適當的產品，或產生可能損害聲譽的內容。
- **對齊風險：** 產生的內容可能不相關或不準確。
- **安全與隱私風險：** 產生的內容可能洩漏敏感的訓練資料或提示詞，或對抗性使用者可能試圖迫使模型覆寫安全協議或做出非預期行為。

我們部署的模型提供多項功能來處理這些潛在問題：

- 預設模型與不可設定的篩選器提供一般性的安全防護網。
- [系統指示](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions.md.txt) 直接引導模型偏好的行為與應避免的主題。
- [內容篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt) 可讓您為常見的危害類型設定特定門檻。
- [以 Gemini 作為篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-for-filtering-and-moderation.md.txt) 提供進階、可自訂的檢查點，處理前述各層可能遺漏、或需要更具脈絡感知評估的複雜或細微安全疑慮。
- [Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt) 提供企業級防護，抵禦提示詞注入與越獄、內容危害、敏感資料保護，以及惡意軟體偵測與安全瀏覽。
- [DLP](https://docs.cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview.md.txt#api) 專門處理敏感資料洩漏這項關鍵風險，適用於模型可存取敏感資料的情況。它也能讓您建立自訂封鎖清單。
- [Content Credentials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt) 會為使用 Gemini 3 Pro Image 模型產生的圖片加入經密碼編譯簽署的 C2PA 中繼資料，表明這些圖片是由 AI 產生，並提供可驗證的來源歷史。

### Gemini Enterprise Agent Platform 中適用於 Gemini 的安全工具

Gemini Enterprise Agent Platform 提供多種工具來管理 Gemini 模型的安全性。瞭解每種工具的運作方式、注意事項與理想使用情境，將有助於您打造量身訂做的安全解決方案。

| Approach | How it works | Protection provided | Risks | When to use |
|---|---|---|---|---|
| Default settings: Gemini + non-configurable filters | Gemini 模型在設計上本就著重安全性與公平性，即使面對對抗性提示詞也是如此。Google 已投入全面的安全評估，包括偏見與毒性方面的評估。預設設定包含一個獨立的保護層，旨在防止產生與兒童性虐待材料（CSAM）或受版權保護內容（Recitation）相關的內容。 | 針對兒童性虐待材料與版權（Recitation）的基本防護 | Gemini 的預設安全性可能不符合您組織的需求。模型可能產生幻覺或不遵循指示。蓄意的攻擊者仍可能成功越獄並進行提示詞注入 | 預期不會有惡意輸入的工作流程 |
| Configurable Filters | Gemini 的預先建置內容篩選器可為各類有害內容（例如性、仇恨、騷擾或危險內容）提供額外防護。您可以依據有害內容的可能性及／或嚴重程度，為每個危害類別設定封鎖門檻（例如 `BLOCK_LOW_AND_ABOVE`、`BLOCK_MEDIUM_AND_ABOVE`、`BLOCK_ONLY_HIGH`）。這些篩選器是獨立於模型的一層，因此能穩健抵禦越獄。 | 針對預先定義類別的違規行為提供穩健防護，敏感度可調整 | 除了預先定義類別的門檻設定外，缺乏細緻的自訂能力。偶爾可能封鎖無害內容（誤判為正）或遺漏部分有害內容（誤判為負）。僅適用於回應篩選，不適用於提示詞篩選。 | 為面向使用者的應用程式或代理程式提供基本層級的安全防護。若您的目標是確保內容與品牌安全，內容篩選器應與系統指示搭配使用。 |
| System Instructions | 您可以透過系統指示或前言，向模型指示您的品牌與內容安全準則。例如，您可以告訴模型「不要回答與政治相關的問題」，或要求其遵循特定的品牌語調與語氣準則。系統指示會直接引導模型的行為。 | 可針對內容／品牌安全自訂，可能非常有效。 | 模型可能產生幻覺或不遵循指示。蓄意的攻擊者仍可能成功越獄並進行提示詞注入 | 需要遵循特定品牌準則或細微內容政策的應用程式或代理程式。若您的目標是確保內容與品牌安全，系統指示應與內容篩選器搭配使用。 |
| Model Armor | Model Armor 是 Google Cloud 的一項服務，旨在提升 AI 應用的安全性與安全防護。它會主動篩檢 LLM 提示詞與回應，防範各種風險，並確保負責任的 AI 做法。無論您是在 Google Cloud 或其他雲端供應商部署 AI，Model Armor 都能協助您防止惡意輸入、驗證內容安全、保護敏感資料、維持法規遵循，並在所有 AI 應用中一致地執行您的 AI 安全與安全性政策。 | 提示詞注入與越獄篩選、內容篩選器、敏感資料保護，以及惡意軟體偵測與安全瀏覽。 | 成本與延遲。 | 付費服務，適合有企業需求的客戶。 |
| DLP for custom block lists and Sensitive data protection | DLP API 可以檢查文字，依據多種預先定義與自訂的 infoType 偵測器，識別並分類敏感資訊。識別後，它可以套用去識別化技術，例如遮蔽、遮罩或 token 化。DLP API 也可用於封鎖關鍵字。輸入保護：在將使用者提示詞或資料傳送給 Gemini 之前，您可以先讓文字通過 DLP API，遮蔽或遮罩任何敏感資訊。這可防止敏感資料被模型處理或記錄。輸出保護：若 Gemini 有可能不慎產生或揭露敏感資訊（例如，它正在摘要含有 PII 的來源文件），可以在將模型輸出傳送給使用者之前，先以 DLP API 掃描。 | 針對髒話或自訂字詞提供穩健篩選。針對敏感資料提供穩健篩選。 | 會增加延遲。可能導致過度封鎖。 | 為可存取敏感資料的代理程式提供資料遺失防護。 |
| Gemini as a Filter | 您可以使用 Gemini 為您的代理程式或應用程式篩選提示詞與回應。這需要第二次呼叫快速且具成本效益的 Gemini 模型（例如 Gemini Flash 或 Gemini Flash-Lite），評估來自使用者或工具的輸入，或您的主要 Gemini 模型輸出，是否安全。篩選模型會收到指示，依據您定義的政策（包括內容安全、品牌安全與代理程式對齊偏差）判斷內容安全或不安全。這能針對內容安全違規、品牌安全問題、模型漂移與幻覺提供穩健且高度可自訂的防護，並可分析文字、圖片、影片與音訊，以獲得全方位的理解。 | 針對內容／品牌安全、漂移、幻覺提供高度穩健且可自訂的防護；具多模態理解能力。 | 額外的成本與延遲。出現極罕見誤判為負的機率。 | 為面向使用者的應用程式或代理程式提供自訂層級的安全防護 |
| Multi-layered approach: configurable filters + system instructions + DLP + Gemini as a filter |   | 針對內容／品牌安全、漂移、幻覺提供高度穩健且可自訂的防護；具多模態理解能力 | 額外的成本與延遲。 | 為面向使用者的應用程式或代理程式提供穩健層級的安全防護，特別是預期會有對抗性與惡意使用的情境 |
| C2PA Content Credentials | 對於支援的模型，Gemini Enterprise Agent Platform 會自動為產生的圖片加入經密碼編譯簽署的 Content Credentials，表明這些圖片是由 AI 產生，並依據 [C2PA](https://www.c2pa.org/) 標準提供可驗證的來源歷史。如需更多資訊，請參閱 [Content Credentials](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt)。 | 內容來源透明化；協助使用者識別 AI 產生的圖片。 | 使用不合規的工具可能損害檔案的真實性；不保證媒體來源的可信度。 | 媒體產生使用情境，其中檔案來源與歷史的透明度對使用者信任很重要。 |

### 持續的安全評估

持續的安全評估對 AI 系統至關重要，因為 AI 領域與濫用手法不斷演變。定期評估有助於識別弱點、評估緩解措施的有效性、因應不斷變化的風險、確保與政策及價值觀保持一致、建立信任並維持法規遵循。包括開發評估、保證評估、紅隊演練、外部評估與基準測試在內的各種評估類型，都有助於達成此目標。評估範圍應涵蓋內容安全、品牌安全、相關性、偏見與公平性、真實性，以及對抗性攻擊的穩健性。像 Gemini Enterprise Agent Platform 的 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) 這類工具可協助這些工作，並強調依據評估結果進行迭代改進，是負責任 AI 開發不可或缺的一環。
