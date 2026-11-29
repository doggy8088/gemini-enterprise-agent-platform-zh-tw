---
title: "文字嵌入 API"
original_title: "Text embeddings API"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api"
lastmod: "2026-11-20T00:25:30+00:00"
---

文字嵌入 API 會將文字資料轉換為數值向量。這些向量表示法旨在擷取其代表字詞的語意與上下文。

## 支援的模型

您可以使用下列模型取得文字嵌入：

| 模型名稱 | 說明 | 輸出維度 | 序列長度上限 | 支援的文字語言 |
|---|---|---|---|---|
| `gemini-embedding-001` | 在英文、多語言與程式碼任務上具備最先進的效能。它統一了先前專門化的模型，例如 `text-embedding-005` 和 `text-multilingual-embedding-002` 並在各自領域達到更佳的效能。請參閱我們的 [技術報告](https://deepmind.google/research/publications/157741/) 以取得更多詳細資訊。 | 最多 3072 | 2048 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |
| `gemini-embedding-2` | 最適合嵌入長字串，包括多語言與非結構化資料。支援文字、圖片、音訊、影片和 PDF 檔案的混合。 | 最多 3072 | 8192 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |
| `text-embedding-005` | 專精於英文與程式碼任務。 | 最多 768 | 2048 個 token | 英文 |
| `text-multilingual-embedding-002` | 專精於多語言任務。 | 最多 768 | 2048 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |

為了獲得優異的嵌入品質， `gemini-embedding-001` 是我們設計用以提供最高效能的大型模型。

## 語法

### curl

```bash
PROJECT_ID = PROJECT_ID
REGION = us-central1
MODEL_ID = MODEL_ID

curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${REGION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${REGION}/publishers/google/models/${MODEL_ID}:predict -d \
  '{
    "instances": [
      ...
    ],
    "parameters": {
      ...
    }
  }'
```

### Python

```python
PROJECT_ID = PROJECT_ID
REGION = us-central1
MODEL_ID = MODEL_ID

import vertexai
from vertexai.language_models import TextEmbeddingModel

vertexai.init(project=PROJECT_ID, location=REGION)

model = TextEmbeddingModel.from_pretrained(MODEL_ID)
embeddings = model.get_embeddings(...)
```

## 參數清單

| 最上層欄位 ||
|---|---|
| `instances` | 包含下列欄位的物件清單： - **`content`** - **`title`** （選填） - **`task_type`** （選填） |
| `parameters` | 包含下列欄位的物件： - **`autoTruncate`** （選填） - **`outputDimensionality`** （選填） |

| `instance` 欄位 ||
|---|---|
| `content` | `string` 您要為其產生嵌入的文字。 |
| `task_type` | 選填： `string` 用於傳達預期的下游應用程式，協助模型產生更好的嵌入。若留空，預設值為 `RETRIEVAL_QUERY`. - `RETRIEVAL_QUERY` - `RETRIEVAL_DOCUMENT` - `SEMANTIC_SIMILARITY` - `CLASSIFICATION` - `CLUSTERING` - `QUESTION_ANSWERING` - `FACT_VERIFICATION` - `CODE_RETRIEVAL_QUERY` 如需任務類型的詳細資訊，請參閱 [選擇嵌入任務類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt). |
| `title` | 選填： `string` 用於協助模型產生更好的嵌入。僅適用於 `task_type=RETRIEVAL_DOCUMENT`. |

#### `task_type`

下表說明 `task_type` 參數值及其使用案例：

| `task_type` | 說明 |
|---|---|
| `RETRIEVAL_QUERY` | 指定給定文字在搜尋或擷取情境中是查詢。文件端請使用 RETRIEVAL_DOCUMENT。 |
| `RETRIEVAL_DOCUMENT` | 指定給定文字在搜尋或擷取情境中是文件。 |
| `SEMANTIC_SIMILARITY` | 指定給定文字用於語意文字相似度（STS）。 |
| `CLASSIFICATION` | 指定該嵌入用於分類。 |
| `CLUSTERING` | 指定該嵌入用於叢集化。 |
| `QUESTION_ANSWERING` | 指定查詢嵌入用於回答問題。文件端請使用 RETRIEVAL_DOCUMENT。 |
| `FACT_VERIFICATION` | 指定查詢嵌入用於事實查核。文件端請使用 RETRIEVAL_DOCUMENT。 |
| `CODE_RETRIEVAL_QUERY` | 指定查詢嵌入用於 Java 與 Python 的程式碼擷取。文件端請使用 RETRIEVAL_DOCUMENT。 |

**擷取工作**:

查詢：使用 task_type=`RETRIEVAL_QUERY` 表示輸入文字是搜尋查詢。語料庫：使用 task_type=`RETRIEVAL_DOCUMENT` 表示輸入文字是正在搜尋之文件集合的一部分。

**相似度工作**:

語意相似度：使用 task_type= `SEMANTIC_SIMILARITY` 套用於兩段輸入文字，以評估其整體語意相似度。

> [!NOTE]
> **注意：** `SEMANTIC_SIMILARITY` 並非用於文件搜尋與資訊檢索等擷取用途。如要用於這些用途，請改用 `RETRIEVAL_DOCUMENT`, `RETRIEVAL_QUERY`, `QUESTION_ANSWERING`，以及 `FACT_VERIFICATION`.

| `parameters` 欄位 ||
|---|---|
| `autoTruncate` | 選填： `bool` 設為 true 時，輸入文字會被截斷。設為 false 時，若輸入文字超過模型支援的長度上限，就會傳回錯誤。預設值為 true。 |
| `outputDimensionality` | 選填： `int` 用於指定輸出嵌入大小。若設定，輸出嵌入將截斷為指定的大小。 |

### 請求主體

```json
{
  "instances": [
    {
      "task_type": "RETRIEVAL_DOCUMENT",
      "title": "document title",
      "content": "I would like embeddings for this text!"
    },
  ]
}
```

### 回應主體

```javascript
{
  "predictions": [
    {
      "embeddings": {
        "statistics": {
          "truncated": boolean,
          "token_count": integer
        },
        "values": [ number ]
      }
    }
  ]
}
```

| 回應元素 ||
|---|---|
| `predictions` | 具有下列欄位的物件清單： - **`embeddings`**：由輸入文字產生的結果。包含下列欄位： - **`values`** - **`statistics`** |

| `embeddings` 欄位 ||
|---|---|
| `values` | 一組 `float`s。 `values` 欄位包含指定輸入文字中語意內容的數值編碼（嵌入向量）。 |
| `statistics` | 從輸入文字計算出的統計資料。包含： - **`truncated`**：指出輸入文字是否因為超過模型允許的 token 數量上限而被截斷。- **`token_count`**：輸入文字的 token 數量。 |

#### 範例回應

```json
{
  "predictions": [
    {
      "embeddings": {
        "values": [
          0.0058424929156899452,
          0.011848051100969315,
          0.032247550785541534,
          -0.031829461455345154,
          -0.055369812995195389,
          ...
        ],
        "statistics": {
          "token_count": 4,
          "truncated": false
        }
      }
    }
  ]
}
```

## 範例

### 嵌入文字字串

下列範例說明如何取得文字字串的嵌入。

### REST


使用任何請求資料之前，請先完成下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers). .
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：您要為其產生嵌入的文字。 **限制：** 五段文字，每段最多 2,048 個 token，適用於所有模型，但 `textembedding-gecko@001`。下列項目的輸入 token 長度上限為 `textembedding-gecko@001` 為 3072。針對 `gemini-embedding-001`，每個請求只能包含單一輸入文字。如需更多資訊，請參閱 [文字嵌入限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#text-embedding-limits).
- <var class="edit" scope="AUTO_TRUNCATE" translate="no">AUTO_TRUNCATE</var>：如果設為 `false`，超過 token 限制的文字會導致請求失敗。預設值為 `true`.


HTTP 方法與網址：

```
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict
```


請求 JSON 主體：

```
{
  "instances": [
    { "content": "TEXT"}
  ],
  "parameters": { 
    "autoTruncate": AUTO_TRUNCATE 
  }
}
```

若要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，或使用 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)（其會自動將您登入 `gcloud` CLI）。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已使用使用者帳戶登入 `gcloud` CLI，方法是執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt).


