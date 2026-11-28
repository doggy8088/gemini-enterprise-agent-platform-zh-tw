---
title: "初學者指南"
original_title: "Beginners Guide"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide"
lastmod: "2026-11-20T00:25:16+00:00"
---

## 簡介

本初學者指南介紹 AutoML。如要瞭解 AutoML 與自訂訓練之間的主要差異，請參閱[選擇訓練方法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/training-methods.md.txt)。

想像一下：

- 您在數位零售商的行銷部門工作。
- 您正在進行一個辨識建築物類型的建築專案。
- 您的企業在網站上有聯絡表單。

手動整理圖片與表格既繁瑣又耗時。教電腦自動辨識並標記內容吧。

### Image

您與一個建築保存委員會合作，該委員會正試圖辨識您城市中具有一致建築風格的社區。您有數十萬張住宅快照需要篩選。然而，試圖手動分類所有這些圖片既繁瑣又容易出錯。幾個月前，一位實習生標記了其中幾百張，但沒有其他人看過這些資料。如果能教您的電腦為您完成這項審查，該有多好！

![introduction](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/intro_image-version.png)

### Tabular

您在數位零售商的行銷部門工作。您與您的團隊正在根據顧客角色，建立個人化電子郵件計畫。您已建立這些角色，行銷電子郵件也已準備就緒。現在您必須建立一個系統，根據零售偏好與消費行為，將顧客分入每個角色，即使他們是新顧客也一樣。為了最大化顧客參與度，您也想預測他們的消費習慣，以便最佳化寄送電子郵件的時機。

![Intro to tabular](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/intro_tables-version.png)

由於您是數位零售商，您擁有顧客及其購買記錄的資料。但新顧客呢？傳統方法可以為具有長期購買歷史的現有顧客計算這些值，但對歷史資料很少的顧客表現不佳。如果您可以建立一個系統來預測這些值，並提高您向所有顧客提供個人化行銷計畫的速度呢？

幸運的是，機器學習與 Agent Platform 非常適合解決這些問題。

本指南將引導您瞭解 Agent Platform 如何處理 AutoML 與模型，並說明 Agent Platform 解決的問題類型。

#### 關於公平性的說明

