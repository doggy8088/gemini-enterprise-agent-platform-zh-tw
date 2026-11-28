---
title: "並排評測"
original_title: "Side-by-side evaluation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval"
lastmod: "2026-11-20T00:25:24+00:00"
---

> [!NOTE]
> **Note:** For the most updated pairwise model-based evaluation features, see [Define your metrics](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval.md.txt).

本頁介紹如何使用 AutoSxS 執行成對模型評測；AutoSxS 是一項透過評測 pipeline 服務執行的工具。我們將說明如何透過 Agent Platform API、Agent Platform SDK for Python 或 Google Cloud 控制台使用 AutoSxS。

## AutoSxS

自動並排評測（AutoSxS）是一項成對模型評測工具，透過評測 pipeline 服務執行。AutoSxS 可用於評測 [Gemini Enterprise Agent Platform 上的 Model Registry](https://console.cloud.google.com/agent-platform/) 中的生成式 AI 模型，或預先產生的預測結果，因此能支援 Agent Platform 基礎模型、微調後的生成式 AI 模型，以及第三方語言模型。AutoSxS 使用自動評分器（autorater）來判定哪個模型對提示詞給出了更好的回應。它可隨需使用，評測語言模型的表現與人類評分者相當。

### 自動評分器（autorater）

從高層次來看，下圖展示 AutoSxS 如何以第三個模型——自動評分器——來比較模型 A 與模型 B 的預測結果。

![Overview of how AutoSxS works](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/autosxs-overview.png)

模型 A 與模型 B 接收輸入提示詞，各自產生回應並傳送給自動評分器。與人類評分者類似，自動評分器是一個語言模型，會根據原始的推論提示詞，評判模型回應的品質。使用 AutoSxS 時，自動評分器會依據一組[準則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#tasks-and-criteria)，比較兩個模型回應在各自推論指令下的品質。這些準則用於比較模型 A 與模型 B 的結果，判定哪個模型表現最佳。自動評分器會輸出回應偏好的[彙總指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#aggregate-metrics)，並為每個範例輸出偏好說明與信心分數。如需詳細資訊，請參閱[判定表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#judgments)。

## 支援的模型

只要提供預先產生的預測結果，AutoSxS 支援評測任何模型。AutoSxS 也支援為 [Model Registry](https://console.cloud.google.com/agent-platform/) 中任何支援在 Agent Platform 上進行批次預測的模型自動產生回應。

如果您的文字模型不受 [Model Registry](https://console.cloud.google.com/agent-platform/) 支援，AutoSxS 也接受以 JSONL 格式儲存在 Cloud Storage 或 BigQuery 資料表中的預先產生預測結果。定價資訊請參閱[文字生成](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#text_generation)。

## 支援的工作與準則

AutoSxS 支援評測摘要與問答工作的模型。每項工作的評測準則皆已預先定義，讓語言評測更客觀，並提升回應品質。

以下依工作列出各項準則。

### 摘要

`summarization` 工作的輸入 token 上限為 4,096。

`summarization` 的評測準則清單如下：

| Criteria |   |
|---|---|
| 1. Follows instructions | 模型的回應在多大程度上展現出對提示詞中指令的理解？ |
| 2. [Grounded](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) | 回應是否只包含來自推論上下文與推論指令的資訊？ |
| 3. Comprehensive | 模型在多大程度上掌握了摘要中的關鍵細節？ |
| 4. Brief | 摘要是否冗長？是否包含華麗的辭藻？是否過於簡略？ |

### 問答

`question_answering` 工作的輸入 [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count)為 4,096。

`question_answering` 的評測準則清單如下：

| Criteria |   |
|---|---|
| 1. Fully answers the question | 答案是否完整地回應了問題。 |
| 2. [Grounded](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt) | 回應是否只包含來自指令上下文與推論指令的資訊？ |
| 3. Relevance | 答案的內容是否與問題相關？ |
| 4. Comprehensive | 模型在多大程度上掌握了問題中的關鍵細節？ |

## 為 AutoSxS 準備評測資料集

本節詳細說明您應在 AutoSxS 評測資料集中提供的資料，以及資料集建構的最佳做法。範例應反映您的模型在正式環境中可能遇到的真實輸入，並能最有效地對比您的線上模型行為。

### 資料集格式

AutoSxS 接受單一評測資料集，結構描述具彈性。資料集可以是 BigQuery 資料表，或以 [JSON Lines](https://jsonlines.org/) 格式儲存在 Cloud Storage 中。

評測資料集的每一列代表一個範例，各欄位為下列其中之一：

- **ID 欄位**：用於識別每個不重複的範例。
- **資料欄位**：用於填入提示詞範本。請參閱[提示詞參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt#prompt-params)
- **預先產生的預測結果**：由同一個模型使用相同提示詞產生的預測結果。使用預先產生的預測結果可節省時間與資源。
- **真實人類偏好**：在兩個模型都提供預先產生的預測結果時，用於將 AutoSxS 與您的真實偏好資料進行基準比較。

以下是一個評測資料集範例，其中 `context` 與 `question` 是資料欄位，`model_b_response` 包含預先產生的預測結果。

| `context` | `question` | `model_b_response` |
|---|---|---|
| Some might think that steel is the hardest material or titanium, but diamond is actually the hardest material. | What is the hardest material? | Diamond is the hardest material. It is harder than steel or titanium. |

如需如何呼叫 AutoSxS 的詳細資訊，請參閱[執行模型評測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#perform-eval)。如需 token 長度的詳細資訊，請參閱[支援的工作與準則](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#tasks-and-criteria)。如要將資料上傳至 Cloud Storage，請參閱
[將評測資料集上傳至 Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computation-based-eval-pipeline#upload-to-storage)。

### 提示詞參數

許多語言模型以提示詞參數作為輸入，而不是單一的提示詞字串。例如，`chat-bison` 接受數個提示詞參數（*messages、examples、context*），這些參數共同組成提示詞的各個部分。然而，`text-bison` 只有一個名為 **prompt** 的提示詞參數，其中包含完整的提示詞。

以下說明如何在推論與評測時，彈性地指定模型提示詞參數。AutoSxS 讓您能透過範本化的提示詞參數，呼叫預期輸入各異的語言模型。

#### 推論

如果任一模型沒有預先產生的預測結果，AutoSxS 會使用 Gemini Enterprise Agent Platform 批次預測來產生回應。每個模型的提示詞參數都必須指定。

在 AutoSxS 中，您可以將評測資料集中的單一欄位作為提示詞參數提供。

```python
{'some_parameter': {'column': 'my_column'}}
```

或者，您也可以定義範本，使用評測資料集中的欄位作為變數，來指定提示詞參數：

```python
{'some_parameter': {'template': 'Summarize the following: {{ my_column }}.'}}
```

在為推論提供模型提示詞參數時，使用者可以使用受保護的 `default_instruction` 關鍵字作為範本引數，它會被替換為該工作的預設推論指令：

```python
model_prompt_parameters = {
        'prompt': {'template': '{{ default_instruction }}: {{ context }}'},
}
```

如果要產生預測結果，請提供模型提示詞參數與輸出欄位。請見下列範例：

### Gemini

對於 Gemini 模型，模型提示詞參數的鍵為 `contents`（必填）與 `system_instruction`（選填），與 [Gemini 請求主體結構描述](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints/generateContent)一致。

```python
model_a_prompt_parameters={
    'contents': {
        'column': 'context'
    },
    'system_instruction': {'template': '{{ default_instruction }}'},
},
```

### `text-bison`

例如，[`text-bison` 使用「prompt」作為輸入、「content」作為輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#sample_response)。請按照下列步驟操作：

1. 識別受評測模型所需的輸入與輸出。
2. 將輸入定義為模型提示詞參數。
3. 將輸出傳入回應欄位。

```python
model_a_prompt_parameters={
    'prompt': {
        'template': {
            'Answer the following question from the point of view of a college professor: {{ context }}\n{{ question }}'
        },
    },
},
response_column_a='content',  # Column in Model A response.
response_column_b='model_b_response',  # Column in eval dataset.
```

#### 評測

正如您必須為推論提供提示詞參數一樣，您也必須為評測提供提示詞參數。[自動評分器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt#autorater)需要下列提示詞參數：

| Autorater prompt parameter | Configurable by user? | Description | Example |
|---|---|---|---|
| Autorater instruction | No | 經校準的指令，說明自動評分器評判給定回應時應使用的準則。 | Pick the response that answers the question and best follows instructions. |
| Inference instruction | Yes | 每個候選模型應執行的工作說明。 | Answer the question accurately: Which is the hardest material? |
| Inference context | Yes | 執行工作所需的額外上下文。 | While titanium and diamond are both harder than copper, diamond has a hardness rating of 98 while titanium has a rating of 36. A higher rating means higher hardness. |
| Responses | No^1^ | 要評測的一對回應，分別來自每個候選模型。 | Diamond |

^1^您只能透過預先產生的回應來設定此提示詞參數。

使用這些參數的範例程式碼：

```python
autorater_prompt_parameters={
    'inference_instruction': {
        'template': 'Answer the following question from the point of view of a college professor: {{ question }}.'
    },
    'inference_context': {
        'column': 'context'
    }
}
```

無論提供的資訊是否相同，模型 A 與模型 B 的推論指令與上下文格式都可以不同。這表示自動評分器接受的是各自獨立但單一的一組推論指令與上下文。

### 評測資料集範例

本節提供一個問答工作評測資料集的範例，其中包含模型 B 的預先產生預測結果。在此範例中，AutoSxS 只為模型 A 執行推論。我們提供了一個 `id` 欄位，用來區分問題與上下文相同的範例。

```javascript
{
  "id": 1,
  "question": "What is the hardest material?",
  "context": "Some might think that steel is the hardest material, or even titanium. However, diamond is actually the hardest material.",
  "model_b_response": "Diamond is the hardest material. It is harder than steel or titanium."
}
{
  "id": 2,
  "question": "What is the highest mountain in the world?",
  "context": "K2 and Everest are the two tallest mountains, with K2 being just over 28k feet and Everest being 29k feet tall.",
  "model_b_response": "Mount Everest is the tallest mountain, with a height of 29k feet."
}
{
  "id": 3,
  "question": "Who directed The Godfather?",
  "context": "Mario Puzo and Francis Ford Coppola co-wrote the screenplay for The Godfather, and the latter directed it as well.",
  "model_b_response": "Francis Ford Coppola directed The Godfather."
}
{
  "id": 4,
  "question": "Who directed The Godfather?",
  "context": "Mario Puzo and Francis Ford Coppola co-wrote the screenplay for The Godfather, and the latter directed it as well.",
  "model_b_response": "John Smith."
}
```

### 最佳做法

定義評測資料集時，請遵循下列最佳做法：

- 提供能代表您的模型在正式環境中處理的輸入類型的範例。
- 您的資料集至少必須包含一個評測範例。我們建議約 100 個範例，以確保彙總指標的品質。當提供的範例超過 400 個時，彙總指標品質的改善幅度往往會遞減。
- 如需撰寫提示詞的指南，請參閱[設計文字提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts)。
- 如果您為任一模型使用預先產生的預測結果，請將這些預測結果包含在評測資料集的某個欄位中。提供預先產生的預測結果很有用，因為它讓您能比較不在 [Model Registry](https://console.cloud.google.com/agent-platform/) 中的模型輸出，並能重複使用回應。

## 執行模型評測

您可以使用 REST API、Agent Platform SDK for Python 或 Google Cloud 控制台來評測模型。

#### 執行這項工作所需的權限

如要執行這項工作，您必須將 [Identity and Access Management (IAM)](https://docs.cloud.google.com/iam/docs.md.txt) 角色授予下列每個服務帳戶：

| Service account | Default principal | Description | Roles |
|---|---|---|---|
| Agent Platform Service Agent | `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` | Agent Platform Service Agent 會自動為您的專案佈建，並被授予預先定義的角色。不過，如果機構政策修改了 Agent Platform Service Agent 的預設權限，您就必須手動將角色授予該服務代理程式。 | [Vertex AI Service Agent (`roles/aiplatform.serviceAgent`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.serviceAgent) |
| Agent Platform Pipelines Service Account | `PROJECT_NUMBER-compute@developer.gserviceaccount.com` | 執行 pipeline 的服務帳戶。預設使用的服務帳戶是 [Compute Engine 預設服務帳戶](https://docs.cloud.google.com/compute/docs/access/service-accounts.md.txt#default_service_account)。您可以選擇使用自訂服務帳戶來取代預設服務帳戶。 | - [Agent Platform User (`roles/aiplatform.user`)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control.md.txt#aiplatform.user) - [Storage Object User (`roles/storage.objectUser`)](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt#standard-roles) |

視您的輸入與輸出資料來源而定，您可能還需要將額外角色授予 Agent Platform Pipelines 服務帳戶：

| Data source | Role | Where to grant the role |
|---|---|---|
| [Standard BigQuery table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行 pipeline 的專案 |
| [Standard BigQuery table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行 pipeline 的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | view 所屬的專案 |
| [標準 BigQuery 資料表](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#standard_tables)的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 資料表所屬的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行 pipeline 的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| 來源為 Cloud Storage 檔案的 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) 的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Editor](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataEditor) | 執行 pipeline 的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) 的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | view 所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) 的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 外部資料表所屬的專案 |
| 來源為 Cloud Storage 檔案之 [BigQuery external table](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#external_tables) 的 [BigQuery view](https://docs.cloud.google.com/bigquery/docs/tables-intro.md.txt#views) | [Storage Object Viewer](https://docs.cloud.google.com/storage/docs/access-control/iam-roles.md.txt) | 來源檔案所屬的專案 |
| Cloud Storage file | [BigQuery Data Viewer](https://docs.cloud.google.com/bigquery/docs/access-control.md.txt#bigquery.dataViewer) | 執行 pipeline 的專案 |

使用下列語法指定模型的路徑：

- **Publisher model**：`publishers/PUBLISHER/models/MODEL` 範例：`publishers/google/models/text-bison`
- **Tuned model**：`projects/PROJECT_NUMBER/locations/LOCATION/models/MODEL@VERSION`
  範例：`projects/123456789012/locations/us-central1/models/1234567890123456789`

### REST

如要建立模型評測工作，請使用 [pipelineJobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs/create.md.txt) 方法傳送 `POST` 請求。

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PIPELINEJOB_DISPLAYNAME" translate="no">PIPELINEJOB_DISPLAYNAME</var>：`pipelineJob` 的顯示名稱。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：執行 pipeline 元件的 Google Cloud 專案。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：執行 pipeline 元件的區域。支援 `us-central1`。
- <var class="edit" scope="OUTPUT_DIR" translate="no">OUTPUT_DIR</var>：儲存評測輸出的 Cloud Storage URI。
- <var class="edit" scope="EVALUATION_DATASET" translate="no">EVALUATION_DATASET</var>：BigQuery 資料表，或以逗號分隔的 Cloud Storage 路徑清單，指向包含評測範例的 JSONL 資料集。
- <var class="edit" scope="TASK" translate="no">TASK</var>：評測工作，可為 `[summarization, question_answering]` 其中之一。
- <var class="edit" scope="ID_COLUMNS" translate="no">ID_COLUMNS</var>：用於區分不重複評測範例的欄位。
- <var class="edit" scope="AUTORATER_PROMPT_PARAMETERS" translate="no">AUTORATER_PROMPT_PARAMETERS</var>：對應至欄位或範本的自動評分器提示詞參數。預期的參數為：`inference_instruction`（如何執行工作的詳細說明）與 `inference_context`（執行工作時要參考的內容）。例如，`{'inference_context': {'column': 'my_prompt'}}` 會將評測資料集的 \`my_prompt\` 欄位用作自動評分器的上下文。
- <var class="edit" scope="RESPONSE_COLUMN_A" translate="no">RESPONSE_COLUMN_A</var>：評測資料集中包含預先定義預測結果的欄位名稱，或模型 A 輸出中包含預測結果的欄位名稱。如果未提供值，系統會嘗試推斷正確的模型輸出欄位名稱。
- <var class="edit" scope="RESPONSE_COLUMN_B" translate="no">RESPONSE_COLUMN_B</var>：評測資料集中包含預先定義預測結果的欄位名稱，或模型 B 輸出中包含預測結果的欄位名稱。如果未提供值，系統會嘗試推斷正確的模型輸出欄位名稱。
- <var class="edit" scope="MODEL_A" translate="no">MODEL_A</var>（選填）：完整格式的模型資源名稱（`projects/{project}/locations/{location}/models/{model}@{version}`）或發布者模型資源名稱（`publishers/{publisher}/models/{model}`）。如果已指定模型 A 的回應，則不應提供此參數。
- <var class="edit" scope="MODEL_B" translate="no">MODEL_B</var>（選填）：完整格式的模型資源名稱（`projects/{project}/locations/{location}/models/{model}@{version}`）或發布者模型資源名稱（`publishers/{publisher}/models/{model}`）。如果已指定模型 B 的回應，則不應提供此參數。
- <var class="edit" scope="MODEL_A_PROMPT_PARAMETERS" translate="no">MODEL_A_PROMPT_PARAMETERS</var>（選填）：模型 A 對應至欄位或範本的提示詞範本參數。如果模型 A 的回應已預先定義，則不應提供此參數。範例：`{'prompt': {'column': 'my_prompt'}}` 會將評測資料集的 `my_prompt` 欄位用作名為 `prompt` 的提示詞參數。
- <var class="edit" scope="MODEL_B_PROMPT_PARAMETERS" translate="no">MODEL_B_PROMPT_PARAMETERS</var>（選填）：模型 B 對應至欄位或範本的提示詞範本參數。如果模型 B 的回應已預先定義，則不應提供此參數。範例：`{'prompt': {'column': 'my_prompt'}}` 會將評測資料集的 `my_prompt` 欄位用作名為 `prompt` 的提示詞參數。
- <var class="edit" scope="JUDGMENTS_FORMAT" translate="no">JUDGMENTS_FORMAT </var>（選填）：寫入判定的格式。可為 `jsonl`（預設）、`json` 或 `bigquery`。
- <var class="edit" scope="BIGQUERY_DESTINATION_PREFIX" translate="no">BIGQUERY_DESTINATION_PREFIX</var>：當指定格式為 `bigquery` 時，要將判定寫入的 BigQuery 資料表。

請求 JSON 主體

```json
  {
    "displayName": "PIPELINEJOB_DISPLAYNAME",
    "runtimeConfig": {
        "gcsOutputDirectory": "gs://OUTPUT_DIR",
        "parameterValues": {
            "evaluation_dataset": "EVALUATION_DATASET",
            "id_columns": ["ID_COLUMNS"],
            "task": "TASK",
            "autorater_prompt_parameters": AUTORATER_PROMPT_PARAMETERS,
            "response_column_a": "RESPONSE_COLUMN_A",
            "response_column_b": "RESPONSE_COLUMN_B",
            "model_a": "MODEL_A",
            "model_a_prompt_parameters": MODEL_A_PROMPT_PARAMETERS,
            "model_b": "MODEL_B",
            "model_b_prompt_parameters": MODEL_B_PROMPT_PARAMETERS,
            "judgments_format": "JUDGMENTS_FORMAT",
            "bigquery_destination_prefix":BIGQUERY_DESTINATION_PREFIX,
        },
    },
    "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/google-cloud-registry/autosxs-template/default"
  }
```

使用 `curl` 傳送您的請求。

```json
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/pipelineJobs"
```

回應

```javascript
  "state": "PIPELINE_STATE_PENDING",
  "labels": {
    "vertex-ai-pipelines-run-billing-id": "1234567890123456789"
  },
  "runtimeConfig": {
    "gcsOutputDirectory": "gs://my-evaluation-bucket/output",
    "parameterValues": {
      "evaluation_dataset": "gs://my-evaluation-bucket/output/data.json",
      "id_columns": [
        "context"
      ],
      "task": "question_answering",
      "autorater_prompt_parameters": {
        "inference_instruction": {
          "template": "Answer the following question: {{ question }} }."
        },
        "inference_context": {
          "column": "context"
        }
      },
      "response_column_a": "",
      "response_column_b": "response_b",
      "model_a": "publishers/google/models/text-bison@002",
      "model_a_prompt_parameters": {
        "prompt": {
          "template": "Answer the following question from the point of view of a college professor: {{ question }}\n{{ context }} }"
        }
      },
      "model_b": "",
      "model_b_prompt_parameters": {}
    }
  },
  "serviceAccount": "123456789012-compute@developer.gserviceaccount.com",
  "templateUri": "https://us-kfp.pkg.dev/ml-pipeline/google-cloud-registry/autosxs-template/default",
  "templateMetadata": {
    "version": "sha256:7366b784205551ed28f2c076e841c0dbeec4111b6df16743fc5605daa2da8f8a"
  }
}
```

### Agent Platform SDK for Python

如要瞭解如何安裝或更新 Agent Platform SDK for Python，請參閱
[安裝 Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk)。如需 Python API 的詳細資訊，請參閱 [Agent Platform SDK for Python API](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest)。

如需 pipeline 參數的詳細資訊，請參閱 [Google Cloud Pipeline Components 參考文件](https://google-cloud-pipeline-components.readthedocs.io/en/google-cloud-pipeline-components-2.8.0/_modules/google_cloud_pipeline_components/preview/model_evaluation/model_based_llm_evaluation/autosxs/autosxs_pipeline.html#autosxs_pipeline)。

在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PIPELINEJOB_DISPLAYNAME" translate="no">PIPELINEJOB_DISPLAYNAME</var>：`pipelineJob` 的顯示名稱。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：執行 pipeline 元件的 Google Cloud 專案。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：執行 pipeline 元件的區域。支援 `us-central1`。
- <var class="edit" scope="OUTPUT_DIR" translate="no">OUTPUT_DIR</var>：儲存評測輸出的 Cloud Storage URI。
- <var class="edit" scope="EVALUATION_DATASET" translate="no">EVALUATION_DATASET</var>：BigQuery 資料表，或以逗號分隔的 Cloud Storage 路徑清單，指向包含評測範例的 JSONL 資料集。
- <var class="edit" scope="TASK" translate="no">TASK</var>：評測工作，可為 `[summarization, question_answering]` 其中之一。
- <var class="edit" scope="ID_COLUMNS" translate="no">ID_COLUMNS</var>：用於區分不重複評測範例的欄位。
- <var class="edit" scope="AUTORATER_PROMPT_PARAMETERS" translate="no">AUTORATER_PROMPT_PARAMETERS</var>：對應至欄位或範本的自動評分器提示詞參數。預期的參數為：`inference_instruction`（如何執行工作的詳細說明）與 `inference_context`（執行工作時要參考的內容）。例如，`{'inference_context': {'column': 'my_prompt'}}` 會將評測資料集的 \`my_prompt\` 欄位用作自動評分器的上下文。
- <var class="edit" scope="RESPONSE_COLUMN_A" translate="no">RESPONSE_COLUMN_A</var>：評測資料集中包含預先定義預測結果的欄位名稱，或模型 A 輸出中包含預測結果的欄位名稱。如果未提供值，系統會嘗試推斷正確的模型輸出欄位名稱。
- <var class="edit" scope="RESPONSE_COLUMN_B" translate="no">RESPONSE_COLUMN_B</var>：評測資料集中包含預先定義預測結果的欄位名稱，或模型 B 輸出中包含預測結果的欄位名稱。如果未提供值，系統會嘗試推斷正確的模型輸出欄位名稱。
- <var class="edit" scope="MODEL_A" translate="no">MODEL_A</var>（選填）：完整格式的模型資源名稱（`projects/{project}/locations/{location}/models/{model}@{version}`）或發布者模型資源名稱（`publishers/{publisher}/models/{model}`）。如果已指定模型 A 的回應，則不應提供此參數。
- <var class="edit" scope="MODEL_B" translate="no">MODEL_B</var>（選填）：完整格式的模型資源名稱（`projects/{project}/locations/{location}/models/{model}@{version}`）或發布者模型資源名稱（`publishers/{publisher}/models/{model}`）。如果已指定模型 B 的回應，則不應提供此參數。
- <var class="edit" scope="MODEL_A_PROMPT_PARAMETERS" translate="no">MODEL_A_PROMPT_PARAMETERS</var>（選填）：模型 A 對應至欄位或範本的提示詞範本參數。如果模型 A 的回應已預先定義，則不應提供此參數。範例：`{'prompt': {'column': 'my_prompt'}}` 會將評測資料集的 `my_prompt` 欄位用作名為 `prompt` 的提示詞參數。
- <var class="edit" scope="MODEL_B_PROMPT_PARAMETERS" translate="no">MODEL_B_PROMPT_PARAMETERS</var>（選填）：模型 B 對應至欄位或範本的提示詞範本參數。如果模型 B 的回應已預先定義，則不應提供此參數。範例：`{'prompt': {'column': 'my_prompt'}}` 會將評測資料集的 `my_prompt` 欄位用作名為 `prompt` 的提示詞參數。
- <var class="edit" scope="JUDGMENTS_FORMAT" translate="no">JUDGMENTS_FORMAT </var>（選填）：寫入判定的格式。可為 `jsonl`（預設）、`json` 或 `bigquery`。
- <var class="edit" scope="BIGQUERY_DESTINATION_PREFIX" translate="no">BIGQUERY_DESTINATION_PREFIX</var>：當指定格式為 `bigquery` 時，要將判定寫入的 BigQuery 資料表。

```python
import os
from google.cloud import aiplatform
parameters = {
    'evaluation_dataset': 'EVALUATION_DATASET',
    'id_columns': ['ID_COLUMNS'],
    'task': 'TASK',
    'autorater_prompt_parameters': AUTORATER_PROMPT_PARAMETERS,
    'response_column_a': 'RESPONSE_COLUMN_A',
    'response_column_b': 'RESPONSE_COLUMN_B',
    'model_a': 'MODEL_A',
    'model_a_prompt_parameters': MODEL_A_PROMPT_PARAMETERS,
    'model_b': 'MODEL_B',
    'model_b_prompt_parameters': MODEL_B_PROMPT_PARAMETERS,
    'judgments_format': 'JUDGMENTS_FORMAT',
    'bigquery_destination_prefix':
    BIGQUERY_DESTINATION_PREFIX,
}
aiplatform.init(project='PROJECT_ID', location='LOCATION', staging_bucket='gs://OUTPUT_DIR')
aiplatform.PipelineJob(
    display_name='PIPELINEJOB_DISPLAYNAME',
    pipeline_root=os.path.join('gs://OUTPUT_DIR', 'PIPELINEJOB_DISPLAYNAME'),
    template_path=(
      'https://us-kfp.pkg.dev/ml-pipeline/google-cloud-registry/autosxs-template/default'),
    parameter_values=parameters,
).run()
```

### Console

如要使用 Google Cloud 控制台建立成對模型評測工作，請按照下列步驟操作：

1. 從 Google 基礎模型開始，或使用已存在於 Gemini Enterprise Agent Platform Model Registry 中的模型：

   - 如要評測 [Google 基礎模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)：

     1. 前往 Gemini Enterprise Agent Platform Model Garden，選取支援成對評測的模型，例如 [`text-bison`](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/text-bison)。

        [前往 Model Garden](https://console.cloud.google.com/agent-platform/model-garden)
     2. 按一下 **Evaluate**。

     3. 在出現的選單中，按一下 **Select** 以選取模型版本。

     4. 如果您還沒有模型副本，**Save model** 窗格可能會要求您在 Gemini Enterprise Agent Platform Model Registry 中儲存一份模型副本。輸入 **Model name** 並按一下 **Save**。

     5. 接著會出現 **Create Evaluation** 頁面。在 **Evaluate Method** 步驟中，選取 **Evaluate this model against another model**。

     6. 按一下 **Continue**。

   - 如要評測 Gemini Enterprise Agent Platform Model Registry 中既有的模型：

     1. 前往 **Gemini Enterprise Agent Platform Model Registry** 頁面：

        [前往 Gemini Enterprise Agent Platform Model Registry](https://console.cloud.google.com/agent-platform/models)
     2. 按一下您要評測的模型名稱。請確認該模型類型支援成對評測。例如 [`text-bison`](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/text-bison)。

     3. 在 **Evaluate** 分頁中，按一下 **SxS**。

     4. 按一下 **Create SxS Evaluation**。

2. 在評測建立頁面的每個步驟中，輸入所需資訊並按一下 **Continue**：

   1. 在 **Evaluation dataset** 步驟中，選取評測目標與要與所選模型比較的模型。選取評測資料集，並輸入 **id columns**（回應欄位）。

   2. 在 **Model settings** 步驟中，指定您要使用資料集中已有的模型回應，或使用 Gemini Enterprise Agent Platform Batch Prediction 來產生回應。為兩個模型都指定回應欄位。對於 Gemini Enterprise Agent Platform Batch Prediction 選項，您可以指定[推論模型提示詞參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#prompt-params-inference)。

   3. 在 **Autorater settings** 步驟中，輸入您的[自動評分器提示詞參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#prompt-params-evaluation)，以及評測結果的輸出位置。

3. 按一下 **Start Evaluation**。

## 查看評測結果

您可以在 [Agent Platform Pipelines](https://console.cloud.google.com/agent-platform/pipelines/runs) 中，透過檢查 AutoSxS pipeline 產生的下列構件來找到評測結果：

- [判定](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt#judgments)表由 AutoSxS 裁判器產生。
- [彙總指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt#aggregate-metrics)由 AutoSxS 指標元件產生。
- [人類偏好對齊指標](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval.md.txt#human-metrics)由 AutoSxS 指標元件產生。

### 判定

AutoSxS 會輸出判定（範例層級指標），協助使用者在範例層級瞭解模型表現。判定包含下列資訊：

- 推論提示詞
- 模型回應
- 自動評分器的決定
- 評分說明
- 信心分數

判定可以 JSONL 格式寫入 Cloud Storage，或寫入具有下列欄位的 BigQuery 資料表：

| Column | Description |
|---|---|
| **id columns** | 用於區分不重複評測範例的欄位。 |
| **`inference_instruction`** | 用於產生模型回應的指令。 |
| **`inference_context`** | 用於產生模型回應的上下文。 |
| **`response_a`** | 模型 A 在給定推論指令與上下文下的回應。 |
| **`response_b`** | 模型 B 在給定推論指令與上下文下的回應。 |
| **`choice`** | 回應較佳的模型。可能的值為 `Model A`、`Model B` 或 `Error`。`Error` 表示有錯誤導致自動評分器無法判定模型 A 或模型 B 的回應何者較佳。 |
| **`confidence`** | 介於 `0` 與 `1` 之間的分數，表示自動評分器對其選擇的信心程度。 |
| **`explanation`** | 自動評分器做出該選擇的原因。 |

### 彙總指標

AutoSxS 使用[判定表](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/side-by-side-eval#judgments)計算彙總（勝率）指標。如果未提供人類偏好資料，則會產生下列彙總指標：

| Metric | Description |
|---|---|
| AutoRater model A win rate | 自動評分器判定模型 A 回應較佳的時間百分比。 |
| AutoRater model B win rate | 自動評分器判定模型 B 回應較佳的時間百分比。 |

為了更深入瞭解勝率，請查看逐列結果與自動評分器的說明，確認結果與說明是否符合您的預期。

### 人類偏好對齊指標

> [!NOTE]
> To see an example of benchmarking AutoSxS against human preference data,
> run the "AutoSxS: Check autorater alignment against a human-preference dataset" notebook in one of the following
> environments:
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/model_based_llm_evaluation/autosxs_check_alignment_against_human_preference_data.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fmodel_evaluation%2Fmodel_based_llm_evaluation%2Fautosxs_check_alignment_against_human_preference_data.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/model_evaluation/model_based_llm_evaluation/autosxs_check_alignment_against_human_preference_data.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/model_evaluation/model_based_llm_evaluation/autosxs_check_alignment_against_human_preference_data.ipynb)

如果提供了人類偏好資料，AutoSxS 會輸出下列指標：
Metric Description AutoRater model A win rate 自動評分器判定模型 A 回應較佳的時間百分比。 AutoRater model B win rate 自動評分器判定模型 B 回應較佳的時間百分比。 Human-preference model A win rate 人類判定模型 A 回應較佳的時間百分比。 Human-preference model B win rate 人類判定模型 B 回應較佳的時間百分比。 TP 自動評分器與人類偏好都認為模型 A 回應較佳的範例數。 FP 自動評分器選擇模型 A 為較佳回應，但人類偏好認為模型 B 回應較佳的範例數。 TN 自動評分器與人類偏好都認為模型 B 回應較佳的範例數。 FN 自動評分器選擇模型 B 為較佳回應，但人類偏好認為模型 A 回應較佳的範例數。 Accuracy 自動評分器與人類評分者意見一致的時間百分比。 Precision 在自動評分器認為模型 A 回應較佳的所有案例中，自動評分器與人類都認為模型 A 回應較佳的時間百分比。 Recall 在人類認為模型 A 回應較佳的所有案例中，自動評分器與人類都認為模型 A 回應較佳的時間百分比。 F1 精確率與召回率的調和平均數。 Cohen's Kappa 衡量自動評分器與人類評分者之間一致程度的指標，並將隨機一致的可能性納入考量。Cohen 建議以下列方式解讀：
`-1.0` - `0.0`Agreement worse than or equivalent to random chance`0.0` - `0.2`Slight agreement`0.2` - `0.4`Fair agreement`0.4` - `0.6`Moderate agreement`0.6` - `0.8`Substantial agreement`0.8` - `1.0`Nearly perfect agreement`1.0`Perfect agreement

## AutoSxS 使用案例

您可以透過三種使用案例情境，探索如何使用 AutoSxS。

### 比較模型

將微調後的第一方（1p）模型與參考 1p 模型進行評測比較。

您可以指定在兩個模型上同時執行推論。

![Figure 2. Both inference models run](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/autosxs-overview.png)

此程式碼範例將 [Model Registry](https://console.cloud.google.com/agent-platform/) 中的微調模型與同一登錄庫中的參考模型進行評測比較。

```python
# Evaluation dataset schema:
#   my_question: str
#   my_context: str
parameters = {
    'evaluation_dataset': DATASET,
    'id_columns': ['my_context'],
    'task': 'question_answering',
    'autorater_prompt_parameters': {
      'inference_instruction': {'column': 'my_question'},
      'inference_context': {'column': 'my_context'},
  },
    'model_a': 'publishers/google/models/text-bison@002',
    'model_a_prompt_parameters': {QUESTION: {'template': '{{my_question}}\nCONTEXT: {{my_context}}'}},
  'response_column_a': 'content',
    'model_b': 'projects/abc/locations/abc/models/tuned_bison',
    'model_b_prompt_parameters': {'prompt': {'template': '{{my_context}}\n{{my_question}}'}},
  'response_column_b': 'content',
}
```

### 比較預測結果

將微調後的第三方（3p）模型與參考 3p 模型進行評測比較。

您可以直接提供模型回應，跳過推論步驟。

![Figure 3. Only one inference model
runs](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/compare-predictions.png)

此程式碼範例將微調後的 3p 模型與參考 3p 模型進行評測比較。

```python
# Evaluation dataset schema:
#   my_question: str
#   my_context: str
#   response_b: str

parameters = {
    'evaluation_dataset': DATASET,
    'id_columns': ['my_context'],
    'task': 'question_answering',
    'autorater_prompt_parameters':
        'inference_instruction': {'column': 'my_question'},
        'inference_context': {'column': 'my_context'},
    },
    'response_column_a': 'content',
    'response_column_b': 'response_b',
}
```

### 檢查對齊程度

所有支援的工作都已使用人類評分者資料進行基準比較，以確保自動評分器的回應與人類偏好一致。如果您想針對自己的使用案例對 AutoSxS 進行基準比較，請直接將人類偏好資料提供給 AutoSxS，它會輸出對齊彙總統計數據。

如要針對人類偏好資料集檢查對齊程度，您可以將兩個輸出（預測結果）都指定給自動評分器。您也可以提供自己的推論結果。

![Figure 4. Outputs from both models provided to the autorater](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/check-alignment.png)

此程式碼範例驗證自動評分器的結果與說明是否符合您的預期。

```python
# Evaluation dataset schema:
#  my_question: str
#  my_context: str
#   response_a: str
#   response_b: str
#   actual: str
parameters = {
    'evaluation_dataset': DATASET,
    'id_columns': ['my_context'],
    'task': 'question_answering',
    'autorater_prompt_parameters': {
      'inference_instruction': {'column': 'my_question'},
      'inference_context': {'column': 'my_context'},
  },
  'response_column_a': 'response_a',
  'response_column_b': 'response_b',
  'human_preference_column': 'actual',
}
```

## 後續步驟

- 瞭解[生成式 AI 評測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt)。
- 瞭解如何使用 [Gen AI evaluation service](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview.md.txt) 進行線上評測。
- 瞭解如何[微調語言基礎模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)。
