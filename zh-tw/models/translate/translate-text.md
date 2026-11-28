---
title: "翻譯文字"
original_title: "Translate text"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/translate/translate-text"
lastmod: "2026-11-20T00:25:16+00:00"
---
對於翻譯工作，Gemini Enterprise Agent Platform 上的生成式 AI 提供 Cloud Translation API 的兩種專用翻譯模型：

- **Translation LLM** - Google 最新、品質最高的 LLM 型翻譯產品。以合理的延遲提供最高品質的翻譯。

- **Cloud Translation 神經機器翻譯 (NMT) 模型** - Google 頂級的即時翻譯產品，可達到約 100ms 延遲的翻譯。在可比延遲下，它在所有受測模型中品質最高，且品質仍持續進步。

## Translation LLM 的主要優勢與差異化特點

- **無與倫比的翻譯品質** - Translation LLM 提供最高的翻譯品質，在基準測試中的表現顯著高於其他受測模型。與其他翻譯模型常見的不自然「逐字」翻譯相比，Translation LLM **更傾向大幅改寫句子，讓它在目標語言中聽起來更自然**。
- **卓越的品質／延遲取捨 -** 雖然 Translation LLM 的延遲高於 NMT 模型，但它通常能為廣泛的應用提供更高品質的回應。

## 模型功能比較

