---
title: "安全性"
original_title: "Safety"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/safety"
lastmod: "2026-11-20T00:25:38+00:00"
---

像 Gemini 這樣的生成式 AI 模型需要健全的安全措施，以緩解產生有害內容、洩漏敏感資訊或被濫用等風險。Gemini Enterprise Agent Platform 提供一套工具與做法，為您的 Gemini 模型實作全方位的安全防護。

## 潛在安全風險與緩解策略

部署 Gemini 模型時，識別並緩解各種潛在風險至關重要。主動了解這些風險，有助於更有效地實作安全措施。多層次的安全做法非常關鍵，因為它可以緩解或預防：

- **內容風險：** 包括有害內容、粗俗用語與性化內容，以及暴力與血腥內容。
- **品牌安全風險：** 產生的內容可能不符合您品牌的語氣或價值觀，可能背書競爭對手或不適當的產品，或產生可能造成聲譽損害的內容。
- **一致性風險：** 產生的內容可能不相關或不準確。
- **安全性與隱私風險：** 產生的內容可能洩漏敏感的訓練資料或提示詞，或對抗性使用者可能試圖迫使模型覆寫安全協定或以非預期的方式行事。

我們部署的模型提供各種功能來處理這些潛在問題：

- 預設模型與不可設定的篩選器提供一般性的安全網。
- [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/safety-system-instructions.md.txt)直接引導模型偏好的行為與應避免的主題。
- [內容篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters.md.txt)讓您為常見的危害類型設定特定門檻。
- [以 Gemini 作為篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-for-filtering-and-moderation.md.txt)為複雜或細微的安全疑慮提供進階、可自訂的檢查點，這些疑慮可能被前述各層遺漏，或需要更具上下文感知能力的評估。
- [Sensitive Data Protection](https://docs.cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview.md.txt#api)專門處理敏感資料洩漏這項關鍵風險，適用於模型可存取敏感資料的情況。它也能讓您建立自訂封鎖清單。
- [Model Armor](https://docs.cloud.google.com/model-armor/overview.md.txt)提供企業級防護，抵禦提示詞注入與越獄、內容危害、敏感資料暴露與惡意軟體偵測。
- [內容憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt)會為使用 Gemini 3 Pro Image 模型產生的圖片加入以加密方式簽署的 C2PA 中繼資料，表明這些圖片是由 AI 產生，並提供可驗證的來源歷史。

### Agent Platform 中適用於 Gemini 的安全工具

Agent Platform 提供多種工具來管理您 Gemini 模型的安全性。了解每種工具的運作方式、注意事項與理想使用案例，將協助您打造量身訂做的安全解決方案。

| 做法 | 運作方式 | 提供的防護 | 風險 | 使用時機 |
|---|---|---|---|---|
| 預設設定：Gemini + 不可設定的篩選器 | Gemini 模型在設計上本就著重安全與公平，即使面對對抗性提示詞亦然。Google 已投入全面的安全評估，包括偏見與毒性評估。預設設定包括一層獨立的防護，旨在防止產生與兒童性虐待素材（CSAM）或受著作權保護內容（重述）相關的內容。 | 針對兒童性虐待素材與著作權（重述）的基準防護 | Gemini 的預設安全防護可能不符合您組織的需求。模型可能產生幻覺或不遵循指令。有動機的攻擊者仍可能成功越獄與注入提示詞 | 預期不會有惡意輸入的工作流程 |
| 可設定的篩選器 | Gemini 預先建置的內容篩選器，針對性、仇恨、騷擾或危險內容等各類有害內容提供額外防護。您可以依有害內容的機率與／或嚴重程度，為每個危害類別設定封鎖門檻（例如 `BLOCK_LOW_AND_ABOVE`、`BLOCK_MEDIUM_AND_ABOVE`、`BLOCK_ONLY_HIGH`）。這些篩選器是獨立於模型的一層，因此能穩健抵禦越獄。 | 針對預先定義的類別穩健抵禦違規行為，敏感度可調整 | 除了預先定義類別的門檻設定外，缺乏細緻的自訂能力。偶爾可能封鎖無害內容（誤判為陽性）或遺漏部分有害內容（誤判為陰性）。僅適用於回應篩選，不適用於提示詞篩選。 | 為面向使用者的應用程式或代理程式提供基準層級的安全防護。如果您的目標是確保內容與品牌安全，內容篩選器應與系統指令搭配使用。 |
| 系統指令 | 您可以透過系統指令或前言，指示模型遵循您的品牌與內容安全準則。例如，您可以告訴模型「不要回答與政治相關的問題」，或要求其遵循特定的品牌語調與語氣準則。系統指令會直接引導模型的行為。 | 可針對內容／品牌安全自訂，效果可能非常顯著。 | 模型可能產生幻覺或不遵循指令。有動機的攻擊者仍可能成功越獄與注入提示詞 | 需要遵循特定品牌準則或細微內容政策的應用程式或代理程式。如果您的目標是確保內容與品牌安全，系統指令應與內容篩選器搭配使用。 |
| 用於自訂封鎖清單的 Sensitive Data Protection | DLP API 可以檢查文字，依據多種預先定義與自訂的 infoType 偵測器，識別並分類敏感資訊。識別後，它可以套用去識別化技術，例如編輯、遮罩或 token 化。DLP API 也可用來封鎖關鍵字。**輸入防護：** 在將使用者提示詞或資料傳送給 Gemini 之前，您可以先讓文字通過 DLP API，編輯或遮罩任何敏感資訊。這可防止敏感資料被模型處理或記錄。**輸出防護：** 如果 Gemini 可能不慎產生或揭露敏感資訊（例如它正在摘要含有 PII 的來源文件），模型的輸出可以在傳送給使用者之前，先由 DLP API 掃描。 | 針對粗俗用語或自訂詞彙的穩健篩選。針對敏感資料的穩健篩選。 | 增加延遲。可能導致過度封鎖。 | 適用於可存取敏感資料的代理程式的 Sensitive Data Protection。 |
| Model Armor | Model Armor 是一項 Google Cloud 服務，旨在提升您 AI 應用程式的安全性與安全防護。它會主動篩檢 LLM 提示詞與回應，防範各種風險並確保負責任的 AI 做法。無論您是在 Google Cloud 還是其他雲端供應商部署 AI，Model Armor 都能協助您防止惡意輸入、驗證內容安全、保護敏感資料、維持合規，並在您的 AI 應用程式之間一致地強制執行 AI 安全與安全性政策。 | 提示詞注入與越獄篩選、內容篩選器、敏感資料防護，以及惡意軟體偵測與安全瀏覽。 | 成本與延遲。 | 適用於有企業需求的客戶的付費產品。 |
| 以 Gemini 作為篩選器 | 您可以使用 Gemini 來篩選代理程式或應用程式的提示詞與回應。這需要對一個快速且具成本效益的 Gemini 模型（例如 Gemini Flash 或 Gemini Flash-Lite）進行第二次呼叫，評估來自使用者或工具的輸入，或來自您主要 Gemini 模型的輸出，是否安全。篩選模型會收到指示，依據您定義的政策（包括內容安全、品牌安全與代理程式不一致）判斷內容安全或不安全。這能針對內容安全違規、品牌安全問題、模型漂移與幻覺提供穩健且高度可自訂的防護，並能分析文字、圖片、影片與音訊，以獲得全方位的理解。 | 針對內容／品牌安全、漂移、幻覺，高度穩健且可自訂；具多模態理解能力。 | 額外成本與延遲。出現極罕見誤判為陰性的機會。 | 為面向使用者的應用程式或代理程式提供自訂層級的安全防護。 |
| **組合做法：** 可設定的篩選器 + 系統指令 + Sensitive Data Protection + 以 Gemini 作為篩選器 | 結合多層防護：以 Sensitive Data Protection 編輯輸入與輸出資料、以系統指令規範品牌與主題準則、以可設定的安全篩選器處理預先定義的危害，以及使用以 Gemini 作為篩選器進行二次檢查。 | 針對內容／品牌安全、漂移、幻覺，高度穩健且可自訂；具多模態理解能力。 | 額外成本與延遲。 | 為面向使用者的應用程式或代理程式提供穩健層級的安全防護，尤其是在預期會有對抗性與惡意使用的情況。 |
| C2PA 內容憑證 | 對於受支援的模型，Gemini Enterprise Agent Platform 會自動為產生的圖片加入以加密方式簽署的內容憑證，表明這些圖片是由 AI 產生，並依 [C2PA](https://www.c2pa.org/) 標準提供可驗證的來源歷史。如需更多資訊，請參閱[內容憑證](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/content-credentials.md.txt)。 | 內容來源透明化；協助使用者識別 AI 產生的圖片。 | 使用不合規的工具可能損害檔案真實性；不保證媒體來源的可信度。 | 媒體產生使用案例，其中檔案來源與歷史的透明度對使用者信任很重要。 |

### 持續安全評估

持續安全評估對 AI 系統至關重要。AI 領域與濫用手法不斷演變，使得這些評估不可或缺。

定期評估帶來多項關鍵效益。它們協助您識別弱點、評估緩解措施的有效性、適應不斷演變的風險、確保與政策及價值觀一致、建立信任，並維持合規。

為了達成這些效益，您可以執行各種類型的評估：

- 開發評估
- 保證評估
- 紅隊演練
- 外部評估
- 基準測試

您的評估範圍應涵蓋幾個關鍵領域：

- 內容安全
- 品牌安全
- 相關性
- 偏見與公平性
- 真實性
- 對抗性攻擊的穩健性

Agent Platform 的 [Gen AI 評估服務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)等工具可以協助這些工作。請記住，根據評估結果進行迭代改進，是負責任 AI 開發的關鍵。

## 後續步驟

總覽

### [政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/overview.md.txt)


取得安全系統管理員如何定義、套用及管理治理代理程式互動之政策的總覽。

指南

### [安全控制項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls.md.txt)


了解 Google Agent Platform 的安全控制項。

指南

### [評估您的代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/evaluate-agents.md.txt)


建立並部署一個基本代理程式，並使用 Gen AI 評估服務來評估該代理程式
