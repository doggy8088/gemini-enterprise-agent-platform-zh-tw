---
title: "文件理解"
original_title: "Document Understanding"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/document-understanding"
lastmod: "2026-12-04T06:08:50+00:00"
---

> [!NOTE]
> 如要查看文件理解的範例，
> 請在下列其中一個環境中執行
> 「Document Processing with Gemini」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/document-processing/document_processing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fuse-cases%2Fdocument-processing%2Fdocument_processing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/use-cases/document-processing/document_processing.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/document-processing/document_processing.ipynb)

您可以將文件 (PDF 與 TXT 檔案) 加入 Gemini 請求中，
執行需要理解所含文件內容的工作。
本頁說明如何使用 Google Cloud 主控台與 Agent Platform API，
在 Gemini Enterprise Agent Platform 中將 PDF 加入您對 Gemini 的請求。

## 支援的模型

下表列出支援文件理解的模型：

| 模型 | 媒體詳細資訊 | MIME 類型 |
|---|---|---|
| - [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview - [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt) - [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview | - 透過 API 或 Cloud Storage 匯入的每個檔案大小上限：50 MB - 透過主控台直接上傳的每個檔案大小上限：7 MB | - `text/plain` |
| - [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) - [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) | - 每個提示詞的檔案數量上限：依 128k token 上下文窗口的支援上限 - 每個檔案的頁數上限：依 128k token 上下文窗口的支援上限 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) | - `application/pdf` - `text/plain` |
| - [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber) - [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt) - [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt) - [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber) - [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt) | - 每個提示詞的檔案數量上限：3,000 份文件 (與圖片共用；加入純文字時檔案總數最多 6,500 個) - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限 (GenerateContent API)：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) - 預設解析度 tokens：560 - 掃描 PDF 的 OCR：預設不使用 | - `application/pdf` - `text/plain` - `application/msword` - `application/vnd.openxmlformats-officedocument.wordprocessingml.document` - `application/vnd.openxmlformats-officedocument.wordprocessingml.template` - `application/vnd.oasis.opendocument.text` - `application/vnd.ms-powerpoint` - `application/vnd.openxmlformats-officedocument.presentationml.presentation` - `application/vnd.oasis.opendocument.presentation` - `application/vnd.ms-excel` - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` - `application/vnd.oasis.opendocument.spreadsheet` |
| - [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber) - [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt) - [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt) - [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt) - [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt) - [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt) - [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt) - [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt) - [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview - [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt) - [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview | - 每個提示詞的檔案數量上限：3,000 個 PDF (與圖片共用；加入純文字時檔案總數最多 6,500 個) - 每個檔案的頁數上限：3,000 - 內嵌部分大小上限 (GenerateContent API)：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) - 預設解析度 tokens：560 - 掃描 PDF 的 OCR：預設不使用 | - `application/pdf` - `text/plain` |
| - [Gemini 3.8 Live](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live.md.txt) |   | - `text/plain` |
| - [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) - [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) | - 每個提示詞的檔案數量上限：依 65,536 token 上下文窗口的支援上限 - 每個檔案的頁數上限：依 65,536 token 上下文窗口的支援上限 - 內嵌部分大小上限：256 MB - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt) - [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt) | - 每個提示詞的檔案數量上限：3,000 個 PDF (與圖片共用；加入純文字時檔案總數最多 6,500 個) - 每個檔案的頁數上限：3,000 (未遷移端點為 1,000) - 內嵌部分大小上限：256 MB (未遷移端點的 PDF 為 50 MiB、純文字為 7 MiB) - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB (未遷移端點的 PDF 為 50 MiB、純文字為 7 MiB) - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB (未遷移端點的純文字為 7 MiB) - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt) | - 每個提示詞的檔案數量上限：3,000 個 PDF (與圖片共用；加入純文字時檔案總數最多 6,500 個) - 每個檔案的頁數上限：1,000 - 內嵌部分大小上限：256 MB (未遷移端點的 PDF 為 50 MiB、純文字為 7 MiB) - 來自 Cloud Storage 的每個檔案大小上限：2 GiB 減 500 KiB (未遷移端點的 PDF 為 50 MiB、純文字為 7 MiB) - 來自公開 HTTP 或 HTTPS URL 的每個檔案大小上限：15 MiB (未遷移端點的純文字為 7 MiB) - 在主控台直接本機上傳的每個檔案大小上限：7 MiB 內嵌 (最多 50 MiB 暫存至 Cloud Storage) - 在主控台透過 Google Drive 匯入的每個檔案大小上限：7 MB (總計 10 MB) | - `application/pdf` - `text/plain` |
| - [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt) | - 每個提示詞的檔案數量上限：3 - 每個檔案的頁數上限：3 - 透過 API 或 Cloud Storage 匯入的每個檔案大小上限：50 MB(application/pdf) 或 7 MB(text/plain) - 透過主控台直接上傳的每個檔案大小上限：7 MB | - `application/pdf` - `text/plain` |

^1^這是專案所有請求中，來自文件輸入的 TPM 上限。
其他模態也請使用 TPM 上限。

配額指標為
`generate_content_document_input_per_base_model_id_and_resolution`。

如需 Gemini 模型支援的語言清單，請參閱模型資訊
[Google 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt)。如要
瞭解如何設計多模態提示詞，請參閱
[設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts.md.txt)。
如果您想直接從行動與
Web 應用程式使用 Gemini，請參閱適用於
Swift、Android、Web、Flutter 與 Unity 應用程式的
[Firebase AI Logic 用戶端 SDK](https://firebase.google.com/docs/ai-logic)。

## API 端點與上下文窗口限制

標準的 Gemini 3 及後續模型，在 `generateContent` 與 [Interactions API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions.md.txt) 上，每個請求最多接受圖片與 PDF 合計 3,000 個、音訊檔案 1,000 個，或影片 10 個 (加入純文字檔案時，多模態檔案合計最多 6,500 個)。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 則強制套用舊版的檔案大小、PDF 頁數 (1,000) 以及 HTTP 或 HTTPS URL 數量限制。實際的請求限制也取決於 API 端點、檔案來源與上下文窗口：

- **Interactions API 對 Cloud Storage 檔案的 URI 限制**：[Interactions API 請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/interactions/developer-guide.md.txt#access-storage-files) 在每個模型互動請求中最多支援 100 個不同的 Cloud Storage (`gs://`) URI，包括透過 `previous_interaction_id` 從先前對話輪次延續而來的 URI。`generateContent` 請求支援的 `gs://` URI 數量以模型項目上限為準。
- **檔案來源、內嵌部分與請求酬載限制**：從 Cloud Storage 參照的個別檔案不得超過 2 GiB 減 500 KiB，從公開 HTTP 或 HTTPS URL 參照的檔案不得超過 15 MiB。在 `generateContent` 與 `streamGenerateContent` 上，標準的 Gemini 3 及後續模型中，每個內嵌附件 (`inline_data`) 不得超過 256 MB，壓縮後的 HTTP 或 gRPC 請求酬載總計不得超過 500 MiB (base64 編碼會增加約 33% 的大小開銷)。在 Interactions API 上，同步或串流請求壓縮後的 HTTP 請求酬載不得超過 256 MiB；當 `service_tier` 設為 `deferred` 時 (這需要 `background` 與 `store` 皆為 `true`)，未壓縮的請求不得超過 9.75 MiB。
- **上下文窗口**：請求中所有多模態輸入與文字的 token 總數不得超過模型的輸入 token 上限 (標準的 Gemini 3 及後續模型為 1,048,576 個 tokens)。

