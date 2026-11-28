---
title: "設計多模態提示詞"
original_title: "Design Multimodal Prompts"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini API 讓您能在提示詞中加入文字、圖片和影片等多模態輸入，
提供給 Gemini 模型使用。
本頁提供設計多模態提示詞的最佳做法，以及
當提示詞未如預期運作時的疑難排解方法。如需提示詞設計的一般指引，請參閱
[我們建議的提示詞設計策略](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/prompt-design-strategies.md.txt)，
或參閱以下多模態專屬最佳做法清單。

## 提示詞設計基礎知識

以下各節說明設計有效多模態提示詞的基本最佳做法。

### 使用具體明確的指令

清楚且詳細的提示詞能帶來最佳結果。如果您心中已有
特定的輸出，請在提示詞中納入該要求，以提高
獲得正確輸出的可能性。

即使提示詞對撰寫者而言看似清楚，提示詞仍可能
不夠明確。如要自訂模型行為，請思考您的提示詞
可能如何被解讀，並確保您給出的指令具體
且清楚。

如果您在提示詞中加入了這張機場告示牌的圖片，
只要求模型「描述這張圖片」，可能會得到一般性的
描述。如果您需要模型從圖片中解析出時間與城市，
請將該要求直接納入提示詞中。

| 提示詞 | 模型回應 |
|---|---|
| ![一塊顯示時間與城市的機場時刻表告示牌。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/timetable.png) *描述這張圖片。* | 這張圖片顯示的是一塊機場航班抵達與出發告示牌。 |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![一塊顯示時間與城市的機場時刻表告示牌。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/timetable.png) *將這張圖片中機場告示牌上的時間與城市解析成清單。* | - 10:50 Moscow - 11:05 Edinburgh - 11:05 London - 11:10 Bucharest - 11:30 Kiev - 11:35 Dublin - 11:45 East Midlands - 12:15 Sofia - 12:30 London - 12:30 Newcastle - 12:40 St Petersburg - 12:40 London - 12:45 Manchester |

*** ** * ** ***

### 加入範例

模型可以接受多個輸入作為範例，以理解您想要的
輸出。加入這些範例能幫助模型辨識模式，
並將給定圖片與回應之間的關係套用到新的
範例上。這稱為*「少樣本」(few-shot) 學習*。

在以下範例中，初始輸出是一個完整的句子，且
包含國家 (Brazil)。如果偏好的輸出只需要城市，而不
需要國家，那麼在提示詞中加入少樣本範例，就能引導
模型以該格式回應。

| **提示詞** | **模型回應** |
|---|---|
| ![位於巴西里約熱內盧的救世基督像。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/redeemer.png) *判斷該地標所在的城市。* | 該地標是位於巴西里約熱內盧的救世基督像。 |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| *判斷該地標所在的城市。* ![位於義大利羅馬的羅馬競技場。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/colosseum.png) | city: Rome, landmark: the Colosseum. |
| ![位於中國北京的紫禁城。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/forbidden-city.png) | city: Beijing, landmark: Forbidden City |
| ![位於巴西里約熱內盧的救世基督像。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/redeemer.png) | city: Rio de Janeiro, landmark: Christ the Redeemer statue |

### 將複雜工作拆分為較小的工作

對於同時需要視覺理解與推理的複雜工作，
請將工作拆分為較小、較直接的步驟，或
直接在提示詞中要求模型逐步思考。

| 提示詞 | 模型回應 |
|---|---|
| ![三捲衛生紙的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg) *我的衛生紙什麼時候會用完？* | 很快，你只剩下 3 捲了。 |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![三捲衛生紙的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg) 1. *首先，數一數這張圖片中有幾捲衛生紙。* 2. *接著，判斷一般人每天使用多少衛生紙。* 3. *計算這些衛生紙可以用多久。* | 1. 這張圖片中有 3 捲衛生紙。 2. 一般人每天約使用 20 張衛生紙。 3. 如果每捲有 200 張，那麼每捲約可使用 10 天。因此，3 捲約可使用一個月。 |

數學問題或其他類型的文字問題也可以拆分為較小的工作。

| **提示詞** | **回應** |
|---|---|
| ![數學數列 b 的圖片。b(1) = 15，且 b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg) 這個數列的第 4 項是多少？ | -135 |

模型的回應不正確。請試著要求模型在回答提示詞之前先解析問題。

