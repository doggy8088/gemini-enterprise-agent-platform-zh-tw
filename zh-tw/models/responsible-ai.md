---
title: "負責任的 AI"
original_title: "Responsible AI"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai"
lastmod: "2026-11-20T00:25:24+00:00"
---

大型語言模型（LLM）可以翻譯語言、摘要文字、產生
創意寫作、產生程式碼、驅動聊天機器人與虛擬助理，並
輔助搜尋引擎與推薦系統。然而，其不斷演進的
能力與用途，也帶來誤用、濫用以及
非預期或未預見後果的可能性。LLM 可能產生你意料之外的輸出，
包括冒犯性、不敏感或事實不正確的文字。

LLM 用途廣泛，因此很難準確預測它們可能產生
哪些非預期或未預見的輸出。有鑑於這些風險與
複雜性，Gemini Enterprise Agent Platform 的生成式 AI API 在設計時已將 [Google 的 AI
原則](https://ai.google/principles/)
納入考量。不過，開發人員務必瞭解並測試自己的
模型，才能安全且負責任地部署。為了協助開發人員，
Vertex AI Studio 內建內容篩選功能，我們的生成式 AI
API 也提供安全屬性評分，協助客戶測試 Google 的安全
篩選器，並定義適合其用途與
業務的信心閾值。如要瞭解如何為 API 使用安全篩選器與屬性，請參閱 [Agent Platform 中的 Gemini API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters)。

當我們的生成式 API 整合到你獨特的用途與情境時，
可能還需要考量其他負責任 AI 的注意事項與[限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt#limitations)。我們鼓勵客戶推廣公平性、
可解釋性、隱私與安全方面的[建議
做法](https://ai.google/responsibilities/responsible-ai-practices/)
。客戶同時也有責任遵守 Google Cloud 的[可接受
使用政策](https://cloud.google.com/terms/aup)（AUP）、[生成式 AI 禁止
使用政策](https://policies.google.com/terms/generative-ai/use-policy)，以及任何
其他使用 AI/ML 與生成式 AI 服務的[服務專屬條款](http://cloud.google.com/terms/service-terms)或
相關要求。

## 模型限制

*使用生成式 AI 模型時可能遇到的限制包括（但
不限於）：*

- **邊界案例**：邊界案例是指不尋常、罕見或特殊的情況，
  在訓練資料中代表性不足。這些案例可能導致
  模型效能上的限制，例如模型過度自信、
  誤解上下文，或不適當的輸出。

- **模型幻覺、接地與事實性**：生成式 AI 模型
  需要以真實世界資訊、物理特性為基礎的上下文，以及
  對你的特定資料的準確理解，才能降低
  模型產生不準確、不相關或無意義輸出的機會。如要
  進一步瞭解 Agent Platform 中的接地，請參閱[接地
  總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview)。

- **資料品質與調校**：輸入模型的提示詞
  或資料的品質、準確性與偏見，可能對其回應的品質
  造成重大影響。如果使用者輸入不準確或不正確的資料或提示詞，
  模型的效能可能不理想，或產生錯誤的模型輸出。

- **偏見放大**：生成式 AI 模型可能在無意間放大
  其訓練資料中既有的偏見，導致輸出進一步
  強化社會偏見，以及對某些群體的不平等待遇。

- **語言品質**：雖然這些模型在我們評估的基準測試中展現了令人印象深刻的多語言
  能力，但我們的大多數基準測試（包括所有公平性評估）都是以英文
  進行。如需更多資訊，請參閱 [Google Research
  部落格](https://ai.googleblog.com/2022/04/pathways-language-model-palm-scaling-to.html)。

  - 生成式 AI 模型對不同使用者提供的服務品質可能不一致。舉例來說，由於某些方言或語言變體在訓練資料中代表性不足，文字生成的效能可能較差。非英文語言，或代表性較少的英文語言變體，效能也可能較差。
- **公平性基準測試與子群體**：Google Research 對我們的生成式 AI 模型所做的公平性分析，
  並未詳盡涵蓋
  各種潛在風險。舉例來說，我們著重於性別、種族、
  族裔與宗教等軸向的偏見，但分析僅針對英文
  語言資料與模型輸出進行。如需更多資訊，請參閱 [Google
  Research
  部落格](https://ai.googleblog.com/2022/04/pathways-language-model-palm-scaling-to.html)。

- **領域專業知識有限**：生成式 AI 模型可能缺乏
  在高度專業或技術性主題上提供準確且詳盡回應所需的資訊深度，
  導致資訊流於表面或不正確。對於專業、複雜的用途，模型應以
  領域專屬資料進行調校，且在可能對個人權利造成實質影響的情境中，必須有實質的人工監督。

- **輸入與輸出的長度與結構**：生成式 AI 模型有
  輸入與輸出 token 數量的上限。如果輸入或輸出超過這個
  限制，我們的安全分類器就不會套用，最終可能導致
  模型效能不佳。雖然託管在 Agent Platform 上的模型
  設計上能處理各種文字格式，但如果輸入資料的結構不尋常或複雜，其效能
  可能受到影響。

## 建議做法

若要安全且負責任地運用這項技術，除了內建的技術防護措施外，
也必須考量你的用途、使用者與業務情境特有的其他風險。

我們建議採取下列步驟：

1. 評估你的應用程式的安全風險。
2. 執行適合你用途的安全測試。
3. 視需要設定安全篩選器。
4. 徵詢使用者意見回饋並監控內容。

### 減輕算繪後模型輸出的風險（Markdown 與 HTML）

如果你的應用程式會在瀏覽器或 UI 中自動算繪模型輸出（例如 Markdown 或 HTML），
你可能容易受到間接提示詞注入與資料外洩的攻擊。

為保護你的使用者，請執行下列事項：

- **清理輸出**：使用嚴格的 HTML 清理工具（例如 DOMPurify），在算繪前移除惡意產物。
- **強制執行 CSP**：使用內容安全政策（CSP）標頭，封鎖外部圖片載入（`img-src`）與不受信任的指令碼執行（`script-src`）。
- **控制圖片載入**：停用外部圖片的自動算繪，或要求使用者同意。
- **強化連結**：自動為產生的連結附加 `rel="noopener noreferrer"`。

## 濫用監控

Google Cloud 已建立相關流程，可用來協助偵測潛在的
濫用行為，以及違反我們生成式 AI 服務使用條款的行為。
你可以進一步瞭解這些流程，以及針對指定為「Advanced AI」的模型或功能所設的更嚴格
要求，請參閱我們的[濫用監控
文件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring)。

## 回報濫用

你可以使用下列
表單，回報疑似濫用服務的行為，或任何含有不當素材或不正確資訊的生成輸出：[回報 Google Cloud 上的疑似濫用行為](https://support.google.com/code/contact/cloud_platform_report)。

## 其他資源

- 進一步瞭解 Google 的[負責任 AI
  做法](https://ai.google/responsibilities/responsible-ai-practices/?category=general)建議。
- 閱讀我們的部落格文章[〈邁向負責任 AI 進展的共同議程〉](https://blog.google/technology/ai/a-shared-agenda-for-responsible-ai-progress/)
