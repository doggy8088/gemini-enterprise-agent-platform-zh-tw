---
title: "工作類型"
original_title: "Task Types"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types"
lastmod: "2026-11-20T00:25:09+00:00"
---

Gemini Enterprise Agent Platform 嵌入模型可以為各種工作類型產生最佳化的嵌入，例如文件擷取、問答與事實查核。工作類型是標籤，用來依據您的預期用途，將模型產生的嵌入最佳化。本文件說明如何為您的嵌入選擇最適合的工作類型。

## 支援的模型

下列模型支援工作類型：

- `text-embedding-005`
- `text-multilingual-embedding-002`
- `gemini-embedding-001`

## 工作類型的效益

工作類型可以提升嵌入模型所產生嵌入的品質。
![問題與其答案在語意上並不相似](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/embeddings/images/task_type_1.png) **圖 1.** 問題與其答案在語意上並不相似，也就是說，嵌入不會自動呈現兩者之間的關係。

舉例來說，在建構檢索增強生成（RAG）系統時，常見的設計是使用文字嵌入與 [Vector Search](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview.md.txt) 進行相似度搜尋。在某些情況下，這可能導致搜尋品質下降，因為問題與其答案在語意上並不相似。例如，「為什麼天空是藍色的？」這個問題與其答案「陽光的散射造成了藍色」，作為陳述句的意義截然不同，也就是說，RAG 系統不會自動辨識出兩者之間的關係，如圖 1 所示。若不使用工作類型，RAG 開發人員就必須[訓練模型學習查詢與答案之間的關係](https://cloud.google.com/blog/products/ai-machine-learning/scaling-deep-retrieval-tensorflow-two-towers-architecture)，這需要進階的資料科學技能與經驗；或是使用[以 LLM 為基礎的查詢擴展](https://arxiv.org/abs/2305.03653)或 [HyDE](https://arxiv.org/abs/2212.10496)，但這些做法可能帶來高延遲與高成本。
![工作類型讓問題與答案在嵌入空間中更接近](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/embeddings/images/task_type_2.png) **圖 2.** 工作類型會針對特定工作將嵌入最佳化。在這個例子中，問題與答案在嵌入空間中被拉得更近。

工作類型讓您能為特定工作產生最佳化的嵌入，省下自行開發工作專屬嵌入所需的時間與成本。查詢「為什麼天空是藍色的？」與其答案「陽光的散射造成了藍色」所產生的嵌入，會落在能呈現兩者關係的共享嵌入空間中，如圖 2 所示。在這個 RAG 範例中，最佳化的嵌入能帶來更好的相似度搜尋結果。

除了查詢與答案的使用案例之外，工作類型也為分類、叢集與事實查核等工作提供最佳化的嵌入空間。

## 支援的工作類型

使用工作類型的嵌入模型支援下列工作類型：

| 工作類型 | 說明 |
|---|---|
| [`CLASSIFICATION`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#classify-texts) | 用於產生最佳化嵌入，以便依預設標籤對文字進行分類 |
| [`CLUSTERING`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#cluster-texts) | 用於產生最佳化嵌入，以便依文字之間的相似度進行叢集 |
| [`RETRIEVAL_DOCUMENT`、`RETRIEVAL_QUERY`、`QUESTION_ANSWERING` 與 `FACT_VERIFICATION`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#retrieve-information-from-texts) | 用於產生最佳化嵌入，以便進行文件搜尋或資訊擷取 |
| [`CODE_RETRIEVAL_QUERY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#code-retrieval) | 用於依自然語言查詢擷取程式碼區塊，例如*排序陣列*或*反轉連結串列*。程式碼區塊的嵌入是使用 `RETRIEVAL_DOCUMENT` 計算的。 |
| [`SEMANTIC_SIMILARITY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#assess-text-similarity) | 用於產生最佳化嵌入，以便評估文字相似度。不適用於擷取使用案例。 |

最適合您嵌入工作的工作類型，取決於您對嵌入的使用案例。在選取工作類型之前，請先確定您的嵌入使用案例。

## 確定您的嵌入使用案例

嵌入的使用案例通常屬於四個類別之一：評估文字相似度、分類文字、叢集文字，或從文字中擷取資訊。如果您的使用案例不屬於上述任何類別，預設請使用 `RETRIEVAL_QUERY` 工作類型。

> [!IMPORTANT]
> **重點：** 如果您的嵌入使用案例與文件中記載的使用案例不符，預設請使用 `RETRIEVAL_QUERY` 工作類型。

工作指示的格式有兩種：非對稱與對稱。您需要依使用案例使用正確的格式。

| 擷取使用案例（非對稱格式） | 查詢工作類型 | 文件工作類型 |
|---|---|---|
| 搜尋查詢 | RETRIEVAL_QUERY | RETRIEVAL_DOCUMENT |
| 問答 | QUESTION_ANSWERING | RETRIEVAL_DOCUMENT |
| 事實查核 | FACT_VERIFICATION | RETRIEVAL_DOCUMENT |
| 程式碼擷取 | CODE_RETRIEVAL_QUERY | RETRIEVAL_DOCUMENT |

<br />


<br />


| 單一輸入使用案例（對稱格式） | 輸入工作類型 |
|---|---|
| 分類 | CLASSIFICATION |
| 叢集 | CLUSTERING |
| 語意相似度（不適用於擷取使用案例；供 STS 使用） | SEMANTIC_SIMILARITY |

<br />

### 分類文字

如果您想使用嵌入依預設標籤對文字進行分類，請使用 `CLASSIFICATION` 工作類型。這種工作類型會在針對分類最佳化的嵌入空間中產生嵌入。

舉例來說，假設您想為社群媒體貼文產生嵌入，再用這些嵌入將貼文的情緒分類為正面、負面或中立。當內容為「我不喜歡搭飛機旅行」的社群媒體貼文嵌入被分類時，其情緒會被歸類為負面。

> [!IMPORTANT]
> **重點：** 若要取得針對使用預先定義標籤進行分類而最佳化的嵌入，請使用 `CLASSIFICATION` 工作類型。

### 叢集文字

如果您想使用嵌入依文字之間的相似度進行叢集，請使用 `CLUSTERING` 工作類型。這種工作類型會產生針對依相似度分組而最佳化的嵌入。

舉例來說，假設您想為新聞文章產生嵌入，以便向使用者顯示與他們先前閱讀過的文章主題相關的文章。嵌入產生並完成叢集之後，您就可以向經常閱讀體育相關內容的使用者推薦更多體育文章。

叢集的其他使用案例包括下列各項：

- **客戶區隔：** 將由客戶個人資料或活動產生的相似嵌入分組，以便進行目標行銷與個人化體驗。
- **產品區隔：** 依產品標題與說明、產品圖片或客戶評論對產品嵌入進行叢集，可協助企業對其產品進行區隔分析。
- **市場研究：** 對消費者問卷回覆或社群媒體資料嵌入進行叢集，可揭示消費者意見、偏好與行為中隱藏的模式與趨勢，有助於市場研究工作並為產品開發策略提供依據。
- **醫療保健：** 對由醫療資料衍生的病患嵌入進行叢集，可協助找出病況或治療反應相似的群體，從而制定更個人化的醫療保健計畫與標靶療法。
- **客戶意見趨勢：** 將來自各種管道（問卷、社群媒體、支援單）的客戶意見分組，可協助找出常見的痛點、功能需求與產品改進空間。

> [!IMPORTANT]
> **重點：** 若要取得針對依相似度叢集而最佳化的嵌入，請使用 `CLUSTERING` 工作類型。

### 從文字中擷取資訊

> [!IMPORTANT]
> **重點：** 若要取得可用於資訊擷取的嵌入，請使用 `RETRIEVAL_DOCUMENT` 工作類型嵌入您的文件，並使用 `RETRIEVAL_QUERY` 工作類型嵌入使用者查詢。

建構搜尋或擷取系統時，您會處理兩種類型的文字：

- **語料庫**：您想要搜尋的文件集合。
- **查詢**：使用者為在語料庫中搜尋資訊而提供的文字。

若要獲得最佳效能，您必須使用不同的工作類型，為語料庫與查詢分別產生嵌入。

首先，為您的整份文件集合產生嵌入。這是將由使用者查詢擷取的內容。嵌入這些文件時，請使用 `RETRIEVAL_DOCUMENT` 工作類型。您通常只需執行這個步驟一次，為整個語料庫建立索引，然後將產生的嵌入存入向量資料庫。

接著，當使用者提交搜尋時，您即時為其查詢文字產生嵌入。為此，您應使用符合使用者意圖的工作類型。系統隨後會使用這個查詢嵌入，在您的向量資料庫中找出最相似的文件嵌入。

下列工作類型用於查詢：

- `RETRIEVAL_QUERY`：用於標準搜尋查詢，也就是您想找出相關文件的情況。模型會尋找在語意上與查詢嵌入接近的文件嵌入。
- `QUESTION_ANSWERING`：當所有查詢預期都是正式的問題時使用，例如「為什麼天空是藍色的？」或「我要怎麼綁鞋帶？」。
- `FACT_VERIFICATION`：當您想從語料庫中擷取一份能證明或推翻某項陳述的文件時使用。例如，查詢「蘋果生長在地下」可能會擷取一篇關於蘋果的文章，最終推翻該陳述。

請參考下列擷取查詢派得上用場的真實情境：

- 對電子商務平台而言，您想使用嵌入讓使用者能同時以文字查詢與圖片搜尋產品，提供更直覺且更吸引人的購物體驗。
- 對教育平台而言，您想建構一個問答系統，能依據教科書內容或教育資源回答學生的問題，提供個人化學習體驗並協助學生理解複雜概念。

### 程式碼擷取

`text-embedding-005` 支援新的工作類型 `CODE_RETRIEVAL_QUERY`，可用於以純文字查詢擷取相關的程式碼區塊。若要使用這項功能，程式碼區塊應使用 `RETRIEVAL_DOCUMENT` 工作類型嵌入，而文字查詢則使用 `CODE_RETRIEVAL_QUERY` 嵌入。

如需探索所有工作類型，請參閱[模型參考資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt)。

以下是一個範例：

### REST

```json
PROJECT_ID=PROJECT_ID

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/text-embedding-005:predict -d \
$'{
  "instances": [
    {
      "task_type": "CODE_RETRIEVAL_QUERY",
      "content": "Function to add two numbers"
    }
  ],
}'
```

### Python


在試用這個範例之前，請先按照[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明操作。


如要向 Agent Platform 進行驗證，請設定應用程式預設憑證。如需更多資訊，請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import os

from google import genai

# TODO (Developer) set the following environment variables.
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION_ID = os.getenv("LOCATION_ID", "us-central1")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-embedding-001")

QUERY_LINES = ["Retrieve a function that adds two numbers"]
CODE_RETRIEVAL_QUERY = "CODE_RETRIEVAL_QUERY"
RETRIEVAL_DOCUMENT = "RETRIEVAL_DOCUMENT"
SOURCE_CODE = [
    "def func(a, b): return a + b",
    "def func(a, b): return a - b",
    "def func(a, b): return (a ** 2 + b ** 2) ** 0.5",
]


def embed_test() -> (
    tuple[genai.types.EmbedContentResponse, genai.types.EmbedContentResponse]
):
    """Generates embeddings for source code indexing and code search queries using the Gemini API.

    Returns:
        tuple[genai.types.EmbedContentResponse, genai.types.EmbedContentResponse]: A tuple containing
        the final source code indexing response and search query embedding response.
    """
    client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION_ID)

    # Index Source Code
    for line in SOURCE_CODE:
        config = genai.types.EmbedContentConfig(task_type=RETRIEVAL_DOCUMENT)

        index_response = client.models.embed_content(
            model=MODEL_NAME, contents=line, config=config
        )

        print(
            f"Task: {RETRIEVAL_DOCUMENT} | "
            f"Vector length: {len(index_response.embeddings)} | "
            f"Preview: {index_response.embeddings[:3]}..."
        )

    # Embed Search Prompts
    for line in QUERY_LINES:
        config = genai.types.EmbedContentConfig(task_type=CODE_RETRIEVAL_QUERY)

        query_response = client.models.embed_content(
            model=MODEL_NAME, contents=line, config=config
        )

        print(
            f"Task: {CODE_RETRIEVAL_QUERY} | "
            f"Vector length: {len(query_response.embeddings)} | "
            f"Preview: {query_response.embeddings[:3]}..."
        )

    return index_response, query_response

```

<br />

### 評估文字相似度

如果您想使用嵌入評估文字相似度，請使用 `SEMANTIC_SIMILARITY` 工作類型。這種工作類型會產生針對產生相似度分數而最佳化的嵌入。

舉例來說，假設您想產生嵌入，用來比較下列文字的相似度：

- The cat is sleeping
- The feline is napping

當這些嵌入用來產生相似度分數時，分數會很高，因為兩段文字的意義幾乎相同。

請參考下列評估輸入相似度派得上用場的真實情境：

- 對推薦系統而言，您想找出與使用者偏好項目（例如產品、文章、電影）在語意上相似的項目，提供個人化推薦並提升使用者滿意度。

> [!IMPORTANT]
> **重點：** 若要取得針對評估文字相似度而最佳化的嵌入，請使用 `SEMANTIC_SIMILARITY` 工作類型。

> [!NOTE]
> **注意：** `SEMANTIC_SIMILARITY` 不適用於擷取使用案例，例如文件搜尋與資訊擷取。這些使用案例請改用 [`RETRIEVAL_DOCUMENT`、`RETRIEVAL_QUERY`、`QUESTION_ANSWERING` 與 `FACT_VERIFICATION`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt#retrieve-information-from-texts)。

使用這些模型時適用下列限制：

- 請勿在關鍵任務或正式環境系統上使用這些預覽模型。
- 這些模型僅在 `us-central1` 提供。
- 不支援批次預測。
- 不支援自訂調整。

## 後續步驟

- 瞭解如何[取得文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。