## 在請求中加入文件

下列程式碼範例說明如何在提示詞請求中加入 PDF。
這個 PDF 範例適用於所有 Gemini 多模態模型。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    model_id = "gemini-3.8-flash"

    prompt = """
    You are a highly skilled document summarization specialist.
    Your task is to provide a concise executive summary of no more than 300 words.
    Please summarize the given document for a general audience.
    """

    pdf_file = Part.from_uri(
        file_uri="gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
        mime_type="application/pdf",
    )

    response = client.models.generate_content(
        model=model_id,
        contents=[pdf_file, prompt],
    )

    print(response.text)
    # Example response:
    # Here is a summary of the document in 300 words.
    #
    # The paper introduces the Transformer, a novel neural network architecture for
    # sequence transduction tasks like machine translation. Unlike existing models that rely on recurrent or
    # convolutional layers, the Transformer is based entirely on attention mechanisms.
    # ...

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要瞭解詳情，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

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

    // generateTextWithPDF shows how to generate text using a PDF file input.
    func generateTextWithPDF(w io.Writer) error {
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
    			{Text: `You are a highly skilled document summarization specialist.
    	Your task is to provide a concise executive summary of no more than 300 words.
    	Please summarize the given document for a general audience.`},
    			{FileData: &genai.FileData{
    				FileURI:  "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
    				MIMEType: "application/pdf",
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
    	// "Attention Is All You Need" introduces the Transformer,
    	// a groundbreaking neural network architecture designed for...
    	// ...

    	return nil
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要瞭解詳情，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.Part;

    public class TextGenerationWithPdf {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        generateContent(modelId);
      }

      // Generates text with PDF file input
      public static String generateContent(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          String prompt =
              "You are a highly skilled document summarization specialist.\n"
                  + " Your task is to provide a concise executive summary of no more than 300 words.\n"
                  + " Please summarize the given document for a general audience";

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  Content.fromParts(
                      Part.fromUri(
                          "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
                          "application/pdf"),
                      Part.fromText(prompt)),
                  null);

          System.out.print(response.text());
          // Example response:
          // The document introduces the Transformer, a novel neural network architecture designed for
          // sequence transduction tasks, such as machine translation. Unlike previous dominant models
          // that rely on complex recurrent or convolutional neural networks, the Transformer proposes a
          // simpler, more parallelizable design based *solely* on attention mechanisms, entirely
          // dispensing with recurrence and convolutions...

          return response.text();
        }
      }
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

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
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function generateText(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const prompt = `You are a highly skilled document summarization specialist.
        Your task is to provide a concise executive summary of no more than 300 words.
        Please summarize the given document for a general audience.`;

      const pdfFile = {
        fileData: {
          fileUri: 'gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf',
          mimeType: 'application/pdf',
        },
      };

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: [pdfFile, prompt],
      });

      console.log(response.text);

      // Example response:
      //  Here is a summary of the document in 300 words.
      //  The paper introduces the Transformer, a novel neural network architecture for
      //  sequence transduction tasks like machine translation. Unlike existing models that rely on recurrent or
      //  convolutional layers, the Transformer is based entirely on attention mechanisms.
      //  ...

      return response.text;
    }