| 功能 | Translation LLM（由 Gemini 驅動） | NMT 模型 |
|---|---|---|
| 說明 | 專為翻譯打造的大型語言模型，由 Gemini 驅動，針對翻譯進行微調。可透過 Gemini Enterprise Agent Platform 上的生成式 AI 以及 Cloud Translation - Advanced API 使用。 | Google 的神經機器翻譯模型，可透過 Cloud Translation - Advanced 與 Cloud Translation - Basic API 使用。針對簡單性與規模最佳化。 |
| 品質 | **最高品質**的翻譯。品質優於 NMT 與 Gemini 2.5 Pro。更傾向改寫句子以求自然流暢。錯誤顯著減少。 | 品質依語言組合而定，介於中到高之間。對於許多語言與領域組合而言，是表現最佳的即時 NMT 模型之一。 |
| 延遲 | 延遲仍比 NMT 慢。 | **最快的即時翻譯**。低延遲，適合聊天與即時應用。 |
| 語言支援 | 支援的語言包括阿拉伯語、中文、捷克語、荷蘭語、英語、法語、德語、印地語、印尼語、義大利語、日語、韓語、波蘭語、葡萄牙語、俄語、西班牙語、泰語、土耳其語、烏克蘭語與越南語。完整清單請參閱[支援的語言](https://docs.cloud.google.com/translate/docs/languages.md.txt#adaptive_translation)。 | 支援的語言包括粵語、斐濟語與巴里語。支援清單中任一語言與其他任一語言之間的翻譯皆可進行。完整清單請參閱[支援的語言](https://docs.cloud.google.com/translate/docs/languages.md.txt#neural_machine_translation_model)。 |
| 自訂 | 支援 - **進階詞彙表**、在 Gemini Enterprise Agent Platform 上針對特定領域／客戶進行**監督式微調**、以少量範例即時自訂風格的 **Adaptive translation**。 | 支援 - 以**詞彙表**控制術語，以及在 Cloud Translation - Advanced API 中以 AutoML Translation 訓練**自訂模型**。 |
| 翻譯功能 | HTML 翻譯 | HTML、批次與格式化文件翻譯 |
| API 整合 | Cloud Translation - Advanced API、Gemini Enterprise API | Cloud Translation - Basic API、Cloud Translation - Advanced API、Gemini Enterprise API |

## 用法

本節示範如何使用 Vertex AI Studio，快速將文字從一種語言翻譯為另一種語言。您可以使用 Google Cloud 主控台或 API，以 Translation LLM 或 NMT 模型翻譯文字。請注意，各模型支援的語言可能有所不同。在請求翻譯之前，請先確認您使用的模型
[支援您的來源與目標語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/translate/translate-text.md.txt#supported-languages)。

### 主控台

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Vertex AI Studio** 的
   **Translate text** 頁面。

   [前往 Vertex AI Studio](https://console.cloud.google.com/agent-platform/generative/language/translation)
2. 在**執行設定**窗格的**模型**
   欄位中，選取一個翻譯模型。

3. 若要變更模型設定（例如溫度），請展開**進階**。

4. 設定來源與目標語言。

5. 在輸入欄位中，輸入要翻譯的文字。

6. 按一下**提交**。

7. 若要取得示範如何請求翻譯的程式碼或 curl 指令，請按一下 **Get code**。

請注意，在 Vertex AI Studio 中，Translation LLM 可讓您提供範例翻譯，讓模型回應更貼近您的風格、語氣與產業領域。模型會在翻譯您的文字之前，將您的範例作為少樣本上下文使用。

### API

選取要用於翻譯的模型。

### Translation LLM

使用 Agent Platform API 與 Translation LLM 翻譯文字。
### REST


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_NUMBER_OR_ID</var>：您的 Google Cloud 專案的數字或英數字 ID
- <var translate="no">LOCATION</var>：您要執行此操作的位置。例如 `us-central1`。
- <var translate="no">SOURCE_LANGUAGE_CODE</var>：輸入文字的語言代碼。設為[自適應翻譯](https://docs.cloud.google.com/translate/docs/languages.md.txt#adaptive_translation)中所列的語言代碼之一。
- <var translate="no">TARGET_LANGUAGE_CODE</var>：要將輸入文字翻譯成的目標語言。設為[自適應翻譯](https://docs.cloud.google.com/translate/docs/languages.md.txt#adaptive_translation)中所列的語言代碼之一。
- <var translate="no">SOURCE_TEXT</var>：要翻譯的來源語言文字。
- <var translate="no">MIME_TYPE</var>（選用）：來源文字的格式，例如 `text/html` 或 `text/plain`。MIME 類型預設為 `text/plain`。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/cloud-translate-text:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "source_language_code": "SOURCE_LANGUAGE_CODE",
      "target_language_code": "TARGET_LANGUAGE_CODE",
      "contents": [
        "SOURCE_TEXT"
      ],
      "mimeType": "MIME_TYPE",
      "model": "projects/PROJECT_ID/locations/LOCATION/models/general/translation-llm"
    }
  ]
}
```

若要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/cloud-translate-text:predict"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_NUMBER_OR_ID" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/cloud-translate-text:predict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "predictions": [
    {
      "translations": [
        {
          "translatedText": "TRANSLATED_TEXT",
          "model": "projects/PROJECT_ID/locations/LOCATION/models/general/translation-llm"
        }
      ]
    }
  ]
}
```

### Node.js


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
async function translate() {
  const request = {
    instances: [{
      source_language_code: SOURCE_LANGUAGE_CODE,
      target_language_code: TARGET_LANGUAGE_CODE,
      contents: [SOURCE_TEXT],
      model: "projects/PROJECT_ID/locations/LOCATION/models/general/translation-llm"
    }]
  };
  const {google} = require('googleapis');
  const aiplatform = google.cloud('aiplatform');
  const endpoint = aiplatform.predictionEndpoint('projects/PROJECT_ID/locations/LOCATION/publishers/google/models/cloud-translate-text');

  const [response] = await endpoint.predict(request)
  console.log('Translating')
  console.log(response)
}
      
```

### Python


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google.cloud import aiplatform

def translate():
  # Create a client
  client_options = {"api_endpoint": "LOCATION-aiplatform.googleapis.com"}
  client = aiplatform.gapic.PredictionServiceClient(client_options=client_options)
  
  # Initialize the request
  endpoint_id = f"projects/PROJECT_ID/locations/LOCATION/publishers/google/models/cloud-translate-text"
  instances=[{
    "model": "projects/PROJECT_ID/locations/LOCATION/models/general/translation-llm",
    "source_language_code": 'SOURCE_LANGUAGE_CODE',
    "target_language_code": 'TARGET_LANGUAGE_CODE',
    "contents": ["SOURCE_TEXT"],
  }]

  # Make the request
  response = client.predict(instances=instances, endpoint=endpoint_id)
  # Handle the response
  print(response)
      
```

### NMT

使用 Cloud Translation API 與 NMT 模型翻譯文字。

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_NUMBER_OR_ID</var>：您的 Google Cloud 專案的數字或英數字 ID。
- <var translate="no">SOURCE_LANGUAGE</var>：（選用）輸入文字的語言代碼。支援的語言代碼請參閱[語言支援](https://docs.cloud.google.com/translate/docs/languages.md.txt)。
- <var translate="no">TARGET_LANGUAGE</var>：要將輸入文字翻譯成的目標語言。設為支援的[語言代碼](https://docs.cloud.google.com/translate/docs/languages.md.txt)之一。
- <var translate="no">SOURCE_TEXT</var>：要翻譯的文字。


HTTP 方法與 URL：

```
POST https://translation.googleapis.com/v3/projects/PROJECT_ID:translateText
```


請求 JSON 主體：

```
{
  "sourceLanguageCode": "SOURCE_LANGUAGE",
  "targetLanguageCode": "TARGET_LANGUAGE",
  "contents": ["SOURCE_TEXT1", "SOURCE_TEXT2"]
}
```

若要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_ID:translateText"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_NUMBER_OR_ID" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://translation.googleapis.com/v3/projects/PROJECT_ID:translateText" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "translations": [
    {
      "translatedText": "TRANSLATED_TEXT1"
    },
    {
      "translatedText": "TRANSLATED_TEXT2"
    }
  ]
}
```

### Node.js


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample
 */
// const projectId = 'YOUR_PROJECT_ID';
// const location = 'global';
// const text = 'text to translate';

// Imports the Google Cloud Translation library
const {TranslationServiceClient} = require('@google-cloud/translate');

// Instantiates a client
const translationClient = new TranslationServiceClient();

async function translateText() {
  // MIME type of the content to translate
  // Supported MIME types:
  // https://cloud.google.com/translate/docs/supported-formats
  const mimeType = 'text/plain';

  // Construct request
  const request = {
    parent: `projects/${projectId}/locations/${location}`,
    contents: [text],
    mimeType: mimeType,
    sourceLanguageCode: 'en',
    targetLanguageCode: 'sr-Latn',
  };

  // Run request
  const [response] = await translationClient.translateText(request);

  for (const translation of response.translations) {
    console.log(`Translation: ${translation.translatedText}`);
  }
}

translateText();
```

### Python


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
import os

# Import the Google Cloud Translation library.
from google.cloud import translate_v3

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")


def translate_text(
    text: str = "YOUR_TEXT_TO_TRANSLATE",
    source_language_code: str = "en-US",
    target_language_code: str = "fr",
) -> translate_v3.TranslationServiceClient:
    """Translate Text from a Source language to a Target language.
    Args:
        text: The content to translate.
        source_language_code: The code of the source language.
        target_language_code: The code of the target language.
            For example: "fr" for French, "es" for Spanish, etc.
            Find available languages and codes here:
            https://cloud.google.com/translate/docs/languages#neural_machine_translation_model
    """

    # Initialize Translation client.
    client = translate_v3.TranslationServiceClient()
    parent = f"projects/{PROJECT_ID}/locations/global"

    # MIME type of the content to translate.
    # Supported MIME types:
    # https://cloud.google.com/translate/docs/supported-formats
    mime_type = "text/plain"

    # Translate text from the source to the target language.
    response = client.translate_text(
        contents=[text],
        parent=parent,
        mime_type=mime_type,
        source_language_code=source_language_code,
        target_language_code=target_language_code,
    )

    # Display the translation for the text.
    # For example, for "Hello! How are you doing today?":
    # Translated text: Bonjour comment vas-tu aujourd'hui?
    for translation in response.translations:
        print(f"Translated text: {translation.translated_text}")

    return response
```

## 自訂翻譯

提供您自己的範例翻譯，即可自訂 Translation LLM 的回應。自訂翻譯僅適用於 Translation LLM。

您可以透過 Vertex AI Studio 主控台或 API 請求自訂翻譯，兩者只有一處差異。主控台僅在您以 TMX 或 TSV 檔案提供範例時支援自訂翻譯。API 僅在您將範例（最多 5 組句子配對）以內嵌方式作為翻譯請求的一部分提供時，支援自訂翻譯。

### 資料需求

如果您在檔案中為 Google Cloud 主控台提供範例翻譯，範例必須以 TMX 或 TSV 檔案寫成片段配對。每個配對包含一個來源語言片段及其翻譯對應片段。詳情請參閱 Cloud Translation 文件中的[準備範例翻譯](https://docs.cloud.google.com/translate/docs/advanced/custom-translations.md.txt#file-prep)。

為了獲得最準確的結果，請納入來自各種不同情境的具體範例。您必須至少納入五組句子配對，但不得超過
10,000 組。此外，一個片段配對總計最多為 512 個字元。

### 主控台

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往 **Vertex AI Studio** 的
   **Translate text** 頁面。

   [前往 Vertex AI Studio](https://console.cloud.google.com/agent-platform/generative/language/translation)
2. 在**執行設定**窗格中，設定您的翻譯設定。

   1. 在**模型**欄位中，選取 **Translation LLM**。
   2. 若要變更溫度，請展開**進階**。
3. 按一下 **Add examples**。

   1. 選取本機檔案或 Cloud Storage 中的檔案。Vertex AI Studio 會從您的檔案判斷來源與目標語言。
   2. 選取模型在產生回應之前要使用的範例數量。

   您選取的範例數量會計入每個請求 3,000 個字元的輸入字元上限。
4. 在輸入欄位中，輸入要翻譯的文字。

5. 按一下**提交**。

   Agent Platform 會自動選取您指定數量的、與您的輸入最相似的參考句子。翻譯模型會從您的範例中辨識模式，然後在產生回應時套用這些模式。

   每個請求的輸出上限為 3,000 個字元。超過此上限的任何文字都會被捨棄。
6. 若要取得示範如何請求翻譯的程式碼或 curl 指令，
   請按一下 **Get code**。

### API

若要請求自訂翻譯，請在翻譯請求中納入最多五組參考句子配對。翻譯模型會使用所有配對，從您的範例中辨識模式，然後在產生回應時套用這些模式。

### REST


使用任何請求資料之前，
請先進行下列替換：

- <var translate="no">PROJECT_NUMBER_OR_ID</var>：您的 Google Cloud 專案的數字或英數字 ID
- <var translate="no">LOCATION</var>：您要執行此操作的位置。例如 `us-central1`。
- <var translate="no">REFERENCE_SOURCE</var>：參考句子配對中的來源語言句子。
- <var translate="no">REFERENCE_TARGET</var>：參考句子配對中的目標語言句子。
- <var translate="no">SOURCE_LANGUAGE</var>：輸入文字的語言代碼。
- <var translate="no">TARGET_LANGUAGE</var>：要將輸入文字翻譯成的目標語言。
- <var translate="no">SOURCE_TEXT</var>：要翻譯的來源語言文字。
- <var translate="no">MIME_TYPE</var>（選用）：來源文字的格式，例如 `text/html` 或 `text/plain`。MIME 類型預設為 `text/plain`。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/translate-llm:predict
```


請求 JSON 主體：

```
{
  "instances": [
    {
      "reference_sentence_config": {
        "reference_sentence_pair_lists": [
          {
            "reference_sentence_pairs": [
              {
                "source_sentence": "REFERENCE_SOURCE_1_1",
                "target_sentence": "REFERENCE_TARGET_1_1"
              },
              {
                "source_sentence": "REFERENCE_SOURCE_1_2",
                "target_sentence": "REFERENCE_SOURCE_1_2"
              }
            ]
          }
        ],
        "source_language_code": "SOURCE_LANGUAGE_CODE",
        "target_language_code": "TARGET_LANGUAGE_CODE"
      },
      "content": [
        "SOURCE_TEXT"
      ],
      "mimeType": "MIME_TYPE"
    }
  ]
}
```

若要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/translate-llm:predict"
```

#### PowerShell (Windows)

> [!NOTE]
> **注意：** 下列指令假設您已透過執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
並執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred"; "x-goog-user-project" = "PROJECT_NUMBER_OR_ID" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/translate-llm:predict" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "predictions": [
    {
      "languageCode": "TARGET_LANGUAGE",
      "translations": [
        {
          "translatedText": "TRANSLATED_TEXT"
        }
      ]
    }
  ]
}
```

<br />


### Node.js


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Node.js 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```javascript
async function translate() {
  const request = {
    instances: [{
        "reference_sentence_config": {
          "reference_sentence_pair_lists": [{
            "reference_sentence_pairs": [{
              "source_sentence": 'SAMPLE_REFERENCE_SOURCE_1',
              "target_sentence": 'SAMPLE_REFERENCE_TARGET_1'
            },
            "reference_sentence_pairs": {
              "source_sentence": 'SAMPLE_REFERENCE_SOURCE_2',
              "target_sentence": 'SAMPLE_REFERENCE_TARGET_2'
            }]
          }],
          "source_language_code": 'SOURCE_LANGUAGE_CODE',
          "target_language_code": 'TARGET_LANGUAGE_CODE'
        },
        "contents": ["SOURCE_TEXT"]
    }]
  };
  const {google} = require('googleapis');
  const aiplatform = google.cloud('aiplatform');
  const endpoint = aiplatform.predictionEndpoint('projects/PROJECT_ID/locations/LOCATION/publishers/google/models/translate-llm');

  const [response] = await endpoint.predict(request)
  console.log('Translating')
  console.log(response)
}
  
```

<br />


### Python


在嘗試此範例之前，請先遵循
[使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries)中的 Python 設定說明。


若要向 Agent Platform 進行驗證，請設定 Application Default Credentials。
詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)。

```python
from google.cloud import aiplatform
from google.protobuf.json_format import MessageToDict

def translate():
  # Create a client
  client_options = {"api_endpoint": "LOCATION-aiplatform.googleapis.com"}
  client = aiplatform.gapic.PredictionServiceClient(client_options=client_options)

  # Initialize the request
  endpoint_id = f"projects/PROJECT_ID/locations/LOCATION/publishers/google/models/translate-llm"
  instances=[{
      "reference_sentence_config": {
        "reference_sentence_pair_lists": [{
          "reference_sentence_pairs": [{
            "source_sentence": 'SAMPLE_REFERENCE_SOURCE_1',
            "target_sentence": 'SAMPLE_REFERENCE_TARGET_1'
          },
          {
            "source_sentence": 'SAMPLE_REFERENCE_SOURCE_2',
            "target_sentence": 'SAMPLE_REFERENCE_TARGET_2'
          }]
        }],
        "source_language_code": 'SOURCE_LANGUAGE_CODE',
        "target_language_code": 'TARGET_LANGUAGE_CODE'
      },
      "content": ["SOURCE_TEXT"]
  }]
  # Make the request
  response = client.predict(
      endpoint=endpoint_id, instances=instances,
  )
  # Handle the response
  print(response)

  # The predictions are a google.protobuf.Value representation of the model's predictions.
  predictions = MessageToDict(response._pb)['predictions']
  for prediction in predictions:
      print(prediction['translations'])
  
```

<br />

您也可以使用 Cloud Translation API 建立資料集，並匯入您的範例句子配對。當您使用 Cloud Translation API 請求翻譯時，可以納入您的資料集來自訂回應。該資料集會持續存在，並可重複用於多個翻譯請求。詳情請參閱 Cloud Translation 文件中的[請求自適應翻譯](https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation.md.txt#api)。

## 支援的語言

### Translation LLM

使用 Translation LLM，您可以在下列任一語言之間互譯。

| 語言名稱 | 語言代碼 |
|---|---|
| 南非語 | `af` |
| 阿爾巴尼亞語 | `sq` |
| 阿姆哈拉語 | `am` |
| 阿拉伯語（沙烏地阿拉伯） | `ar-SA` |
| 阿拉伯語 | `ar` |
| 亞美尼亞語 | `hy` |
| 亞塞拜然語 | `az` |
| 巴斯克語 | `eu` |
| 白俄羅斯語 | `be` |
| 孟加拉語（印度） | `bn-IN` |
| 孟加拉語 | `bn` |
| 波士尼亞語（西里爾字母） | `bs-Cyrl` |
| 波士尼亞語 | `bs` |
| 保加利亞語 | `bg` |
| 緬甸語 | `my` |
| 加泰隆尼亞語 | `ca` |
| 中文（中國） | `zh-CN` |
| 中文（香港） | `zh-HK` |
| 中文（簡體） | `zh-Hans` |
| 中文（台灣） | `zh-TW` |
| 中文（繁體） | `zh-Hant` |
| 中文 | `zh` |
| 克羅埃西亞語 | `hr` |
| 捷克語 | `cs` |
| 丹麥語 | `da` |
| 荷蘭語（比利時） | `nl-BE` |
| 荷蘭語 | `nl` |
| 英語（澳洲） | `en-AU` |
| 英語（加拿大） | `en-CA` |
| 英語（紐西蘭） | `en-NZ` |
| 英語（菲律賓） | `en-PH` |
| 英語（南非） | `en-ZA` |
| 英語（英國） | `en-GB` |
| 英語（美國） | `en-US` |
| 英語 | `en` |
| 愛沙尼亞語 | `et` |
| 菲律賓語 | `fil` |
| 芬蘭語 | `fi` |
| 法語（加拿大） | `fr-CA` |
| 法語（瑞士） | `fr-CH` |
| 法語 | `fr` |
| 弗里西語 | `fy` |
| 加利西亞語 | `gl` |
| 喬治亞語 | `ka` |
| 德語 | `de` |
| 希臘語 | `el` |
| 瓜拉尼語 | `gn` |
| 古加拉特語 | `gu` |
| 豪薩語 | `ha` |
| 希伯來語 | `he` |
| 希伯來語 | `iw` |
| 印地語 | `hi` |
| 匈牙利語 | `hu` |
| 冰島語 | `is` |
| 伊博語 | `ig` |
| 印尼語 | `id` |
| 愛爾蘭語 | `ga` |
| 義大利語 | `it` |
| 日語 | `ja` |
| 卡納達語 | `kn` |
| 高棉語 | `km` |
| 韓語 | `ko` |
| 吉爾吉斯語 | `ky` |
| 寮語 | `lo` |
| 拉脫維亞語 | `lv` |
| 林加拉語 | `ln` |
| 立陶宛語 | `lt` |
| 盧森堡語 | `lb` |
| 馬其頓語 | `mk` |
| 馬來語 | `ms` |
| 馬拉雅拉姆語 | `ml` |
| 馬耳他語 | `mt` |
| 馬拉提語 | `mr` |
| 蒙古語 | `mn` |
| 尼泊爾語 | `ne` |
| 挪威博克馬爾語 | `nb` |
| 挪威語 | `no` |
| 奧迪亞語 | `or` |
| 波斯語 | `fa` |
| 波蘭語 | `pl` |
| 葡萄牙語（巴西） | `pt-BR` |
| 葡萄牙語（葡萄牙） | `pt-PT` |
| 葡萄牙語 | `pt` |
| 旁遮普語（巴基斯坦） | `pa-PK` |
| 旁遮普語 | `pa` |
| 羅馬尼亞語 | `ro` |
| 俄語 | `ru` |
| 蘇格蘭蓋爾語 | `gd` |
| 塞爾維亞語 | `sr` |
| 斯洛伐克語 | `sk` |
| 斯洛維尼亞語 | `sl` |
| 索馬利語 | `so` |
| 西班牙語（阿根廷） | `es-AR` |
| 西班牙語（智利） | `es-CL` |
| 西班牙語（哥倫比亞） | `es-CO` |
| 西班牙語（哥斯大黎加） | `es-CR` |
| 西班牙語（厄瓜多） | `es-EC` |
| 西班牙語（薩爾瓦多） | `es-SV` |
| 西班牙語（瓜地馬拉） | `es-GT` |
| 西班牙語（海地） | `es-HT` |
| 西班牙語（宏都拉斯） | `es-HN` |
| 西班牙語（拉丁美洲） | `es-419` |
| 西班牙語（墨西哥） | `es-MX` |
| 西班牙語（尼加拉瓜） | `es-NI` |
| 西班牙語（巴拿馬） | `es-PA` |
| 西班牙語（巴拉圭） | `es-PY` |
| 西班牙語（秘魯） | `es-PE` |
| 西班牙語（波多黎各） | `es-PR` |
| 西班牙語（西班牙） | `es-ES` |
| 西班牙語（美國） | `es-US` |
| 西班牙語（烏拉圭） | `es-UY` |
| 西班牙語（委內瑞拉） | `es-VE` |
| 西班牙語 | `es` |
| 斯瓦希利語 | `sw` |
| 瑞典語 | `sv` |
| 他加祿語 | `tl` |
| 塔吉克語 | `tg` |
| 坦米爾語 | `ta` |
| 泰盧固語 | `te` |
| 泰語 | `th` |
| 土耳其語 | `tr` |
| 烏克蘭語 | `uk` |
| 烏爾都語 | `ur` |
| 烏茲別克語 | `uz` |
| 越南語 | `vi` |
| 威爾斯語 | `cy` |
| 祖魯語 | `zu` |

### NMT

關於 Cloud Translation NMT 模型支援哪些語言的資訊，請參閱下列文件：

- [Translation NMT 模型語言支援](https://docs.cloud.google.com/translate/docs/languages.md.txt#neural_machine_translation_model)
