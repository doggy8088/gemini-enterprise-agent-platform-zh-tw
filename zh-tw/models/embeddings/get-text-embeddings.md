---
title: "取得文字嵌入"
original_title: "Get Text Embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings"
lastmod: "2026-11-20T00:24:58+00:00"
---

[影片](https://www.youtube.com/watch?v=vlcQV4j2kTo)

本文件說明如何使用 Gemini Enterprise Agent Platform [Text embeddings API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api) 建立文字嵌入。

Gemini Enterprise Agent Platform 文字嵌入 API 使用密集向量表示法：例如 [gemini-embedding-001](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt#supported-models) 使用 3072 維向量。密集向量嵌入模型使用與大型語言模型類似的深度學習方法。稀疏向量往往直接將文字對應到數字，密集向量則不同，其設計目的是更能呈現一段文字的意義。在生成式 AI 中使用密集向量嵌入的好處是，您不必搜尋直接的文字或語法相符項目，而是能更有效地搜尋與查詢意義相符的段落，即使這些段落使用的措辭並不相同。

這些向量已經過正規化，因此您可以使用餘弦相似度、內積或歐幾里得距離，得到相同的相似度排名。

- 如需進一步瞭解嵌入，請參閱[嵌入 API 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings.md.txt)。
- 如需瞭解文字嵌入模型，請參閱 [Text embeddings](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings.md.txt)。
- 如需每個嵌入模型支援哪些語言的資訊，請參閱[支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages)。

> [!NOTE]
> 如需取得文字嵌入的範例，
> 請在下列任一環境中執行「Getting Started with Text Embeddings + Vector Search」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro-textemb-vectorsearch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fembeddings%2Fintro-textemb-vectorsearch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/embeddings/intro-textemb-vectorsearch.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/embeddings/intro-textemb-vectorsearch.ipynb)

## 開始之前

1. 為您的嵌入工作[選擇工作類型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types.md.txt)。

<br />

### API 限制

每個請求最多可包含 250 段輸入文字。此 API 的輸入 token 上限為 20,000。超過此上限的輸入會導致 400 錯誤。每段個別輸入文字還進一步限制為 2048 個 token；任何超出部分都會被無聲截斷。您也可以將 `autoTruncate` 設為 `false`，停用無聲截斷。

如需更多資訊，請參閱 [Text embedding limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#text-embedding-limits)。

## 為一段文字取得文字嵌入

您可以使用 Agent Platform API 或 Agent Platform SDK for Python，為一段文字取得文字嵌入。

### 選擇嵌入維度

所有模型預設都會產生完整長度的嵌入向量。對 `gemini-embedding-001` 而言，這個向量有 3072 個維度，其他模型則產生 768 維向量。不過，透過使用 `output_dimensionality` 參數，使用者可以控制輸出嵌入向量的大小。選擇較小的輸出維度可以節省儲存空間，並提高下游應用程式的運算效率，同時在品質上的犧牲很小。

下列範例使用 `gemini-embedding-001` 模型。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需更多資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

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

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需更多資訊，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"

    	"google.golang.org/genai"
    )

    // generateEmbedContentWithText shows how to embed content with text.
    func generateEmbedContentWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	outputDimensionality := int32(3072)
    	config := &genai.EmbedContentConfig{
    		TaskType:             "RETRIEVAL_DOCUMENT",  //optional
    		Title:                "Driver's License",    //optional
    		OutputDimensionality: &outputDimensionality, //optional
    	}

    	contents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{
    					Text: "How do I get a driver's license/learner's permit?",
    				},
    				{
    					Text: "How long is my driver's license valid for?",
    				},
    				{
    					Text: "Driver's knowledge test study guide",
    				},
    			},
    			Role: genai.RoleUser,
    		},
    	}

    	modelName := "gemini-embedding-001"
    	resp, err := client.Models.EmbedContent(ctx, modelName, contents, config)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	fmt.Fprintln(w, resp)

    	// Example response:
    	// embeddings=[ContentEmbedding(values=[-0.06302902102470398, 0.00928034819662571, 0.014716853387653828, -0.028747491538524628, ... ],
    	// statistics=ContentEmbeddingStatistics(truncated=False, token_count=13.0))]
    	// metadata=EmbedContentMetadata(billable_character_count=112)

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需更多資訊，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;

    async function generateEmbeddingsForRetrieval(
      projectId = GOOGLE_CLOUD_PROJECT
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
      });

      const prompt = [
        "How do I get a driver's license/learner's permit?",
        "How long is my driver's license valid for?",
        "Driver's knowledge test study guide",
      ];

      const response = await client.models.embedContent({
        model: 'gemini-embedding-001',
        contents: prompt,
        config: {
          taskType: 'RETRIEVAL_DOCUMENT', // Optional
          outputDimensionality: 3072, // Optional
          title: "Driver's License", // Optional
        },
      });

      console.log(response);

      // Example response:
      //  embeddings=[ContentEmbedding(values=[-0.06302902102470398, 0.00928034819662571, 0.014716853387653828, -0.028747491538524628, ... ],
      //  statistics=ContentEmbeddingStatistics(truncated=False, token_count=13.0))]
      //  metadata=EmbedContentMetadata(billable_character_count=112)

      return response;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如需更多資訊，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.EmbedContentConfig;
    import com.google.genai.types.EmbedContentResponse;
    import java.util.List;

    public class EmbeddingsDocRetrievalWithTxt {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-embedding-001";
        embedContent(modelId);
      }

      // Shows how to embed content with text.
      public static EmbedContentResponse embedContent(String modelId) {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client = Client.builder().location("global").vertexAI(true).build()) {

          EmbedContentResponse response =
              client.models.embedContent(
                  modelId,
                  List.of(
                      "How do I get a driver's license/learner's permit?",
                      "How long is my driver's license valid for?",
                      "Driver's knowledge test study guide"),
                  EmbedContentConfig.builder()
                      .taskType("RETRIEVAL_DOCUMENT")
                      .outputDimensionality(3072)
                      .title("Driver's License")
                      .build());

          System.out.println(response);
          // Example response:
          // embeddings=Optional[[ContentEmbedding{values=Optional[[-0.035855383, 0.008127963, ... ]]
          // statistics=Optional[ContentEmbeddingStatistics{truncated=Optional[false],
          // tokenCount=Optional[11.0]}]}]],
          // metadata=Optional[EmbedContentMetadata{billableCharacterCount=Optional[153]}]}
          return response;
        }
      }
    }