### C#

瞭解如何安裝或更新 [C#](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要瞭解詳情，請參閱
[SDK 參考文件](https://github.com/googleapis/dotnet-genai).


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    using Google.GenAI;
    using Google.GenAI.Types;
    using System;
    using System.Collections.Generic;
    using System.Threading.Tasks;

    public class TextGenWithPdf
    {
        public async Task<string> GenerateContent(
            string projectId = "your-project-id",
            string location = "global",
            string model = "gemini-2.5-flash")
        {
            await using var client = new Client(
                project: projectId,
                location: location,
                vertexAI: true,
                httpOptions: new HttpOptions { ApiVersion = "v1" });

            string prompt = @"
                You are a highly skilled document summarization specialist.
                Your task is to provide a concise executive summary of no more than 300 words.
                Please summarize the given document for a general audience.";

            var contents = new List<Content>
            {
                new Content
                {
                    Role = "user",
                    Parts = new List<Part>
                    {
                        new Part
                        {
                            FileData = new FileData
                            {
                                FileUri = "gs://cloud-samples-data/generative-ai/pdf/1706.03762v7.pdf",
                                MimeType = "application/pdf",
                            }
                        },
                        new Part { Text = prompt }
                    }
                }
            };

            GenerateContentResponse response = await client.Models.GenerateContentAsync(model: model, contents: contents);

            string responseText = response.Candidates[0].Content.Parts[0].Text;
            Console.WriteLine(responseText);
            // Example response:
            // This paper introduces the Transformer, a novel neural network architecture designed
            // for processing sequences, such as those found in language translation. Traditionally,
            // such tasks have relied on complex recurrent or convolutional neural networks...
            return responseText;
        }
    }

### REST


設定好環境之後，您可以使用 REST 測試文字提示詞。
下列範例會將請求傳送至發布者模型端點。


使用任何請求資料之前，
請先進行下列替換：

- `PROJECT_ID`：您的 [專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。.
- `FILE_URI`：要加入提示詞的檔案 URI 或 URL。可接受的值包括下列各項：
  - **Cloud Storage 值區 URI：** 該物件必須可公開讀取，或位於傳送請求的同一個 Google Cloud 專案中。
  - **HTTP URL：** 檔案 URL 必須可公開讀取，且每個檔案不得超過 15 MiB。標準的 Gemini 3 及後續模型每個請求最多接受圖片與 PDF 合計 3,000 個、音訊檔案 1,000 個，或影片 10 個 (加入純文字檔案時，檔案總數最多 6,500 個)。未遷移的 Gemini 2.5 端點與 `gemini-3.1-pro-preview-customtools` 將 HTTP 或 HTTPS URL 限制為每個請求 10 張圖片、1 個音訊檔案或 1 個影片。
  - **YouTube 影片 URL：**該 YouTube 影片必須為您用來登入 Google Cloud 主控台的帳戶所擁有，或為公開影片。每個請求僅支援一個 YouTube 影片 URL。

  指定 `fileURI` 時，您也必須指定檔案的媒體類型
  (`mimeType`)。如果已啟用 VPC Service Controls，則不支援為 `fileURI` 指定媒體檔案
  URL。


  如果您在 Cloud Storage 中沒有 PDF 檔案，可以使用下列
  公開可用的檔案：
  `gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf`，其 mime 類型為
  `application/pdf`。如要查看這個 PDF，請
  [開啟範例 PDF](https://storage.googleapis.com/cloud-samples-data/generative-ai/pdf/2403.05530.pdf)
  檔案。
- `MIME_TYPE`：在 `data` 或 `fileUri` 欄位中指定之檔案的媒體類型。可接受的值包括下列各項：**點擊展開 MIME 類型**
  - `application/pdf`
  - `audio/mpeg`
  - `audio/mp3`
  - `audio/wav`
  - `image/png`
  - `image/jpeg`
  - `image/webp`
  - `text/plain`
  - `video/mov`
  - `video/mpeg`
  - `video/mp4`
  - `video/mpg`
  - `video/avi`
  - `video/wmv`
  - `video/mpegps`
  - `video/flv`
- `TEXT`：要加入提示詞的文字指令。例如 `You are a very professional document summarization specialist. Please summarize the given
  document.`

如要傳送請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
這個檔案：

```
cat > request.json << 'EOF'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
EOF
```


然後執行下列指令，傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
這個檔案：

```
@'
{
  "contents": {
    "role": "USER",
    "parts": [
      {
        "fileData": {
          "fileUri": "FILE_URI",
          "mimeType": "MIME_TYPE"
        }
      },
      {
        "text": "TEXT"
      }
    ]
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


然後執行下列指令，傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應。

#### 回應

```
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "text": "This report presents Gemini 2.0 Pro.\n"
          }
        ]
      },
      "finishReason": "STOP",
      "safetyRatings": [
        {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.13273923,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.08819004
        },
        {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.1046602,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.0996453
        },
        {
          "category": "HARM_CATEGORY_HARASSMENT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.15987214,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.098946586
        },
        {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "probability": "NEGLIGIBLE",
          "probabilityScore": 0.056966383,
          "severity": "HARM_SEVERITY_NEGLIGIBLE",
          "severityScore": 0.075721376
        }
      ]
    }
  ],
  "usageMetadata": {
    "promptTokenCount": 19882,
    "candidatesTokenCount": 336,
    "totalTokenCount": 20218
  }
}
```
請注意此範例 URL 的下列事項：

- 使用 [`generateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/generateContent.md.txt) 方法，要求在回應完整產生後才傳回。如要降低人類使用者感受到的延遲，請使用 [`streamGenerateContent`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.publishers.models/streamGenerateContent.md.txt) 方法，在回應產生時即時串流傳送。
- 多模態模型 ID 位於 URL 末尾、方法之前 (例如 `gemini-3.5-flash`)。這個範例可能也支援其他模型。
- 當您使用區域 API 端點時 (例如 `us-central1`)，端點 URL 中的區域決定了請求的處理位置。資源路徑中任何衝突的位置都會被忽略。

