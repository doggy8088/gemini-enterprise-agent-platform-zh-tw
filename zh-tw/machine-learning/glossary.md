---
title: "術語表"
original_title: "Glossary"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/glossary"
lastmod: "2026-11-20T00:25:38+00:00"
---

-

  ##### **annotation set**

  - 標註集包含與資料集中已上傳來源檔案相關聯的標籤。標註集同時與資料類型及目標相關聯（例如 video/classification）。
-

  ##### **API endpoint**

  - API 端點是服務設定的一個層面，用於指定網路位址，也就是服務端點（例如 aiplatform.googleapis.com）。
-

  ##### **Application Default Credentials (ADC)**

  - 應用程式預設憑證 (ADC) 提供了一種簡單的方式，可取得用於呼叫 Google API 的授權憑證。最適用於呼叫需要與應用程式具有相同身分與授權層級，且與使用者無關的情況。這是授權呼叫 Google Cloud API 的建議做法，特別是當您要建置部署至 Google App Engine (GAE) 或 Compute Engine 虛擬機器的應用程式時。詳情請參閱[應用程式預設憑證的運作方式](https://cloud.google.com/docs/authentication/application-default-credentials)。
-

  ##### **Approximate Nearest Neighbor (ANN)**

  - 近似最近鄰 (ANN) 服務是一種高擴充性、低延遲的解決方案，可為大型語料庫尋找相似的向量（更具體地說，是「嵌入」）。詳情請參閱[如何使用 Vector Search 進行語意比對](https://cloud.google.com/vertex-ai/docs/vector-search/overview#how_to_use_for_semantic_matching)。
-

  ##### **artifact**

  - 構件是由機器學習工作流程產生並消耗的獨立實體或資料片段。構件的範例包括資料集、模型、輸入檔案與訓練記錄。
-

  ##### **Artifact Registry**

  - Artifact Registry 是一項通用的構件管理服務。它是 Google Cloud 上管理容器與其他構件的建議服務。詳情請參閱 [Artifact Registry](https://cloud.google.com/artifact-registry/docs/overview)。
-

  ##### **Artificial Intelligence (AI)**

  - 人工智慧（AI）是研究與設計看似具有「智慧」的機器的學科，也就是模仿人類或智力功能（例如機械運動、推理或解決問題）的機器。人工智慧最熱門的子領域之一是機器學習，它使用統計與資料驅動的方法來建立 AI。不過，有些人會將這兩個術語交替使用。
-

  ##### **authentication**

  - 驗證使用者端（可能是使用者或其他程序）的身分，以取得受保護系統存取權的程序。已證明身分的用戶端稱為已通過驗證。詳情請參閱 [Google 的驗證方法](https://cloud.google.com/docs/authentication)。
-

  ##### **Automatic side-by-side (AutoSxS)**

  - 自動並排比較 (AutoSxS) 是一種模型輔助評估工具，可並排比較兩個大型語言模型 (LLM)。可用於評估 Vertex AI Model Registry 中的生成式 AI 模型或預先產生的推論的效能。AutoSxS 使用自動評分器來判斷哪個模型對提示詞給出較佳的回應。AutoSxS 可隨需使用，並以與人類評分者相當的效能評估語言模型。
-

  ##### **AutoML**

  - 透過黑箱最佳化「學會學習」的機器學習演算法。詳情請參閱 [ML Glossary](https://developers.google.com/machine-learning/glossary#automl)。
-

  ##### **autologging**

  - 自動記錄是機器學習平台與程式庫中的一項功能，可在模型訓練過程中自動記錄關鍵指標、參數與構件，無需明確撰寫程式碼檢測。自動記錄會自動擷取超參數、評估指標（例如準確率、損失）與模型檢查點等資訊，藉此簡化實驗追蹤流程，讓開發人員能輕鬆比較與重現實驗。
-

  ##### **autorater**

  - 自動評分器是一種語言模型，可根據原始推論提示詞評估模型回應的品質。它用於 AutoSxS 管道中，比較兩個模型的推論並判斷哪個模型表現最佳。詳情請參閱[自動評分器](https://cloud.google.com/vertex-ai/generative-ai/docs/models/side-by-side-eval#autorater)。
-

  ##### **autoscaling**

  - 自動擴縮是運算資源（例如 Ray 叢集的工作集區）根據工作負載需求自動調整節點數量的能力，可最佳化資源利用率與成本。詳情請參閱[在 Vertex AI 上擴縮 Ray 叢集：自動擴縮](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/scale-clusters#autoscaling)。
-

  ##### **baseline**

  - 用來作為比較另一個模型（通常是更複雜的模型）表現好壞的參考點的模型。例如，邏輯迴歸模型可以作為深度模型的良好基準。針對特定問題，基準可協助模型開發人員量化新模型必須達到的最低預期效能，新模型才有實用價值。詳情請參閱[基準與目標資料集](https://cloud.google.com/vertex-ai/docs/model-monitoring/set-up-model-monitoring#baseline_and_target_datasets)。
-

  ##### **batch**

  - 一次訓練反覆運算中所使用的一組範例。批次大小決定了批次中的範例數量。
-

  ##### **batch size**

  - 批次中的範例數量。例如，SGD 的批次大小為 1，而小批次的批次大小通常介於 10 到 1000 之間。批次大小在訓練與推論期間通常是固定的；不過，TensorFlow 允許使用動態批次大小。
-

  ##### **batch inference**

  - 批次推論會將一組推論請求集中處理，並將結果輸出至一個檔案。詳情請參閱 [Vertex AI 取得推論總覽](https://cloud.google.com/vertex-ai/docs/predictions/overview#batch-inference)。
-

  ##### **bias**

  - 1. 對某些事物、人物或群體的刻板印象、偏見或偏袒，勝過其他事物、人物或群體。這些偏差可能影響資料的收集與解讀、系統的設計，以及使用者與系統的互動方式。2. 由抽樣或回報程序引入的系統性誤差。
-

  ##### **bidrectional**

  - 用來描述一種系統的術語，該系統會評估目標文字區段前後兩側的文字。相較之下，單向系統只評估目標文字區段之前的文字。
-

  ##### **Bidirectional Encoder Representations from Transformers (BERT)**

  - BERT 是一種預先訓練語言表示的方法，也就是說，我們先在大型文字語料庫（例如維基百科）上訓練一個通用「語言理解」模型，再將該模型用於我們關心的下游 NLP 工作（例如問答）。BERT 的表現優於以往的方法，因為它是第一個用於預先訓練 NLP 的非監督式深度雙向系統。
-

  ##### **BigQuery**

  - BigQuery 是 Google Cloud 提供的全代管、無伺服器且高度可擴充的企業資料倉儲，專為使用 SQL 查詢以極高速度分析大量資料集而設計。BigQuery 可提供強大的商業智慧與分析功能，無需使用者管理任何基礎架構。詳情請參閱[從資料倉儲到自主資料與 AI 平台](https://cloud.google.com/bigquery/docs)。
-

  ##### **BigQuery ML**

  - BigQuery ML 是 Google Cloud BigQuery 資料倉儲中的一項功能，可讓資料分析師與資料科學家直接在 BigQuery 內使用標準 SQL 查詢建立、訓練與部署機器學習模型。這樣就無需將資料移至個別的 ML 平台，簡化了機器學習工作流程，也讓 SQL 使用者更容易使用 ML。詳情請參閱[在 BigQuery ML 中建立機器學習模型](https://cloud.google.com/bigquery/docs/create-machine-learning-model)。
-

  ##### **Bigtable**

  - 全代管的 NoSQL 資料庫服務，使用 Vertex AI 時也建議作為訓練資料的儲存選項。詳情請參閱 [Bigtable 總覽](https://cloud.google.com/bigtable/docs)。
-

  ##### **Bilingual Evaluation Understudy (BLEU)**

  - 一種熱門的衡量標準，透過將機器翻譯演算法的輸出結果與一或多個人工翻譯的結果進行比較，來評估機器翻譯演算法的品質。
-

  ##### **bounding box**

  - 影片影格中物件的邊界框可以用下列兩種方式之一指定：(i) 使用由一組 x、y 座標組成的 2 個頂點，前提是這兩個頂點是矩形的對角頂點。例如：x_relative_min、y_relative_min、x_relative_max、y_relative_max；(ii) 使用全部 4 個頂點。詳情請參閱[準備影片資料](https://cloud.google.com/vertex-ai/docs/video-data/object-tracking/prepare-data#csv)。
-

  ##### **bucket**

  - Cloud Storage 的頂層資料夾。值區名稱在所有 Cloud Storage 使用者之間必須是唯一的。值區內含檔案。詳情請參閱 [Cloud Storage 產品總覽](https://cloud.google.com/storage/docs/introduction)。
-

  ##### **chat**

  - 與 ML 系統（通常是大型語言模型）來回對話的內容。對話中先前的互動（您輸入的內容與大型語言模型的回應方式）會成為後續對話內容的上下文。聊天機器人是大型語言模型的一種應用。
-

  ##### **checkpoint**

  - 擷取模型參數狀態的資料，可能是訓練期間或訓練完成後的狀態。例如，在訓練期間，您可以：1. 停止訓練，可能是刻意停止，也可能是因為發生某些錯誤。2. 擷取檢查點。3. 稍後重新載入檢查點，可能是在不同的硬體上。4. 重新開始訓練。在 Gemini 中，檢查點是指在特定資料集上訓練的特定 Gemini 模型版本。
-

  ##### **classification model**

  - 推論結果為類別的模型。例如，下列模型都是分類模型：預測輸入句子語言的模型（法文？西班牙文？義大利文？）。預測樹種的模型（楓樹？橡樹？猴麵包樹？）。預測特定疾病呈陽性或陰性類別的模型。
-

  ##### **classification metrics**

  - Vertex AI SDK for Python 支援的分類指標包括混淆矩陣與 ROC 曲線。
-

  ##### **Cloud Logging**

  - Cloud Logging 是 Google Cloud 提供的全代管即時記錄服務，可讓您收集、儲存、分析及監控來自所有 Google Cloud 資源、地端應用程式，甚至自訂來源的記錄。Cloud Logging 可集中管理記錄，讓您更輕鬆地進行疑難排解、稽核，並瞭解應用程式的行為與健康狀態。詳情請參閱 [Cloud Logging 總覽](https://cloud.google.com/logging/docs/overview)。
-

  ##### **Cloud Monitoring**

  - Cloud Monitoring 是全面的可觀測性平台，可收集並視覺化來自 Google Cloud 服務、地端基礎架構與應用程式元件的指標、記錄與事件。它可讓使用者深入瞭解系統的效能、可用性與整體健康狀態，進而主動偵測問題、進行疑難排解與發出警示。詳情請參閱 [Vertex AI 的 Cloud Monitoring 指標](https://cloud.google.com/vertex-ai/docs/general/monitoring-metrics)。
-

  ##### **Cloud Network Address Translation (Cloud NAT)**

  - Cloud NAT（網路位址轉譯）是 Google Cloud 提供的全代管服務，可讓沒有外部 IP 位址的虛擬機器執行個體與其他資源連線至網際網路。詳情請參閱 [Cloud NAT 文件](https://cloud.google.com/nat/docs)。
-

  ##### **Cloud Profiler**

  - Cloud Profiler 是一項持續性的效能分析服務，可協助您識別並分析應用程式中的 CPU 與記憶體耗用量，以及其他資源使用情形（例如堆積、實際執行時間、競爭）。它會以極低的負擔，自動收集正式環境應用程式的效能分析資料，讓您視覺化並瞭解各項服務的效能瓶頸，進而最佳化程式碼以提升效能並降低成本。詳情請參閱 [Cloud Profiler 總覽](https://cloud.google.com/profiler/docs/about-profiler)。
-

  ##### **Cloud Router**

  - Cloud Router 是分散式全代管服務，提供邊界閘道協定 (BGP) 發言者與回應者功能。Cloud Router 可搭配 Cloud Interconnect、Cloud VPN、Cloud NAT 與路由器設備使用，根據 BGP 接收的路由與自訂學習路由，在 VPC 網路中建立動態路由。詳情請參閱 [Cloud Router 概念總覽](https://cloud.google.com/network-connectivity/docs/router/concepts/overview)。
-

  ##### **Cloud Storage**

  - Google Cloud 具可擴充性且安全的物件儲存服務，建議用於儲存使用 Vertex AI 進行訓練與驗證的大型資料集，以獲得最佳效能。詳情請參閱 [Cloud Storage 文件](https://cloud.google.com/storage/docs)。
-

  ##### **Cloud Storage Fuse**

  - 開放原始碼 FUSE 轉接器，可讓您在 Linux 或 macOS 系統上將 Cloud Storage 值區掛載為檔案系統。詳情請參閱 [Cloud Storage Fuse](https://cloud.google.com/storage/docs/cloud-storage-fuse/overview)。
-

  ##### **Cloud TPU**

  - 專為加速 Google Cloud 上的機器學習工作負載而設計的專用硬體加速器。
-

  ##### **Colab Enterprise**

  - Colab Enterprise 是協作式代管 Jupyter 筆記本環境，將廣受歡迎的 Google Colab 使用體驗帶入 Google Cloud，並提供企業級安全性與法規遵循功能。Colab Enterprise 提供以筆記本為中心、零設定的體驗，運算資源由 Vertex AI 管理，並與 BigQuery 等其他 Google Cloud 服務整合。詳情請參閱 [Colab Enterprise 簡介](https://cloud.google.com/colab/docs/introduction)。
-

  ##### **consumer VPC**

  - 消費者虛擬私人雲端 (VPC) 網路用於從 VPC 網路內部私下存取代管服務。詳情請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect#interfaces)。
-

  ##### **container image**

  - 容器映像檔是一種套件，包含元件的可執行程式碼，以及程式碼執行環境的定義。詳情請參閱 [Vertex AI 無伺服器訓練總覽](https://cloud.google.com/vertex-ai/docs/training/overview).
-

  ##### **context**

  - 上下文用於將構件與執行作業歸類在單一可查詢且具類型的類別之下。上下文可用來表示中繼資料的集合。上下文的範例是機器學習管道的一次執行。
-

  ##### **context cache**

  - Vertex AI 中的上下文快取是大量資料，可在多次向 Gemini 模型提出的請求中使用。快取內容會儲存在提出建立快取請求的區域中。可以是 Gemini 多模態模型支援的任何 MIME 類型，例如文字、音訊或影片。詳情請參閱[上下文快取總覽](https://cloud.google.com/vertex-ai/generative-ai/docs/context-cache/context-cache-overview)。
-

  ##### **context window**

  - 模型在特定提示詞中可處理的 token 數量。上下文視窗越大，模型可用來提供連貫且一致回應的資訊就越多。
-

  ##### **Customer-managed encryption keys (cmek)**

  - 客戶管理的加密金鑰 (CMEK) 是一種整合功能，可讓客戶使用自己在 Cloud KMS（亦稱為 Storky）中管理的金鑰，加密現有 Google 服務中的資料。Cloud KMS 中的金鑰是用來保護其資料的金鑰加密金鑰。詳情請參閱[客戶管理的加密金鑰 (CMEK)](https://cloud.google.com/vertex-ai/docs/general/cmek)。
-

  ##### **consumer VPC network**

  - 消費者 VPC 網路是 Google Cloud 虛擬私人雲端 (VPC)，可私下存取代管在另一個 VPC（稱為生產者 VPC）中的服務。詳情請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect#producers-and-consumers).
-

  ##### **CustomJob**

  - CustomJob 是使用者可在 Vertex AI 上建立的三種 Vertex AI 資源之一，用於訓練自訂模型。無伺服器訓練工作是在 Vertex AI 中執行自訂機器學習 (ML) 訓練程式碼的基本方式。詳情請參閱[建立無伺服器訓練工作](https://cloud.google.com/vertex-ai/docs/training/create-custom-job).
-

  ##### **custom container image**

  - 自訂容器映像檔是一種獨立的可執行套件，包含使用者的應用程式程式碼、其執行階段、程式庫、相依性與環境設定。在 Google Cloud（特別是 Vertex AI）的情境中，它可讓使用者將機器學習訓練程式碼或服務應用程式，連同其確切的相依性一起封裝，確保可重現性，並讓使用者能在代管服務上使用特定的軟體版本或標準環境未提供的獨特設定來執行工作負載。詳情請參閱[推論的自訂容器需求](https://cloud.google.com/vertex-ai/docs/predictions/custom-container-requirements).
-

  ##### **custom training**

  - Vertex AI 提供兩種主要模式來執行您的自訂訓練程式碼：無伺服器隨需環境，或專用的預留叢集。詳情請參閱[訓練並使用您自己的模型](https://cloud.google.com/vertex-ai/docs/training-overview#custom-training).
-

  ##### **Dask**

  - Dask 是分散式運算平台，經常與 TensorFlow、Pytorch 及其他 ML 架構搭配使用，以管理分散式訓練工作。詳情請參閱 [Wikipedia](https://en.wikipedia.org/wiki/Dask_%28software%29).
-

  ##### **data analysis**

  - 透過考量樣本、測量與視覺化來瞭解資料。資料分析在初次收到資料集、建立第一個模型之前特別有用，在瞭解實驗與偵錯系統問題時也至關重要。
-

  ##### **data augmentation**

  - 透過轉換現有範例來建立更多範例，以人工方式擴大訓練範例的範圍與數量。例如，假設圖片是您的特徵之一，但資料集中沒有足夠的圖片範例可供模型學習有用的關聯。理想情況下，您會在資料集中加入足夠的標記圖片，讓模型能正確訓練。如果無法做到，資料擴增可以旋轉、拉伸與翻轉每張圖片，產生原始圖片的許多變體，可能產生足夠的標記資料來實現優異的訓練效果。
-

  ##### **Data Center GPU manager (DCGM )**

  - NVIDIA 提供的一套工具，用於管理與監控資料中心環境中的 NVIDIA GPU。詳情請參閱 [NVIDIA Data Center GPU Manager (DCGM)](https://cloud.google.com/monitoring/agent/ops-agent/third-party-nvidia).
-

  ##### **DataFrame**

  - 熱門的 pandas 資料類型，用於在記憶體中表示資料集。DataFrame 類似於表格或試算表。DataFrame 的每個資料欄都有名稱（標頭），每列則以唯一編號識別。DataFrame 中的每個資料欄的結構類似二維陣列，唯一的差別是每個資料欄都可以指定自己的資料類型。
-

  ##### **dataset (data set)**

  - 資料集廣義上定義為結構化或非結構化資料記錄的集合。原始資料的集合，通常（但不限於）以下列格式之一組織：試算表、CSV（逗號分隔值）格式的檔案。詳情請參閱[建立資料集](https://cloud.google.com/vertex-ai/docs/samples/aiplatform-create-dataset-sample).
-

  ##### **decoder**

  - 一般來說，任何將經過處理、密集或內部表示轉換為更原始、稀疏或外部表示的 ML 系統。解碼器通常是較大型模型的一部分，且經常與編碼器搭配使用。在序列對序列工作中，解碼器會從編碼器產生的內部狀態開始，預測下一個序列。
-

  ##### **deep neural network (DNN)**

  - 具有多個隱藏層的神經網路，通常透過深度學習技術編寫程式。
-

  ##### **depth**

  - 神經網路中下列項目的總和：1. 隱藏層的數量 2. 輸出層的數量，通常為一個 3. 任何嵌入層的數量。例如，具有五個隱藏層與一個輸出層的神經網路，深度為 6。請注意，輸入層不會影響深度。
-

  ##### **DevOps**

  - DevOps 是一套 Google Cloud Platform 產品，例如 Artifact Registry、Cloud Deploy。
-

  ##### **early stopping**

  - 一種正規化方法，在訓練損失完成下降之前結束訓練。在提前停止中，當驗證資料集的損失開始增加時（也就是泛化效能惡化時），您會刻意停止訓練模型。
-

  ##### **embedding**

  - 文字或文字片段的數值表示。這些數字可擷取文字的語意與上下文。相似或相關的文字往往具有相似的嵌入，也就是說，它們在高維向量空間中彼此靠近。
-

  ##### **embedding space (latent space)**

  - 在生成式 AI 中，嵌入空間是指文字、圖片或影片的數值表示，可擷取輸入內容之間的關係。機器學習模型（特別是生成式 AI 模型）擅長透過辨識大型資料集中的模式來建立這些嵌入。應用程式可以利用嵌入來處理與產生語言，辨識特定內容的複雜意義與語意關係。
-

  ##### **embedding vector**

  - 項目的密集且通常為低維度的向量表示，也就是說，如果兩個項目在語意上相似，它們各自的嵌入在嵌入向量空間中會彼此靠近。
-

  ##### **encoder**

  - 一般來說，任何將原始、稀疏或外部表示轉換為更經過處理、更密集或更內部表示的 ML 系統。編碼器通常是較大型模型的一部分，且經常與解碼器搭配使用。有些 Transformer 會將編碼器與解碼器配對使用，有些 Transformer 則只使用編碼器或只使用解碼器。有些系統會將編碼器的輸出當作分類或迴歸網路的輸入。在序列對序列工作中，編碼器會接收輸入序列並傳回內部狀態（向量）。然後，解碼器會使用該內部狀態預測下一個序列。
-

  ##### **endpoint**

  - 可部署已訓練模型以提供推論的資源。詳情請參閱[選擇端點類型](https://cloud.google.com/vertex-ai/docs/predictions/choose-endpoint-type).
-

  ##### **ensemble**

  - 一組獨立訓練的模型集合，其推論結果會取平均或彙整。在許多情況下，集成模型產生的推論比單一模型更好。例如，隨機森林是由多棵決策樹建構而成的集成模型。請注意，並非所有決策森林都是集成模型。
-

  ##### **environment**

  - 在強化學習中，包含智慧代理並讓智慧代理觀察該世界狀態的世界。例如，所表示的世界可以是西洋棋這類遊戲，或迷宮這類實體世界。當智慧代理對環境採取動作時，環境會在狀態之間轉換。
-

  ##### **evaluation (eval)**

  - 評估（eval）是一種實驗類型，透過兩個搜尋堆疊傳送已記錄或合成的查詢：一個是包含您變更的實驗堆疊，另一個是沒有您變更的基準堆疊。評估會產生差異與指標，讓您評估變更對搜尋結果與 Google 使用者體驗其他部分的影響、品質與其他效果。評估會在調整或反覆運算變更期間使用，也會在將變更發布至實際使用者流量時使用。
-

  ##### **event**

  - 事件說明了構件與執行作業之間的關係。每個構件可以由一次執行作業產生，並由其他執行作業消耗。事件可透過將 ML 工作流程中的構件與執行作業串連起來，協助您判斷構件在 ML 工作流程中的來源。
-

  ##### **execution**

  - 執行作業是個別機器學習工作流程步驟的記錄，通常會以其執行階段參數加以註解。執行作業的範例包括資料擷取、資料驗證、模型訓練、模型評估與模型部署。
-

  ##### **experiment**

  - 實驗是一種上下文，可包含一組 n 次實驗執行，以及管道執行，使用者可以在其中以群組方式研究不同的設定，例如輸入構件或超參數。
-

  ##### **experiment run**

  - Vertex AI 實驗中特定且可追蹤的執行，會記錄輸入（例如演算法、參數與資料集）與輸出（例如模型、檢查點與指標），以監控與比較 ML 開發反覆運算。詳情請參閱[建立與管理實驗執行](https://cloud.google.com/vertex-ai/docs/experiments/create-manage-exp-run).
-

  ##### **Explainable AI**

  - Vertex AI 的一項功能，提供工具與功能來瞭解及解讀 ML 模型所做的推論，並提供特徵重要性與模型行為的深入分析。詳情請參閱 [Vertex Explainable AI 簡介](https://cloud.google.com/vertex-ai/docs/explainable-ai/overview).
-

  ##### **exploratory data analysis**

  - 在統計學中，探索式資料分析 (EDA) 是一種分析資料集的方法，用來摘要資料集的主要特徵，通常使用視覺化方法。可以使用或不使用統計模型，但 EDA 主要是在正式建模或假設檢定工作之外，瞭解資料可以告訴我們什麼。
-

  ##### **F1 Score**

  - F1 分數是一種用來評估模型輸出準確率的指標。特別適用於評估在準確率與召回率都很重要的工作上，例如資訊擷取，的模型效能。對於生成式 AI 模型，F1 分數可用於將模型的推論與實測值資料進行比較，以判斷模型的準確率。不過，對於摘要與文字產生等生成式工作，其他指標（例如 Rough-L 分數）可能更為合適。
-

  ##### **feature**

  - 在機器學習 (ML) 中，特徵是執行個體或實體的特性或屬性，用作訓練 ML 模型的輸入或進行推論。
-

  ##### **feature engineering**

  - 特徵工程是將原始機器學習 (ML) 資料轉換為可用於訓練 ML 模型或進行推論的特徵的過程。
-

  ##### **feature group**

  - 特徵群組是一種特徵登錄資源，對應於包含特徵資料的 BigQuery 來源資料表或檢視。特徵檢視可能包含特徵，可視為資料來源中特徵資料欄的邏輯群組。
-

  ##### **feature record**

  - 特徵記錄是彙整描述特定時間點唯一實體屬性的所有特徵值。
-

  ##### **feature registry**

  - 特徵登錄是集中式介面，用於記錄您要提供線上推論的特徵資料來源。詳情請參閱[特徵登錄設定](https://cloud.google.com/vertex-ai/docs/featurestore/latest/overview#feature_registry_setup).

  ##### **feature serving**

  - 特徵提供是匯出或擷取特徵值以供訓練或推論的過程。在 Vertex AI 中，特徵提供有兩種類型：線上提供與離線提供。線上提供會為線上推論擷取特徵資料來源子集的最新特徵值。離線或批次提供則會匯出大量特徵資料（包括歷史資料），以供離線處理，例如 ML 模型訓練。
-

  ##### **feature timestamp**

  - 特徵時間戳記表示實體的特定特徵記錄中的特徵值集合產生的時間。
-

  ##### **feature value**

  - 特徵值對應於執行個體或實體的特徵（屬性）的實際可測量值。唯一實體的特徵值集合代表了與該實體對應的特徵記錄。
-

  ##### **feature view**

  - 特徵檢視是從 BigQuery 資料來源具體化至線上存放區執行個體的特徵邏輯集合。特徵檢視會儲存客戶的特徵資料，並定期從 BigQuery 來源重新整理。特徵檢視會直接或透過與特徵登錄資源的關聯，與特徵資料儲存空間相關聯。
-

  ##### **Filestore**

  - Google Cloud 提供的全代管高效能檔案儲存服務，經常使用於需要共用檔案系統的應用程式。詳情請參閱 [Filestore 總覽](https://cloud.google.com/filestore/docs/overview).
-

  ##### **foundation model (FM)**

  - 在廣泛資料上訓練的模型，可加以調整（例如微調）以適用於各種下游工作。
-

  ##### **Foundation Model Operations (FMOPs)**

  - FMOps 擴充了 MLOps 的功能，專注於有效率地將預先訓練（從頭開始訓練）或客製化（微調）的基礎模型投入正式環境。
-

  ##### **Google Cloud pipeline components SDK**

  - Google Cloud 管道元件 (GCPC) SDK 提供了一組預先建置的 Kubeflow Pipelines 元件，具備正式環境品質、效能優異且易於使用。您可以使用 Google Cloud Pipeline Components 來定義並在 Vertex AI Pipelines 及其他符合 Kubeflow Pipelines 規範的 ML 管道執行後端中執行 ML 管道。詳情請參閱 [Google Cloud Pipeline Components 簡介](https://cloud.google.com/vertex-ai/docs/pipelines/components-introduction).
-

  ##### **Compute Engine**

  - Compute Engine 是 Google Cloud Platform 的元件，屬於基礎架構即服務 (IaaS) 產品，可讓使用者在 Google 的基礎架構上執行虛擬機器。詳情請參閱 [Compute Engine 總覽](https://cloud.google.com/compute/docs/overview).
-

  ##### **Compute Engine instance**

  - Compute Engine 執行個體是在 Google 基礎架構上執行的虛擬機器 (VM)。您可以選擇其規格、在上面執行應用程式，並透過網際網路連線至它，但無需管理實體硬體。詳情請參閱[適用於任何工作負載的虛擬機器](https://cloud.google.com/products/compute).
-

  ##### **Google Embedded Modem System (GEMS)**

  - GEMS 是針對數據機的嵌入式軟體架構，以及隨附的一組開發工作流程與基礎架構。GEMS 的核心願景是提供可在許多含有數據機的 Google 裝置上高度重複使用的高品質數據機系統程式碼。為實現此廣泛願景，GEMS 提供了一個全面的開發人員環境，由下列主要建構區塊組成。
-

  ##### **gradient**

  - 對所有自變數的偏導數所組成的向量。在機器學習中，梯度是模型函數的偏導數向量。梯度指向最陡上升的方向。
-

  ##### **graph**

  - 在 Vertex AI 的情境中，圖形是指表示實體及其屬性之間關係的資料結構。它用於建模與分析複雜資料，例如知識圖譜、社交網路與業務程序。詳情請參閱 [Vertex ML Metadata 簡介](https://cloud.google.com/vertex-ai/docs/ml-metadata/introduction#overview_of).
-

  ##### **ground truth (GT)**

  - 實測值是一個用於各領域的術語，指的是某項決策或測量問題的絕對真相，與某些系統的估計值相對。在機器學習中，「實測值」一詞指的是監督式學習技術的訓練集。
-

  ##### **heuristic**

  - 針對問題的簡單且可快速實作的解決方案。例如：「使用啟發式方法，我們達到了 86% 的準確率。改用深度神經網路後，準確率提升至 98%。」
-

  ##### **hidden layer**

  - 神經網路中位於輸入層（特徵）與輸出層（推論）之間的層。每個隱藏層由一或多個神經元組成。深度神經網路包含一個以上的隱藏層。
-

  ##### **histogram**

  - 使用長條圖來顯示一組資料變化的圖形。直方圖可視覺化在簡單數字表格中難以偵測的模式。
-

  ##### **hyperparameter**

  - 超參數是指控制機器學習模型訓練過程的變數。這些變數可以包括學習率、最佳化器中的動量值，以及模型最後一個隱藏層中的單元數量。詳情請參閱[超參數調整總覽](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview).
-

  ##### **hyperparameter tuning**

  - Vertex AI 中的超參數調整是指在指定限制內，使用不同超參數值執行訓練應用程式的多次試驗。目標是最佳化超參數設定，以最大化模型的預測準確率。詳情請參閱[超參數調整總覽](https://cloud.google.com/vertex-ai/docs/training/hyperparameter-tuning-overview).
-

  ##### **Identity and Access Management permissions (IAM)**

  - Identity and Access Management (IAM) 權限是特定的精細功能，用於定義誰可以對哪些 Google Cloud 資源執行哪些操作。它們會透過角色指派給主體（例如使用者、群組或服務帳戶），以精確控制 Google Cloud 專案或機構內服務與資料的存取權。詳情請參閱 [使用 IAM 進行存取控制](https://cloud.google.com/support/docs/access-control).
-

  ##### **image recognition**

  - 圖片辨識是對圖片中的物件、圖案或概念進行分類的過程，也稱為圖片分類。圖片辨識是機器學習與電腦視覺的子領域。
-

  ##### **index**

  - 一起部署以供相似度搜尋的向量集合。向量可以加入索引或從索引中移除。相似度搜尋查詢會針對特定索引發出，並搜尋該索引中的向量。
-

  ##### **inference**

  - 在 Vertex AI 平台的情境中，推論是指將資料點輸入機器學習模型以計算輸出（例如單一數值分數）的過程。此過程也稱為「將機器學習模型投入營運」或「將機器學習模型投入正式環境」。推論是機器學習工作流程中的重要步驟，因為它能讓模型用於對新資料進行推論。在 Vertex AI 中，推論可以透過多種方式執行，包括批次推論與線上推論。批次推論是指執行一組推論請求，並將結果輸出至一個檔案，而線上推論則可對個別資料點進行即時推論。
-

  ##### **information retrieval (IR)**

  - 資訊檢索 (IR) 是 Vertex AI Search 的關鍵元件，是從大量資料集合中尋找並擷取相關資訊的過程。在 Vertex AI 的情境中，IR 用於根據使用者查詢從語料庫中擷取文件。Vertex AI 提供了一套 API，可協助您建置自己的檢索增強生成 (RAG) 應用程式或自己的搜尋引擎。詳情請參閱[使用 Vertex AI Search 作為 RAG Engine 的檢索後端](https://cloud.google.com/vertex-ai/generative-ai/docs/use-vertexai-search).
-

  ##### **Infrastructure as Code (IaC)**

  - 基礎架構即程式碼。一種管理 IT 基礎架構的方法，團隊可以透過程式碼來管理與佈建服務。使用 IaC 時，會建立包含基礎架構規格的設定檔，讓大規模建立與編輯基礎架構變得更加容易。
-

  ##### **Infrastructure as Code (IaC)**

  - 基礎架構即程式碼。一種管理 IT 基礎架構的方法，團隊可以透過程式碼來管理與佈建服務。使用 IaC 時，會建立包含基礎架構規格的設定檔，讓大規模建立與編輯基礎架構變得更加容易。
-

  ##### **IP address exhaustion**

  - IP 位址耗盡是指指定範圍內可用的 IP 位址已耗盡。詳情請參閱 [Cloud Run 網路最佳做法](https://cloud.google.com/run/docs/configuring/networking-best-practices).
-

  ##### **Location**

  - 位置是雲端資源在世界上實際代管的實體地點。這個概念分為兩個主要部分：地區與區域。詳情請參閱[地區與區域](https://cloud.google.com/docs/geography-and-regions).
-

  ##### **Location**

  - 位置是雲端資源在世界上實際代管的實體地點。這個概念分為兩個主要部分：地區與區域。詳情請參閱[地區與區域](https://cloud.google.com/docs/geography-and-regions).
-

  ##### **login node**

  - 登入節點是使用者存取叢集、提交工作及管理檔案的主要進入點。詳情請參閱[什麼是高效能運算？](https://cloud.google.com/discover/what-is-high-performance-computing).
-

  ##### **Machine Learning Metadata**

  - ML Metadata (MLMD) 是用於記錄與擷取與 ML 開發人員及資料科學家工作流程相關之中繼資料的程式庫。MLMD 是 TensorFlow Extended (TFX) 不可或缺的一部分，但設計上也可以獨立使用。作為更廣泛的 TFX 平台的一部分，大多數使用者只會在檢查管道元件的結果時與 MLMD 互動，例如在筆記本或 TensorBoard 中。
-

  ##### **managed dataset**

  - 在 Vertex AI 中建立並代管的資料集物件。
-

  ##### **manual logging**

  - 明確新增程式碼（例如使用 Vertex AI SDK for Python）至訓練指令碼，以追蹤並記錄自訂參數、指標與構件至 Vertex AI Experiments 執行的過程。詳情請參閱[監控與記錄總覽](https://cloud.google.com/run/docs/monitoring-overview).
-

  ##### **Managed Lustre**

  - 專為高效能運算設計的平行分散式檔案系統。Google Cloud 的 Managed Lustre 為要求嚴苛的工作負載提供高輸送量的檔案系統。詳情請參閱 [Managed Lustre 總覽](https://cloud.google.com/managed-lustre/docs/overview).
-

  ##### **Managed Training on reserved clusters**

  - 預留叢集上的代管訓練是 Google Cloud 服務，旨在透過在專用預留硬體上提供全代管體驗，簡化並加速最大型且最複雜的 AI/ML 工作負載。它專為解決大規模訓練的常見挑戰而建置，包括複雜的叢集設定、硬體故障復原與架構最佳化。詳情請參閱[預留叢集上的代管訓練總覽](https://docs.cloud.google.com/vertex-ai/docs/training/training-clusters/overview).
-

  ##### **manual scaling**

  - 手動擴縮是指由使用者或管理員明確且刻意地調整分配給應用程式或服務的運算資源（例如虛擬機器、容器或伺服器）數量的過程。與根據需求自動調整資源的自動擴縮不同，手動擴縮需要直接介入以佈建或取消佈建資源，可提供精確的控制，但缺乏自動化解決方案的動態回應能力。詳情請參閱[在 Vertex AI 上擴縮 Ray 叢集：手動擴縮](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/scale-clusters#manual_scaling).
-

  ##### **manual scaling**

  - 手動擴縮是指由使用者或管理員明確且刻意地調整分配給應用程式或服務的運算資源（例如虛擬機器、容器或伺服器）數量的過程。與根據需求自動調整資源的自動擴縮不同，手動擴縮需要直接介入以佈建或取消佈建資源，可提供精確的控制，但缺乏自動化解決方案的動態回應能力。詳情請參閱[在 Vertex AI 上擴縮 Ray 叢集：手動擴縮](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/scale-clusters#manual_scaling).
-

  ##### **Maximum transmission unit (MTU)**

  - 網路連線裝置可傳輸的資料封包最大大小。較大的 MTU 大小（巨型訊框）可改善特定工作負載的網路效能。詳情請參閱[最大傳輸單元](https://cloud.google.com/vpc/docs/mtu).
-

  ##### **MetadataSchema**

  - MetadataSchema 說明了特定類型構件、執行作業或上下文的結構描述。MetadataSchema 用於在建立對應的中繼資料資源期間，驗證鍵/值配對。只有在資源與 MetadataSchema 之間相符的欄位上才會執行結構描述驗證。類型結構描述會使用 OpenAPI 結構描述物件表示，應使用 YAML 來描述。
-

  ##### **MetadataStore**

  - MetadataStore 是中繼資料資源的頂層容器。MetadataStore 具有區域性，並與特定的 Google Cloud 專案相關聯。通常，一個機構會在每個專案內為中繼資料資源使用一個共用的 MetadataStore。
-

  ##### **ML pipelines**

  - ML 管道是基於容器的可攜式且可擴充的 ML 工作流程。
-

  ##### **model**

  - 任何模型，不論是否經過預先訓練。一般來說，任何處理輸入資料並傳回輸出的數學建構。換句話說，模型是系統進行推論所需的參數與結構集合。
-

  ##### **model distillation (knowledge distillation, teacher-student models)**

  - 模型蒸餾是一種技術，可讓較小的學生模型向較大的教師模型學習。學生模型經過訓練後可模仿教師模型的輸出，然後可用來產生新資料或進行推論。模型蒸餾經常用於提高大型模型的效率，或讓資源有限的裝置更容易使用。也可以透過減少過度擬合來改善模型的泛化能力。
-

  ##### **Model Evaluation**

  - Vertex AI Model Evaluation 是 Google Cloud Vertex AI 平台內的代管服務，可協助使用者評估機器學習模型的效能與品質。它提供工具來產生各種評估指標與視覺化圖表，讓使用者瞭解模型的表現、識別潛在偏差，並就模型部署與改進做出明智的決策。詳情請參閱 [Vertex AI 中的模型評估](https://cloud.google.com/vertex-ai/docs/evaluation/introduction).
-

  ##### **Model Monitoring**

  - Vertex AI Model Monitoring 是一項服務，可透過偵測預測請求中的特徵偏斜與漂移，持續評估已部署模型的效能，協助維持模型品質。詳情請參閱 [Vertex AI Model Monitoring 簡介](https://cloud.google.com/vertex-ai/docs/model-monitoring/overview).
-

  ##### **model resource name**

  - [`model`](https://docs.cloud.google.com/vertex-ai/docs/reference/rest/v1/projects.locations.models) 的資源名稱如下：`projects/<PROJECT_ID>/locations/<LOCATION_ID>/models/<MODEL_ID>`。您可以在 Cloud 控制台的 Model Registry 頁面上找到模型的 ID。
-

  ##### **Network File System (NFS)**

  - 用戶端/伺服器系統，可讓使用者透過網路存取檔案，並將其視為位於本機檔案目錄中。詳情請參閱[掛載網路檔案系統共用區](https://cloud.google.com/vertex-ai/docs/training/train-nfs-share).
-

  ##### **NVIDIA Collective Communications Library (NCCL)**

  - 提供經最佳化的 GPU 間通訊基本指令的程式庫，適用於深度學習架構，可實現高效能的多 GPU 訓練。詳情請參閱 [NVIDIA Collective Communications Library (NCCL)](https://developer.nvidia.com/nccl).
-

  ##### **node**

  - 叢集內的單一虛擬機器（Compute Engine 執行個體）。在預留叢集上的代管訓練情境中，節點是指叢集內作為單一運算單元的個別虛擬機器 (VM)。您可以將其視為專用工作機器之一，負責執行整體訓練工作的一部分。每個節點都配備了特定的資源，例如 CPU、記憶體與加速器（例如 A3 或 A4 GPU），且所有節點會以協調的方式共同運作，以處理大規模分散式訓練工作。
-

  ##### **offline store**

  - 離線存放區是儲存近期與歷史特徵資料的儲存設施，通常用於訓練 ML 模型。離線存放區也包含最新的特徵值，可提供線上推論使用。
-

  ##### **Online inference**

  - 同步取得個別執行個體的推論。詳情請參閱[線上推論](https://cloud.google.com/vertex-ai/docs/predictions/overview#online-inference).
-

  ##### **Online prediction**

  - 同步取得個別執行個體的預測。詳情請參閱[線上預測](https://cloud.google.com/vertex-ai/docs/predictions/overview#online-inference).
-

  ##### **online store**

  - 在特徵管理中，線上存放區是儲存最新特徵值的儲存設施，供線上推論使用。
-

  ##### **parameter**

  - 參數是用來設定執行、規範執行行為並影響執行結果的鍵控輸入值。範例包括學習率、捨棄率與訓練步驟數量。
-

  ##### **partition**

  - 在 Slurm 中，節點的邏輯群組，通常用於分隔具有不同硬體設定的節點。
-

  ##### **performance tier**

  - Managed Lustre 執行個體的設定，用於定義其輸送量速度（每 TiB 的 MBps），並影響其最小與最大容量。
-

  ##### **persistent resource**

  - Vertex AI 運算資源的類型，例如 Ray 叢集，會持續分配並保持可用，直到明確刪除為止，有利於反覆開發並減少工作之間的啟動負擔。詳情請參閱[取得持續性資源資訊](https://cloud.google.com/vertex-ai/docs/training/persistent-resource-get).
-

  ##### **pipeline**

  - ML 管道是基於容器的可攜式且可擴充的 ML 工作流程。詳情請參閱 [Vertex AI Pipelines 簡介](https://cloud.google.com/vertex-ai/docs/pipelines/introduction).
-

  ##### **pipeline component**

  - 在管道工作流程中執行一個步驟的獨立程式碼集合，例如資料前置處理、資料轉換與模型訓練。
-

  ##### **pipeline job**

  - 管道工作或管道執行對應於 Vertex AI API 中的 PipelineJob 資源。它是 ML 管道定義的執行執行個體，定義為一組透過輸入輸出相依性相互連結的 ML 工作。
-

  ##### **pipeline run**

  - 一或多個 Vertex PipelineJob 可以與實驗相關聯，其中每個 PipelineJob 代表一次執行。在此情境中，執行的參數是根據 PipelineJob 的參數推斷而來。指標是根據該 PipelineJob 產生的 system.Metric 構件推斷而來。執行的構件是根據該 PipelineJob 產生的構件推斷而來。
-

  ##### **pipeline template**

  - ML 工作流程定義，可供單一使用者或多位使用者重複使用，以建立多次管道執行。
-

  ##### **positive class**

  - 「正類別」是指模型經過訓練要預測的結果或類別。例如，如果模型要預測客戶是否會購買夾克，正類別就是「客戶購買夾克」。同樣地，在預測客戶是否註冊定期存款的模型中，正類別就是「客戶已註冊」。其對立面是「負類別」。
-

  ##### **Prebuilt container**

  - Vertex AI 提供的容器映像檔，預先安裝了常見的 ML 架構與相依性，可簡化訓練與推論工作的設定。詳情請參閱[無伺服器訓練的預先建置容器](https://cloud.google.com/vertex-ai/docs/training/pre-built-containers).

  ##### **Private Google Access (PGA)**

  - Private Google Access 可讓僅具有內部（私人）IP 位址（沒有外部 IP 位址）的 VM 執行個體，連線至 Google API 與服務的公開 IP 位址。詳情請參閱[設定 Private Google Access](https://cloud.google.com/vpc/docs/configure-private-google-access).
-

  ##### **private services access**

  - 私人服務存取是您的虛擬私人雲端 (VPC) 網路與 Google 或第三方服務供應商所擁有網路之間的私人連線。它可讓 VPC 網路中的虛擬機器 (VM) 執行個體使用內部 IP 位址與這些服務通訊，避免暴露於公開網際網路。詳情請參閱[私人服務存取](https://cloud.google.com/vpc/docs/private-services-access).
-

  ##### **Private Service Connect (PSC)**

  - Private Service Connect 是一項技術，可讓 Compute Engine 客戶將其網路中的私人 IP 對應至另一個 VPC 網路或 Google API。詳情請參閱 [Private Service Connect](https://cloud.google.com/vpc/docs/private-service-connect).
-

  ##### **Private Service Connect interface (PSC-I)**

  - Private Service Connect 介面提供了一種方式，讓生產者能私下對消費者 VPC 中的任何網路資源發起連線。
-

  ##### **producer VPC**

  - 生產者 VPC 是代管服務並將其提供給其他 VPC 網路的虛擬私人雲端 (VPC) 網路。
-

  ##### **quantization**

  - 量化是一種模型最佳化技術，用於降低表示模型參數的數字精確度。這可產生較小的模型、較低的耗電量，並減少推論延遲。
-

  ##### **Random Forest**

  - 隨機森林是一種機器學習演算法，可用於分類與迴歸。它本身並不是直接的生成式 AI 模型，但可以用作較大型生成式 AI 系統中的元件。隨機森林由多棵決策樹組成，其推論是這些個別樹木推論結果的彙整。例如，在分類工作中，每棵樹會為某個類別「投票」，最終推論就是獲得最多票數的類別。詳情請參閱[決策森林](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/prompt-design-strategies).
-

  ##### **Ray client API (Ray Client)**

  - Ray 用戶端是一種 API，可讓本機 Python 指令碼或互動式 Shell（例如 Jupyter 筆記本）連線至遠端 Ray 叢集並與之互動。基本上，Ray 用戶端可讓使用者開發並執行 Ray 程式碼，就像程式碼是在本機執行一樣，同時實際上運用遠端叢集的分散式運算能力。詳情請參閱 [Vertex AI 上的 Ray 總覽](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview).
-

  ##### **Ray cluster on Vertex AI**

  - Vertex AI 上的 Ray 叢集是代管的運算節點叢集，可用於執行分散式機器學習 (ML) 與 Python 應用程式。它提供執行分散式運算與平行處理的基礎架構，以支援您的 ML 工作流程。Ray 叢集內建於 Vertex AI，可確保關鍵 ML 工作負載或尖峰期間的容量可用性。與自訂工作不同，訓練服務會在工作完成後釋放資源，而 Ray 叢集會持續可用，直到刪除為止。詳情請參閱 [Vertex AI 上的 Ray 總覽](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview).
-

  ##### **Ray on Vertex AI (RoV)**

  - Vertex AI 上的 Ray 專為讓您使用相同的開放原始碼 Ray 程式碼，在 Vertex AI 上撰寫程式與開發應用程式而設計，只需極少的變更。詳情請參閱 [Vertex AI 上的 Ray 總覽](https://cloud.google.com/vertex-ai/docs/open-source/ray-on-vertex-ai/overview).
-

  ##### **Ray on Vertex AI SDK for Python**

  - Vertex AI 上的 Ray Python SDK 是 Vertex AI SDK for Python 的一個版本，包含 Ray 用戶端、Ray BigQuery 連接器、Vertex AI 上的 Ray 叢集管理，以及 Vertex AI 上的推論功能。詳情請參閱 [Vertex AI SDK for Python 簡介](https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk-ref).
-

  ##### **recall**

  - 索引傳回的真實最近鄰百分比。例如，如果查詢 20 個最近鄰的最近鄰查詢傳回了 20 個「實測值」最近鄰中的 19 個，召回率就是 19/20x100 = 95%。
-

  ##### **recipe**

  - 在代管訓練的情境中，配方是一種全面且可重複使用的套件，包含執行特定大規模訓練工作負載所需的一切。
-

  ##### **Reduction Server**

  - Reduction Server 是 Vertex AI 中的一項功能或元件，專為最佳化分散式 GPU 訓練而設計。Reduction Server 是一種全歸約演算法，可協助提高輸送量並降低大規模機器學習模型訓練的延遲。詳情請參閱[使用 Reduction Server 縮短訓練時間](https://cloud.google.com/vertex-ai/docs/training/distributed-training#reduce_training_time_with_reduction_server).
-

  ##### **regularization**

  - 正規化是一種用於防止機器學習模型過度擬合的技術。過度擬合是指模型對訓練資料學習得過於徹底，導致在未見過的資料上表現不佳。提及的一種特定正規化類型是提前停止，也就是在驗證資料集的損失開始增加之前停止訓練，表示泛化效能下降。詳情請參閱[過度擬合：L2 正規化](https://developers.google.com/machine-learning/crash-course/overfitting/regularization).
-

  ##### **Reinforcement Learning (RL)**

  - 一種機器學習類型，智慧代理透過在環境中採取行動來學習做決策，以最大化累積獎勵。詳情請參閱 [使用 Vertex AI 進行 RLHF 調整](https://cloud.google.com/blog/products/ai-machine-learning/rlhf-on-google-cloud).
-

  ##### **restricts**

  - 使用布林規則將搜尋「限制」在索引子集的功能。限制也稱為「篩選」。使用 Vector Search 時，您可以使用數值篩選與文字屬性篩選。
-

  ##### **service account**

  - 服務帳戶是特殊的 Google Cloud 帳戶，供應用程式或虛擬機器用來對 Google Cloud 服務進行授權的 API 呼叫。與使用者帳戶不同，服務帳戶並非與個別人員綁定，而是作為程式碼的身分，讓您無需人員憑證即可安全地透過程式化方式存取資源。詳情請參閱[服務帳戶總覽](https://cloud.google.com/iam/docs/service-account-overview).
-

  ##### **service agent**

  - 服務代理人是指 Google 代管的服務帳戶。當服務需要存取由不同服務建立的資源時，就會使用服務代理人。例如，當 Dataflow 或 Dataproc 服務需要在執行階段建立執行個體，或 Cloud Function 想要使用 Key Management Service (KMS) 來保護 Cloud Function 時。服務代理人會在服務需要時由 Google Cloud 自動建立。它們通常用於管理資源的存取權，並代表服務執行各種工作。詳情請參閱[服務代理人](https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents).
-

  ##### **Simple Linux Utility for Resource Management (SLURM)**

  - Slurm 是開放原始碼、功能強大且廣泛使用的工作負載管理員與工作排程器，適用於 Linux 與類 Unix 核心，特別是在高效能運算 (HPC) 環境中。詳情請參閱 [Slurm 工作負載管理員](https://slurm.schedmd.com/documentation.html).
-

  ##### **Slurm cluster**

  - 由 Slurm 管理的 Compute Engine 執行個體集合，包含一個登入節點與多個工作節點，專為執行訓練工作而設定。詳情請參閱 [Slurm 工作負載管理員](https://slurm.schedmd.com/overview.html).
-

  ##### **summary metrics**

  - 摘要指標是實驗執行中每個指標鍵的單一值。例如，實驗的測試準確率是訓練結束時根據測試資料集計算的準確率，可以擷取為單一值摘要指標。
-

  ##### **Supervised fine-tuning (SFT)**

  - 一種機器學習技術，預先訓練的模型會在較小且已標記的資料集上進一步訓練，以適應特定工作。
-

  ##### **TensorBoard**

  - TensorBoard 是一套用於視覺化與瞭解 TensorFlow 執行與模型的網頁應用程式。詳情請參閱 [TensorBoard](https://www.tensorflow.org/tensorboard/get_started).
-

  ##### **TensorBoard instance**

  - TensorBoard 執行個體是區域化資源，可儲存與專案相關聯的 Vertex AI TensorBoard 實驗。如果您想要多個啟用 CMEK 的執行個體，可以在專案中建立多個 TensorBoard 執行個體。這與 API 中的 TensorBoard 資源相同。
-

  ##### **TensorBoard Resource name**

  - TensorBoard 資源名稱用於完整識別 Vertex AI TensorBoard 執行個體。格式如下：projects/PROJECT_ID_OR_NUMBER/locations/REGION/tensorboards/TENSORBOARD_INSTANCE_ID。
-

  ##### **TensorFlow Extended (TFX)**

  - TensorFlow Extended (TFX) 是以 TensorFlow 平台為基礎，用於部署正式環境機器學習管道的端對端平台。
-

  ##### **TensorFlow Serving container**

  - 專為有效率地提供 TensorFlow 模型以進行推論而設計的專用容器映像檔，適用於使用 Vertex AI Model Monitoring 部署自訂表格模型時。
-

  ##### **time offset**

  - 時間偏移是相對於影片開頭的時間。
-

  ##### **time segment**

  - 時間區段以開始與結束時間偏移來識別。
-

  ##### **time series metrics**

  - 時間序列指標是縱向指標值，其中每個值代表執行中訓練常式部分的某個步驟。時間序列指標會儲存在 Vertex AI TensorBoard 中。Vertex AI Experiments 會儲存 Vertex TensorBoard 資源的參照。
-

  ##### **token**

  - 語言模型中的 token 是模型訓練與推論所用的原子單位，也就是文字、詞素與字元。在語言模型以外的領域中，token 可以代表其他種類的原子單位。例如，在電腦視覺中，token 可能是圖片的子集。詳情請參閱[列出並計算 token](https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/list-token).
-

  ##### **training cluster**

  - 訓練叢集是一組相互連結的運算資源（例如虛擬機器、GPU 與相關儲存空間），經過專門設定與指派，用於以分散式方式執行機器學習模型訓練工作負載。這些叢集旨在提供訓練複雜模型所需的運算能力與可擴充性，通常會利用跨多個節點的平行處理。詳情請參閱[訓練叢集的結構](https://cloud.google.com/vertex-ai/docs/training/distributed-training.md#cluster-structure).
-

  ##### **training set**

  - 在 Vertex AI 中，訓練集是資料中最大的部分（通常為 80%），用於訓練機器學習模型。模型會學習此資料中的模式與關係，以進行推論。訓練集與驗證集及測試集不同，後者用於在訓練期間與訓練後評估模型的效能。
-

  ##### **trajectory**

  - 「軌跡」是指智慧代理或模型採取的一系列步驟或動作。它經常在生成式模型的評估中使用，其中模型的文字、程式碼或其他內容產生能力會受到評估。有數種軌跡指標可用於評估生成式模型，包括軌跡完全相符、軌跡順序相符、軌跡任意順序相符與軌跡精確度。這些指標可測量模型輸出與一組人工產生參考輸出之間的相似度。
-

  ##### **Transformer**

  - 「Transformer」是一種神經網路架構，是大多數先進生成式模型的基礎。它用於各種語言模型應用，包括翻譯。Transformer 由編碼器與解碼器組成；編碼器會將輸入文字轉換為中間表示，解碼器再將其轉換為有用的輸出。它們運用自注意力機制，從正在處理的文字周圍的文字收集上下文。雖然訓練 Transformer 需要大量資源，但針對特定應用微調預先訓練的 Transformer 會更有效率。
-

  ##### **true positive**

  - 「真陽性」是指模型正確識別正類別的推論。例如，如果模型經過訓練要識別會購買夾克的客戶，真陽性就是正確預測客戶會進行此類購買。
-

  ##### **unmanaged artifacts**

  - 存在於 Vertex AI 上下文之外的構件。
-

  ##### **vector**

  - 向量是指文字、圖片或影片的數值表示，可擷取輸入內容之間的關係。機器學習模型擅長透過辨識大型資料集中的模式來建立嵌入。應用程式可以使用嵌入來處理與產生語言，辨識特定內容的複雜意義與語意關係。詳情請參閱 [Embeddings API 總覽](https://cloud.google.com/vertex-ai/generative-ai/docs/embeddings).
-

  ##### **Vertex AI Agent Engine**

  - Vertex AI Agent Engine 是 Vertex AI Platform 的一部分，是一組服務，可讓開發人員在正式環境中部署、管理與擴充 AI 智慧代理。Agent Engine 會處理在正式環境中擴充智慧代理所需的基礎架構，讓您可以專注於建立應用程式。詳情請參閱 [Vertex AI Agent Engine 總覽](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview).
-

  ##### **Vertex AI data type**

  - Vertex AI 資料類型包括「image」、「text」、「tabular」與「video」。
-

  ##### **Vertex AI Experiments**

  - Vertex AI Experiments 可讓使用者追蹤下列項目：1. 實驗執行的步驟（例如前置處理與訓練）。2. 這些步驟的輸入（例如演算法、參數與資料集）。3. 這些步驟的輸出（例如模型、檢查點與指標）。
-

  ##### **Vertex AI Feature Store**

  - 用於儲存、提供與管理機器學習特徵的代管服務。詳情請參閱[關於 Vertex AI Feature Store](https://cloud.google.com/vertex-ai/docs/featurestore/latest/overview).
-

  ##### **Vertex AI Inference**

  - Vertex AI 服務，可讓您使用已訓練的機器學習 (ML) 模型，從新的未見過的資料進行推論。Vertex AI 提供部署模型以進行推論的服務。詳情請參閱[從自訂訓練模型取得推論](https://cloud.google.com/vertex-ai/docs/predictions/get-predictions).
-

  ##### **Vertex ML Metadata**

  - 用於追蹤與分析機器學習工作流程中繼資料的系統。詳情請參閱 [Vertex ML Metadata 簡介](https://cloud.google.com/vertex-ai/docs/ml-metadata/introduction).
-

  ##### **Vertex AI Model Registry**

  - Vertex AI Model Registry 是中央存放庫，可用於管理 ML 模型的生命週期。透過 Vertex AI Model Registry，您可以總覽模型，以便更好地組織、追蹤與訓練新版本。當您有想要部署的模型版本時，可以直接從登錄將其指派至端點，或使用別名將模型部署至端點。詳情請參閱 [Vertex AI Model Registry 簡介](https://cloud.google.com/vertex-ai/docs/model-registry/introduction).
-

  ##### **Vertex AI SDK for Python**

  - Vertex AI SDK for Python 提供的功能與 Vertex AI Python 用戶端程式庫類似，唯一的差別是 SDK 的層級較高且精細度較低。
-

  ##### **Vertex AI TensorBoard**

  - Vertex AI TensorBoard 是 Google Cloud 上的代管可擴充服務，可讓資料科學家與 ML 工程師使用熟悉的開放原始碼 TensorBoard 介面，視覺化機器學習實驗、偵錯模型訓練並追蹤效能指標。它可與 Vertex AI Training 及其他服務無縫整合，提供持久性的實驗資料儲存空間，並支援協作分析模型開發。詳情請參閱 [Vertex AI TensorBoard 簡介](https://cloud.google.com/vertex-ai/docs/experiments/tensorboard-introduction).
-

  ##### **Vertex AI Vizier**

  - 用於調整超參數與其他參數的黑箱最佳化服務。詳情請參閱 [Vertex AI Vizier 總覽](https://cloud.google.com/vertex-ai/docs/vizier/overview).
-

  ##### **Vertex AI Workbench**

  - Vertex AI Workbench 是統一的 Jupyter 筆記本式開發環境，支援從資料探索與分析到模型開發、訓練與部署的整個資料科學工作流程。Vertex AI Workbench 提供代管且可擴充的基礎架構，並內建與 BigQuery 與 Cloud Storage 等其他 Google Cloud 服務的整合，讓資料科學家無需管理底層基礎架構，即可有效率地執行機器學習工作。詳情請參閱 [Vertex AI Workbench 簡介](https://cloud.google.com/vertex-ai/docs/workbench/introduction).
-

  ##### **video segment**

  - 影片區段以影片的開始與結束時間偏移來識別。
-

  ##### **Virtual Machine (VM)**

  - 虛擬機器 (VM) 是完全以軟體模擬的完整電腦系統。它會以獨立的「訪客」身分在實體「主機」機器上執行。詳情請參閱 [Compute Engine 執行個體](https://cloud.google.com/compute/docs/instances).
-

  ##### **Virtual Private Cloud (VPC)**

  - 在公開雲端內代管的安全隔離私人雲端，可讓您定義在邏輯上與 Google Cloud 中其他虛擬網路隔離的虛擬網路。詳情請參閱[虛擬私人雲端](https://cloud.google.com/vpc).
-

  ##### **VPC Network Peering**

  - 允許兩個 VPC 網路私下通訊的網路連線。在預留叢集上的代管訓練情境中，VPC 網路對等互連是整合基本服務的關鍵元件。例如，這是將叢集的 VPC 連線至 Filestore 執行個體的必要方法，而 Filestore 執行個體會為叢集中的所有節點提供必要的共用 `/home` 目錄。
-

  ##### **VPC Service Controls**

  - VPC Service Controls 是 Google Cloud 中的安全性功能，可讓機構在敏感資料與資源周圍建立安全的邊界，以降低資料外洩的風險。VPC Service Controls 會限制未經授權的網路對指定 Google Cloud 服務與資料的存取，並防止資料移出這些已定義的邊界，藉此針對內部威脅與意外資料外洩提供強大的防禦。詳情請參閱 [VPC Service Controls](https://cloud.google.com/vpc-service-controls/docs).
-

  ##### **worker node**

  - 工作節點是指叢集內負責執行工作或執行任務的個別機器或運算執行個體。在 Kubernetes 或 Ray 叢集等系統中，節點是基本的運算單元。詳情請參閱[什麼是高效能運算 (HPC)？](https://cloud.google.com/discover/what-is-high-performance-computing).
-

  ##### **worker pool**

  - 執行分散式工作的 Ray 叢集元件。工作集區可以設定特定的機器類型，並支援自動擴縮與手動擴縮。詳情請參閱[訓練叢集的結構](https://cloud.google.com/vertex-ai/docs/training/distributed-training#cluster-structure).
-

  ##### **zone**

  - Google Cloud 地區內的特定部署區域。在預留叢集上的代管訓練情境中，為獲得最佳效能，服務的所有元件（叢集、Filestore 與 Managed Lustre 執行個體）都應建立在相同的區域中。

<br />