| **提示詞** | **回應** |
|---|---|
| ![數學數列 b 的圖片。b(1) = 15，且 b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg) 先解析圖片中的公式。然後根據公式回答「這個數列的第 4 項是多少？」。 | *點擊展開結果* $$b(n) = b(n-1) \* (-3)$$ $$b(1) = 15$$ 1. 將 n = 4 代入公式： $$b(4) = b(4-1) \* (-3)$$ $$b(4) = b(3) \* (-3)$$ 2. 我們不知道 b(3) 的值，所以將 n = 3 代入公式： $$b(3) = b(3-1) \* (-3)$$ $$b(3) = b(2) \* (-3)$$ 3. 我們不知道 b(2) 的值，所以將 n = 2 代入公式： $$b(2) = b(2-1) \* (-3)$$ $$b(2) = b(1) \* (-3)$$ 4. 我們知道 b(1) 的值是 15，所以將它代入公式： $$b(2) = 15 \* (-3)$$ $$b(2) = -45$$ 5. 現在我們知道 b(2) 的值了，將它代入 b(3) 的公式： $$b(3) = b(2) \* (-3)$$ $$b(3) = -45 \* (-3)$$ $$b(3) = 135$$ 6. 現在我們知道 b(3) 的值了，將它代入 b(4) 的公式： $$b(4) = b(3) \* (-3)$$ $$b(4) = 135 \* (-3)$$ $$b(4) = -405$$ 因此，這個數列的第 4 項是 -405。 |

如要讓回應更加精簡，您可以要求模型
逐步思考提示詞。

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![數學數列 b 的圖片。b(1) = 15，且 b(n) = b(n-1) * (-3)。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/math.jpg) 這個數列的第 4 項是多少？請逐步思考。 | 第一項是 15。第二項是 b(1) \* (-3) = 15 \* (-3) = -45。第三項是 b(2) \* (-3) = -45 \* (-3) = 135。第四項是 b(3) \* (-3) = 135 \* (-3) = -405。 |

### 指定輸出格式

當需要特定格式時，您可以指示模型在輸出中使用該格式。

| 提示詞 | 模型回應 |
|---|---|
| ![Excel 試算表的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/excel-example.png) 將這張圖片中的表格解析為 Markdown 格式 | ``` | Subject   | Status      | Time    | Start date | Due on     | |---|---|---|---|---| | Math      | Done        | 1.5 hrs | 11/29/2023 | 12/1/2023  | | Geography | Done        | 30 min  | 12/2/2023  | 12/4/2023  | | Physics   | In progress | 2 hrs   | 12/3/2023  | 12/5/2023  | | Biology   | Not started | 6 hrs   | 11/2/2016  | 12/6/2023  | ``` |

| **提示詞** | **模型回應** |
|---|---|
| ![一餐含有蝦子、蛤蜊和其他食材的餐點圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/spanish-meal.png) 以 JSON 格式提供下列所有屬性的清單：ingredients、type of cuisine、vegetarian or not | { "ingredients": [ "rice", "shrimp", "clams", "mussels", "peas", "tomatoes", "onions", "garlic", "olive oil", "paprika", "salt", "pepper" ], "type of cuisine": "Spanish", "vegetarian": false } |

## 多模態提示詞疑難排解

提示詞的疑難排解可能包括改善提示詞的用語、
引導提示詞的焦點，或調整參數。這些不同的
方法能帶來更好的結果，尤其是在判斷出問題的根本
原因之後。

### 聚焦圖片的相關部分

如要改善回應，請指出圖片中哪些部分與
提示詞最相關。

| 提示詞 | 模型回應 |
|---|---|
| ![一盒尿布側面的圖片；盒子上寫著數字 198。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/diapers.png) 這盒尿布可以讓寶寶用幾天？ | 這盒尿布在用完之前可以使用 198 天。 |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![一盒尿布側面的圖片；盒子上寫著數字 198。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/diapers.png) 這盒尿布在用完之前可以用多久？請使用盒子上顯示的體重來判斷孩子的年齡，並使用盒中尿布的總數量。將總數量除以孩子每天用掉的尿布數量。 | 這盒尿布共有 198 片。盒子上標示這款尿布適用於體重 22-37 磅的孩子。這個體重範圍的孩子平均年齡可能介於 1 到 2 歲之間。2 歲的孩子通常每天用掉 6 片尿布，因此，這盒尿布約可使用 33 天 (198/6)。 |

### 讓模型的回應配合輸入內容

要求模型在執行提示詞中的工作之前，先描述圖片。