將請求主體儲存在名為 `request.json`的檔案中，然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict" | Select-Object -Expand Content
```

您應會收到類似下列的 JSON 回應。請注意 `values` 已遭截斷以節省空間。

#### 回應

```
{
  "predictions": [
    {
      "embeddings": {
        "statistics": {
          "truncated": false,
          "token_count": 6
        },
        "values": [ ... ]
      }
    }
  ]
}
```

### Python


在嘗試這個範例前，請先按照下列連結中的 Python 設定操作說明： [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries).


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```python
from google import genai
from google.genai.types import EmbedContentConfig

client = genai.Client()
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=[
        "How do I get a driver's license/learner's permit?",
        "How long is my driver's license valid for?",
        "Driver's knowledge test study guide",
    ],
    config=EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",  # Optional
        output_dimensionality=3072,  # Optional
        title="Driver's License",  # Optional
    ),
)
print(response)
# Example response:
# embeddings=[ContentEmbedding(values=[-0.06302902102470398, 0.00928034819662571, 0.014716853387653828, -0.028747491538524628, ... ],
# statistics=ContentEmbeddingStatistics(truncated=False, token_count=13.0))]
# metadata=EmbedContentMetadata(billable_character_count=112)
```

### Go


在嘗試這個範例前，請先按照下列連結中的 Go 設定操作說明： [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries).


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```go
import (
	"context"
	"fmt"
	"io"

	aiplatform "cloud.google.com/go/aiplatform/apiv1"
	"cloud.google.com/go/aiplatform/apiv1/aiplatformpb"

	"google.golang.org/api/option"
	"google.golang.org/protobuf/types/known/structpb"
)

