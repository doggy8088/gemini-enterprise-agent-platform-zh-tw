---
title: "使用 Gemini 編輯圖片"
original_title: "Gemini Edit Images"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images"
lastmod: "2026-11-24T18:06:28+00:00"
---

> [!NOTE]
> 如要查看使用 Gemini 編輯圖片的範例，
> 請在下列其中一個環境中執行
> 「Gemini Nano Banana 2.1 Image Generation in Gemini Enterprise Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)

Gemini 支援改良的圖片編輯與多輪編輯，並
支援更新後的安全篩選器，提供更彈性且限制較少的
使用體驗。

下列 Gemini 模型支援圖片編輯：

#### 點擊展開支援的模型

- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)

如需模型功能的詳細資訊，請參閱 [Gemini
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models)。

### 編輯圖片

### Console

如要編輯圖片，請按照下列步驟操作：

1. 開啟 [**Agent Studio \> Create prompt**](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)。
2. 點擊 **Switch model**，然後選取其中一個顯示的模型。
3. 在 **Outputs** 面板中，從下拉式選單選取 **Image and text**。
4. 點擊 **Insert media** ()，從選單中選取來源，然後按照對話框的指示操作。
5. 在 **Write a prompt** 文字區域中，寫下您想對圖片做的編輯。
6. 點擊 **Prompt** () 按鈕。


