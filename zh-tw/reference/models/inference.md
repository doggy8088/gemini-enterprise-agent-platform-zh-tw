---
title: "推論"
original_title: "Inference"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference"
lastmod: "2026-12-04T00:47:26+00:00"
---

使用 `generateContent` 或 `streamGenerateContent` 搭配 Gemini 產生內容。

Gemini 模型系列包含可處理多模態提示詞請求的模型。多模態一詞表示您可以在提示詞中使用多種模態，也就是多種類型的輸入。非多模態模型僅接受文字提示詞。模態可包括文字、音訊、影片等。

## 開始使用

如要開始使用 Gemini 產生內容，請執行下列操作：

1. [建立 Google Cloud
   帳戶](https://console.cloud.google.com/freetrial?redirectPath=/marketplace/product/google/cloudaicompanion.googleapis.com).

2. 請參閱本文件，以瞭解 Gemini 模型的
   [請求主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#request)、[參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#parameters)，以及
   [回應主體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#response)。如要查看一些範例請求，
   請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#sample-requests)。

3. 如要瞭解如何使用程式語言 SDK 或 REST API 向 Gemini API 傳送請求，請參閱
   [Gemini API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start)。

## 支援的模型

所有 Gemini 模型都支援內容生成。

> [!NOTE]
> **注意：** 在請求中加入大量圖片會增加回應延遲。

## 參數清單

如需實作細節，請參閱[範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#sample-requests)。

### 請求主體

```json
{
  "cachedContent": string,
  "contents": [
    {
      "role": string,
      "parts": [
        {
          // Union field data can be only one of the following:
          "text": string,
          "inlineData": {
            "mimeType": string,
            "data": string
          },
          "fileData": {
            "mimeType": string,
            "fileUri": string
          },
          // End of list of possible types for union field data.

          "thought": boolean,
          "thoughtSignature": string,
          "videoMetadata": {
            "startOffset": {
              "seconds": integer,
              "nanos": integer
            },
            "endOffset": {
              "seconds": integer,
              "nanos": integer
            },
            "fps": double
          },
          "mediaProcessing": string,
          "mediaResolution": MediaResolution
        }
      ]
    }
  ],
  "systemInstruction": {
    "role": string,
    "parts": [
      {
        "text": string
      }
    ]
  },
  "tools": [
    {
      "functionDeclarations": [
        {
          "name": string,
          "description": string,
          "parameters": {
            object (OpenAPI Object Schema)
          }
        }
      ]
    }
  ],
  "safetySettings": [
    {
      "category": enum (HarmCategory),
      "threshold": enum (HarmBlockThreshold)
    }
  ],
  "generationConfig": {
    "temperature": number,
    "topP": number,
    "topK": number,
    "candidateCount": integer,
    "maxOutputTokens": integer,
    "presencePenalty": float,
    "frequencyPenalty": float,
    "stopSequences": [
      string
    ],
    "responseMimeType": string,
    "responseSchema": schema,
    "seed": integer,
    "responseLogprobs": boolean,
    "logprobs": integer,
    "audioTimestamp": boolean,
    "thinkingConfig": {
      "thinkingBudget": integer,
      "thinkingLevel": enum
    },
    "mediaProcessing": string,
    "mediaResolution": MediaResolution
  },
  "continuationToken": string,
  "labels": {
    string: string
  }
}
```

請求主體包含具有下列參數的資料：

| 參數 ||
|---|---|
| `cachedContent` | 選填：`string` 用於作為提供預測之上下文的快取內容名稱。格式：`projects/{project}/locations/{location}/cachedContents/{cachedContent}` |
| `contents` | 必填：`Content` 與模型目前對話的內容。對於單輪查詢，這是單一執行個體。對於多輪查詢，這是重複欄位，包含對話記錄和最新的請求。 |
| `systemInstruction` | 選填：`Content` 給模型的指示，引導模型達到更好的效能。例如：「盡可能簡潔地回答」或「回答時不要使用技術術語」。`text` 字串會計入 token 上限。`systemInstruction` 的 `role` 欄位會被忽略，且不影響模型的效能。 > [!NOTE] > **注意：** `parts` 中應只使用 `text`，且每個 `part` 中的內容應放在個別段落。 |
| `tools` | 選填。一段程式碼，可讓系統與外部系統互動，以執行模型知識與範圍外的動作或一組動作。請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |
| `toolConfig` | 選填。請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |
| `safetySettings` | 選填：`SafetySetting` 用來封鎖不安全內容的個別請求設定。會強制套用於 `GenerateContentResponse.candidates`。 |
| `generationConfig` | 選填：`GenerationConfig` 生成設定。 |
| `continuationToken` | 選填：`string` (bytes) 先前 `GenerateContentResponse`（`candidates[].continuationToken`）中傳回的不透明續傳 token，當長時間解碼在達到單一請求輸出上限（串流請求為 `65,536` 個 token，非串流直接 HTTP 請求為 `32,768` 個 token）後，以 `finishReason` 設為 `CONTINUATION` 停止時會傳回此 token。若要在 Gemini 4 模型上繼續生成至 `1,048,576` 個 token 的上限，請重新傳送原始請求承載資料（`contents`、`systemInstruction`、`tools` 和 `maxOutputTokens`），並將 `continuationToken` 設為最新傳回的 token。使用 `continuationToken` 時，請勿將部分模型文字附加到 `contents`。在 Google Gen AI SDK 中，自動續傳預設為啟用（可使用 `GenerateContentConfig` 中的 `automatic_continuation` 設定）。 > [!NOTE] > **注意：** 使用 `continuationToken` 的長時間解碼僅支援 `v1beta1` API（不支援 `v1`）。除非在 `http_options` 中指定 `api_version="v1"`，否則 Google Gen AI SDK 預設使用 `v1beta1`。 |
| `labels` | 選填：`string` 可加入 API 呼叫的中繼資料，格式為鍵值對。 |

#### `contents`

包含訊息多部分內容的基礎結構化資料類型。

此類別包含兩個主要屬性：`role` 和 `parts`。`role`
屬性代表產生內容的個人，而 `parts`
屬性包含多個元素，每個元素代表訊息中的一個資料區段。

| 參數 ||
|---|---|
| `role` | `string` 建立訊息的實體身分。支援下列值： - `user`：表示訊息是由真人傳送，通常是使用者產生的訊息。 - `model`：表示訊息是由模型產生。在多輪對話期間，`model` 值用於將模型的訊息插入對話中。 |
| `parts` | `Part` 組成單一訊息的有序部分清單。不同部分可能有不同的 [IANA MIME 類型](https://www.iana.org/assignments/media-types/media-types.xml)。關於輸入的限制，例如 token 數量上限或圖片數量，請參閱 [Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)頁面上的模型規格。如要計算請求中的 token 數量，請參閱[取得 token 數量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count.md.txt)。 |

#### `parts`

一種資料類型，包含屬於多部分 `Content` 訊息一部分的媒體。

| 參數 ||
|---|---|
| `text` | 選填：`string` 文字提示詞或程式碼片段。 |
| `inlineData` | 選填：`Blob` 原始位元組的內嵌資料。 |
| `fileData` | 選填：`fileData` 儲存在檔案中的資料。 |
| `functionCall` | 選填：`FunctionCall`。其中包含代表 `FunctionDeclaration.name` 欄位的字串，以及內含模型預測之函式呼叫任何參數的結構化 JSON 物件。請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |
| `functionResponse` | 選填：`FunctionResponse`。`FunctionCall` 的結果輸出，其中包含代表 `FunctionDeclaration.name` 欄位的字串，以及內含函式呼叫任何輸出的結構化 JSON 物件。它會用作模型的上下文。請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |
| `thought` | 選填：`boolean` 指出該部分是否代表模型的思考過程或推理。 |
| `thoughtSignature` | 選填：`string (bytes format)` 用於該思考的不透明簽章，以便在後續請求中重複使用。Base64 編碼字串。 |
| `videoMetadata` | 選填：`VideoMetadata` 對於影片輸入，影片的開始和結束位移量採用 [Duration](https://protobuf.dev/reference/protobuf/google.protobuf/#duration) 格式，以及影片的影格率 。例如，如要指定從 1:00 開始、影格率為每秒 10 個影格的 10 秒片段，請設定下列項目： - `"startOffset": { "seconds": 60 }` - `"endOffset": { "seconds": 70 }` - `"fps": 10.0` 只有在影片資料以 `inlineData` 或 `fileData` 呈現時，才應指定中繼資料。 |
| `mediaProcessing` | 選填：`string` 模型如何處理此媒體部分。設為 `AGENTIC` 時，會使用模型驅動的動態影片導覽。設為 `STATIC` 時，會使用固定速率的影格擷取。僅支援 3.5 及更高版本的 Gemini 模型。若為使用不支援模型的請求設定此項，則會回退至 `STATIC`。支援的值：`AGENTIC`、`STATIC`。 |
| `mediaResolution` | 選填：`MediaResolution` 輸入媒體的個別部分媒體解析度。控制輸入媒體的處理方式。若指定此項，會覆寫 `generationConfig` 中的 `mediaResolution` 設定。`LOW` 會減少每張圖片/影片的 token 數量，可能遺失細節，但允許在上下文中放入更長的影片。支援的值：`HIGH`、`MEDIUM`、`LOW`。 |

#### `blob`

內容 blob。若可能，請以文字而非原始位元組傳送。

| Parameters ||
|---|---|
| `mimeType` | `string` `data` 或 `fileUri` 欄位中所指定檔案的媒體類型。可接受的值包括下列各項：**按一下以展開 MIME 類型** - `application/pdf` - `audio/mpeg` - `audio/mp3` - `audio/wav` - `image/png` - `image/jpeg` - `image/webp` - `text/plain` - `video/mov` - `video/mpeg` - `video/mp4` - `video/mpg` - `video/avi` - `video/wmv` - `video/mpegps` - `video/flv` 如需詳細資訊，請參閱 Gemini 的[音訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/audio-understanding.md.txt#audio-requirements)與[影片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/video-understanding.md.txt#video-requirements)需求。文字檔必須以 UTF-8 編碼。文字檔的內容會計入 token 限制。圖片解析度則沒有限制。 |
| `data` | `bytes` 要內嵌於提示詞中的圖片、PDF 或影片之 [base64 編碼](https://docs.cloud.google.com/gemini-enterprise-agent-platform/tutorials/base64-encode.md.txt)。內嵌媒體時，您也必須指定資料的媒體類型（`mimeType`）。大小限制：在標準 Gemini 3 與後續模型上，跨所有模態的每個內嵌部分最多可達 256 MB（在未遷移的 Gemini 2.5 端點和 `gemini-3.1-pro-preview-customtools` 上，圖片為 30 MiB、PDF 為 50 MiB，純文字為 7 MiB）。壓縮後的 HTTP 或 gRPC 請求酬載總計不得超過 500 MiB（base64 編碼會增加約 33% 的大小額外負擔）。 |

#### FileData

URI 或 Web URL 資料。

| Parameters ||
|---|---|
| `mimeType` | `string` 資料的 [IANA MIME 類型](https://www.iana.org/assignments/media-types/media-types.xml)。 |
| `fileUri` | `string` 要納入提示詞中之檔案的 URI 或 URL。可接受的值包括下列各項： - **Cloud Storage bucket URI：** 物件必須可公開讀取，或位於傳送請求的相同 Google Cloud 專案中。 - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準 Gemini 3 與後續模型在每個請求中最多接受合計 3,000 個圖片與 PDF、1,000 個音訊檔，或 10 部影片（包含純文字檔時，檔案總數最多 6,500 個）。未遷移的 Gemini 2.5 端點和 `gemini-3.1-pro-preview-customtools` 會將每個請求的 HTTP 或 HTTPS URL 限制為 10 張圖片、1 個音訊檔或 1 部影片。 - **YouTube video URL：**YouTube 影片必須是由您用來登入 Google Cloud 控制台的帳戶所擁有，或必須是公開的。每個請求僅支援一個 YouTube 影片 URL。指定 `fileURI` 時，您也必須指定檔案的媒體類型（`mimeType`）。如果啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案 URL。 <br /> |

#### `functionCall`

由模型傳回的預測 `functionCall`，其中包含一個字串
代表 `functionDeclaration.name`，以及一個結構化 JSON 物件
包含參數及其值。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。 |
| `args` | `Struct` 以 JSON 物件格式表示的函式參數與值。參數詳細資料請參閱[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling.md.txt)。 |

#### `functionResponse`

`FunctionCall` 所產生的輸出，其中包含代表
`FunctionDeclaration.name` 的字串。也包含一個結構化 JSON 物件，內含
函式的輸出（並將其用作模型的上下文）。這應包含
根據模型預測所做之 `FunctionCall` 的結果。

| 參數 ||
|---|---|
| `name` | `string` 要呼叫的函式名稱。 |
| `response` | `Struct` 以 JSON 物件格式表示的函式回應。 |

#### `videoMetadata`

描述輸入影片內容的中繼資料。

| 參數 ||
|---|---|
| `startOffset` | 選用：`google.protobuf.Duration` 影片的起始偏移量。 |
| `endOffset` | 選用：`google.protobuf.Duration` 影片的結束偏移量。 |
| `fps` | 選用：`double` 傳送給模型的影片影格率。若未指定，預設為 `1.0`。可接受的最小值最低可達（但不包含）`0.0`。最大值為 `24.0`。 |

#### `safetySetting`

安全性設定。

| 參數 ||
|---|---|
| `category` | 選用：`HarmCategory` 要設定閾值的安全性類別。可接受的值包括下列各項： **按一下以展開安全性類別** - `HARM_CATEGORY_SEXUALLY_EXPLICIT` - `HARM_CATEGORY_HATE_SPEECH` - `HARM_CATEGORY_HARASSMENT` - `HARM_CATEGORY_DANGEROUS_CONTENT` |
| `threshold` | 選用：`HarmBlockThreshold` 根據機率封鎖可能屬於指定安全性類別的回應時所用的閾值。 - `OFF` - `BLOCK_NONE` - `BLOCK_LOW_AND_ABOVE` - `BLOCK_MEDIUM_AND_ABOVE` - `BLOCK_ONLY_HIGH` |
| `method` | 選用：`HarmBlockMethod` 指定閾值是用於機率分數還是嚴重性分數。若未指定，閾值會用於機率分數。 |

#### `harmCategory`

會封鎖內容的有害類別。

| 參數 ||
|---|---|
| `HARM_CATEGORY_UNSPECIFIED` | 危害類別未指定。 |
| `HARM_CATEGORY_HATE_SPEECH` | 危害類別為仇恨言論。 |
| `HARM_CATEGORY_DANGEROUS_CONTENT` | 危害類別為危險內容。 |
| `HARM_CATEGORY_HARASSMENT` | 危害類別為騷擾。 |
| `HARM_CATEGORY_SEXUALLY_EXPLICIT` | 危害類別為性露骨內容。 |

#### `harmBlockThreshold`

用於封鎖回應的機率閾值層級。

| 參數 ||
|---|---|
| `HARM_BLOCK_THRESHOLD_UNSPECIFIED` | 未指定的危害封鎖閾值。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖低閾值及以上（亦即封鎖更多）。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖中閾值及以上。 |
| `BLOCK_ONLY_HIGH` | 僅封鎖高閾值（亦即封鎖較少）。 |
| `BLOCK_NONE` | 不封鎖任何項目。 |
| `OFF` | 如果所有類別都設為 OFF，則關閉安全性 |

#### `harmBlockMethod`

一種機率閾值，會根據機率與嚴重程度的組合來封鎖回應。

| 參數 ||
|---|---|
| `HARM_BLOCK_METHOD_UNSPECIFIED` | 未指定危害封鎖方法。 |
| `SEVERITY` | 危害封鎖方法同時使用機率和嚴重程度分數。 |
| `PROBABILITY` | 危害封鎖方法使用機率分數。 |

#### `generationConfig`

產生提示詞時所使用的設定。

| Parameters ||
|---|---|
| `temperature` | 選填：`float` 各模型的取值範圍和預設值不同。請參閱 [temperature 範圍與預設值清單](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#temperature-ranges)。temperature 用於產生回應期間的取樣，這會在套用 `topP` 和 `topK` 時發生。temperature 可控制 token 選取的隨機程度。較低的 temperature 適合需要較不開放式或較不具創意之回應的提示詞，而較高的 temperature 則可能產生更多樣或更具創意的結果。`temperature` 為 `0` 表示一律選取機率最高的 token。在此情況下，指定提示詞的回應大多具有確定性，但仍可能出現少量變化。如果模型傳回的回應過於一般、過短，或模型提供備援回應，請嘗試提高 temperature。如果模型進入無限產生，將 temperature 提高到至少 `0.1` 可能可改善結果。temperature 的建議起始值為 `1.0`。<br /> - Gemini 3 模型 (3.5 Flash 及更早版本) 的範圍：`0.0 - 2.0` (預設值：`1.0`) > [!WARNING] > **警告：** 對於 Gemini 3.6 Flash 及後續模型，取樣參數 (`temperature`、`topP` 和 `topK`) 的自訂值不受支援，若設定也會被忽略，而懲罰參數 (`frequencyPenalty` 和 `presencePenalty`) 的自訂值會傳回錯誤。請從請求中移除這些參數。如需更多資訊，請參閱 [內容產生參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#temperature)。 |
| `topP` | 選填：`float` 如果指定，則會使用核心取樣。[Top-P](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#top-p) 會改變模型選取輸出 token 的方式。系統會從最可能（請參閱 top-K）到最不可能的 token 中選取，直到其機率總和等於 top-P 值。舉例來說，如果 token A、B、C 的機率分別為 0.3、0.2、0.1，且 top-P 值為 `0.5`，則模型會使用 temperature 從 A 或 B 中選取一個作為下一個 token，並將 C 排除在候選之外。指定較低的值可獲得較不隨機的回應，指定較高的值則可獲得較隨機的回應。 - 範圍：`0.0 - 1.0` |
| `topK` | 選填：`float` 指定 top-k 取樣閾值。模型只會考慮下一個 token 最可能的前 k 個 token。這有助於生成更連貫且較不隨機的文字。例如，\`topK\` 為 40 表示模型會從最可能的 40 個字詞中選擇下一個字詞。如需更多資訊，請參閱[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#top-k)。 |
| `candidateCount` | 選填：`int` 要傳回的回應變體數量。對於每個請求，系統會依所有候選項目的輸出 tokens 計費，但輸入 tokens 只會計費一次。指定多個候選項目是預覽功能，可搭配 `generateContent` 使用（不支援 `streamGenerateContent`）。 <br /> 如需詳細資訊，請參閱[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#candidate-count)。 |
| `maxOutputTokens` | 選填：int 回應中可生成的 tokens 數量上限。一個 token 約為四個字元。100 個 tokens 大約對應 60 到 80 個字。若希望回應較短，請指定較低的值；若可能會有較長回應，請指定較高的值。 <br /> 如需更多資訊，請參閱[內容生成參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#max-output-tokens)。 |
| `stopSequences` | 選用：`List[string]` 指定字串清單，用來告訴模型若在回應中遇到其中一個字串，就停止產生文字。如果某個字串在回應中出現多次，回應會在第一次遇到該字串的位置截斷。這些字串區分大小寫。 <br /> 舉例來說，如果下列是未指定 `stopSequences` 時傳回的回應： <br /> `public static string reverse(string myString)` <br /> 則將 `stopSequences` 設為 `["Str", "reverse"]` 時，傳回的回應會是： <br /> `public static string ` 清單最多 5 個項目。如需詳細資訊，請參閱 [內容產生參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#stop-sequences)。 |
| `presencePenalty` | 選用：`float` 正向懲罰。正值會懲罰已出現在生成文字中的 tokens，提高生成更多樣化內容的機率。`presencePenalty` 的最大值最高可達（但不包含）`2.0`。其最小值為 `-2.0`。 |
| `frequencyPenalty` | 選填：`float` 正值會懲罰在生成文字中重複出現的 token，降低重複內容的機率。`frequencyPenalty` 的最大值最高可達但不包含 `2.0`。其最小值為 `-2.0`。 |
| `responseMimeType` | 選填：`string (enum)` 所產生候選文字的輸出回應 MIME 類型。支援下列 MIME 類型： - `application/json`：候選項目中的 JSON 回應。 - `text/plain`（預設）：純文字輸出。 - `text/x.enum`：用於分類工作時，輸出回應結構定義中所定義的 enum 值。請指定適當的回應類型，以避免非預期行為。例如，如果您需要 JSON 格式的回應，請指定 `application/json`，而非 `text/plain`。`text/plain` 不支援與 `responseSchema` 搭配使用。 > [!CAUTION] > **注意：** 將 `responseMimeType` 設為 `application/json`（JSON 模式）而未指定 [`responseSchema`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#responseSchema)，僅作為對模型的強烈提示，並不保證 JSON 100% 有效。 > 由於 JSON 模式缺少嚴格的結構定義強制機制、類型檢查與關聯性限制，複雜的酬載偶爾會導致尾隨字元或格式錯誤的輸出。 > 為確保 100% 有效的 JSON 物件，請求必須同時包含 `responseSchema` 與 `responseMimeType: > "application/json"`。最佳做法是，如果您的用途無法預先定義結構定義，請實作用戶端 JSON 驗證器並搭配重試機制。如需更多資訊，請參閱[內容產生參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt#response-mime-type)。 |
| `responseSchema` | 選填：[結構定義](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents.md.txt#Schema) 產生的候選文字必須遵循的結構定義。詳情請參閱[控制產生的輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output.md.txt)。如要使用這個參數，您必須為 [`responseMimeType`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#responseMimeType) 參數指定支援的 MIME 類型，且不能是 `text/plain`。為確保 JSON 物件 100% 有效，請求必須同時包含 `responseSchema`，並將 `responseMimeType` 設為 `application/json`。 |
| `seed` | 選填：`int` 當 seed 固定為特定值時，模型會盡最大努力對重複的請求提供相同的回應。不保證輸出具有確定性。此外，變更模型或參數設定 (例如 temperature) 可能會導致回應變動，即使您使用相同的 seed 值。根據預設，會使用隨機 seed 值。 |
| `responseLogprobs` | 選填：`boolean` 若為 true，會傳回模型在每個步驟所選取 token 的對數機率。預設情況下，此參數會設為 `false`。 > [!WARNING] > **警告：** `responseLogprobs` 參數在 Gemini 3.x 模型中已棄用，且即將完全棄用。 |
| `logprobs` | 選用：`int` 傳回每個生成步驟中排名前幾的候選 token 的對數機率。模型所選的 token 可能與每個步驟中排名最高的候選 token 不同。請使用 `1` 到 `20` 範圍內的整數值，指定要傳回的候選數量。您必須啟用 [`responseLogprobs`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/inference.md.txt#responseLogprobs) 才能使用這個參數。 > [!WARNING] > **警告：** `logprobs` 參數在 Gemini 3.x 模型中已淘汰，且即將完全淘汰。 |
| `audioTimestamp` | 選用：`boolean` 啟用僅音訊檔案的時間戳記理解功能。這是預覽功能。 |
| `thinkingConfig` | 選填：`object`，用於設定 Gemini 2.5 以上模型的 [思考流程](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking.md.txt)。`thinkingConfig` 物件包含下列欄位： - `thinkingBudget`：`integer`。根據預設，模型會自動控制其思考量，最多可達 `8,192` 個 tokens。支援 Gemini 2.5 模型；Gemini 3 模型已棄用；不支援 Gemini 4 模型（在 Gemini 4 模型上設定 `thinkingBudget` 會傳回 `400 INVALID_ARGUMENT` 錯誤）。 - `thinkingLevel`：`enum`。控制模型在產生回應之前所執行的內部推理量。較高等級可能會改善複雜工作的品質，但會增加延遲與成本。支援的值為 `MINIMAL`（Gemini 4 模型不支援）、`LOW`、`MEDIUM` 和 `HIGH`（支援情形因模型而異）。 |
| `mediaResolution` | 選填：`MediaResolution` 控制輸入媒體的處理方式。`LOW` 會減少每張圖片/影片的 tokens，可能遺失細節，但可讓更長的影片納入上下文中。支援的值：`HIGH`、`MEDIUM`、`LOW`。 |

### 回應主體

```protobuf
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": string
          }
        ]
      },
      "finishReason": enum (FinishReason),
      "continuationToken": string,
      "safetyRatings": [
        {
          "category": enum (HarmCategory),
          "probability": enum (HarmProbability),
          "blocked": boolean
        }
      ],
      "citationMetadata": {
        "citations": [
          {
            "startIndex": integer,
            "endIndex": integer,
            "uri": string,
            "title": string,
            "license": string,
            "publicationDate": {
              "year": integer,
              "month": integer,
              "day": integer
            }
          }
        ]
      },
      "avgLogprobs": double,
      "logprobsResult": {
        "topCandidates": [
          {
            "candidates": [
              {
                "token": string,
                "logProbability": float
              }
            ]
          }
        ],
        "chosenCandidates": [
          {
            "token": string,
            "logProbability": float
          }
        ]
      }
    }
  ],
  "usageMetadata": {
    "promptTokenCount": integer,
    "candidatesTokenCount": integer,
    "totalTokenCount": integer
  },
  "modelVersion": string
}
```

| 回應元素 | 說明 |
|---|---|
| `modelVersion` | 用於生成內容的模型與版本。例如：`gemini-3.5-flash`。 |
| `text` | 生成的文字。 |
| `continuationToken` | 當 `finishReason` 為 `CONTINUATION` 時，Gemini 4 模型會傳回的不透明 token，原因是生成在達到 `maxOutputTokens` 或自然停止點之前，已達到單一請求輸出上限（串流請求為 `65,536` 個 token，非串流直接 HTTP 請求為 `32,768` 個 token）。請在後續 `GenerateContentRequest` 的頂層 `continuationToken` 欄位中傳遞此 token，並使用相同的提示詞以繼續生成。 |
| `finishReason` | 模型停止生成 token 的原因。若為空，表示模型尚未停止生成 token。因為回應會使用提示詞作為上下文，因此無法變更模型停止生成 token 的行為。 - `FINISH_REASON_STOP`：模型的自然停止點或提供的停止序列。 - `FINISH_REASON_MAX_TOKENS`：已達到請求中指定的 token 數量上限。 - `FINISH_REASON_CONTINUATION`：token 生成已停止，因為回應達到單一請求的 token 上限，但生成尚未完成；請在後續請求中傳遞傳回的 `continuationToken` 以繼續生成。 - `FINISH_REASON_SAFETY`：token 生成已停止，因為回應因安全理由而遭標記。請注意，如果內容篩選器封鎖輸出，`Candidate.content` 會是空的。 - `FINISH_REASON_RECITATION`：token 生成已停止，因為回應因未經授權的引用而遭標記。 - `FINISH_REASON_BLOCKLIST`：token 生成已停止，因為回應包含遭封鎖的字詞。 - `FINISH_REASON_PROHIBITED_CONTENT`：token 生成已停止，因為回應因禁止的內容而遭標記，例如兒童性虐待素材（CSAM）。 - `FINISH_REASON_IMAGE_PROHIBITED_CONTENT`：token 生成已停止，因為提示詞中提供的圖片因禁止的內容而遭標記。 - `FINISH_REASON_NO_IMAGE`：token 生成已停止，因為提示詞中預期要有圖片，但未提供任何圖片。 - `FINISH_REASON_SPII`：token 生成已停止，因為回應因敏感個人識別資訊（SPII）而遭標記。 - `FINISH_REASON_MALFORMED_FUNCTION_CALL`：候選項遭到封鎖，因為函式呼叫格式錯誤且無法解析。 - `FINISH_REASON_OTHER`：停止 token 的所有其他原因 - `FINISH_REASON_UNSPECIFIED`：未指定完成原因。 |
| `category` | 要設定閾值的安全類別。可接受的值包括下列：**按一下以展開安全類別** - `HARM_CATEGORY_SEXUALLY_EXPLICIT` - `HARM_CATEGORY_HATE_SPEECH` - `HARM_CATEGORY_HARASSMENT` - `HARM_CATEGORY_DANGEROUS_CONTENT` |
| `probability` | 內容中的傷害機率等級。 - `HARM_PROBABILITY_UNSPECIFIED` - `NEGLIGIBLE` - `LOW` - `MEDIUM` - `HIGH` |
| `blocked` | 與安全屬性相關的布林旗標，指出模型的輸入或輸出是否遭到封鎖。 |
| `startIndex` | 整數，指定引用在 `content` 中的開始位置。`startIndex` 以位元組為單位，並根據以 UTF-8 編碼的回應計算。 |
| `endIndex` | 整數，指定引用在 `content` 中的結束位置。`endIndex` 以位元組為單位，並根據以 UTF-8 編碼的回應計算。 |
| `url` | 引用來源的 URL。URL 來源的範例可能是新聞網站或 GitHub 儲存庫。 |
| `title` | 引用來源的標題。來源標題的範例可能是新聞文章或書籍的標題。 |
| `license` | 與引用相關的授權。 |
| `publicationDate` | 引用發布的日期。有效格式為 `YYYY`、`YYYY-MM` 與 `YYYY-MM-DD`。 |
| `avgLogprobs` | 候選項的平均對數機率。 |
| `logprobsResult` | 傳回每一步排名最高的候選 token（`topCandidates`）與實際選取的 token（`chosenCandidates`）。 |
| `token` | 生成式 AI 模型會將文字資料拆解成 token 進行處理，token 可以是字元、單字或詞組。 |
| `logProbability` | 對數機率值，指出模型對特定 token 的信心程度。 |
| `promptTokenCount` | 請求中的 token 數量。 |
| `candidatesTokenCount` | 回應中的 token 數量。 |
| `totalTokenCount` | 請求和回應中的 token 數量。 |

> [!NOTE]
> **備註：** 就計費而言，Gemini 3 及後續模型的文件輸入所耗用的 tokens 會計為圖片 tokens。

## 範例

下列範例說明如何使用 Gemini 模型產生內容。

### 文字生成

從文字輸入產生文字回覆。

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents="How does AI work?",
    )
    print(response.text)
    # Example response:
    # Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
    #
    # Here's a simplified overview:
    # ...

### Python (OpenAI)

你可以使用 OpenAI 程式庫呼叫推論 API。詳情請參閱
[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


```python
from google.auth import default
import google.auth.transport.requests

import openai

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
    api_key=credentials.token,
)

response = client.chat.completions.create(
    model="google/gemini-3.8-flash",
    messages=[{"role": "user", "content": "Why is the sky blue?"}],
)

print(response)
```

<br />

### Go

    import (
    	"context"
    	"fmt"
    	"io"

    	"google.golang.org/genai"
    )

    // generateWithText shows how to generate text using a text prompt.
    func generateWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		"gemini-3.8-flash",
    		genai.Text("How does AI work?"),
    		nil,
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)
    	// Example response:
    	// That's a great question! Understanding how AI works can feel like ...
    	// ...
    	// **1. The Foundation: Data and Algorithms**
    	// ...

    	return nil
    }

### 使用多模態提示詞

從多模態輸入（例如文字和圖片）產生文字回覆。

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            "What is shown in this image?",
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/image/scones.jpg",
                mime_type="image/jpeg",
            ),
        ],
    )
    print(response.text)
    # Example response:
    # The image shows a flat lay of blueberry scones arranged on parchment paper. There are ...

### Python (OpenAI)

你可以使用 OpenAI 程式庫呼叫推論 API。詳情請參閱
[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


```python

from google.auth import default
import google.auth.transport.requests

import openai

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
    api_key=credentials.token,
)

response = client.chat.completions.create(
    model="google/gemini-3.8-flash",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe the following image:"},
                {
                    "type": "image_url",
                    "image_url": "gs://cloud-samples-data/generative-ai/image/scones.jpg",
                },
            ],
        }
    ],
)