Google 致力於在遵循[負責任的 AI 做法](https://ai.google/responsibilities/responsible-ai-practices/)方面取得進展。為了實現這一點，我們的 ML 產品（包括 AutoML）都是圍繞公平性與[以人為本的機器學習](https://medium.com/google-design/human-centered-machine-learning-a770d10562cd)等核心原則設計的。

### 為什麼 Agent Platform 是解決此問題的合適工具？

傳統程式設計要求程式設計師指定電腦要遵循的逐步指示。顏色、角度、解析度與光線存在太多變化，需要編寫過多的規則，才能告訴機器如何做出正確決策。很難想像該從何開始。或者，顧客留言使用廣泛而多樣的詞彙與結構，過於多樣，簡單的規則集無法捕捉。如果您試圖建立手動篩選器，很快就會發現您無法分類大多數顧客留言。您需要一個可以泛化到各種留言的系統。在特定規則序列必然會指數級擴張的情境中，您需要一個可以從範例中學習的系統。

幸運的是，機器學習可以解決這些問題。

### Agent Platform 如何運作？

Agent Platform 涉及**監督式學習工作**，以達成選定的結果。演算法與訓練方法的具體細節，會根據使用案例而改變。機器學習存在許多不同的子類別，全都解決不同的問題，並在不同的限制下運作。

### Image

您使用範例圖片來訓練、測試與驗證機器學習模型，這些圖片針對分類標註了標籤，或針對物件偵測同時標註了標籤*與*邊界框。使用監督式學習，您可以訓練模型，辨識圖片中您關心的模式與內容。

### Tabular

您使用範例資料訓練機器學習模型。Agent Platform 使用表格（結構化）資料，訓練機器學習模型對新資料進行推論。資料集中的一個資料欄稱為目標，是您的模型將學習預測的對象。其他若干資料欄是輸入（稱為特徵），模型將從中學習模式。您只需變更目標欄與訓練選項，就可以使用相同的輸入特徵建構多種模型。從電子郵件行銷範例來看，這意味著您可以建構具有相同輸入特徵、但目標推論不同的模型。一個模型可以預測顧客的角色（類別目標），另一個模型可以預測他們的每月支出（數值目標），另一個模型可以預測您產品未來三個月的每日需求（數值目標序列）。

![how automl table works](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/how-automl-table-works.png)

## Agent Platform 工作流程

Agent Platform 使用標準的機器學習工作流程：

1. 收集您的資料：根據您想達成的結果，決定訓練與測試模型所需的資料。
2. 準備您的資料：確保您的資料格式正確且已標記。
3. 訓練：設定參數並建構您的模型。
4. 評估：檢視模型指標。
5. 部署與推論：讓您的模型可供使用。

### Data Preparation

但在您開始收集資料之前，請先思考您試圖解決的問題。這將決定您的資料需求。

#### 評估您的使用案例

從您的問題開始：您想達成什麼結果？

### Image

在彙整資料集時，務必從您的使用案例開始。您可以從下列問題開始：

- 您試圖達成什麼結果？
- 為了達成此結果，您需要辨識哪些類別或物件？
- 人類是否能辨識這些類別？雖然 Agent Platform 可以處理比人類在任何時刻能記住與指派的更大數量級的類別，但如果人類無法辨識特定類別，Agent Platform 也會很困難。
- 哪些範例最能反映您的系統將看到並試圖分類的資料類型與範圍？

### Tabular

目標欄是哪種資料？您能存取多少資料？根據您的答案，Agent Platform 會建立解決您使用案例所需的模型：

- **二元分類**模型預測二元結果（兩個類別之一）。將其用於是或否的問題，例如預測顧客是否會購買訂閱。在其他條件相同下，二元分類問題所需的資料比其他模型類型少。
- **多類別分類**模型從三個或更多離散類別中預測一個類別。將其用於分類事物。對於零售範例，您會想建構多類別分類模型，將顧客區隔為不同的角色。
- **預測**模型預測值序列。例如，作為零售商，您可能想預測產品未來 3 個月的每日需求，以便提前適當備貨。
- **迴歸**模型預測連續值。對於零售範例，您會想建構迴歸模型，預測顧客下個月將花費多少。

#### 收集您的資料

在確立您的使用案例後，收集能讓您建立所需模型的資料。

### Image

![gather enough data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/gather-your-data.png)
在您確立需要哪些資料後，必須找到取得資料的方法。您可以先考慮貴組織收集的所有資料。您可能會發現，您已經在收集訓練模型所需的相關資料。如果您沒有這些資料，可以手動取得，或外包給第三方供應商。

#### 在每個類別中納入足夠的已標記範例

![include enough data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/include-enough-data.png)
Vertex AI Training 要求的最低限度是每個類別／標籤 100 個圖片範例。成功辨識標籤的可能性，會隨著每個標籤高品質範例的數量而提高；一般而言，您能帶入訓練過程的已標記資料越多，模型就越好。**目標是每個標籤至少 1000 個範例**。

#### 在各類別間平均分配範例

重要的是，為每個類別擷取大致相似數量的訓練範例。即使您某個標籤有大量資料，最好每個標籤都有平均的分配。想瞭解原因，想像您用來建構模型的圖片中，有 80% 是現代風格的獨棟住宅照片。在標籤分配如此不平衡的情況下，您的模型很可能會學到，永遠告訴您照片是現代獨棟住宅是安全的，而不願冒險嘗試預測不常見的標籤。這就像編寫一份選擇題測驗，幾乎所有正確答案都是「C」，很快，精明的考生就會發現，他可以每次都回答「C」，甚至不用看題目。

![distribute evenly](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/distribute-evenly-image.png)

我們瞭解，為每個標籤取得大致相等數量的範例，並非總是可行。某些類別的高品質、無偏誤範例可能更難取得。在這種情況下，您可以遵循這個經驗法則：範例數量最少的標籤，應至少擁有範例數量最多標籤的 10% 範例。因此，如果最大的標籤有 10,000 個範例，最小的標籤應至少有 1,000 個範例。

#### 擷取問題空間中的變化

基於類似的原因，請盡量確保您的資料能擷取問題空間的多樣性與多樣化。模型訓練過程看到的選擇越廣泛，它就越容易泛化到新範例。例如，如果您試圖將消費電子產品照片分類，模型在訓練中接觸到的消費電子產品種類越廣泛，它就越有可能區分新型號的平板電腦、手機或筆記型電腦，即使它以前從未見過該特定型號。

![capture variation](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/capture-variation.png)

#### 使資料與模型的預期輸出相符

![match data to intended output](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/match-data-to-intended-output-image.png)

尋找在視覺上與您計畫進行推論的對象相似的圖片。如果您試圖分類全都是在下雪的冬季天氣拍攝的房屋圖片，您可能無法從僅在晴天拍攝的房屋圖片上訓練的模型獲得良好效能，即使您已用您感興趣的類別標記它們，因為光線與景色可能差異大到足以影響效能。理想情況下，您的訓練範例是來自您計畫使用模型分類的同一資料集的真實世界資料。

### Tabular

![test set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/gather-your-data.png)
在您確立使用案例後，您需要收集資料來訓練模型。資料取得與準備，是建構機器學習模型的關鍵步驟。您可用的資料，決定了您可以解決的問題類型。您有多少可用資料？您的資料與您試圖回答的問題相關嗎？在收集資料時，請牢記以下關鍵考量。

#### 選取相關特徵

特徵是用於模型訓練的輸入屬性。特徵是您的模型辨識模式以進行推論的方式，因此它們需要與您的問題相關。例如，若要建構預測信用卡交易是否為詐欺的模型，您需要建構一個包含買方、賣方、金額、日期與時間，以及所購物品等交易詳情的資料集。其他有用的特徵，可能是買方與賣方的歷史資訊，以及所購物品涉及詐欺的頻率。還有哪些特徵可能相關？

考慮簡介中的零售電子郵件行銷使用案例。以下是您可能需要的一些特徵欄：

- 已購物品清單（包括品牌、類別、價格、折扣）
- 已購物品數量（過去一天、一週、一個月、一年）
- 花費金額總和（過去一天、一週、一個月、一年）
- 每件物品每天的總銷售量
- 每件物品每天的總庫存量
- 您是否在特定日子進行促銷
- 購物者的已知人口統計資料

#### 納入足夠的資料

![include enough data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/include-enough-data.png)
一般而言，您擁有的訓練範例越多，結果就越好。所需範例資料的數量，也會隨著您試圖解決的問題的複雜度而擴展。與多類別模型相比，您不需要那麼多資料就能獲得準確的二元分類模型，因為從兩個類別中預測一個類別，比從許多類別中預測要不複雜得多。

沒有完美的公式，但有建議的範例資料最低量：

- **Classification** 問題：50 列 x 特徵數量
- **Forecasting** 問題：
  - 5000 列 x 特徵數量
  - 時間序列識別碼欄中 10 個不重複值 x 特徵數量
- **Regression** 問題：200 x 特徵數量

#### 擷取變化

您的資料集應擷取問題空間的多樣性。模型在訓練期間看到的範例越有多樣性，它就越容易泛化到新的或較不常見的範例。想像一下，如果您的零售模型僅使用冬季的購買資料訓練。它能成功預測夏季服裝偏好或購買行為嗎？

<br />

#### 準備您的資料

### Image

![gather enough data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/prepare-data.png)
在您決定何者適合您（手動分割或預設分割）後，您可以使用下列其中一種方法，在 Agent Platform 中新增資料：

- 您可以從電腦或從 Cloud Storage，以可用格式（CSV 或 [JSON Lines](https://jsonlines.org/)）匯入資料，標籤（以及必要時的邊界框）內嵌其中。如需匯入檔案格式的詳細資訊，請參閱[準備您的訓練資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data.md.txt)。如果您想手動分割資料集，可以在 CSV 或 JSON Lines 匯入檔案中指定分割。
- 如果您的資料尚未標註，您可以上傳未標記的圖片，並使用 Google Cloud 主控台套用註解。您可以在同一組圖片的多個[註解集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/create-annotation-set.md.txt)中管理這些註解。例如，對於同一組圖片，您可以有一個包含邊界框與標籤資訊的註解集來進行物件偵測，也可以有另一個僅包含標籤註解的註解集來進行分類。

### Tabular

![prepare data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/prepare-data.png)
在您辨識出可用資料後，需要確保它已準備好進行訓練。如果您的資料有偏誤，或包含遺失或錯誤的值，這會影響模型的品質。在開始訓練模型之前，請考慮以下事項。[瞭解詳情](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview.md.txt)。

#### 防止資料洩漏與訓練-服務偏差

資料洩漏是指您在訓練期間使用輸入特徵，這些特徵「洩漏」了您試圖預測的目標資訊，而這些資訊在模型實際提供服務時無法取得。當與目標欄高度相關的特徵被納入輸入特徵之一時，可以偵測到這一點。例如，如果您正在建構模型，預測顧客是否會在下個月註冊訂閱，而輸入特徵之一是該顧客未來的訂閱付款。這可能導致測試期間模型效能強勁，但在部署到正式環境時卻不然，因為未來的訂閱付款資訊在提供服務時無法取得。

訓練-服務偏差是指訓練期間使用的輸入特徵，與提供服務時提供給模型的特徵不同，導致正式環境中的模型品質不佳。例如，建構模型來預測每小時溫度，但僅使用包含每週溫度的資料進行訓練。另一個範例：在預測學生輟學時，訓練資料中總是提供學生的成績，但在提供服務時不提供此資訊。

瞭解您的訓練資料，對於防止資料洩漏與訓練-服務偏差很重要：

- 在使用任何資料之前，請確保您知道資料的含義，以及是否應將其用作特徵
- 檢查 Train 分頁中的相關性。高相關性應標記以供審查。
- 訓練-服務偏差：請確保您僅向模型提供在提供服務時以完全相同形式可用的輸入特徵。

#### 清理遺失、不完整與不一致的資料

範例資料中常見遺失與不準確的值。請花時間審查，並在可能時，在使用資料進行訓練之前提高資料品質。遺失值越多，您的資料對訓練機器學習模型的用處就越小。

- 檢查您的資料是否有遺失值，並在可能時更正它們，或如果該欄設為可為 null，則將值留空。Agent Platform 可以處理遺失值，但如果所有值都可用，您更有可能獲得最佳結果。
- 對於預測，檢查訓練列之間的間隔是否一致。Agent Platform 可以填補遺失值，但如果所有列都可用，您更有可能獲得最佳結果。
- 透過更正或刪除資料錯誤或雜訊來清理您的資料。使您的資料一致：審查拼字、縮寫與格式。

#### 匯入後分析您的資料

Agent Platform 在資料集匯入後，提供資料集的總覽。審查您匯入的資料集，確保每個資料欄都有正確的變數類型。Agent Platform 會根據資料欄的值自動偵測變數類型，但最好逐一審查。您也應審查每個資料欄的可為 null 性，這決定了資料欄是否可以有遺失或 NULL 值。

### Train model

### Image

#### 考慮 Agent Platform 如何使用您的資料集建立自訂模型

您的資料集包含訓練、驗證與測試集。如果您未指定分割（請參閱[準備您的資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide.md.txt#prepare-data)），則 Agent Platform 會自動使用您 80% 的圖片進行訓練、10% 進行驗證、10% 進行測試。

![training validation test sets](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/training-validation-test-sets.png)

##### Training Set

![training set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/training-set.png)
您絕大多數的資料應在訓練集中。這是您的模型在訓練期間「看到」的資料：它用於學習模型的參數，即神經網路節點之間連接的權重。

##### Validation Set

![validation set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/validation-set.png)
驗證集，有時也稱為「dev」集，也在訓練過程中使用。在模型學習架構於訓練過程的每次迭代中納入訓練資料後，它會使用模型在驗證集上的效能，來調整模型的超參數，這些變數指定了模型的結構。如果您試圖使用訓練集來調整超參數，模型很可能會最終過度聚焦於您的訓練資料，並且難以泛化到與其不完全相符的範例。使用稍微新穎的資料集來微調模型結構，意味著您的模型將能更好地泛化。

##### Test Set

![test set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/test-set.png)
測試集完全不參與訓練過程。一旦模型完全完成訓練，我們會使用測試集作為模型的全新挑戰。您的模型在測試集上的效能，旨在讓您對模型在真實世界資料上的表現有相當好的瞭解。

##### Manual splitting

![manual splitting](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/manual-splitting.png)
您也可以自行分割資料集。當您想對過程行使更多控制，或有特定範例您確定想納入模型訓練生命週期的某個部分時，手動分割資料是很好的選擇。

### Tabular

在資料集匯入後，下一步是訓練模型。Agent Platform 會以訓練預設值生成可靠的機器學習模型，但您可能想根據使用案例調整部分參數。

盡量選取盡可能多的特徵欄進行訓練，但請審查每一欄，確保其適合訓練。特徵選取請牢記以下事項：

- 不要選取會產生雜訊的特徵欄，例如每列都有不重複值的隨機指派識別碼欄。
- 確保您瞭解每個特徵欄及其值。
- 如果您從一個資料集建立多個模型，請移除不屬於目前推論問題的目標欄。
- 回顧公平性原則：您是否正以可能導致對邊緣化群體有偏誤或不公平決策的特徵訓練模型？

#### Agent Platform 如何使用您的資料集

您的資料集將被分割為訓練、驗證與測試集。Agent Platform 套用的預設分割，取決於您正在訓練的模型類型。必要時，您也可以指定分割（手動分割）。如需詳細資訊，請參閱 [About data splits for AutoML models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/ml-use#default)。
![training validation test sets](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/training-validation-test-sets.png)

##### Training Set

![training set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/training-set.png)
您絕大多數的資料應在訓練集中。這是您的模型在訓練期間「看到」的資料：它用於學習模型的參數，即神經網路節點之間連接的權重。

##### Validation Set

![validation set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/validation-set.png)
驗證集，有時也稱為「dev」集，也在訓練過程中使用。在模型學習架構於訓練過程的每次迭代中納入訓練資料後，它會使用模型在驗證集上的效能，來調整模型的超參數，這些變數指定了模型的結構。如果您試圖使用訓練集來調整超參數，模型很可能會最終過度聚焦於您的訓練資料，並且難以泛化到與其不完全相符的範例。使用稍微新穎的資料集來微調模型結構，意味著您的模型將能更好地泛化。

##### Test Set

![test set](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/test-set.png)
測試集完全不參與訓練過程。在模型完全完成訓練後，Agent Platform 會使用測試集作為模型的全新挑戰。您的模型在測試集上的效能，旨在讓您對模型在真實世界資料上的表現有相當好的瞭解。

<br />

### Evaluate, test, and deploy your model

#### Evaluate model

### Image

在模型訓練後，您將收到模型效能的摘要。按一下 **evaluate** 或 **see full evaluation** 以查看詳細分析。

![gather enough data](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/evaluate-model.png)
偵錯模型，更多是偵錯資料而非模型本身。如果在您於推送至正式環境前後評估其效能時，模型在任何時候開始以非預期的方式運作，您應返回並檢查您的資料，看看可以在哪裡改進。

#### 我可以在 Agent Platform 中執行哪些分析？

> [!NOTE]
> **Note:** The following information applies to the classification objective only.

在 Agent Platform 評估區段中，您可以使用模型在測試範例上的輸出，以及常見的機器學習指標，來評估自訂模型的效能。在本節中，我們將涵蓋這些概念各自的含義。

<br />

- The model output
- The score threshold
- True positives, true negatives, false positives, and false negatives
- Precision and recall
- Precision/recall curves
- Average precision

#### 如何解讀模型的輸出？

Agent Platform 從您的測試資料中提取範例，為您的模型呈現全新的挑戰。對於每個範例，模型會輸出一系列數字，傳達它將每個標籤與該範例關聯的強度。如果數字很高，模型就有很高的信心，認為該標籤應套用到該文件。

![model output](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/model-output-image.png)

##### 什麼是 Score Threshold？

我們可以透過設定分數閾值，將這些機率轉換為二元的「開」／「關」值。分數閾值是指模型必須具備的信心水準，才能將類別指派給測試項目。Google Cloud 主控台中的分數閾值滑桿，是一個視覺工具，用於測試不同閾值對資料集中所有類別與個別類別的影響。如果您的分數閾值很低，您的模型將分類更多圖片，但在此過程中會有誤分類少數圖片的風險。如果您的分數閾值很高，您的模型分類的圖片較少，但誤分類圖片的風險較低。您可以在 Google Cloud 主控台中調整每個類別的閾值來進行實驗。然而，在正式環境中使用模型時，您必須在您這一方強制執行您找到的最佳閾值。

![threshold score](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/threshold-score-image.png)

##### 什麼是 True Positives、True Negatives、False Positives、False Negatives？

套用分數閾值後，模型做出的推論將屬於下列四個類別之一：

The thresholds you found optimal on your side.

![true positive negatives](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/true-positive-negatives-image.png)

我們可以使用這些類別來計算精確率與召回率，這些指標有助於我們衡量模型的有效性。

##### 什麼是精確率與召回率？

精確率與召回率有助於我們瞭解模型擷取資訊的效果如何，以及它遺漏了多少。精確率告訴我們，在所有被指派標籤的測試範例中，有多少實際上本應以該標籤分類。召回率告訴我們，在所有本應被指派標籤的測試範例中，有多少實際上被指派了標籤。

![precision recall](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/precision-recall-image.png)

##### 我應該最佳化精確率還是召回率？

根據您的使用案例，您可能想最佳化精確率或召回率。在決定哪種方法最適合您時，請考慮下列兩個使用案例。

###### Use Case: Privacy in images

假設您想建立一個系統，自動偵測敏感資訊並將其模糊化。

![harmless false positive](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/harmless-false-positive.png)

此情況下的偽陽性，是不需要模糊卻被模糊的事物，這可能令人困擾，但無害。

![harmful false negative](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/harmful-false-negative.png)

此情況下的偽陰性，是需要模糊卻未能被模糊的事物，例如信用卡，這可能導致身分盜用。

在此情況下，您會想最佳化召回率。此指標衡量在所有做出的推論中，有多少被遺漏。高召回率模型很可能會標記邊際相關的範例。這對於您的類別訓練資料稀缺的情況很有用。

###### Use case: Stock photo search

假設您想建立一個系統，為給定關鍵字尋找最佳的圖庫照片。

![false positive](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/false-positive-image.png)

此情況下的偽陽性，是傳回不相關的圖片。由於您的產品以僅傳回最佳配對圖片為傲，這將是重大失敗。

![false negative](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/false-negative-image.png)

此情況下的偽陰性，是未能為關鍵字搜尋傳回相關圖片。由於許多搜尋字詞都有數千張強力潛在配對的照片，這是可以接受的。

在此情況下，您會想最佳化精確率。此指標衡量在所有做出的推論中，有多少是正確的。高精確率模型很可能僅標記最相關的範例，這對於您的類別在訓練資料中常見的情況很有用。

##### 如何使用 Confusion Matrix？

![confusion matrix](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/confusion-matrix-image.png)

###### 如何解讀精確率-召回率曲線？

![precision recall curves](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/precision-recall-curves.png)

分數閾值工具可讓您探索所選分數閾值如何影響精確率與召回率。當您拖曳分數閾值列上的滑桿時，您可以看到該閾值將您置於精確率-召回率取捨曲線上的位置，以及該閾值如何個別影響您的精確率與召回率（對於多類別模型，在這些圖表上，精確率與召回率意味著用於計算精確率與召回率指標的唯一標籤，是我們傳回的標籤集中得分最高的標籤）。這有助於您在偽陽性與偽陰性之間找到良好的平衡。

一旦您選擇了對整個模型而言似乎可接受的閾值，請按一下個別標籤，看看該閾值在其每個標籤的精確率-召回率曲線上落在哪裡。在某些情況下，這可能意味著您會為少數標籤得到大量不正確的推論，這可能有助於您決定為這些標籤選擇自訂的每個類別閾值。例如，假設您查看您的房屋資料集，發現 0.5 的閾值對除「Tudor」之外的每種圖片類型都有合理的精確率與召回率，或許因為它是一個非常通用的類別。對於該類別，您看到大量的偽陽性。在此情況下，您可能決定在呼叫分類器進行推論時，僅為「Tudor」使用 0.8 的閾值。

###### 什麼是平均精確率？

衡量模型準確度的一個有用指標，是精確率-召回率曲線下的面積。它衡量您的模型在所有分數閾值上的表現。在 Agent Platform 中，此指標稱為 Average Precision。此分數越接近 1.0，您的模型在測試集上的表現就越好；對每個標籤隨機猜測的模型，平均精確率約為 0.5。

### Tabular

![evaluate model](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/evaluate-model.png)
模型訓練後，您將收到其效能摘要。模型評估指標是以模型在您資料集的一部分（測試資料集）上的表現為基礎。在決定您的模型是否已準備好與真實資料一起使用時，有幾個關鍵指標與概念需要考慮。

#### Classification metrics

##### Score threshold

考慮一個預測顧客是否會在明年購買夾克的機器學習模型。模型需要有多確定，才能預測給定顧客會購買夾克？在分類模型中，每個推論都會被指派一個**信心分數**，這是模型對預測類別正確性的確定程度的數值評估。**分數閾值**是決定給定分數何時轉換為是或否決策的數字；也就是說，您的模型在此值表示「是的，此信心分數夠高，可以得出此顧客將在明年購買外套的結論。

![evaluate thresholds](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/evaluate-threshold-tables.png)

如果您的分數閾值很低，您的模型將有誤分類的風險。因此，分數閾值應以給定使用案例為基礎。

##### Inference outcomes

套用分數閾值後，模型做出的推論將屬於四個類別之一。如要瞭解這些類別，再次想像一個夾克二元分類模型。在此範例中，陽性類別（模型試圖預測的對象）是顧客將在明年購買夾克。

- **True positive**：模型正確預測陽性類別。模型正確預測顧客購買了夾克。
- **False positive**：模型不正確地預測陽性類別。模型預測顧客購買了夾克，但他們並沒有。
- **True negative**：模型正確預測陰性類別。模型正確預測顧客沒有購買夾克。
- **False negative**：模型不正確地預測陰性類別。模型預測顧客沒有購買夾克，但他們購買了。

![prediction outcomes](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/beginner/images/prediction-outcomes-tables.png)

##### Precision and recall

精確率與召回率指標有助於您瞭解模型擷取資訊的效果如何，以及它遺漏了什麼。進一步瞭解[精確率與召回率](https://developers.google.com/machine-learning/crash-course/classification/precision-and-recall)。

- **Precision** 是正確的陽性推論所佔的比例。在所有顧客購買的推論中，有多少比例是實際購買？
- **Recall** 是模型正確預測的具有此標籤的資料列所佔的比例。在所有本可被辨識的顧客購買中，有多少比例被辨識出來？

根據您的使用案例，您可能需要最佳化精確率或召回率。

##### Other classification metrics

- AUC PR：精確率-召回率 (PR) 曲線下的面積。此值介於零與一之間，值越高表示模型品質越高。
- AUC ROC：接收者操作特徵 (ROC) 曲線下的面積。此值介於零與一之間，值越高表示模型品質越高。
- Accuracy：模型產生的分類推論中正確的比例。
- Log loss：模型推論與目標值之間的交叉熵。此值介於零與無限大之間，值越低表示模型品質越高。
- F1 score：精確率與召回率的調和平均數。如果您在精確率與召回率之間尋求平衡，且類別分配不均，F1 是有用的指標。

#### Forecasting and regression metrics

在模型建構後，Agent Platform 提供多種標準指標供您審查。如何評估模型沒有完美的答案；請結合您的問題類型與您想透過模型達成的目標，來考量評估指標。下列清單是 Agent Platform 可提供的部分指標總覽。

##### Mean absolute error (MAE)

MAE 是目標值與預測值之間絕對差異的平均值。它衡量一組推論中誤差的平均大小（目標值與預測值之間的差異）。而且由於它使用絕對值，MAE 不考慮關係的方向，也不指示效能不足或效能過高。評估 MAE 時，值越小表示模型品質越高（0 代表完美的預測器）。

##### Root mean square error (RMSE)

RMSE 是目標值與預測值之間平方差異平均值的平方根。RMSE 對離群值比 MAE 更敏感，因此如果您擔心大誤差，RMSE 可能是更有用的評估指標。與 MAE 類似，值越小表示模型品質越高（0 代表完美的預測器）。

##### Root mean squared logarithmic error (RMSLE)

RMSLE 是對數尺度下的 RMSE。RMSLE 對相對誤差比對絕對誤差更敏感，且更在意效能不足而非效能過高。

##### Observed quantile (forecasting only)

對於給定的目標分位數，觀察分位數顯示低於指定分位數推論值的觀察值實際比例。觀察分位數顯示模型與目標分位數的距離有多遠或多近。兩個值之間的差異越小，表示模型品質越高。

##### Scaled pinball loss (forecasting only)

衡量模型在給定目標分位數下的品質。數字越低表示模型品質越高。您可以比較不同分位數下的縮放 pinball loss 指標，來判定模型在這些不同分位數之間的相對準確度。

<br />

#### Test your model

### Image

Agent Platform 會自動使用您 10% 的資料（或者，如果您自行選擇資料分割，則使用您選擇的任何百分比）來測試模型，而「Evaluate」頁面會告訴您模型在該測試資料上的表現。但萬一您想對模型進行信心檢查，有幾種方法可以做到。最簡單的方法是在「Deploy & test」頁面上上傳幾張圖片，並查看模型為您的範例選擇的標籤。希望這符合您的期望。試試您預期收到的每種類型的圖片的幾個範例。

如果您想在自己的自動化測試中使用模型，「Deploy & test」頁面也會告訴您如何以程式設計方式呼叫模型。

### Tabular

評估模型指標，是您判定模型是否已準備好部署的主要方式，但您也可以用新資料測試它。上傳新資料，看看模型的推論是否符合您的期望。根據評估指標或以新資料測試的結果，您可能需要繼續改進模型的效能。

#### Deploy your model

### Image

當您對模型的效能感到滿意時，就可以使用模型了。這或許意味著正式環境規模的使用，或許是一次性的推論請求。根據您的使用案例，您可以透過不同方式使用模型。

#### Batch inference

批次推論對於一次提出許多推論請求很有用。批次推論是非同步的，意味著模型會等到處理完所有推論請求後，才傳回帶有推論值的 [JSON Lines](https://jsonlines.org/) 檔案。

#### Online inference

部署您的模型，使其可透過 REST API 用於推論請求。線上推論是同步的（即時的），意味著它會快速傳回推論結果，但每個 API 呼叫僅接受一個推論請求。如果您的模型是應用程式的一部分，且系統的某些部分依賴快速的推論周轉，線上推論就很有用。

### Tabular

當您對模型的效能感到滿意時，就可以使用模型了。這或許意味著正式環境規模的使用，或許是一次性的推論請求。根據您的使用案例，您可以透過不同方式使用模型。

#### Batch inference

批次推論對於一次提出許多推論請求很有用。批次推論是非同步的，意味著模型會等到處理完所有推論請求後，才傳回帶有推論值的 CSV 檔案或 BigQuery Table。

#### Online inference

部署您的模型，使其可透過 REST API 用於推論請求。線上推論是同步的（即時的），意味著它會快速傳回推論，但每個 API 呼叫僅接受一個推論請求。如果您的模型是應用程式的一部分，且系統的某些部分依賴快速的推論周轉，線上推論就很有用。

> [!NOTE]
> **Note:** Online inference is not available for forecasting models.

### Clean up

為了協助避免不必要的費用，請在模型未使用時取消部署模型。

當您使用完模型後，請刪除您建立的資源，以避免您的帳戶產生不必要的費用。

- [Hello image data: Clean up your project](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/image-classification-custom/cleanup.md.txt)
- [Hello tabular data: Clean up your project](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tutorials/tabular-automl/cleanup.md.txt)
