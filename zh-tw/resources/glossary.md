---
title: "詞彙表"
original_title: "Glossary"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/glossary"
lastmod: "2026-11-20T00:25:24+00:00"
---

-

  ##### **agent**

  - 在生成式 AI 的脈絡中，agent（代理程式）是一種軟體，能自主規劃並執行一系列動作以追求目標，甚至能應對新穎的情境。代理程式可用於各種應用，例如自然語言處理、機器學習與機器人技術。舉例來說，LLM 代理程式會使用語言模型來評估環境，並選擇有助於達成目標的動作。LLM 代理程式可用於生成文字、翻譯語言與回答問題。
-

  ##### **API endpoint**

  - API Endpoints 是服務設定的一個面向，用於指定網路位址，也就是服務端點（例如 aiplatform.googleapis.com）。
-

  ##### **Application Default Credentials (ADC)**

  - Application Default Credentials (ADC) 提供一種簡單的方式，取得呼叫 Google API 時所需的授權憑證。這最適合呼叫需要與應用程式相同身分與授權層級、且與使用者無關的情況。這是呼叫 Google Cloud API 時建議採用的授權方式，特別是當您建構的應用程式部署在 Google App Engine (GAE) 或 Compute Engine 虛擬機器上時。如需詳細資訊，請參閱 [How Application Default Credentials works](https://cloud.google.com/docs/authentication/application-default-credentials)。
-

  ##### **Approximate Nearest Neighbor (ANN)**

  - Approximate Nearest Neighbor (ANN) 服務是一種高規模、低延遲的解決方案，可為大型語料庫尋找相似的向量（更具體地說是「embeddings」）。如需詳細資訊，請參閱 [How to use Vector Search for semantic matching](https://cloud.google.com/vertex-ai/docs/vector-search/overview#how_to_use_for_semantic_matching)。
-

  ##### **artifact**

  - artifact（成品）是機器學習工作流程所產生及使用的離散實體或資料片段。artifact 的範例包括資料集、模型、輸入檔案與訓練記錄。
-

  ##### **Artifact Registry**

  - Artifact Registry 是一種通用的 artifact 管理服務，是在 Google Cloud 上管理容器及其他 artifact 的建議服務。如需詳細資訊，請參閱 [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview)。
-

  ##### **Artificial Intelligence (AI)**

  - 人工智慧（即 AI）是研究與設計看似具備「智慧」的機器的學科，也就是模仿人類或智力功能（例如機械運動、推理或解決問題）的機器。AI 最受歡迎的子領域之一是機器學習，它使用統計與資料驅動的方法來建立 AI。不過，有些人會交替使用這兩個詞彙。
-

  ##### **Augmented Reality (AR)**

  - 將算繪出的數位內容與現實世界內容融合，方式包括透過手機等顯示器呈現，或是疊加在透過眼鏡等光學裝置所看到的世界之上。數位內容應隨著相機或眼鏡的移動（取決於場景的算繪方式）進行追蹤，使其看起來像是現實世界的一部分。
-

  ##### **authentication**

  - 驗證用戶端（可能是使用者或另一個程序）身分的程序，目的是取得受保護系統的存取權。已證明其身分的用戶端即稱為已通過驗證。如需詳細資訊，請參閱 [Authentication methods at Google](https://cloud.google.com/docs/authentication)。
-

  ##### **Automatic side-by-side (AutoSxS)**

  - Automatic side-by-side (AutoSxS) 是一種模型輔助評估工具，可將兩個大型語言模型 (LLM) 並排比較。它可用於評估 Vertex AI Model Registry 中生成式 AI 模型的效能，或預先生成的推論結果。AutoSxS 使用 autorater 來決定哪個模型對提示詞給出較好的回應。AutoSxS 可隨需使用，其評估語言模型的表現與人類評分者相當。
-

  ##### **Automatic Speech Recognition (ASR,Speech to Text)**

  - 將口語（語音）自動轉錄為文字。
-

  ##### **AutoML**

  - 透過黑箱最佳化「學會學習」的機器學習演算法。如需詳細資訊，請參閱 [ML Glossary](https://developers.google.com/machine-learning/glossary#automl)。
-

  ##### **autorater**

  - autorater 是一種語言模型，會根據原始推論提示詞評估模型回應的品質。它用於 AutoSxS 管線中，比較兩個模型的推論結果並決定哪個模型表現最佳。如需詳細資訊，請參閱 [The autorater](https://cloud.google.com/vertex-ai/generative-ai/docs/models/side-by-side-eval#autorater)。
-

  ##### **baseline**

  - 用作參考點的模型，用於比較另一個模型（通常是更複雜的模型）表現的好壞。舉例來說，邏輯迴歸模型可以作為深度模型的良好基準。對於特定問題，基準可協助模型開發人員量化新模型必須達到的最低預期效能，新模型才算有用。如需詳細資訊，請參閱 [Baseline and target datasets](https://cloud.google.com/vertex-ai/docs/model-monitoring/set-up-model-monitoring#baseline_and_target_datasets)。
-

  ##### **batch**

  - 在一次訓練迭代中使用的範例集合。批次大小決定一個批次中的範例數量。
-

  ##### **batch size**

  - 一個批次中的範例數量。舉例來說，SGD 的批次大小為 1，而小批次的批次大小通常介於 10 到 1000 之間。批次大小在訓練與推論期間通常是固定的；不過，TensorFlow 允許動態批次大小。
-

  ##### **batch inference**

  - 批次推論會接收一組推論請求，並將結果輸出至單一檔案。如需詳細資訊，請參閱 [Overview of getting inferences on Vertex AI](https://cloud.google.com/vertex-ai/docs/predictions/overview#batch-inference)。
-

  ##### **bias**

  - 1. 對某些事物、人或群體的刻板印象、偏見或偏好，勝過其他對象。這些偏見會影響資料的收集與解讀、系統的設計，以及使用者與系統互動的方式。2. 由抽樣或報告程序引入的系統性誤差。
-

  ##### **bidrectional**

  - 用於描述會同時評估目標文字段落之前與之後文字的系統。相較之下，單向系統只會評估目標文字段落之前的文字。
-

  ##### **Bidirectional Encoder Representations from Transformers (BERT)**

  - BERT 是一種預訓練語言表徵的方法，也就是在大型文字語料庫（例如 Wikipedia）上訓練一個通用目的的「語言理解」模型，然後將該模型用於我們關心的下游 NLP 任務（例如問答）。BERT 的表現優於先前的方法，因為它是第一個用於預訓練 NLP 的無監督、深度雙向系統。
-

  ##### **Bilingual Evaluation Understudy (BLEU)**

  - 一種廣受歡迎的衡量方式，透過將機器翻譯演算法的輸出與一個或多個人工譯文比較，來評估其品質。
-

  ##### **boosting**

  - 在模型訓練中：boosting 可指用於增加訓練資料集規模與多樣性的資料擴增技術。其做法是轉換現有範例，產生額外的多樣化範例，藉此改善模型效能，尤其是在原始資料集有限時。
-

  ##### **bounding box**

  - 影片影格中物件的邊界框可以用兩種方式之一指定：(i) 使用由一組 x、y 座標組成的 2 個頂點，前提是它們是矩形的對角相對點。例如：x_relative_min, y_relative_min,,,x_relative_max,y_relative_max,, (ii) 使用全部 4 個頂點。如需詳細資訊，請參閱 [Prepare video data](https://cloud.google.com/vertex-ai/docs/video-data/object-tracking/prepare-data#csv)。
-

  ##### **bucket**

  - Cloud Storage 的最上層資料夾。值區名稱在 Cloud Storage 的所有使用者之間必須是唯一的。值區中包含檔案。如需詳細資訊，請參閱 [Product overview of Cloud Storage](https://cloud.google.com/storage/docs/introduction)。
-

  ##### **Chain-of-Thought**

  - 在生成式 AI 中，Chain-of-Thought (CoT) 是一種提示技術，鼓勵大型語言模型 (LLM) 在得出結論之前，明確詳述其推理過程。這包括提示模型展現它解決問題所採取的中間步驟，而不只是提供最終答案。這種方法能顯著改善 LLM 在複雜推理任務上的效能。
-

  ##### **chat**

  - 與 ML 系統（通常是大型語言模型）來回對話的內容。聊天中的先前互動（您輸入的內容以及大型語言模型的回應）會成為聊天後續部分的上下文。聊天機器人是大型語言模型的一種應用。
-

  ##### **checkpoint**

  - 在訓練期間或訓練完成後，擷取模型參數狀態的資料。舉例來說，在訓練期間，您可以：1. 停止訓練，可能是有意為之，也可能是某些錯誤造成的結果。2. 擷取檢查點。3. 稍後重新載入檢查點，可能是在不同的硬體上。4. 重新開始訓練。在 Gemini 中，檢查點是指在特定資料集上訓練的特定版本 Gemini 模型。
-

  ##### **classification model**

  - 推論結果為類別的模型。舉例來說，下列都是分類模型：預測輸入句子語言的模型（法文？西班牙文？義大利文？）。預測樹種的模型（楓樹？橡樹？猴麵包樹？）。預測特定醫療狀況為陽性或陰性類別的模型。
-

  ##### **classification metrics**

  - Vertex AI SDK for Python 支援的分類指標為混淆矩陣與 ROC 曲線。
-

  ##### **Cloud TPU**

  - 專為加速 Google Cloud 上機器學習工作負載而設計的專用硬體加速器。
-

  ##### **clustering**

  - 在生成式 AI 的脈絡中，clustering（叢集分析）是一種無監督機器學習技術，根據資料點的特徵將相似的資料點分組。其做法是定義相似度量（或指標）來比較資料點，並將相似度高的資料點分到同一個叢集。在生成式 AI 應用中，這可能涉及對 embeddings（文字、圖片或其他資料的數值表徵）進行叢集分析，以執行搜尋、分類或異常偵測等任務。舉例來說，客群區隔可以透過對客戶資料進行叢集分析，找出具有相似行為或特徵的群體來達成。如需詳細資訊，請參閱 [What is clustering?](https://developers.google.com/machine-learning/clustering/overview)。
-

  ##### **container image**

  - 容器映像檔是一個套件，包含元件的可執行程式碼，以及程式碼執行環境的定義。如需詳細資訊，請參閱 [Vertex AI serverless training overview](https://cloud.google.com/vertex-ai/docs/training/overview)。
-

  ##### **context**

  - context（上下文）用於將 artifact 與執行分組在單一、可查詢且具型別的類別之下。Contexts 可用於表示中繼資料的集合。Context 的一個範例是機器學習管線的一次執行。
-

  ##### **context cache**

  - Vertex AI 中的 context cache（上下文快取）是大量資料，可用於對 Gemini 模型的多個請求中。快取內容儲存在提出建立快取請求的區域。它可以是 Gemini 多模態模型支援的任何 MIME 類型，例如文字、音訊或影片。如需詳細資訊，請參閱 [Context caching overview](https://cloud.google.com/vertex-ai/generative-ai/docs/context-cache/context-cache-overview)。
-

  ##### **context window**

  - 模型在給定提示詞中可處理的 tokens 數量。上下文視窗越大，模型可用來對提示詞提供連貫且一致回應的資訊就越多。
-

  ##### **Customer-managed encryption keys (cmek)**

  - Customer-managed encryption keys (CMEK) 是一種整合方式，讓客戶使用自己在 Cloud KMS 中管理的金鑰（也稱為 Storky），為現有 Google 服務中的資料加密。Cloud KMS 中的金鑰是保護其資料的金鑰加密金鑰。如需詳細資訊，請參閱 [Customer-managed encryption keys (CMEK)](https://cloud.google.com/vertex-ai/docs/general/cmek)。
-

  ##### **consumer VPC network**

  - consumer VPC network 是 Google Cloud Virtual Private Cloud (VPC)，以私人方式存取託管在另一個 VPC（稱為 producer VPC）中的服務。如需詳細資訊，請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect#producers-and-consumers)。
-

  ##### **data analysis**

  - 透過考量樣本、測量與視覺化來獲得對資料的理解。資料分析在首次收到資料集、建立第一個模型之前特別有用。它對於理解實驗與偵錯系統問題也至關重要。
-

  ##### **data augmentation**

  - 透過轉換現有範例來建立額外範例，人為地擴大訓練範例的範圍與數量。舉例來說，假設圖片是您的特徵之一，但您的資料集沒有足夠的圖片範例讓模型學習有用的關聯。理想情況下，您會在資料集中加入足夠的已標記圖片，讓模型能妥善訓練。若無法做到，資料擴增可以旋轉、拉伸與鏡射每張圖片，產生原始圖片的許多變體，可能藉此產生足夠的已標記資料，讓訓練達到優異效果。
-

  ##### **DataFrame**

  - 一種廣受歡迎的 pandas 資料型別，用於在記憶體中表示資料集。DataFrame 類似於表格或試算表。DataFrame 的每一欄都有名稱（標頭），每一列則由唯一編號識別。DataFrame 中的每一欄結構類似 2D 陣列，不同之處在於每一欄可以指定自己的資料型別。
-

  ##### **data indexing**

  - 在生成式 AI 的脈絡中，data indexing（資料索引）是結構化與組織知識庫以最佳化搜尋與擷取的程序。這涉及建立索引（通常稱為語料庫），以便有效搜尋資料。此程序與語料庫建立是分開的，而索引後的資料可用於豐富大型語言模型 (LLM) 的上下文，減少幻覺並提高回應的準確性。舉例來說，在網站脈絡中，資料索引可能涉及加入 datePublished 與 dateModified 等中繼資料，以改善搜尋功能。索引資料的方法有多種，包括在查詢時為 LLM 擷取相關資訊等應用中使用向量搜尋進行相似度搜尋。如需詳細資訊，請參閱 [RAG Engine overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview)。
-

  ##### **data ingestion**

  - data ingestion（資料擷取）是從各種來源提取資料並將其整合到中央位置，以便進一步處理與分析的程序。在生成式 AI 的脈絡中，資料擷取涉及從不同資料來源（例如臨床表單、病患紀錄或非結構化文字）提取資訊，以訓練及微調生成式 AI 模型。擷取的資料通常會經過處理與轉換，以確保其品質與一致性，然後才用於訓練生成式 AI 模型。此程序可能涉及資料清理、特徵工程與資料擴增技術，以改善模型的效能與泛化能力。如需詳細資訊，請參閱 [Use generative AI for utilization management](https://cloud.google.com/architecture/use-generative-ai-utilization-management)。
-

  ##### **data parallelism**

  - 一種擴展訓練或推論的方式，將整個模型複製到多個裝置上，然後將輸入資料的子集傳遞給每個裝置。資料平行處理可讓訓練與推論使用非常大的批次大小；不過，資料平行處理要求模型必須小到足以放入所有裝置。資料平行處理通常會加快訓練與推論的速度。
-

  ##### **dataset (data set)**

  - 資料集廣義定義為結構化或非結構化資料紀錄的集合。原始資料的集合，通常（但不限於）以以下格式之一組織：試算表、CSV（逗號分隔值）格式的檔案。如需詳細資訊，請參閱 [Create a dataset](https://cloud.google.com/vertex-ai/docs/samples/aiplatform-create-dataset-sample)。
-

  ##### **data transformation**

  - 在 Retrieval Augmented Generation (RAG) 的脈絡中，data transformation（資料轉換）是指將資料轉換為適合由 LLM 索引與處理的格式。這通常涉及將資料切分為較小的區塊，使其易於進行 embedding 與索引。其他轉換可能包括清理與驗證步驟，以確保資料品質。如需詳細資訊，請參閱 [RAG Engine overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview)。
-

  ##### **decoder**

  - 一般而言，任何將已處理、密集或內部表徵轉換為較原始、稀疏或外部表徵的 ML 系統。解碼器通常是較大模型的元件，常與編碼器配對使用。在序列對序列任務中，解碼器以編碼器產生的內部狀態為起點，來預測下一個序列。
-

  ##### **deep neural network (DNN)**

  - 具有多個隱藏層的神經網路，通常透過深度學習技術來編程。
-

  ##### **depth**

  - 神經網路中以下各項的總和：1. 隱藏層的數量 2. 輸出層的數量，通常為一個 3. 任何 embedding 層的數量。舉例來說，具有五個隱藏層和一個輸出層的神經網路，其深度為 6。請注意，輸入層不影響深度。
-

  ##### **DevOps**

  - DevOps 是 Google Cloud Platform 產品套組，例如 Artifact Registry、Cloud Deploy。
-

  ##### **early stopping**

  - 一種正則化方法，在訓練損失尚未停止下降之前就結束訓練。在早停法中，當驗證資料集上的損失開始增加時，也就是泛化效能變差時，您會有意停止訓練模型。
-

  ##### **embedding**

  - 文字或文字片段的數值表徵。這些數字捕捉了文字的語義與上下文。相似或相關的詞彙或文字往往具有相似的 embeddings，也就是說，它們在高維向量空間中彼此更接近。
-

  ##### **embedding space (latent space)**

  - 在生成式 AI 中，embedding space（embedding 空間）是指文字、圖片或影片的數值表徵，捕捉了輸入之間的關係。機器學習模型，特別是生成式 AI 模型，擅長透過識別大型資料集中的模式來建立這些 embeddings。應用程式可利用 embeddings 來處理及生成語言，辨識內容特有的複雜含義與語義關係。
-

  ##### **embedding vector**

  - 項目密集且通常低維的向量表徵，使得若兩個項目在語義上相似，它們各自的 embeddings 在 embedding 向量空間中會彼此靠近。
-

  ##### **encoder**

  - 一般而言，任何將原始、稀疏或外部表徵轉換為更經處理、更密集或更內部表徵的 ML 系統。編碼器通常是較大模型的元件，常與解碼器配對使用。有些 Transformer 將編碼器與解碼器配對，不過其他 Transformer 只使用編碼器或只使用解碼器。有些系統將編碼器的輸出用作分類或迴歸網路的輸入。在序列對序列任務中，編碼器接收輸入序列並傳回內部狀態（向量）。然後，解碼器使用該內部狀態來預測下一個序列。
-

  ##### **ensemble**

  - 獨立訓練的模型集合，其推論結果會被平均或聚合。在許多情況下，集成模型比單一模型產生更好的推論結果。舉例來說，隨機森林是由多個決策樹建立的集成模型。請注意，並非所有決策森林都是集成模型。
-

  ##### **environment**

  - 在強化學習中，環境是包含代理程式的世界，讓代理程式能觀察該世界的狀態。舉例來說，所表示的世界可以是西洋棋等遊戲，或是迷宮等實體世界。當代理程式對環境施加動作時，環境會在狀態之間轉換。
-

  ##### **evaluation (eval)**

  - eval 是「evaluation」的縮寫，是一種實驗類型，其中記錄的或合成的查詢會透過兩個 Search 堆疊傳送：包含您的變更的實驗堆疊，以及不含您的變更的基礎堆疊。Eval 會產生差異與指標，讓您評估變更對搜尋結果與 Google 使用者體驗其他部分的影響、品質及其他效果。Eval 會在對變更進行微調或迭代期間使用。它們也會在將變更發布至正式使用者流量時使用。
-

  ##### **execution**

  - execution（執行）是單一機器學習工作流程步驟的紀錄，通常會標註其執行階段參數。execution 的範例包括資料擷取、資料驗證、模型訓練、模型評估與模型部署。
-

  ##### **F1 Score**

  - F1 分數是用於評估模型輸出準確性的指標。它在評估精確率與召回率都很重要的任務（例如資訊提取）上特別有用。對於生成式 AI 模型，F1 分數可用於將模型的推論結果與基準真值資料比較，以判斷模型的準確性。不過，對於摘要與文字生成等生成任務，Rough-L 分數等其他指標可能更合適。
-

  ##### **feature**

  - 在機器學習 (ML) 中，特徵是執行個體或實體的特性或屬性，用作訓練 ML 模型或進行推論的輸入。
-

  ##### **feature extraction**

  - 在生成式 AI 的脈絡中，feature extraction（特徵提取）是指識別及選取輸入資料中的相關特徵，以用於模型訓練的程序。這些特徵隨後會用於生成與原始輸入相似的新資料。舉例來說，在圖片生成中，特徵提取可能涉及識別邊緣、紋理與顏色。在自然語言處理中，它可能涉及提取關鍵字、片語與文法結構。提取出的特徵隨後會由生成模型用來建立新內容。
-

  ##### **feature serving**

  - Feature serving（特徵供應）是匯出或擷取特徵值以供訓練或推論的程序。在 Vertex AI 中，特徵供應有兩種類型：線上供應與離線供應。線上供應會擷取特徵資料來源子集的最新特徵值，以供線上推論。離線或批次供應會匯出大量特徵資料（包括歷史資料），以供離線處理，例如 ML 模型訓練。
-

  ##### **feature view**

  - feature view（特徵檢視）是將 BigQuery 資料來源具體化至線上商店執行個體的特徵邏輯集合。feature view 會儲存客戶的特徵資料並定期重新整理，這些資料會定期從 BigQuery 來源重新整理。feature view 直接或透過與特徵登錄資源的關聯，與特徵資料儲存空間相關聯。
-

  ##### **few-shot prompt (few-shot)**

  - 在生成式 AI 中，「few-shot」是指一種包含少量範例來引導模型回應的提示詞。這些範例可協助模型理解期望的輸出格式、用詞、範圍或回應的一般模式。少樣本提示詞常用於規範語言模型的輸出，確保其生成的回應準確、高品質且符合使用者的期望。透過為模型提供一些相關範例，使用者可以影響模型的行為並獲得更滿意的結果。如需詳細資訊，請參閱 [Include few-shot examples](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/few-shot-examples)。
-

  ##### **foundation model (FM)**

  - 在廣泛資料上訓練的模型，使其能夠調整（例如微調）以適用於各種下游任務。
-

  ##### **Foundation Model Operations (FMOPs)**

  - FMOps 擴展了 MLOps 的能力，專注於將預訓練（從頭訓練）或自訂（微調）的 FM 高效地投入生產。
-

  ##### **Gemini**

  - Gemini 是 Google 的一組大型序列式多模態模型。這意味著它們可以同時接受多種媒介的輸入並產生輸出，包括文字、音訊與視覺媒體。它們的設計目的是與能夠執行各種任務的代理程式整合。如需詳細資訊，請參閱 [Google models](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models)。
-

  ##### **generalization**

  - 模型對新的、未曾見過的資料做出正確推論的能力。能夠泛化的模型與過度擬合的模型正好相反。
-

  ##### **generation**

  - 在生成式 AI 的脈絡中，「generation」是指從現有資料或資訊建立新資料或內容的程序。生成式 AI 模型在大型資料集上訓練，能學習資料中的模式與關係。然後，它們可以使用這些知識來生成與訓練資料相似但並非完全複製的新穎獨特內容。如需詳細資訊，請參閱 [When to use generative AI or traditional AI](https://cloud.google.com/docs/ai-ml/generative-ai/generative-ai-or-traditional-ai)。
-

  ##### **generative model**

  - 一種機器學習模型，能根據其訓練資料建立新穎的輸出。最簡單來說，模型會生成看起來像是它所訓練的某組類別的新資料。通常與大型語言模型相關聯，但其他類型的模型也可以是生成式的。
-

  ##### **Google Embedded Modem System (GEMS)**

  - GEMS 是一個以數據機為目標的嵌入式軟體框架，以及一套配套的開發工作流程與基礎架構。GEMS 的核心願景是提供高品質的數據機系統程式碼，並在許多含有數據機的 Google 裝置之間具有高度可重複使用性。為了實現這個廣泛願景，GEMS 為開發人員提供了一個完整的環境，由下圖所示的主要建構區塊組成。
-

  ##### **gradient**

  - 相對於所有自變數的偏導數向量。在機器學習中，梯度是模型函數偏導數的向量。梯度指向最陡上升的方向。
-

  ##### **graph**

  - 在生成式 AI 的脈絡中，graph（圖）是指資訊的結構化表徵，將資料組織並連接為由節點與邊組成的網路。這些圖常用於表示實體之間的知識與關係，使其對需要深入理解資料中上下文與關係的生成式 AI 系統特別有用。運用知識圖譜的 GenAI 系統可以利用它們來提升擷取模型的效能。透過將知識圖譜納入系統，生成式 AI 可以存取富含上下文的資料，並遍歷圖來根據使用者查詢擷取相關的子圖。這讓系統能透過生成與上下文相關的內容，提供更準確且資訊更豐富的回應。
-

  ##### **ground truth (GT)**

  - ground truth（基準真值）是各領域使用的術語，指某個決策或測量問題的絕對真實，相對於某個系統的估計而言。在機器學習中，「ground truth」一詞是指監督式學習技術的訓練集。
-

  ##### **hallucination**

  - 生成式 AI 中的幻覺是指 AI 給出自信的回應，但該回應無法以其訓練資料為依據。它在事實上可能不正確。在文字生成的脈絡中，它是指生成的文字內容中聽起來合理卻隨機的錯誤內容。
-

  ##### **heuristic**

  - 針對問題簡單且能快速實作的解決方案。舉例來說：「使用啟發式方法，我們達到了 86% 的準確率。當我們改用深度神經網路時，準確率上升到 98%」。
-

  ##### **hidden layer**

  - 神經網路中位於輸入層（特徵）與輸出層（推論）之間的一層。每個隱藏層由一個或多個神經元組成。深度神經網路包含一個以上的隱藏層。
-

  ##### **histogram**

  - 使用長條圖呈現一組資料變化的圖形顯示。直方圖能視覺化呈現簡單數字表格中難以察覺的模式。
-

  ##### **hyperparameter**

  - 超參數是指控制機器學習模型訓練過程的變數。這些變數可以包括學習率、最佳化器中的動量值，以及模型最後一個隱藏層中的單元數量。如需詳細資訊，請參閱 [Hyperparameter tuning overview](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview)。
-

  ##### **hyperparameter tuning**

  - Vertex AI 中的超參數微調涉及以所選超參數的不同值（在指定限制內設定）多次執行訓練應用程式的試驗。其目標是最佳化超參數設定，以最大化模型的預測準確率。如需詳細資訊，請參閱 [Hyperparameter tuning overview](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview)。
-

  ##### **Identity and Access Management permissions (IAM)**

  - Identity and Access Management (IAM) 權限是具體且細粒度的能力，定義誰可以在哪些 Google Cloud 資源上做什麼。它們透過角色指派給主體（例如使用者、群組或服務帳戶），讓您可以精確控制 Google Cloud 專案或機構內對服務與資料的存取。如需詳細資訊，請參閱 [Access control with IAM](https://cloud.google.com/support/docs/access-control)。
-

  ##### **Imagen**

  - Imagen 是透過 Vertex AI 平台提供的文字轉圖片生成式 AI 服務。它讓使用者能生成新穎的圖片、編輯圖片、微調風格或主題模型、為圖片加註解，或取得圖片內容相關問題的答案。如需詳細資訊，請參閱 [Imagen on Vertex AI overview](https://cloud.google.com/vertex-ai/generative-ai/docs/image/overview)。
-

  ##### **image recognition**

  - 圖片辨識是對圖片中的物件、模式或概念進行分類的程序。它也稱為圖片分類。圖片辨識是機器學習與電腦視覺的子領域。
-

  ##### **index**

  - 一起部署以進行相似度搜尋的向量集合。可以將向量加入索引或從索引中移除。相似度搜尋查詢會向特定索引發出，並在該索引中的向量上進行搜尋。
-

  ##### **inference**

  - 在 Vertex AI 平台的脈絡中，inference（推論）是指將資料點透過機器學習模型執行以計算輸出的程序，例如單一數值分數。此程序也稱為「將機器學習模型投入運作」或「將機器學習模型投入生產」。推論是機器學習工作流程中的重要步驟，因為它讓模型能用於對新資料進行推論。在 Vertex AI 中，推論可以透過各種方式執行，包括批次推論與線上推論。批次推論涉及執行一組推論請求並將結果輸出至單一檔案，而線上推論則允許對個別資料點進行即時推論。
-

  ##### **information retrieval (IR)**

  - Information retrieval (IR) 是 Vertex AI Search 的關鍵元件。它是從大型資料集合中尋找並擷取相關資訊的程序。在 Vertex AI 的脈絡中，IR 用於根據使用者的查詢從語料庫中擷取文件。Vertex AI 提供一套 API，協助您建構自己的 Retrieval Augmented Generation (RAG) 應用程式或自己的 Search 引擎。如需詳細資訊，請參閱 [Use Vertex AI Search as a retrieval backend using RAG Engine](https://cloud.google.com/vertex-ai/generative-ai/docs/use-vertexai-search)。
-

  ##### **Infrastructure as Code (IaC)**

  - Infrastructure as Code（基礎架構即程式碼）。一種管理 IT 基礎架構的方法，團隊可以透過程式碼管理及佈建服務。使用 IaC 時，會建立包含基礎架構規格的設定檔，讓大規模建立與編輯基礎架構變得更容易。
-

  ##### **Infrastructure as Code (IaC)**

  - Infrastructure as Code（基礎架構即程式碼）。一種管理 IT 基礎架構的方法，團隊可以透過程式碼管理及佈建服務。使用 IaC 時，會建立包含基礎架構規格的設定檔，讓大規模建立與編輯基礎架構變得更容易。
-

  ##### **login node**

  - login node（登入節點）是使用者存取叢集、提交工作及管理檔案的主要進入點。如需詳細資訊，請參閱 [What is high performance computing?](https://cloud.google.com/discover/what-is-high-performance-computing)。
-

  ##### **managed dataset**

  - 在 Vertex AI 中建立並由 Vertex AI 託管的資料集物件。
-

  ##### **Managed Training on reserved clusters**

  - Managed Training on reserved clusters 是 Google Cloud 的一項服務，旨在透過在專用、保留的硬體上提供全代管體驗，簡化並加速規模最大、最複雜的 AI/ML 工作負載。它的建構目的是解決常見的大規模訓練挑戰，包括複雜的叢集設定、硬體故障復原與框架最佳化。如需詳細資訊，請參閱 [Managed Training on reserved clusters overview](https://docs.cloud.google.com/vertex-ai/docs/training/training-clusters/overview)。
-

  ##### **model**

  - 任何模型，無論是否經過預訓練。一般而言，任何處理輸入資料並傳回輸出的數學構造。換句話說，模型是系統進行推論所需的一組參數與結構。
-

  ##### **model distillation (knowledge distillation, teacher-student models)**

  - 模型蒸餾是一種技術，讓較小的學生模型向較大的教師模型學習。學生模型經過訓練以模仿教師模型的輸出，然後可用於生成新資料或進行推論。模型蒸餾常用於讓大型模型更有效率，或讓資源有限的裝置更容易使用。它也可以透過減少過度擬合來改善模型的泛化能力。
-

  ##### **Model Monitoring**

  - Vertex AI Model Monitoring 是一項服務，透過偵測預測請求中的特徵偏斜與漂移，持續評估已部署模型的效能，協助長期維持模型品質。如需詳細資訊，請參閱 [Introduction to Vertex AI Model Monitoring](https://cloud.google.com/vertex-ai/docs/model-monitoring/overview)。
-

  ##### **model resource name**

  - [`model`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.models) 的資源名稱如下：`projects/<PROJECT_ID>/locations/<LOCATION_ID>/models/<MODEL_ID>`。您可以在 Cloud 控制台的 Model Registry 頁面找到模型的 ID。
-

  ##### **Network File System (NFS)**

  - 一種用戶端／伺服器系統，讓使用者可以透過網路存取檔案，並將它們視為位於本機檔案目錄中。如需詳細資訊，請參閱 [Mount a Network File System share](https://cloud.google.com/vertex-ai/docs/training/train-nfs-share)。
-

  ##### **node**

  - 叢集中的單一虛擬機器（Compute Engine 執行個體）。在 Managed Training on reserved clusters 的脈絡中，節點是指單一虛擬機器 (VM)，作為叢集中單一運算單位。可以將它想成是執行整體訓練工作一部分的專用工作機器之一。每個節點都配備特定的資源，例如 CPU、記憶體與加速器（例如 A3 或 A4 GPU），它們全都以協調的方式共同運作，處理大規模、分散式的訓練任務。
-

  ##### **one-hot encoding**

  - one-hot 編碼將每個類別表示為具有 N 個元素的向量（其中 N 是類別數量），其中恰好有一個元素的值為 1.0，其餘所有元素的值為 0.0。如需詳細資訊，請參閱 [One-hot encoding](https://developers.google.com/machine-learning/crash-course/categorical-data/one-hot-encoding#one-hot_encoding)。
-

  ##### **one-shot prompt**

  - 包含一個範例的提示詞，示範大型語言模型應該如何回應。如需詳細資訊，請參閱 [one-shot prompt](https://ai.google.dev/gemini-api/docs/models/generative-models#one-shot-prompts)。
-

  ##### **parameter**

  - 參數是帶有鍵的輸入值，用於設定一次執行、規範執行的行為，並影響執行的結果。範例包括學習率、丟棄率與訓練步驟數量。
-

  ##### **partition**

  - 在 Slurm 中，節點的邏輯分組，常用於分隔具有不同硬體設定的節點。
-

  ##### **performance tier**

  - Managed Lustre 執行個體的設定，用於定義其吞吐速度（以每 TiB 的 MBps 為單位），並影響其最小與最大容量。
-

  ##### **perplexity**

  - perplexity（困惑度）是用於評估語言模型效能的指標。它根據模型訓練文字的分布，衡量模型生成給定文字序列的可能性。困惑度是評估語言模型的常用指標，常被用於比較不同模型的效能，或追蹤模型在訓練期間的進展。
-

  ##### **pipeline**

  - ML 管線是以容器為基礎、可移植且可擴展的 ML 工作流程。如需詳細資訊，請參閱 [Introduction to Vertex AI Pipelines](https://cloud.google.com/vertex-ai/docs/pipelines/introduction)。
-

  ##### **pipeline job**

  - pipeline job（管線工作）或 pipeline run 對應 Vertex AI API 中的 PipelineJob 資源。它是您的 ML 管線定義的執行執行個體，該定義被定義為一組透過輸入輸出相依性相互連接的 ML 任務。
-

  ##### **pipeline run**

  - 一個或多個 Vertex PipelineJob 可以與實驗相關聯，其中每個 PipelineJob 都表示為單次執行。在此脈絡中，執行的參數由 PipelineJob 的參數推斷。指標由該 PipelineJob 產生的 system.Metric artifact 推斷。執行的 artifact 由該 PipelineJob 產生的 artifact 推斷。
-

  ##### **private services access**

  - Private services access（私人服務存取）是您的 Virtual Private Cloud (VPC) 網路與 Google 或第三方服務供應商所擁有網路之間的私人連線。它讓 VPC 網路中的虛擬機器 (VM) 執行個體能使用內部 IP 位址與這些服務通訊，避免暴露於公開網際網路。如需詳細資訊，請參閱 [Private services access](https://cloud.google.com/vpc/docs/private-services-access)。
-

  ##### **prompt**

  - 提示詞是提交給語言模型的自然語言請求，以取得回應。提示詞可以包含問題、指令、上下文資訊、少樣本範例，以及供模型完成或接續的部分輸入。模型收到提示詞後，視所使用的模型類型而定，可以生成文字、embeddings、程式碼、圖片、影片、音樂等。如需詳細資訊，請參閱 [Overview of prompting strategies](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-design-strategies)。
-

  ##### **prompt engineering (prompt design)**

  - 生成式 AI 中的提示詞工程是精心設計有效提示詞的程序，以從大型語言模型 (LLM) 中引出期望的輸出。這是一個迭代、測試驅動的程序，專注於精煉輸入以達成特定成果。這涉及同時考量提示詞的內容與結構，以確保回應準確且高品質。有效的提示詞工程對於複雜任務至關重要，儘管較簡單的任務可能不需要它。其目標是快速原型化以 LLM 為基礎的應用程式。如需詳細資訊，請參閱 [Introduction to prompt engineering](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/introduction-prompt-design)。
-

  ##### **prompt tuning**

  - prompt tuning（提示詞微調）是一種參數高效的微調方法，用於改善生成式 AI 模型在特定任務上的效能。它涉及學習一個「前綴」，將其前置於實際提示詞，有時是在每一層都前置。這種方法被認為比其他微調方法更便宜、更快速，且常能產生良好的結果。當您有特定任務並希望模型以特定方式執行該任務時，提示詞微調特別有效。它有時也稱為 prompt learning 或參數高效（微）調。如需詳細資訊，請參閱 [Introduction to prompt engineering](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/introduction-prompt-design)。
-

  ##### **Provisioned Throughput (PT)**

  - Provisioned Throughput (PT) 是 Vertex AI 生成式 AI 模型的高級服務，透過容量保證與可預測的定價提供有保證的體驗。與隨用隨付（隨需）選項不同，PT 讓客戶購買專用配額，確保他們的請求不會與他人競爭模型容量。PT 是固定費用的每月或每週訂閱，為指定模型與位置保留吞吐量。如需詳細資訊，請參閱 [Provisioned Throughput overview](https://cloud.google.com/vertex-ai/generative-ai/docs/provisioned-throughput)。
-

  ##### **quantization**

  - quantization（量化）是一種模型最佳化技術，用於降低表示模型參數的數字精度。這可以帶來更小的模型、更低的功耗，以及更低的推論延遲。
-

  ##### **Random Forest**

  - Random Forest（隨機森林）是一種機器學習演算法，用於分類與迴歸。它本身並不直接是生成式 AI 模型，但它是可以運用在更大的生成式 AI 系統中的元件。隨機森林由多個決策樹組成，其推論是這些個別樹推論的聚合。舉例來說，在分類任務中，每棵樹為一個類別「投票」，最終推論是得票最多的類別。如需詳細資訊，請參閱 [Decision forest](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-design-strategies)。
-

  ##### **Ray cluster on Vertex AI**

  - Vertex AI 上的 Ray cluster 是運算節點的代管叢集，可用於執行分散式機器學習 (ML) 與 Python 應用程式。它提供執行分散式運算與平行處理的基礎架構，以支援您的 ML 工作流程。Ray clusters 內建於 Vertex AI 中，以確保關鍵 ML 工作負載或旺季期間的容量可用性。與自訂工作在工作完成後由訓練服務釋放資源不同，Ray clusters 會保持可用，直到被刪除為止。如需詳細資訊，請參閱 [Ray on Vertex AI overview](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview)。
-

  ##### **Ray on Vertex AI (RoV)**

  - Ray on Vertex AI 的設計讓您能以最少的變更，使用相同的開放原始碼 Ray 程式碼在 Vertex AI 上撰寫程式並開發應用程式。如需詳細資訊，請參閱 [Ray on Vertex AI overview](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview)。
-

  ##### **Ray on Vertex AI SDK for Python**

  - Ray on Vertex AI SDK for Python 是 Vertex AI SDK for Python 的一個版本，包含 Ray Client、Ray BigQuery 連接器、Vertex AI 上的 Ray 叢集管理，以及 Vertex AI 上的推論等功能。如需詳細資訊，請參閱 [Introduction to the Vertex AI SDK for Python](https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk-ref)。
-

  ##### **recall**

  - 索引傳回的真實最近鄰居百分比。舉例來說，若對 20 個最近鄰居的最近鄰居查詢傳回了 19 個「基準真值」最近鄰居，則召回率為 19/20x100 = 95%。
-

  ##### **recipe**

  - 在 Managed Training 的脈絡中，recipe（配方）是一個完整且可重複使用的套件，包含執行特定大規模訓練工作負載所需的一切。
-

  ##### **recommendation system**

  - 推薦系統是以機器學習為基礎的系統，協助使用者在大型語料庫中找到引人入勝的內容。它從可能非常龐大的語料庫中生成較小的候選子集，對候選項目評分及排名，並重新排名最終排名以考量額外的限制。如需詳細資訊，請參閱 [Recommendation systems overview](https://developers.google.com/machine-learning/recommendation/overview/types)。
-

  ##### **regularization**

  - regularization（正則化）是一種用於防止機器學習模型過度擬合的技術。過度擬合發生在模型對訓練資料學習得太好時，導致在未見過的資料上表現不佳。文中提到的一種特定正則化類型是早停法，即在驗證資料集上的損失開始增加（表示泛化效能下降）之前停止訓練。如需詳細資訊，請參閱 [Overfitting: L2 regularization](https://developers.google.com/machine-learning/crash-course/overfitting/regularization)。
-

  ##### **Reinforcement Learning (RL)**

  - 一種機器學習類型，其中代理程式透過在環境中採取行動來學習做決策，以最大化累積獎勵。如需詳細資訊，請參閱 [RLHF Tuning with Vertex AI](https://cloud.google.com/blog/products/ai-machine-learning/rlhf-on-google-cloud)。
-

  ##### **service account**

  - 服務帳戶是特殊的 Google Cloud 帳戶，供應用程式或虛擬機器用來對 Google Cloud 服務進行經授權的 API 呼叫。與使用者帳戶不同，它們不與個別人類綁定，而是作為您程式碼的身分，讓您無需人類憑證即可安全地以程式化方式存取資源。如需詳細資訊，請參閱 [Service accounts overview](https://cloud.google.com/iam/docs/service-account-overview)。
-

  ##### **service agent**

  - service agent（服務代理）是指由 Google 管理的服務帳戶。當某個服務需要存取由不同服務建立的資源時，就會使用它。舉例來說，當 Dataflow 或 Dataproc 服務需要在執行階段建立執行個體時，或當 Cloud Function 想要使用 Key Management Service (KMS) 來保護 Cloud Function 時。服務代理會在服務需要時由 Google Cloud 自動建立。它們通常用於管理資源存取，並代表服務執行各種任務。如需詳細資訊，請參閱 [Service agents](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents)。
-

  ##### **Slurm cluster**

  - 由 Slurm 管理的 Compute Engine 執行個體集合，包含一個登入節點與多個設定為執行訓練工作的工作節點。如需詳細資訊，請參閱 [Slurm workload manager](https://slurm.schedmd.com/overview.html)。
-

  ##### **summary metrics**

  - summary metrics（摘要指標）是實驗執行中每個指標鍵的單一值。舉例來說，實驗的測試準確率是在訓練結束時針對測試資料集計算出的準確率，可以擷取為單一值的摘要指標。
-

  ##### **TensorBoard**

  - TensorBoard 是一套 Web 應用程式，用於視覺化及理解 TensorFlow 的執行與模型。如需詳細資訊，請參閱 [TensorBoard](https://www.tensorflow.org/tensorboard/get_started)。
-

  ##### **TensorBoard instance**

  - TensorBoard instance（TensorBoard 執行個體）是一種區域化資源，儲存與專案相關聯的 Vertex AI TensorBoard Experiments。您可以在專案中建立多個 TensorBoard 執行個體，例如當您想要多個啟用 CMEK 的執行個體時。這與 API 中的 TensorBoard 資源相同。
-

  ##### **TensorBoard Resource name**

  - TensorBoard Resource name（TensorBoard 資源名稱）用於完整識別 Vertex AI TensorBoard 執行個體。格式如下：projects/PROJECT_ID_OR_NUMBER/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID。
-

  ##### **time offset**

  - 時間偏移是相對於影片開頭的時間。
-

  ##### **time series metrics**

  - time series metrics（時間序列指標）是縱向指標值，其中每個值代表一次執行中訓練例程部分的一個步驟。時間序列指標儲存在 Vertex AI TensorBoard 中。Vertex AI Experiments 儲存對 Vertex TensorBoard 資源的參照。
-

  ##### **token**

  - 語言模型中的 token 是模型進行訓練與推論的原子單位，也就是詞彙、詞素與字元。在語言模型以外的領域，tokens 可以代表其他類型的原子單位。舉例來說，在電腦視覺中，token 可能是圖片的一個子集。如需詳細資訊，請參閱 [List and count tokens](https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/list-token)。
-

  ##### **trajectory**

  - 「trajectory」（軌跡）是指代理程式或模型採取的一系列步驟或動作。它常用於生成模型的評估，評估模型生成文字、程式碼或其他內容的能力。可用於評估生成模型的軌跡指標有幾種類型，包括軌跡完全匹配、軌跡依序匹配、軌跡任意順序匹配與軌跡精確率。這些指標衡量模型輸出與一組人類生成參照輸出之間的相似度。
-

  ##### **Transformer**

  - 「Transformer」是一種神經網路架構，是大多數最先進生成模型的基礎。它用於各種語言模型應用，包括翻譯。Transformer 由編碼器與解碼器組成；編碼器將輸入文字轉換為中間表徵，解碼器則將其轉換為有用的輸出。它們利用自注意力機制，從正在處理的詞彙周圍的詞彙收集上下文。雖然訓練 Transformer 需要大量資源，但為特定應用微調預訓練的 Transformer 更有效率。
-

  ##### **Transformer Reinforcement Learning**

  - Transformer Reinforcement Learning (TRL) 是指將強化學習 (RL) 技術應用於訓練以 Transformer 為基礎的模型以執行生成任務。這種方法解決了傳統生成模型的限制，這類模型通常在下一個 token 推論上訓練，沒有針對連貫性、安全性與合理性等期望品質進行明確最佳化。TRL 透過使用 RL 直接在複雜目標上最佳化語言模型，通常會納入人類回饋 (RLHF) 來引導學習過程。範例包括使用獎勵模型微調模型以生成毒性較低的內容，以及使用 TRL 微調生成模型 Gemma。如需詳細資訊，請參閱 [Hugging Face DLCs: Fine-tuning Gemma with Transformer Reinforcement Learning (TRL) on Vertex AI](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/fine-tuning/vertex_ai_trl_fine_tuning_gemma.ipynb)。
-

  ##### **true positive**

  - 「true positive」（真陽性）是指模型正確識別出陽性類別的推論。舉例來說，若模型經過訓練以識別會購買外套的客戶，真陽性就是正確預測某位客戶會進行這樣的購買。
-

  ##### **validation**

  - validation（驗證）會對照驗證集檢查模型推論的品質。這涉及定義指標來衡量生成內容的品質、速度、對指令的遵循程度與安全性。驗證通常使用已標記資料（輸入提示詞與期望輸出），將模型的推論結果與基準真值比較。可能會使用 F1 分數（用於分類）與 ROUGE-L 分數（用於摘要）等指標。此程序也包括測試邊緣案例與不尋常情境，以確保穩健性。對於已部署的模型，持續監控並擷取常見資料點與邊緣案例，有助於改善未來的驗證工作。
-

  ##### **vector**

  - vector（向量）是指文字、圖片或影片的數值表徵，捕捉了輸入之間的關係。機器學習模型適合透過識別大型資料集中的模式來建立 embeddings。應用程式可以使用 embeddings 來處理及產生語言，辨識內容特有的複雜含義與語義關係。如需詳細資訊，請參閱 [Embeddings APIs overview](https://cloud.google.com/vertex-ai/generative-ai/docs/embeddings)。
-

  ##### **Vertex AI Agent Engine**

  - Vertex AI Agent Engine 是 Vertex AI Platform 的一部分，是一組服務，讓開發人員能在生產環境中部署、管理及擴展 AI 代理程式。Agent Engine 處理在生產環境中擴展代理程式的基礎架構，讓您可以專注於建立應用程式。如需詳細資訊，請參閱 [Vertex AI Agent Engine overview](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview)。
-

  ##### **Vertex AI Experiments**

  - Vertex AI Experiments 讓使用者追蹤下列事項：1. 實驗執行的步驟（例如預處理與訓練）。2. 輸入（例如演算法、參數與資料集）。3. 這些步驟的輸出（例如模型、檢查點與指標）。
-

  ##### **Vertex AI Inference**

  - Vertex AI 的一項服務，讓您使用訓練好的機器學習 (ML) 模型，從新的、未見過的資料進行推論。Vertex AI 提供將模型部署以進行推論的服務。如需詳細資訊，請參閱 [Get inferences from a custom trained model](https://cloud.google.com/vertex-ai/docs/predictions/get-predictions)。
-

  ##### **Vertex AI Model Registry**

  - Vertex AI Model Registry 是一個中央存放庫，您可以在其中管理 ML 模型的生命週期。在 Vertex AI Model Registry 中，您可以總覽您的模型，以便更好地組織、追蹤及訓練新版本。當您有想要部署的模型版本時，可以直接從登錄將其指派給端點，或使用別名將模型部署至端點。如需詳細資訊，請參閱 [Introduction to the Vertex AI Model Registry](https://cloud.google.com/vertex-ai/docs/model-registry/introduction)。
-

  ##### **video segment**

  - 影片片段由影片的開始與結束時間偏移來識別。
-

  ##### **Virtual Private Cloud (VPC)**

  - 託管在公有雲內的安全、隔離的私有雲，讓您可以定義與 Google Cloud 中其他虛擬網路邏輯隔離的虛擬網路。如需詳細資訊，請參閱 [Virtual Private Cloud](https://cloud.google.com/vpc)。
-

  ##### **VPC Network Peering**

  - 一種網路連線，讓兩個 VPC 網路能以私人方式通訊。在 Managed Training on reserved clusters 的脈絡中，VPC Network Peering 是整合基本服務的關鍵元件。舉例來說，它是將叢集的 VPC 連接到 Filestore 執行個體的必要方法，Filestore 為叢集中所有節點提供必要的共用 `/home` 目錄。
-

  ##### **word embedding**

  - word embeddings（詞 embedding）是一種將詞彙表示為浮點值密集向量的方法。這讓相似的詞彙具有相似的編碼。詞 embeddings 常用於生成式 AI 中，以捕捉詞彙之間的關係並生成新的文字或程式碼，無來源。在生成式 AI 中，詞 embeddings 可用於訓練能生成新文字或程式碼的模型。透過理解詞彙之間的關係，生成式 AI 模型可以建立既連貫又相關的新內容。
-

  ##### **zero-shot prompt (direct prompting)**

  - 在生成式 AI 中，zero-shot 提示詞是一種提示詞，讓大型語言模型 (LLM) 無需任何額外訓練或範例即可執行任務。這與少樣本提示等方法形成對比，後者為模型提供範例輸入與輸出。zero-shot 提示詞完全依賴模型既有的知識來生成回應。如需詳細資訊，請參閱 [zero-shot prompt](https://ai.google.dev/gemini-api/docs/models/generative-models#zero-shot-prompts)。
-

  ##### **zone**

  - Google Cloud 區域內的特定部署區域。在 Managed Training on reserved clusters 的脈絡中，為了獲得最佳效能，服務的所有元件（叢集、Filestore 與 Managed Lustre 執行個體）都應在同一個可用區中建立。

<br />