// embedTexts shows how embeddings are set for gemini-embedding-001 model
func embedTexts(w io.Writer, project, location string) error {
	// location := "us-central1"
	ctx := context.Background()

	apiEndpoint := fmt.Sprintf("%s-aiplatform.googleapis.com:443", location)
	dimensionality := 3072
	model := "gemini-embedding-001"
	texts := []string{"banana muffins? ", "banana bread? banana muffins?"}

	client, err := aiplatform.NewPredictionClient(ctx, option.WithEndpoint(apiEndpoint))
	if err != nil {
		return err
	}
	defer client.Close()

	endpoint := fmt.Sprintf("projects/%s/locations/%s/publishers/google/models/%s", project, location, model)
	allEmbeddings := make([][]float32, 0, len(texts))
	// gemini-embedding-001 takes 1 input at a time
	for _, text := range texts {
		instances := make([]*structpb.Value, 1)
		instances[0] = structpb.NewStructValue(&structpb.Struct{
			Fields: map[string]*structpb.Value{
				"content":   structpb.NewStringValue(text),
				"task_type": structpb.NewStringValue("QUESTION_ANSWERING"),
			},
		})

		params := structpb.NewStructValue(&structpb.Struct{
			Fields: map[string]*structpb.Value{
				"outputDimensionality": structpb.NewNumberValue(float64(dimensionality)),
			},
		})

		req := &aiplatformpb.PredictRequest{
			Endpoint:   endpoint,
			Instances:  instances,
			Parameters: params,
		}
		resp, err := client.Predict(ctx, req)
		if err != nil {
			return err
		}

		// Process the prediction for the single text
		// The response will contain one prediction because we sent one instance.
		if len(resp.Predictions) == 0 {
			return fmt.Errorf("no predictions returned for text \"%s\"", text)
		}

		prediction := resp.Predictions[0]
		embeddingValues := prediction.GetStructValue().Fields["embeddings"].GetStructValue().Fields["values"].GetListValue().Values

		currentEmbedding := make([]float32, len(embeddingValues))
		for j, value := range embeddingValues {
			currentEmbedding[j] = float32(value.GetNumberValue())
		}
		allEmbeddings = append(allEmbeddings, currentEmbedding)
	}

	if len(allEmbeddings) > 0 {
		fmt.Fprintf(w, "Dimensionality: %d. Embeddings length: %d", len(allEmbeddings[0]), len(allEmbeddings))
	} else {
		fmt.Fprintln(w, "No texts were processed.")
	}
	return nil
}
```

### Java


在嘗試這個範例前，請先按照下列連結中的 Java 設定操作說明： [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries).


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```java
import static java.util.stream.Collectors.toList;

