---
title: "翻譯"
original_title: "Translation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/translation"
lastmod: "2026-11-20T00:25:30+00:00"
---

當您有翻譯任務且具備已標記的文字資料時，監督式微調是個不錯的選擇。對於特定領域的應用尤其有效，這類應用的翻譯與大型模型最初訓練所用的一般資料有顯著差異。

監督式微調使用已標記的資料集調整模型行為。這個程序會調整模型的權重，將模型推論結果與實際標籤之間的差異降到最低。

## 支援的模型

下列 Translation LLM 模型支援監督式調整：

- `translation-llm-002`

## 限制

- 輸入與輸出 token 上限：
  - 供應服務：1,000（約 4000 個字元）
- 驗證資料集大小：1024 個範例
- 訓練資料集檔案大小：JSONL 最高 1GB
- 訓練範例長度：1,000（約 4000 個字元）
- 轉接器大小：
  - `Translation LLM V2`：僅支援值 4。使用任何其他值（例如 1 或 8）將導致失敗。

## 使用監督式微調的使用案例

當待翻譯文字是模型已學過的一般常見文字結構時，通用的預先訓練翻譯模型就能有良好表現。如果您希望模型學習偏離一般翻譯的小眾或特定領域內容，就可能需要考慮調整該模型。例如，您可以使用模型調整，教導模型下列事項：

- 帶有術語或特定風格的產業領域專屬內容
- 產生輸出所用的特定結構或格式。
- 特定行為，例如何時提供簡潔或詳盡的輸出。
- 針對特定類型輸入的特定自訂輸出。

## 設定調整工作的區域

使用者資料（例如轉換後的資料集與調整後的模型）會儲存在調整工作所在的區域。唯一支援的區域是 `us-central1`。

- 如果您使用 Vertex AI SDK，可以在初始化時指定區域。例如：

  ```python
  import vertexai
  vertexai.init(project='myproject', location='us-central1')
  ```
- 如果您透過使用
  [`tuningJobs.create`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs/create.md.txt)
  方法傳送 POST 請求來建立監督式微調工作，則使用網址指定調整工作執行的區域。例如，在下列網址中，您可以將 <var translate="no">`TUNING_JOB_REGION`</var> 的兩個出現位置都替換為工作執行的區域，藉此指定區域。

  ```bash
   https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
  ```
- 如果您使用 [Google Cloud 控制台](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use.md.txt#create_a_text_model_supervised_tuning_job)，
  可以在**模型詳細資料**頁面的 **Region**
  下拉欄位中選取區域名稱。這也是您選取基礎模型與調整後模型名稱的同一個頁面。

## 配額

系統會對並行調整工作的數量強制執行配額。每個專案都有預設配額，至少可執行一個調整工作。這是全域配額，由所有可用區域與支援的模型共用。如果您想同時執行更多工作，必須為 `Global concurrent tuning jobs` [要求額外配額](https://docs.cloud.google.com/docs/quota_detail/view_manage#requesting_higher_quota)。

## 定價

調整費用依 [Translation Model
調整定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#model-tuning)計費。

相關服務（例如 Cloud Storage 與
Translation LLM Prediction）也會另外計費。

瞭解 [Translation LLM
定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#translation-text)、[Cloud Storage 定價](http://cloud.google.com/storage/pricing)。

## 後續步驟

- 準備[監督式微調資料集](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/translation/prepare-data.md.txt)。