| 提示詞 | 模型回應 |
|---|---|
| ![一個人正在打包行李箱的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg) ![購物中心空無一人的走廊圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg) ![三捲衛生紙的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg) ![烏雲在海面上散開的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg) 這些圖片有什麼共同點？ | 這四張圖片都是風景攝影的範例。 |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![一個人正在打包行李箱的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg) ![購物中心空無一人的走廊圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg) ![三捲衛生紙的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg) ![烏雲在海面上散開的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg) 首先，詳細描述每張圖片的內容。這些圖片有什麼共同點？ | 第一張圖片顯示一個人正在打包行李箱。第二張圖片顯示購物中心裡一條空無一人的走廊。第三張圖片顯示一捲衛生紙。第四張圖片顯示一片黑暗且波濤洶湧的海洋。這些圖片的共同點是它們都是閾限空間 (liminal spaces) 的範例。閾限空間是介於另外兩個地方或情境之間的地方或情境。它們通常帶有不確定或模糊不清的感覺。第一張圖片顯示這個人正介於在家與旅行途中之間。第二張圖片顯示介於兩家商店之間的走廊。第三張圖片是衛生紙，可以代表浴室。浴室是私人與公共領域之間的過渡空間，是我們準備進入或離開外面世界的地方。第四張圖片顯示介於平靜與暴風雨之間的海洋。閾限空間既可能令人興奮，也可能令人不安。它們可以是新開始的地方，也可以是結束的地方。它們可以是反思的地方，也可以是行動的地方。 |

您可以明確要求模型參照圖片中的內容。

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![一個人正在打包行李箱的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/packing.jpg) ![購物中心空無一人的走廊圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/mall.jpg) ![三捲衛生紙的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/toilet-paper.jpg) ![烏雲在海面上散開的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/ocean.jpg) 這些圖片有什麼共同點？請在回應中參照圖片中的內容。 | 所有圖片都與旅行有關。第一張圖片顯示一個人正在打包行李箱，第二張圖片顯示購物中心裡一條空無一人的走廊，第三張圖片顯示一疊衛生紙，第四張圖片顯示一片黑暗且波濤洶湧的海洋。這些圖片都與旅行有關，因為它們都是人們旅行時需要或會用到的事物。第一張圖片顯示一個人正在打包行李箱，這是人們要去旅行時會做的事。第二張圖片顯示購物中心裡一條空無一人的走廊，這是人們經常去購買旅行用品的地方。第三張圖片顯示一疊衛生紙，這是人們旅行時經常用到的物品。第四張圖片顯示一片黑暗且波濤洶湧的海洋，這是人們旅行時經常會遇到的景象。 |

同樣的技巧也適用於創意輸出。明確要求模型納入
圖片中的元素；這能改善輸出。

| 提示詞 | 模型回應 |
|---|---|
| ![一隻棕色兔子的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/rabbit.jpg) 你能為我寫一首關於這張圖片的詩嗎？ | ``` Little bunny, so soft and brown, Hopping through the field, up and down. Your ears so long, your tail so small, You're the cutest creature of them all. ``` ``` You nibble on the grass, so green and sweet, And hop away when you see me. But I'll always be your friend, Little bunny, until the very end. ``` |

| **更新後的提示詞** | **改善後的回應** |
|---|---|
| ![一隻棕色兔子的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/rabbit.jpg) 你能為我寫一首關於這張圖片、具描寫性且戲劇化的詩，並加入地點嗎？ | ``` Little bunny on the green, Ears so long, so keen. What do you see out there, In the distance, where you stare? ``` ``` Is it the ocean blue, Sparkling in the sun's hue? Or the waves that crash and roar, A rhythm that you adore? ``` ``` Little bunny, tell me true, What captures your attention so? Is it the salty breeze, Or the seagulls' cries that please? ``` ``` Perhaps it's the vastness of it all, A world so big and small. A place where dreams can roam, And adventures can be sown. ``` ``` Little bunny, I wonder what you dream, As you sit on the grass, so serene. Do you yearn to explore the deep, Or stay on land, where you can leap? ``` ``` Whatever it may be, little bunny, Keep that spark of wonder burning brightly. For in your dreams and aspirations, Lies a world waiting for your creation. ``` |

### 判斷提示詞失敗的原因

提示詞失敗，可能是因為模型完全不理解圖片，或
是因為它之後沒有執行正確的推理步驟。如要
區分這兩種原因，請要求模型描述圖片中的內容。

在這個範例中，如果模型回應的點心與茶搭配起來似乎出人意料
(例如爆米花)，請先判斷模型是否辨識出
圖片中含有茶。

| 提示詞 | 疑難排解用提示詞 |
|---|---|
| ![一套茶具的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png) 有什麼點心是我可以在 1 分鐘內做好、又適合搭配這個的？ | ![一套茶具的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png) 描述這張圖片中的內容。 |