Gemini 會根據您的描述，產生所提供圖片的編輯版本。
這個過程需要幾秒鐘，但視容量而定，
速度可能相對較慢。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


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
    from google.genai.types import GenerateContentConfig, Modality
    from PIL import Image
    from io import BytesIO

    client = genai.Client()

    # Using an image of Eiffel tower, with fireworks in the background.
    image = Image.open("test_resources/example-image-eiffel-tower.png")

    response = client.models.generate_content(
        model="gemini-3.1-flash-image",
        contents=[image, "Edit this image to make it look like a cartoon."],
        config=GenerateContentConfig(response_modalities=[Modality.TEXT, Modality.IMAGE]),
    )
    for part in response.candidates[0].content.parts:
        if part.text:
            print(part.text)
        elif part.inline_data:
            image = Image.open(BytesIO((part.inline_data.data)))
            image.save("output_folder/bw-example-image.png")

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要瞭解詳情，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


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
    import com.google.genai.types.Blob;
    import com.google.genai.types.Candidate;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.Part;
    import java.awt.image.BufferedImage;
    import java.io.ByteArrayInputStream;
    import java.io.File;
    import java.io.IOException;
    import java.nio.file.Files;
    import java.nio.file.Paths;
    import java.util.ArrayList;
    import java.util.List;
    import javax.imageio.ImageIO;

    public class ImageGenMmFlashEditImageWithTextAndImage {

      public static void main(String[] args) throws IOException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash-image";
        String outputFile = "resources/output/bw-example-image.png";
        generateContent(modelId, outputFile);
      }

      // Edits an image with image and text input
      public static void generateContent(String modelId, String outputFile) throws IOException {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client = Client.builder().location("global").vertexAI(true).build()) {

          byte[] localImageBytes =
              Files.readAllBytes(Paths.get("resources/example-image-eiffel-tower.png"));

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  Content.fromParts(
                      Part.fromBytes(localImageBytes, "image/png"),
                      Part.fromText("Edit this image to make it look like a cartoon.")),
                  GenerateContentConfig.builder().responseModalities("TEXT", "IMAGE").build());

          // Get parts of the response
          List<Part> parts =
              response
                  .candidates()
                  .flatMap(candidates -> candidates.stream().findFirst())
                  .flatMap(Candidate::content)
                  .flatMap(Content::parts)
                  .orElse(new ArrayList<>());

          // For each part print text if present, otherwise read image data if present and
          // write it to the output file
          for (Part part : parts) {
            if (part.text().isPresent()) {
              System.out.println(part.text().get());
            } else if (part.inlineData().flatMap(Blob::data).isPresent()) {
              BufferedImage image =
                  ImageIO.read(new ByteArrayInputStream(part.inlineData().flatMap(Blob::data).get()));
              ImageIO.write(image, "png", new File(outputFile));
            }
          }

          System.out.println("Content written to: " + outputFile);

          // Example response:
          // No problem! Here's the image in a cartoon style...
          //
          // Content written to: resources/output/bw-example-image.png
        }
      }
    }

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要瞭解詳情，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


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
    	"os"

    	"google.golang.org/genai"
    )

    // generateImageMMFlashEditWithTextImg demonstrates editing an image with text and image inputs.
    func generateImageMMFlashEditWithTextImg(w io.Writer) error {
    	// TODO(developer): Update below lines
    	outputFile := "bw-example-image.png"
    	inputFile := "example-image-eiffel-tower.png"
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	image, err := os.ReadFile(inputFile)
    	if err != nil {
    		return fmt.Errorf("failed to read image: %w", err)
    	}

    	modelName := "gemini-2.5-flash-image"
    	prompt := "Edit this image to make it look like a cartoon."
    	contents := []*genai.Content{
    		{
    			Role: "user",
    			Parts: []*genai.Part{
    				{Text: prompt},
    				{InlineData: &genai.Blob{
    					MIMEType: "image/png",
    					Data:     image,
    				}},
    			},
    		},
    	}
    	resp, err := client.Models.GenerateContent(ctx,
    		modelName,
    		contents,
    		&genai.GenerateContentConfig{
    			ResponseModalities: []string{
    				string(genai.ModalityText),
    				string(genai.ModalityImage),
    			},
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
    		return fmt.Errorf("no content was generated")
    	}

    	for _, part := range resp.Candidates[0].Content.Parts {
    		if part.Text != "" {
    			fmt.Fprintln(w, part.Text)
    		} else if part.InlineData != nil {
    			if len(part.InlineData.Data) > 0 {
    				if err := os.WriteFile(outputFile, part.InlineData.Data, 0644); err != nil {
    					return fmt.Errorf("failed to save image: %w", err)
    				}
    				fmt.Fprintln(w, outputFile)
    			}
    		}
    	}

    	// Example response:
    	// Here's the image of the Eiffel Tower and fireworks, cartoonized for you!
    	// Cartoon-style edit:
    	//  - Simplified the Eiffel Tower with bolder lines and slightly exaggerated proportions.
    	//  - Brightened and saturated the colors of the sky, fireworks, and foliage for a more vibrant, cartoonish look.
    	//  ....
    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const fs = require('fs');
    const {GoogleGenAI, Modality} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION =
      process.env.GOOGLE_CLOUD_LOCATION || 'us-central1';

    const FILE_NAME = 'test-data/example-image-eiffel-tower.png';

    async function generateImage(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const imageBytes = fs.readFileSync(FILE_NAME);

      const response = await client.models.generateContent({
        model: 'gemini-2.5-flash-image',
        contents: [
          {
            role: 'user',
            parts: [
              {
                inlineData: {
                  mimeType: 'image/png',
                  data: imageBytes.toString('base64'),
                },
              },
              {
                text: 'Edit this image to make it look like a cartoon',
              },
            ],
          },
        ],
        config: {
          responseModalities: [Modality.TEXT, Modality.IMAGE],
        },
      });

      for (const part of response.candidates[0].content.parts) {
        if (part.text) {
          console.log(`${part.text}`);
        } else if (part.inlineData) {
          const outputDir = 'output-folder';
          if (!fs.existsSync(outputDir)) {
            fs.mkdirSync(outputDir, {recursive: true});
          }
          const imageBytes = Buffer.from(part.inlineData.data, 'base64');
          const filename = `${outputDir}/bw-example-image.png`;
          fs.writeFileSync(filename, imageBytes);
        }
      }

      // Example response:
      // Okay, I will edit this image to give it a cartoonish style, with bolder outlines, simplified details, and more vibrant colors.
      return response;
    }

### REST


在終端機中執行下列指令，在目前目錄中建立或覆寫這個檔案：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${API_ENDPOINT}:generateContent \
  -d '{
    "contents": {
      "role": "USER",
      "parts": [
        {"fileData": {
          "mimeType": "image/jpg",
          "fileUri": "FILE_NAME"
          }
        },
        {"text": "Convert this photo to black and white, in a cartoonish style."},
      ]

    },
    "generationConfig": {
      "imageConfig": {
        "aspectRatio": "16:9",
        "imageSize": "4K",
        "responseModalities": ["TEXT", "IMAGE"],
        "imageOutputOptions": {
          "mimeType": "image/png"
        },
      "personGeneration": "allow_all"
      },
    },
    "safetySettings": {
      "method": "PROBABILITY",
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
  }' 2>/dev/null >response.json
```

<br />

如需模型功能的詳細資訊，包括支援的長寬比
與輸出解析度，請參閱 [Gemini
模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models#gemini-models)。

Gemini 會根據您的描述產生圖片。這個過程需要
幾秒鐘，但視容量而定，速度可能相對較慢。

### 將編輯後的圖片儲存至 Cloud Storage

使用 Gemini 圖片模型 (例如
[Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
(`gemini-nano-banana-2.1`)) 透過 `generateContent` 與
`streamGenerateContent` API 編輯圖片時，您可以設定 `outputConfig.outputUriPrefix` 與
`generationConfig.responseFormat[].image.delivery` 為 `"URI"`，將編輯後的
圖片直接寫入 Cloud Storage 值區，並收到
`fileData.fileUri` 參照，而非內嵌的 base64 位元組。如需支援的
模型、設定說明與請求語法，請參閱 [將產生的圖片儲存至
Cloud Storage](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation#save-generated-images-cloud-storage)。

### 多輪圖片編輯

多輪編輯讓您能在模型顯示編輯後的圖片回應後，再以變更內容回應模型。

> [!NOTE]
> **注意：** 如果您將編輯後的圖片儲存至不同專案的 Cloud Storage 值區，然後在後續對話輪次中參照這些圖片，呼叫專案的 Gemini Enterprise Agent Platform 服務代理程式必須具有該 Cloud Storage 值區的讀取權限。詳情請參閱 [Cloud Storage 輸出限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation.md.txt#cloud-storage-output-limitations)。

下列 Gemini 模型支援多輪編輯：

#### 點擊展開支援的模型

- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)

每個內嵌附件不得超過 256 MB，壓縮後的請求酬載總計不得超過 500 MiB。

如要試用多輪圖片編輯，請參閱 [Gemini Nano Banana 2.1 Image Generation in Agent Platform](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb) 筆記本。

如要查看使用 Gemini 3 Pro Image 進行多輪圖片建立與編輯的相關程式碼範例，請參閱
[使用思考簽章進行多輪圖片編輯的範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures.md.txt#multi-turn-image-editing)。

## 後續步驟

請參閱下列連結，瞭解 Gemini 圖片產生的詳細資訊：

- [使用
  Gemini 產生圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation)

- [Gemini 圖片產生最佳
  做法](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices)

- [Gemini 圖片產生
  限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations)

- [Gemini 圖片產生與負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
