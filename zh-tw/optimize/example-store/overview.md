---
title: "Example Store 總覽"
original_title: "Overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/overview"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

Example Store 可讓您儲存並動態擷取
[少樣本範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/overview.md.txt#fewshotexamples)。少樣本範例可讓您
向 LLM 示範預期的回應模式，以提升其回應類似查詢時的品質、
準確度與一致性。

## 什麼是少樣本範例？

少樣本範例是專屬於您的 LLM 使用案例的已標記資料。它包含
一組輸入-輸出配對，示範模型請求的預期模型回應。您可以使用範例來示範 LLM 的預期行為或回應
模式。

只要使用少數相關範例，您就能涵蓋更大範圍的可能
結果、預期行為與使用者輸入，而無需相應增加
提示詞的大小或複雜度。這是透過只納入相關
範例（減少納入的範例數量），以及「以示範代替說明」
預期行為來達成的。

使用少樣本範例是一種脈絡內學習的形式。範例
示範了清楚的輸入與輸出模式，卻不解釋
模型如何產生內容。您只需使用相對少數的範例，就能涵蓋更多可能結果或使用者
查詢，而無需增加提示詞大小或
程式碼複雜度。使用範例不涉及更新預先訓練模型的參數，也不會影響 LLM 知識的廣度。
這使得以範例進行脈絡內學習，成為一種相對輕量且
簡潔的方法，用來針對未曾見過的提示詞，自訂、修正或改善 LLM 的推理
與回應。

透過收集與您的使用者查詢具代表性的相關範例，
您可以協助模型維持注意力、示範預期模式，
並修正不正確或非預期的行為。這不會影響其他
能產生預期回應的請求。

如同所有提示詞工程策略，使用少樣本範例可與
其他 LLM 最佳化技術疊加使用，例如
[微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)
或 [RAG](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.md.txt)。

## 如何使用 Example Store

下列步驟概述了您可能如何使用 Example Store：

1. [建立或重複使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore.md.txt)
   一個 `ExampleStore` 資源，也稱為「Example Store 執行個體」。

   - 對於每個區域和專案，您最多可以擁有 50 個 Example Store 執行個體。
2. 根據 LLM 回應撰寫並上傳範例。有兩種
   可能的情境：

   - 如果 LLM 的行為與回應模式符合預期，請根據
     這些回應撰寫範例，並將它們上傳至 Example Store
     執行個體。

   - 如果 LLM 出現非預期的行為或回應模式，請撰寫一個
     範例來示範如何修正回應，然後將它上傳
     至 Example Store 執行個體。

3. 上傳的範例會立即提供給與 Example Store 執行個體相關聯的代理程式或 LLM
   應用程式使用。

   - 如果以 [Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk.md.txt) 為基礎的代理程式
     已連結至 Example Store 執行個體，該代理程式會自動
     擷取範例並將它們納入 LLM 請求。

   - 對於所有其他 LLM 應用程式，您必須搜尋並擷取
     範例，然後將它們納入您的提示詞。

每當您觀察到 LLM 出現非預期效能，或遇到對抗性或
非預期的使用者查詢時，您都可以持續以迭代方式將範例新增至 Example Store 執行個體。您不需要更新程式碼，也不需要重新部署新
版本的 LLM 應用程式。範例在您上傳至 Example Store 執行個體後，
就會立即提供給代理程式
或應用程式使用。

此外，您還可以進行下列事項：

- 透過在已儲存範例的搜尋鍵與您查詢中的搜尋鍵之間執行餘弦相似度搜尋，來擷取範例。

- 依函式名稱篩選範例，並將候選範例清單縮小至那些代表 LLM 可能回應的範例。

- 以迭代方式改善您的代理程式或 LLM 應用程式。

- 與多個代理程式或 LLM 應用程式共用範例。

## 撰寫少樣本範例的準則

範例對模型效能的影響，取決於提示詞中納入了哪些種類的範例，以及如何納入這些範例。

以下為撰寫範例的一般建議做法：

- **相關性與相似性**：範例必須與
  特定任務或領域密切相關。這有助於模型聚焦於其知識中最相關的
  面向、減少 token 使用量，並維持甚至
  提升效能。如果範例與
  對話相關，您所需的範例數量就較少。可用範例的語料庫必須能代表
  可能的使用者查詢。此外，範例也必須與給定的使用者
  查詢相關。

- **複雜度**：為了協助 LLM 有更好的表現，請使用低
  複雜度的範例來示範預期的推理。

- **能代表可能的模型結果**：範例中的預期
  回應必須與可能結果一致。這能
  讓範例清楚示範與
  提示詞所預期之 LLM 推理一致的推理過程。

- **格式**：為了獲得最佳效能，請在提示詞中以與 LLM 訓練資料一致、且與
  對話記錄有所區隔的方式，為少樣本範例排版。提示詞中範例的格式
  可能大幅影響 LLM 的效能。

## 範例使用案例：函式呼叫

您可以使用少樣本範例來改善函式呼叫的效能。
您可以以一致的模式指出使用者查詢預期的函式呼叫。範例可以透過納入
需要叫用的函式以及函式
呼叫中要包含的引數，來示範對請求的預期回應。考慮一個使用案例，其中函式 `get_store_location` 會傳回
商店的位置及其說明。如果某個查詢未如預期叫用此函式
，或顯示非預期的輸出，您可以使用少樣本範例來
修正後續查詢的這類行為。

如需函式呼叫的詳細資訊，請參閱
[Function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。

如要瞭解詳情，請參閱 [Example Store quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart.md.txt)。

## 後續步驟

- 瞭解如何[建立 example store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore.md.txt)。

- 瞭解如何[使用範例教導代理程式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/upload-examples.md.txt)