import com.google.cloud.aiplatform.v1.EndpointName;
import com.google.cloud.aiplatform.v1.PredictRequest;
import com.google.cloud.aiplatform.v1.PredictResponse;
import com.google.cloud.aiplatform.v1.PredictionServiceClient;
import com.google.cloud.aiplatform.v1.PredictionServiceSettings;
import com.google.protobuf.Struct;
import com.google.protobuf.Value;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.OptionalInt;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class PredictTextEmbeddingsSample {
  public static void main(String[] args) throws IOException {
    // TODO(developer): Replace these variables before running the sample.
    // Details about text embedding request structure and supported models are available in:
    // https://cloud.google.com/vertex-ai/docs/generative-ai/embeddings/get-text-embeddings
    String endpoint = "us-central1-aiplatform.googleapis.com:443";
    String project = "YOUR_PROJECT_ID";
    String model = "gemini-embedding-001";
    predictTextEmbeddings(
        endpoint,
        project,
        model,
        List.of("banana bread?", "banana muffins?"),
        "QUESTION_ANSWERING",
        OptionalInt.of(3072));
  }

  // Gets text embeddings from a pretrained, foundational model.
  public static List<List<Float>> predictTextEmbeddings(
      String endpoint,
      String project,
      String model,
      List<String> texts,
      String task,
      OptionalInt outputDimensionality)
      throws IOException {
    PredictionServiceSettings settings =
        PredictionServiceSettings.newBuilder().setEndpoint(endpoint).build();
    Matcher matcher = Pattern.compile("^(?<Location>\\w+-\\w+)").matcher(endpoint);
    String location = matcher.matches() ? matcher.group("Location") : "us-central1";
    EndpointName endpointName =
        EndpointName.ofProjectLocationPublisherModelName(project, location, "google", model);

    List<List<Float>> floats = new ArrayList<>();
    // You can use this prediction service client for multiple requests.
    try (PredictionServiceClient client = PredictionServiceClient.create(settings)) {
      // gemini-embedding-001 takes one input at a time.
      for (int i = 0; i < texts.size(); i++) {
        PredictRequest.Builder request = 
            PredictRequest.newBuilder().setEndpoint(endpointName.toString());
        if (outputDimensionality.isPresent()) {
          request.setParameters(
              Value.newBuilder()
                  .setStructValue(
                      Struct.newBuilder()
                          .putFields(
                              "outputDimensionality", valueOf(outputDimensionality.getAsInt()))
                          .build()));
        }
        request.addInstances(
            Value.newBuilder()
                .setStructValue(
                    Struct.newBuilder()
                        .putFields("content", valueOf(texts.get(i)))
                        .putFields("task_type", valueOf(task))
                        .build()));
        PredictResponse response = client.predict(request.build());

        for (Value prediction : response.getPredictionsList()) {
          Value embeddings = prediction.getStructValue().getFieldsOrThrow("embeddings");
          Value values = embeddings.getStructValue().getFieldsOrThrow("values");
          floats.add(
              values.getListValue().getValuesList().stream()
                  .map(Value::getNumberValue)
                  .map(Double::floatValue)
                  .collect(toList()));
        }
      }
      return floats;
    }
  }

  private static Value valueOf(String s) {
    return Value.newBuilder().setStringValue(s).build();
  }

  private static Value valueOf(int n) {
    return Value.newBuilder().setNumberValue(n).build();
  }
}
```

### Node.js


在嘗試這個範例前，請先按照下列連結中的 Node.js 設定操作說明： [使用用戶端程式庫的 Agent Platform 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries).


如要向 Agent Platform 進行驗證，請設定 Application Default Credentials。詳情請參閱

[為本機開發環境設定驗證](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt).

```javascript
async function main(
  project,
  model = 'gemini-embedding-001',
  texts = 'banana bread?;banana muffins?',
  task = 'QUESTION_ANSWERING',
  dimensionality = 0,
  apiEndpoint = 'us-central1-aiplatform.googleapis.com'
) {
  const aiplatform = require('@google-cloud/aiplatform');
  const {PredictionServiceClient} = aiplatform.v1;
  const {helpers} = aiplatform; // helps construct protobuf.Value objects.
  const clientOptions = {apiEndpoint: apiEndpoint};
  const location = 'us-central1';
  const endpoint = `projects/${project}/locations/${location}/publishers/google/models/${model}`;

  async function callPredict() {
    const instances = texts
      .split(';')
      .map(e => helpers.toValue({content: e, task_type: task}));

    const client = new PredictionServiceClient(clientOptions);
    const parameters = helpers.toValue(
      dimensionality > 0 ? {outputDimensionality: parseInt(dimensionality)} : {}
    );
    const allEmbeddings = []
    // gemini-embedding-001 takes one input at a time.
    for (const instance of instances) {
      const request = {endpoint, instances: [instance], parameters};
      const [response] = await client.predict(request);
      const predictions = response.predictions;

      const embeddings = predictions.map(p => {
        const embeddingsProto = p.structValue.fields.embeddings;
        const valuesProto = embeddingsProto.structValue.fields.values;
        return valuesProto.listValue.values.map(v => v.numberValue);
      });

      allEmbeddings.push(embeddings[0])
    }


    console.log('Got embeddings: \n' + JSON.stringify(allEmbeddings));
  }

  callPredict();
}
```

<br />

## 支援的文字語言

所有文字嵌入模型都支援英文文字，並已針對英文文字進行評估。 `text-multilingual-embedding-002` 模型另外支援並已針對下列語言進行評估：

- **已評估的語言：** `Arabic (ar)`, `Bengali (bn)`, `English (en)`, `Spanish (es)`, `German (de)`, `Persian (fa)`, `Finnish (fi)`, `French (fr)`, `Hindi (hi)`, `Indonesian (id)`, `Japanese (ja)`, `Korean (ko)`, `Russian (ru)`, `Swahili (sw)`, `Telugu (te)`, `Thai (th)`, `Yoruba (yo)`, `Chinese (zh)`
- **支援的語言** : `Afrikaans`, `Albanian`, `Amharic`, `Arabic`, `Armenian`, `Azerbaijani`, `Basque`, `Belarusiasn`, `Bengali`, `Bulgarian`, `Burmese`, `Catalan`, `Cebuano`, `Chichewa`, `Chinese`, `Corsican`, `Czech`, `Danish`, `Dutch`, `English`, `Esperanto`, `Estonian`, `Filipino`, `Finnish`, `French`, `Galician`, `Georgian`, `German`, `Greek`, `Gujarati`, `Haitian Creole`, `Hausa`, `Hawaiian`, `Hebrew`, `Hindi`, `Hmong`, `Hungarian`, `Icelandic`, `Igbo`, `Indonesian`, `Irish`, `Italian`, `Japanese`, `Javanese`, `Kannada`, `Kazakh`, `Khmer`, `Korean`, `Kurdish`, `Kyrgyz`, `Lao`, `Latin`, `Latvian`, `Lithuanian`, `Luxembourgish`, `Macedonian`, `Malagasy`, `Malay`, `Malayalam`, `Maltese`, `Maori`, `Marathi`, `Mongolian`, `Nepali`, `Norwegian`, `Pashto`, `Persian`, `Polish`, `Portuguese`, `Punjabi`, `Romanian`, `Russian`, `Samoan`, `Scottish Gaelic`, `Serbian`, `Shona`, `Sindhi`, `Sinhala`, `Slovak`, `Slovenian`, `Somali`, `Sotho`, `Spanish`, `Sundanese`, `Swahili`, `Swedish`, `Tajik`, `Tamil`, `Telugu`, `Thai`, `Turkish`, `Ukrainian`, `Urdu`, `Uzbek`, `Vietnamese`, `Welsh`, `West Frisian`, `Xhosa`, `Yiddish`, `Yoruba`, `Zulu`.

`gemini-embedding-001` 模型支援下列語言：

`Arabic`, `Bengali`, `Bulgarian`, `Chinese (Simplified and Traditional)`, `Croatian`, `Czech`, `Danish`, `Dutch`, `English`, `Estonian`, `Finnish`, `French`, `German`, `Greek`, `Hebrew`, `Hindi`, `Hungarian`, `Indonesian`, `Italian`, `Japanese`, `Korean`, `Latvian`, `Lithuanian`, `Norwegian`, `Polish`, `Portuguese`, `Romanian`, `Russian`, `Serbian`, `Slovak`, `Slovenian`, `Spanish`, `Swahili`, `Swedish`, `Thai`, `Turkish`, `Ukrainian`, `Vietnamese`, `Afrikaans`, `Amharic`, `Assamese`, `Azerbaijani`, `Belarusian`, `Bosnian`, `Catalan`, `Cebuano`, `Corsican`, `Welsh`, `Dhivehi`, `Esperanto`, `Basque`, `Persian`, `Filipino (Tagalog)`, `Frisian`, `Irish`, `Scots Gaelic`, `Galician`, `Gujarati`, `Hausa`, `Hawaiian`, `Hmong`, `Haitian Creole`, `Armenian`, `Igbo`, `Icelandic`, `Javanese`, `Georgian`, `Kazakh`, `Khmer`, `Kannada`, `Krio`, `Kurdish`, `Kyrgyz`, `Latin`, `Luxembourgish`, `Lao`, `Malagasy`, `Maori`, `Macedonian`, `Malayalam`, `Mongolian`, `Meiteilon (Manipuri)`, `Marathi`, `Malay`, `Maltese`, `Myanmar (Burmese)`, `Nepali`, `Nyanja (Chichewa)`, `Odia (Oriya)`, `Punjabi`, `Pashto`, `Sindhi`, `Sinhala (Sinhalese)`, `Samoan`, `Shona`, `Somali`, `Albanian`, `Sesotho`, `Sundanese`, `Tamil`, `Telugu`, `Tajik`, `Uyghur`, `Urdu`, `Uzbek`, `Xhosa`, `Yiddish`, `Yoruba`, `Zulu`.

## 模型版本

如要使用目前的穩定模型，請指定模型版本號碼，例如 `gemini-embedding-001`。不建議指定未含版本號的模型，因為它只是指向另一個模型的舊式指標，並不穩定。

詳情請參閱 [模型版本與生命週期](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt).

## 後續步驟

如需詳細說明文件，請參閱下列內容：

- [文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)