print(response)
```

<br />

### Go

    import (
    	"context"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // generateWithTextImage shows how to generate text using both text and image input
    func generateWithTextImage(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "What is shown in this image?"},
    			{FileData: &genai.FileData{
    				// Image source: https://storage.googleapis.com/cloud-samples-data/generative-ai/image/scones.jpg
    				FileURI:  "gs://cloud-samples-data/generative-ai/image/scones.jpg",
    				MIMEType: "image/jpeg",
    			}},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	respText := resp.Text()

    	fmt.Fprintln(w, respText)

    	// Example response:
    	// The image shows an overhead shot of a rustic, artistic arrangement on a surface that ...

    	return nil
    }

### 串流文字回覆

從文字輸入產生串流模型回覆。

### Google Gen AI SDK for Python

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    for chunk in client.models.generate_content_stream(
        model="gemini-3.8-flash",
        contents="Why is the sky blue?",
    ):
        print(chunk.text, end="")
    # Example response:
    # The
    #  sky appears blue due to a phenomenon called **Rayleigh scattering**. Here's
    #  a breakdown of why:
    # ...

### Python (OpenAI)

你可以使用 OpenAI 程式庫呼叫推論 API。詳情請參閱
[使用 OpenAI 程式庫呼叫 Agent Platform 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview.md.txt)。


```python
from google.auth import default
import google.auth.transport.requests

import openai

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"
# location = "global"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/{location}/endpoints/openapi",
    api_key=credentials.token,
)

response = client.chat.completions.create(
    model="google/gemini-3.8-flash",
    messages=[{"role": "user", "content": "Why is the sky blue?"}],
    stream=True,
)
for chunk in response:
    print(chunk)
```

<br />

### Go

    import (
    	"context"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // generateWithTextStream shows how to generate text stream using a text prompt.
    func generateWithTextStream(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := genai.Text("Why is the sky blue?")

    	for resp, err := range client.Models.GenerateContentStream(ctx, modelName, contents, nil) {
    		if err != nil {
    			return fmt.Errorf("failed to generate content: %w", err)
    		}

    		chunk := resp.Text()

    		fmt.Fprintln(w, chunk)
    	}

    	// Example response:
    	// The
    	//  sky is blue
    	//  because of a phenomenon called **Rayleigh scattering**. Here's the breakdown:
    	// ...

    	return nil
    }

## 後續步驟

- 進一步瞭解[函式
  呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling)。
- 進一步瞭解[接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview.md.txt)。