### REST


在使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- <var class="edit" scope="TEXT" translate="no">TEXT</var>：您想要為其產生嵌入的文字。**限制：** 除 `textembedding-gecko@001` 之外的所有模型，每段文字最多 2,048 個 token，最多五段文字。`textembedding-gecko@001` 的輸入 token 長度上限為 3072。對 `gemini-embedding-001` 而言，每個請求只能包含一段輸入文字。如需更多資訊，請參閱 [Text embedding limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt#text-embedding-limits)。
- <var class="edit" scope="AUTO_TRUNCATE" translate="no">AUTO_TRUNCATE</var>：若設為 `false`，超過 token 上限的文字會導致請求失敗。預設值為 `true`。


HTTP 方法與 URL：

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

若要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) 以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，並執行下列指令：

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

您應該會收到類似下列的 JSON 回應。請注意，為了節省空間，`values` 已被截斷。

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

#### curl 指令範例

```json
MODEL_ID="gemini-embedding-001"
PROJECT_ID=PROJECT_ID

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/${MODEL_ID}:predict -d \
$'{
  "instances": [
    { "content": "What is life?"}
  ],
}'
```

<br />

## 支援的模型

下表列出可用的 Google 文字嵌入模型。

### Google 模型

您可以使用下列模型取得文字嵌入：

| 模型名稱 | 說明 | 輸出維度 | 序列長度上限 | 支援的文字語言 |
|---|---|---|---|---|
| `gemini-embedding-001` | 在英文、多語言與程式碼工作上皆有最先進的效能。它整合了先前專門化的模型，例如 `text-embedding-005` 與 `text-multilingual-embedding-002`，並在各自的領域中達到更好的效能。如需更多詳情，請參閱我們的 [Tech Report](https://deepmind.google/research/publications/157741/)。 | 最多 3072 | 2048 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |
| `gemini-embedding-2` | 最適合嵌入長字串，包括多語言與非結構化資料。支援文字、圖片、音訊、影片與 PDF 檔案的混合內容。 | 最多 3072 | 8192 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |
| `text-embedding-005` | 專精於英文與程式碼工作。 | 最多 768 | 2048 個 token | 英文 |
| `text-multilingual-embedding-002` | 專精於多語言工作。 | 最多 768 | 2048 個 token | [支援的文字語言](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api.md.txt#supported_text_languages) |

若追求卓越的嵌入品質，`gemini-embedding-001` 是我們的大型模型，設計目的是提供最高的效能。

## 將嵌入加入向量資料庫

產生嵌入之後，您可以將嵌入加入向量資料庫，例如 Vector Search。這能實現低延遲擷取，而且隨著您的資料規模增長，這一點至關重要。

如需進一步瞭解 Vector Search，請參閱 [Vector Search 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview)。

## 後續步驟

- 如需進一步瞭解速率限制，請參閱 [Agent Platform 配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas)。
- 如需為嵌入取得批次預測，請參閱[取得批次文字嵌入推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings)
  - 如需進一步瞭解多模態嵌入，請參閱[取得多模態嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings)
- 如需微調嵌入，請參閱[微調文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/embeddings.md.txt)
- 如需進一步瞭解 `text-embedding-005` 與 `text-multilingual-embedding-002` 背後的研究，請參閱研究論文 [Gecko: Versatile Text Embeddings Distilled from Large Language Models](https://arxiv.org/abs/2403.20327)。