### Console

如要使用 Google Cloud 主控台傳送多模態提示詞，請按照下列步驟操作：

<br />

1. 在 Google Cloud 主控台的 Agent Platform 區段中，前往
   **Agent Studio** 頁面。

   [前往 Agent Studio](https://console.cloud.google.com/agent-platform/generative/multimodal)
2. 點擊 **Create prompt**。

3. 選用：設定模型與參數：

   - **Model**：選取模型。
4. 選用：如要設定進階參數，請點擊 **Advanced**，然後
   按照下列方式設定：

   #### 點擊展開進階設定

   - **Top-K**：使用滑桿或文字框輸入 top-K 的值。

     Top-K 會改變模型選取輸出 tokens 的方式。top-K 為 `1` 表示下一個選取的 token 是模型詞彙表中機率最高的 token (也稱為貪婪解碼)，而 top-K 為 `3` 表示下一個 token 會使用 temperature，從三個機率最高的 tokens 中選出。

     在每個 token 選取步驟中，會對機率最高的 top-K 個 tokens
     進行取樣。然後再根據 top-P 進一步篩選 tokens，
     最終的 token 則使用 temperature 取樣選出。

     指定較低的值可獲得隨機性較低的回應，指定較高的值則可獲得隨機性較高的
     回應。
   - **Top-P**：使用滑桿或文字框輸入 top-P 的值。tokens 會依機率由最高到最低選取，直到其機率總和等於 top-P 的值為止。如要獲得變異最小的結果，請將 top-P 設為 `0`。
   - **Max responses**：使用滑桿或文字框輸入要產生的回應數量。
   - **Streaming responses**：啟用後可在回應產生時即時顯示。
   - **Safety filter threshold**：選取您可能看到有害回應的可能性門檻。
   - **Enable Grounding**：多模態提示詞不支援接地。
   - **Region**：選取您想使用的區域。
   - **Temperature**：使用滑桿或文字框輸入 temperature 的值。

     <br />

     ```console
         
     The temperature is used for sampling during response generation, which occurs when `topP`
     and `topK` are applied. Temperature controls the degree of randomness in token selection.
     Lower temperatures are good for prompts that require a less open-ended or creative response, while
     higher temperatures can lead to more diverse or creative results. A temperature of `0`
     means that the highest probability tokens are always selected. In this case, responses for a given
     prompt are mostly deterministic, but a small amount of variation is still possible.


     If the model returns a response that's too generic, too short, or the model gives a fallback
     response, try increasing the temperature. If the model enters infinite generation, increasing the
     temperature to at least `0.1` may lead to improved results.
      `1.0` is the
     recommended starting value for temperature.
     </li>
       <li>**Output token limit**: Use the slider or textbox to enter a value for
         the max output limit.

         
     Maximum number of tokens that can be generated in the response. A token is
     approximately four characters. 100 tokens correspond to roughly 60-80 words.


     Specify a lower value for shorter responses and a higher value for potentially longer
     responses.

     </li>
       <li>**Add stop sequence**: Optional. Enter a stop sequence, which is a
         series of characters that includes spaces. If the model encounters a
         stop sequence, the response generation stops. The stop sequence isn't
         included in the response, and you can add up to five stop sequences.</li>
     </ul>
     ```


   <br />

5. 點擊 **Insert Media**，然後為您的檔案選取來源。

   ### 上傳

   選取您想上傳的檔案，然後點擊 **Open**。

   ### 透過 URL

   輸入您想使用的檔案 URL，然後點擊 **Insert**。

   ### Cloud Storage

   選取值區，然後從該值區中選取您想匯入的檔案，
   再點擊 **Select**。

   ### Google Drive

   1. 第一次選取這個選項時，請選擇帳戶並同意 Agent Studio 存取您的帳戶。您可以上傳多個檔案，總大小最多 10 MB。單一檔案不得超過 7 MB。
   2. 點擊您想加入的檔案。
   3. 點擊 **Select**。

      檔案縮圖會顯示在 **Prompt** 窗格中。tokens
      總數也會顯示。如果您的提示詞資料超過
      [token 上限](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models.md.txt#gemini-models)，
      tokens 會被截斷，且不會納入資料處理。
6. 在 **Prompt** 窗格中輸入您的文字提示詞。

7. 選用：如要查看 **Token ID to text** 與 **Token IDs**，請點擊
   **Prompt** 窗格中的 **tokens count**。

   > [!NOTE]
   > **注意：** 不支援媒體 tokens。

8. 點擊 **Submit**。

9. 選用：如要將提示詞儲存至 **My prompts**，請點擊 **Save**。

10. 選用：如要取得提示詞的 Python 程式碼或 curl 指令，請點擊
    **Build with code \> Get code**。


<br />

## 設定選用的模型參數

每個模型都有一組可設定的選用參數。如需詳細資訊，請參閱
[內容產生參數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/content-generation-parameters.md.txt)。

## 文件 token 化

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

使用 Gemini 3 模型時，文件 token 化採用可變
序列長度，取代先前模型使用的 Pan and Scan 方法，
以獲得更好的品質與更低的延遲。

您可以為 PDF 輸入指定媒體解析度，這會影響
文件的 token 化方式，以及每份文件使用的 tokens 數量。
您可以在 `generationConfig` 中設定 `media_resolution`，套用到請求中的所有媒體，
也可以為個別媒體部分設定，這將覆寫
頂層設定。

Gemini 3 模型提供下列解析度：

- `MEDIA_RESOLUTION_HIGH`：PDF 為 1120 個 tokens
- `MEDIA_RESOLUTION_MEDIUM`：PDF 為 560 個 tokens
- `MEDIA_RESOLUTION_LOW`：PDF 每頁 280 個 tokens
- `MEDIA_RESOLUTION_UNSPECIFIED`：PDF 為 560 個 tokens (預設)

下列程式碼範例示範如何調整 `media_resolution`：

#### GenerateContent API

```python
from google import genai
from google.genai import types

client = genai.Client()

response = client.models.generate_content(
  model="gemini-3.1-pro-preview",
  contents=[
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
              mime_type="image/jpeg",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_HIGH
          ),
      ),
      types.Part(
          file_data=types.FileData(
              file_uri="gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
              mime_type="video/mp4",
          ),
          media_resolution=types.PartMediaResolution(
              level=types.PartMediaResolutionLevel.MEDIA_RESOLUTION_LOW
          ),
      ),
      "When does the image appear in the video? What is the context?",
  ],
)
print(response.text)
```

#### Interactions API

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {
            "type": "image",
            "uri": "gs://cloud-samples-data/generative-ai/image/a-man-and-a-dog.png",
            "mime_type": "image/png",
            "resolution": "high",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "video",
            "uri": "gs://cloud-samples-data/generative-ai/video/behind_the_scenes_pixel.mp4",
            "mime_type": "video/mp4",
            "resolution": "low",  # Options: "low", "medium", "high", "ultra_high"
        },
        {
            "type": "text",
            "text": "When does the image appear in the video? What is the context?",
        },
    ],
)
print(interaction.output_text)
```

## PDF 最佳做法


使用 PDF 時，請遵循下列最佳做法與資訊，以獲得
最佳結果：

- 如果您的提示詞包含單一 PDF，請在請求中將 PDF 放在文字提示詞之前。
- 如果文件很長，請考慮將其拆分為多個 PDF 來處理。
- 請使用以文字形式呈現文字所建立的 PDF，而不要使用掃描圖片中的文字。這種格式可確保文字是機器可讀的，讓模型相較於掃描圖片 PDF 更容易編輯、搜尋與操作。處理合約等文字密集的文件時，這種做法能提供最佳結果。

<br />

## 限制


雖然 Gemini 多模態模型在許多多模態使用情境中
功能強大，但瞭解模型的限制也很重要：

- **空間推理**：模型在定位 PDF 中的文字或物件時並不精確。它們可能只會傳回物件的近似數量。
- **準確性**：模型在解讀 PDF 文件中的手寫文字時，可能會產生幻覺。

<br />

## 後續步驟

- 瞭解如何 [傳送聊天提示詞請求](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini.md.txt)。
- 瞭解 [負責任的 AI 最佳做法與 Agent Platform 的安全篩選器](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai.md.txt)。