要求模型說明其推理過程，有助於縮小範圍，判斷推理的哪個部分
出了問題 (如果有的話)。

| 提示詞 | 疑難排解用提示詞 |
|---|---|
| ![一套茶具的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png) 有什麼點心是我可以在 1 分鐘內做好、又適合搭配這個的？ | ![一套茶具的圖片。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/tea-set.png) 有什麼點心是我可以在 1 分鐘內做好、又適合搭配這個的？請說明原因。 |

### Cloud Storage 存取與權限疑難排解

Agent Platform 如何驗證及限制 Cloud Storage (`gs://`) URI，取決於 API 端點：

- **`generateContent` 與 Agent Studio**：Agent Platform 使用呼叫專案的 Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) 存取 `gs://` 物件，而非您的個人使用者憑證，且支援的 `gs://` URI 數量以各模態的模型項目上限為準 (圖片與 PDF 合計 3,000 個、音訊檔案 1,000 個、影片 10 個，加入純文字檔案時多模態檔案合計最多 6,500 個，每個檔案上限為 2 GiB 減 500 KiB)。
- **Interactions API**：模型互動請求會先以呼叫者的憑證檢查 `storage.objects.get` 權限，作為前置檢查步驟，之後才由呼叫專案的 Agent Platform Service Agent 從 Cloud Storage 擷取物件。對於跨專案的 Cloud Storage 值區，或具有自訂 IAM 政策的 Cloud Storage 值區，經驗證的呼叫者與服務代理程式都需要讀取權限。請求在目前的對話輪次以及任何連結的 `previous_interaction_id` 歷史記錄中，最多支援 100 個不同的 `gs://` URI。Interactions API 的設定與錯誤處理方式，請參閱 [存取已上傳的 Cloud Storage 檔案](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files)。

如果請求在存取 Cloud Storage 輸入檔案時因權限錯誤而失敗 (`HTTP 403`)，請檢查下列事項：

1. **在 Cloud Storage 值區上授予 Storage Object Viewer**：確保呼叫專案的 Agent Platform Service Agent 在存放檔案的 Cloud Storage 值區上具有 `Storage Object Viewer` (`roles/storage.objectViewer`) 角色 (對於 Interactions API 請求，也請將 `roles/storage.objectViewer` 授予經驗證的呼叫主體)：

   ```bash
   gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
     --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com" \
     --role="roles/storage.objectViewer"
   ```
2. **跨專案 Cloud Storage 值區存取**：如果 Cloud Storage 值區位於與您的 Agent Platform 專案不同的 Google Cloud 專案中，請將 `roles/storage.objectViewer` 授予發出 Agent Platform 請求之專案的服務代理程式 (呼叫 Interactions API 時，也授予呼叫主體)。

3. **接地與工具相容性**：處理 Cloud Storage 媒體輸入時，請確保已在設定面板中停用 [使用 Google 搜尋接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)，或確認工具與您所選模型版本的相容性。

### 調整取樣參數

在每個請求中，您傳送給模型的不只是多模態提示詞，還有一組取樣
參數。模型會因不同的參數值而產生不同的結果。請試驗不同的參數，為工作取得最佳
值。最常調整的參數如下：

- [Temperature](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt#temperature)
- [top-P](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt#top-p)

#### Temperature

Temperature 用於回應產生期間的取樣，發生在
套用 top-P 與 top-K 時。Temperature 控制 token 選取的隨機程度。較低的 temperature 適合需要更
具確定性、較不開放或較不具創意回應的提示詞，而較高的
temperature 則能帶來更多樣或更具創意的結果。temperature 為
0 時具有確定性，意味著最有可能被選中的是機率最高的回應。

對於大多數使用情境，請從 temperature 0.4 開始。如果您需要更
具創意的結果，請提高 temperature。如果您觀察到明顯的
幻覺，請降低 temperature。

#### Top-P

Top-P 會改變模型選取輸出 token 的方式。token 會依機率
由最高到最低選取，直到其機率總和等於
top-P 值為止。舉例來說，如果 token A、B 和 C 的機率分別為 0.6、
0.3、0.1，而 top-P 值為 0.9，那麼模型會使用 temperature 從 A 或 B 中選出
下一個 token，並將 C 排除在候選之外。

指定較低的值可獲得隨機性較低的回應，指定較高的值則可獲得隨機性較高的
回應。top-P 的預設值為 1.0。

## 後續步驟

- 使用 [Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt) 試用快速入門教學課程。
- 如要開始使用 Gemini API，請參閱 [Gemini API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt)。
